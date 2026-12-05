import struct
SRC='/mnt/user-data/attachments/5914de6d-5c75-5a51-b72b-ea3a17fc152e/4483876f-default.exe'
e=bytearray(open(SRC,'rb').read()); B=0x82000000
rd=lambda va: struct.unpack_from('>I',e,va-B)[0]
wr=lambda va,w: struct.pack_into('>I',e,va-B,w)
def D(op,rt,ra,imm): return (op<<26)|(rt<<21)|(ra<<16)|(imm&0xFFFF)
def bl(frm,to):
    d=to-frm; assert -(1<<25)<=d<(1<<25) and d%4==0; return 0x48000001|(d&0x03FFFFFC)
def bc(op,frm,to):
    d=to-frm; assert d%4==0 and 0<d<0x8000; return op|(d&0xFFFC)
BGT=0x41810000; BNE=0x40820000
C=0x829D6430; PADTYPE=0x823D9B18; MKSYM=0x82512998
S0=C+0xC0; S1=S0+8
def hi(a): return ((a>>16)+(1 if a&0x8000 else 0))&0xFFFF
def lo(a): return a&0xFFFF
DONE=C+0x70
code=[
 ("mflr r12",0x7D8802A6),
 ("stw r12,-8(r1)",D(36,12,1,-8)),
 ("stwu r1,-0x70(r1)",D(37,1,1,-0x70)),
 ("stw r3,0x50(r1)          ; out ptr",D(36,3,1,0x50)),
 ("stw r4,0x54(r1)          ; pad slot",D(36,4,1,0x54)),
 ("bl sub_823D9B18          ; original lookup",bl(C+0x14,PADTYPE)),
 ("lwz r4,0x54(r1)",D(32,4,1,0x54)),
 ("cmplwi r4,3",0x28040003),
 ("bgt done                 ; only pad slots 0-3",bc(BGT,C+0x20,DONE)),
 ("addi r3,r1,0x58",D(14,3,1,0x58)),
 ("lis r4,hi(S0)            ; \"analog\"",D(15,4,0,hi(S0))),
 ("addi r4,r4,lo(S0)",D(14,4,4,lo(S0))),
 ("bl sub_82512998          ; make Symbol",bl(C+0x30,MKSYM)),
 ("lwz r10,0(r3)",D(32,10,3,0)),
 ("lwz r9,0x50(r1)",D(32,9,1,0x50)),
 ("lwz r8,0(r9)             ; symbol returned by lookup",D(32,8,9,0)),
 ("cmplw r8,r10",0x7C085040),
 ("bne done                 ; not 'analog' -> leave alone",bc(BNE,C+0x44,DONE)),
 ("lwz r4,0x54(r1)",D(32,4,1,0x54)),
 ("rlwinm r4,r4,3,0,28      ; slot*8",(21<<26)|(4<<21)|(4<<16)|(3<<11)|(0<<6)|(28<<1)),
 ("lis r5,hi(S1)            ; \"analog0\"..",D(15,5,0,hi(S1))),
 ("addi r5,r5,lo(S1)",D(14,5,5,lo(S1))),
 ("add r4,r4,r5",0x7C842A14),
 ("addi r3,r1,0x58",D(14,3,1,0x58)),
 ("bl sub_82512998          ; Symbol 'analogN'",bl(C+0x60,MKSYM)),
 ("lwz r11,0(r3)",D(32,11,3,0)),
 ("lwz r9,0x50(r1)",D(32,9,1,0x50)),
 ("stw r11,0(r9)            ; replace result",D(36,11,9,0)),
 ("lwz r3,0x50(r1)          ; done",D(32,3,1,0x50)),
 ("addi r1,r1,0x70",D(14,1,1,0x70)),
 ("lwz r12,-8(r1)",D(32,12,1,-8)),
 ("mtlr r12",0x7D8803A6),
 ("blr",0x4E800020),
]
assert C+4*len(code)==C+0x84 and C+4*len(code)<=S0
strings=b''.join(s.ljust(8,b'\0') for s in (b'analog',b'analog0',b'analog1',b'analog2',b'analog3'))
n=0xC0+len(strings)
for i in range(n//4): assert rd(C+4*i)==0
for i,(t,w) in enumerate(code): wr(C+4*i,w)
e[C-B+0xC0:C-B+0xC0+len(strings)]=strings
for site in (0x8225C7B0,0x82260F6C):
    assert rd(site)==bl(site,PADTYPE), hex(site)
    wr(site,bl(site,C))
open('default_patched_v2.exe','wb').write(e)
with open('patch_v2_listing.txt','w') as f:
    f.write("HOOKS (replace 'bl sub_823D9B18' with 'bl 829D6430'):\n")
    for s in (0x8225C7B0,0x82260F6C): f.write("  %08X: %08X -> %08X\n"%(s,bl(s,PADTYPE),bl(s,C)))
    f.write("\nNEW CODE at %08X (padding after .text):\n"%C)
    for i,(t,w) in enumerate(code): f.write("  %08X: %08X  %s\n"%(C+4*i,w,t))
    f.write("\nSTRINGS at %08X: analog, analog0, analog1, analog2, analog3 (8 bytes each)\n"%S0)
print(open('patch_v2_listing.txt').read())
o=open(SRC,'rb').read(); print("changed bytes:",sum(1 for i in range(len(o)) if o[i]!=e[i]))
