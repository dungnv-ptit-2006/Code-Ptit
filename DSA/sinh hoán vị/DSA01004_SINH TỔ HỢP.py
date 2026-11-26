t = int(input())
for _ in range(t):
    n, k = map(int, input().split())
    res = []

    def Try(i, p):
        if len(p) == k:
            res.append(''.join(map(str, p)))
            return
        for j in range(i, n + 1):
            Try(j + 1, p + [j])

    Try(1, [])
    print(' '.join(res))