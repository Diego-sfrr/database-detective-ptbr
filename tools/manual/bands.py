import sys
import numpy as np
from PIL import Image

def bands(path, xmin=0, gap=3):
    a = np.array(Image.open(path).convert('L'))
    ink = a < 200
    ink[:, :xmin] = False
    rows = ink.sum(1) > 0
    out = []
    y = 0
    H = len(rows)
    while y < H:
        if rows[y]:
            y0 = y
            while y < H and (rows[y] or (y + gap < H and rows[y:y + gap].any())):
                y += 1
            y1 = y
            xs = np.where(ink[y0:y1].any(0))[0]
            out.append((y0, y1, int(xs.min()), int(xs.max())))
        else:
            y += 1
    return out

if __name__ == '__main__':
    p = sys.argv[1]
    xmin = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    for i, b in enumerate(bands(p, xmin)):
        print(i, b)
