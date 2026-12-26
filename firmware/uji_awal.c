/* titik masuk untuk emulator: argumen lewat register a0..a7 */
#include "kilat.h"
void _start(void){ for(;;); }
void *memset(void*d,int v,unsigned long n){char*p=d;while(n--)*p++=v;return d;}
void *memcpy(void*d,const void*s,unsigned long n){char*p=d;const char*q=s;while(n--)*p++=*q++;return d;}
