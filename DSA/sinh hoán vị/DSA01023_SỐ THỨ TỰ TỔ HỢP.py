from itertools import combinations
t = int(input())
for _ in range(t):
    n, k = map(int, input().split())
    a= tuple(map(int,input().split()))
    dem=0
    for c in combinations(range(1, n + 1), k):
        dem+=1
        if c==a:
            print(dem)
            break
  