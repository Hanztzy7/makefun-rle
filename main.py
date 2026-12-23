import sys

PAIR = [bytes([c]) + str(n).encode() for c in range(97, 123) for n in range(10)]


def encode(d):
    out = bytearray()
    L = len(d)
    if L > 8192:
        import re
        pat = re.compile(rb'a+|b+|c+|d+|e+|f+|g+|h+|i+|j+|k+|l+|m+|n+|o+|p+|q+|r+|s+|t+|u+|v+|w+|x+|y+|z+')
        s = d[:2048] + d[L // 2 - 1024:L // 2 + 1024] + d[-2048:]
        runs = len(pat.findall(s))
        if runs and len(s) / runs >= 6:
            parts = []
            add = parts.append
            for m in pat.finditer(d):
                g = m.group()
                n = len(g)
                if n < 10:
                    add(PAIR[(g[0] - 97) * 10 + n])
                else:
                    add(g[:1])
                    add(str(n).encode())
            return bytearray(b''.join(parts))
    pair = PAIR
    prev = -1
    n = 0
    # Sentinel 0 (never in lowercase input) flushes the final run in-loop.
    for c in d + b'\0':
        if c == prev:
            n += 1
        else:
            if n:
                if n < 10:
                    out += pair[(prev - 97) * 10 + n]
                else:
                    out.append(prev)
                    out += str(n).encode()
            prev = c
            n = 1
    return out


def main():
    d = sys.stdin.buffer.read().strip()
    out = encode(d)
    out.append(10)
    sys.stdout.buffer.write(out)


if __name__ == '__main__':
    main()
