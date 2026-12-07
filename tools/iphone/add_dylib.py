"""Agrega LC_LOAD_DYLIB <path> al slice arm64 de un Mach-O (fat o thin), usando el relleno del header.
Uso: add_dylib.py binario @executable_path/x.dylib"""
import struct, sys
p, dl = sys.argv[1], sys.argv[2].encode()
d = bytearray(open(p, 'rb').read())
bases = []
if struct.unpack_from('>I', d, 0)[0] == 0xcafebabe:
    for i in range(struct.unpack_from('>I', d, 4)[0]):
        ct, cs, off, size, al = struct.unpack_from('>IIIII', d, 8 + i * 20)
        if ct == 0x0100000c: bases.append(off)
else:
    bases.append(0)
for b in bases:
    assert struct.unpack_from('<I', d, b)[0] == 0xfeedfacf
    ncmds, sizeofcmds = struct.unpack_from('<II', d, b + 16)
    o, first = b + 32, None
    for _ in range(ncmds):
        cmd, sz = struct.unpack_from('<II', d, o)
        if cmd == 0xc and dl in d[o:o + sz]: sys.exit('ya estaba')
        if cmd == 0x19:  # LC_SEGMENT_64: buscar el offset de la primera sección con datos
            nsect = struct.unpack_from('<I', d, o + 64)[0]
            for s in range(nsect):
                so = struct.unpack_from('<I', d, o + 72 + s * 80 + 48)[0]
                if so and (first is None or so < first): first = so
        o += sz
    name = dl + b'\0'
    cl = (24 + len(name) + 7) & ~7
    end = b + 32 + sizeofcmds
    assert end + cl <= b + first, f'sin espacio en el header ({b + first - end} libres)'
    assert not any(d[end:end + cl]), 'relleno no vacío'
    lc = struct.pack('<IIIIII', 0xc, cl, 24, 2, 0x10000, 0x10000) + name
    d[end:end + cl] = lc.ljust(cl, b'\0')
    struct.pack_into('<II', d, b + 16, ncmds + 1, sizeofcmds + cl)
    print(f'LC_LOAD_DYLIB agregado en slice @0x{b:x} ({b + first - end - cl} bytes libres quedan)')
open(p, 'wb').write(d)
