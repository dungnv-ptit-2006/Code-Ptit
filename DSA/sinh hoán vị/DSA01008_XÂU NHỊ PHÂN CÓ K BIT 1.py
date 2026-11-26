from itertools import combinations

t = int(input())
for _ in range(t):
    n, k = map(int, input().split())
    res = []

    for pos in combinations(range(n), k):
        s = ['0'] * n
        for p in pos:
            s[p] = '1'
        res.append(''.join(s))

    res.sort()
    for x in res:
        print(x)
        