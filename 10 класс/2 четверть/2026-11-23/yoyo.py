n = 256
m = 256
with open('pic3.bmp', 'wb') as f:
    f.write(b'B')
    f.write(b'M')
    f.write((54 + n * m * 3).to_bytes(4, 'little'))
    f.write((0).to_bytes(4, 'little'))
    f.write((54).to_bytes(4, 'little'))
    f.write((40).to_bytes(4, 'little'))
    f.write((m).to_bytes(4, 'little'))
    f.write((n).to_bytes(4, 'little'))
    f.write((1).to_bytes(2, 'little'))
    f.write((24).to_bytes(2, 'little'))
    f.write((0).to_bytes(4, 'little'))
    f.write((n * m * 3).to_bytes(4, 'little'))
    f.write((0).to_bytes(4, 'little'))
    f.write((0).to_bytes(4, 'little'))
    f.write((0).to_bytes(4, 'little'))
    f.write((0).to_bytes(4, 'little'))
    for y in range(m):
        yy = m - 1 - y
        for x in range(n):
            v = (x + yy) * 255 // (n + m - 2)
            f.write(v.to_bytes(1, 'little'))
            f.write(v.to_bytes(1, 'little'))
            f.write(v.to_bytes(1, 'little'))