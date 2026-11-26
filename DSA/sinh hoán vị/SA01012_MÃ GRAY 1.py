t = int(input())
for _ in range(t):
    n = int(input())
    res = []
    for i in range(1 << n):
        g = i ^ (i >> 1)
        res.append(format(g, '0' + str(n) + 'b'))
    print(' '.join(res))

