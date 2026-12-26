
import struct,sys,json,numpy as np
from unicorn import *; from unicorn.riscv_const import *
from elf import muat
class Cip:
    def __init__(s,p):
        s.u=Uc(UC_ARCH_RISCV,UC_MODE_RISCV32);s.sym,segs=muat(p)
        s.u.mem_map(0x42000000,0x100000);s.u.mem_map(0x3FC80000,0x64000);s.flash=0;s.data=0
        for va,b,ms,fl in segs:
            s.u.mem_write(va,b);s.flash=max(s.flash,va+len(b)-0x42000000)
        s.RAM=0x3FC80000;s.TOP=0x3FC80000+0x60000;s.n=0;s.lo=s.TOP
    def panggil(s,f,args,hitung=False):
        u=s.u;R=[UC_RISCV_REG_A0,UC_RISCV_REG_A1,UC_RISCV_REG_A2,UC_RISCV_REG_A3,UC_RISCV_REG_A4,UC_RISCV_REG_A5,UC_RISCV_REG_A6]
        for r,a in zip(R,args):u.reg_write(r,a if isinstance(a,int) else struct.unpack('<I',struct.pack('<f',a))[0])
        u.reg_write(UC_RISCV_REG_SP,s.TOP);u.reg_write(UC_RISCV_REG_RA,0x420F0000)
        hk=None
        if hitung:
            u.ctl_flush_tb();s.n=0;s.lo=s.TOP
            def hc(uc,ad,sz,d):
                s.n+=1;p=uc.reg_read(UC_RISCV_REG_SP)
                if p<s.lo:s.lo=p
            hk=u.hook_add(UC_HOOK_CODE,hc)
        u.emu_start(s.sym[f],0x420F0000)
        if hk:u.hook_del(hk);u.ctl_flush_tb()
        return u.reg_read(UC_RISCV_REG_A0)
