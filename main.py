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
            for m in pat.finditer(d):
                g = m.group()
                out.append(g[0])
                out += str(len(g)).encode()
            return out
    prev = -1
    n = 0
    for c in d:
        if c == prev:
            n += 1
        else:
            if n:
                if n < 10:
                    out += PAIR[(prev - 97) * 10 + n]
                else:
                    out.append(prev)
                    out += str(n).encode()
            prev = c
            n = 1
    if n:
        if n < 10:
            out += PAIR[(prev - 97) * 10 + n]
        else:
            out.append(prev)
            out += str(n).encode()
    return out


def main():
    d = sys.stdin.buffer.read().strip()
    out = encode(d)
    out.append(10)
    sys.stdout.buffer.write(out)


if __name__ == '__main__':
    main()
