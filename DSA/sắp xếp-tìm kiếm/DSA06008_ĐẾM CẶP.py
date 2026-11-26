import sys
from bisect import bisect_left

data = list(map(int, sys.stdin.buffer.read().split()))
idx = 0
t = data[idx]; idx += 1
out = []

for _ in range(t):
    n = data[idx]; idx += 1
    m = data[idx]; idx += 1
    X = data[idx:idx + n]; idx += n
    Y = data[idx:idx + m]; idx += m

    Y.sort()
    count = 0
    for x in X:
        count += bisect_left(Y, x)
    out.append(str(count))

sys.stdout.write('\n'.join(out))