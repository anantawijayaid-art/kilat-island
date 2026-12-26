ENTRY(_start)
SECTIONS { . = 0x42000000; .text : { *(.text._start) *(.text*) } .rodata : { *(.rodata*) *(.srodata*) } .data : { *(.data*) *(.sdata*) } .bss : { *(.bss*) *(.sbss*) } /DISCARD/ : { *(.eh_frame*) *(.comment) } }
