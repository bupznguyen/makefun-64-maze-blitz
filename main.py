"""Fastest exact shortest-path solver for batches of grid mazes.

Reads a batch from the single file in /input (or stdin when no input file
exists) and writes one answer line per maze to /output/<id>.out (or stdout).

Each maze: 'R C' then R rows of '.', '#', 'S', 'E'. Answer per maze is the
fewest 4-directional steps from S to E, or -1 when E cannot be reached.

Engine: bidirectional breadth-first search, one layer at a time from each
end in strict alternation. Walls and the visited set of each side are packed
into one bytearray each, so the hot neighbour test is a single byte lookup;
the distance of a cell on the other side is kept in a plain int list and is
only read when the two searches meet. When a layer meets the other side, the
answer is that layer's depth plus the smallest opposite-side distance among
the met cells, which is the shortest path: any shorter path would have met
in an earlier layer. The search stops as soon as one side's component is
exhausted, so a start or exit sealed in a small pocket is answered after
exploring only the pocket, not the whole grid.

Python 3.13, standard library only, no network.
"""

import os
import sys

_TAB = bytes.maketrans(b'#.SE', b'\x01\x00\x00\x00')


def solve(data):
    if data.startswith(b'\xef\xbb\xbf'):
        data = data[3:]
    lines = data.split(b'\n')
    t = int(lines[0])
    idx = 1
    out = []
    tab = _TAB
    for _ in range(t):
        r, c = lines[idx].split(b' ')
        R = int(r)
        C = int(c)
        idx += 1
        rows = lines[idx:idx + R]
        idx += R
        W = C + 2
        N = (R + 2) * W
        wall = bytearray(b'\x01' * W + b''.join(
            b'\x01' + row.translate(tab) + b'\x01' for row in rows) + b'\x01' * W)
        s = e = -1
        for ri, row in enumerate(rows):
            j = row.find(b'S')
            if j >= 0:
                s = (ri + 1) * W + 1 + j
            j = row.find(b'E')
            if j >= 0:
                e = (ri + 1) * W + 1 + j
        fw = wall
        bw = bytearray(fw)
        fw[s] = 1
        bw[e] = 1
        df = [0] * N
        db = [0] * N
        df[s] = 1
        db[e] = 1
        qf = [s]
        qb = [e]
        hf = hb = 0
        ans = -1
        d = 0
        while hf < len(qf) and hb < len(qb):
            d += 1
            end = len(qf)
            best = -1
            while hf < end:
                x = qf[hf]
                hf += 1
                nb = x - 1
                if not fw[nb]:
                    b = db[nb]
                    if b:
                        cand = d + b - 1
                        if best < 0 or cand < best:
                            best = cand
                    else:
                        fw[nb] = 1
                        df[nb] = d + 1
                        qf.append(nb)
                nb = x + 1
                if not fw[nb]:
                    b = db[nb]
                    if b:
                        cand = d + b - 1
                        if best < 0 or cand < best:
                            best = cand
                    else:
                        fw[nb] = 1
                        df[nb] = d + 1
                        qf.append(nb)
                nb = x - W
                if not fw[nb]:
                    b = db[nb]
                    if b:
                        cand = d + b - 1
                        if best < 0 or cand < best:
                            best = cand
                    else:
                        fw[nb] = 1
                        df[nb] = d + 1
                        qf.append(nb)
                nb = x + W
                if not fw[nb]:
                    b = db[nb]
                    if b:
                        cand = d + b - 1
                        if best < 0 or cand < best:
                            best = cand
                    else:
                        fw[nb] = 1
                        df[nb] = d + 1
                        qf.append(nb)
            if best >= 0:
                ans = best
                break
            end = len(qb)
            best = -1
            while hb < end:
                x = qb[hb]
                hb += 1
                nb = x - 1
                if not bw[nb]:
                    f = df[nb]
                    if f:
                        cand = d + f - 1
                        if best < 0 or cand < best:
                            best = cand
                    else:
                        bw[nb] = 1
                        db[nb] = d + 1
                        qb.append(nb)
                nb = x + 1
                if not bw[nb]:
                    f = df[nb]
                    if f:
                        cand = d + f - 1
                        if best < 0 or cand < best:
                            best = cand
                    else:
                        bw[nb] = 1
                        db[nb] = d + 1
                        qb.append(nb)
                nb = x - W
                if not bw[nb]:
                    f = df[nb]
                    if f:
                        cand = d + f - 1
                        if best < 0 or cand < best:
                            best = cand
                    else:
                        bw[nb] = 1
                        db[nb] = d + 1
                        qb.append(nb)
                nb = x + W
                if not bw[nb]:
                    f = df[nb]
                    if f:
                        cand = d + f - 1
                        if best < 0 or cand < best:
                            best = cand
                    else:
                        bw[nb] = 1
                        db[nb] = d + 1
                        qb.append(nb)
            if best >= 0:
                ans = best
                break
        out.append(str(ans))
    return ('\n'.join(out) + '\n').encode()


def main():
    in_dir = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    files = None
    try:
        files = sorted(os.listdir(in_dir))
    except OSError:
        files = None
    if files:
        name = files[0]
        with open(os.path.join(in_dir, name), 'rb') as f:
            data = f.read()
        result = solve(data)
        os.makedirs(out_dir, exist_ok=True)
        stem = name[:-3] if name.endswith('.in') else name
        path = os.path.join(out_dir, stem + '.out')
        with open(path, 'wb') as f:
            f.write(result)
        os.chmod(path, 0o644)
    else:
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))


if __name__ == '__main__':
    main()
