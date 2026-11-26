import sys

data = list(map(int, sys.stdin.buffer.read().split()))
idx = 0
t = data[idx]
idx += 1

out = []

for _ in range(t):
    n = data[idx]
    idx += 1

    a = data[idx:idx + n]
    idx += n

    b = sorted(a)

    l = 0
    while l < n and a[l] == b[l]:
        l += 1

    r = n - 1
    while r >= 0 and a[r] == b[r]:
        r -= 1

    out.append(f"{l + 1} {r + 1}")

sys.stdout.write('\n'.join(out))