#!/usr/bin/env python3
"""Apply the controller-key patch to an UNENCRYPTED, UNCOMPRESSED default.xex.

usage: python apply_patch_to_xex.py original_default.exe default_patched.exe in.xex out.xex

It never edits in.xex. It finds each patch site inside the xex by matching the
64 bytes that precede it in the original exe, checks that the bytes at the site
are what we expect, and only then writes the new bytes into a copy.
"""
import sys

BASE = 0x82000000
# (virtual address, length in bytes)
REGIONS = [(0x8225C7B0, 4), (0x82260F6C, 4), (0x829D6430, 0xE8)]
CONTEXT = 64

def main():
    if len(sys.argv) != 5:
        sys.exit(__doc__)
    orig = open(sys.argv[1], 'rb').read()
    new = open(sys.argv[2], 'rb').read()
    xex = bytearray(open(sys.argv[3], 'rb').read())
    if len(orig) != len(new):
        sys.exit("original and patched exe differ in size")
    changed = 0
    for va, n in REGIONS:
        off = va - BASE
        ctx = orig[off - CONTEXT: off]
        hits = []
        i = xex.find(ctx)
        while i != -1:
            hits.append(i)
            i = xex.find(ctx, i + 1)
        if len(hits) != 1:
            sys.exit("site %08X: context found %d times in the xex (need exactly 1).\n"
                     "The xex is probably still encrypted or compressed; "
                     "run xextool to make it unencrypted and uncompressed first." % (va, len(hits)))
        pos = hits[0] + CONTEXT
        if bytes(xex[pos:pos + n]) != orig[off:off + n]:
            sys.exit("site %08X: bytes in the xex are not the expected original bytes" % va)
        xex[pos:pos + n] = new[off:off + n]
        print("patched %08X (%d bytes) at xex file offset 0x%X" % (va, n, pos))
        changed += 1
    open(sys.argv[4], 'wb').write(xex)
    print("wrote", sys.argv[4], "(%d sites)" % changed)

main()
