from itertools import permutations

t = int(input())
for _ in range(t):
    n, k = map(int, input().split())
    c = [list(map(int, input().split())) for _ in range(n)]
    
    ans = []
    for p in permutations(range(n)):
        tong = 0
        for i in range(n):
            tong += c[i][p[i]]
            
        if tong == k:
            ans.append([x + 1 for x in p])
            
    print(len(ans))
    for a in ans:
        print(*a)
        