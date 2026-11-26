from itertools import permutations
t = int(input())
for _ in range(t):
    n= int(input())
    a=tuple(map(int,input().split()))
    dem=0
    for p in permutations(range(1, n + 1)):
        dem+=1
        if p==a:
            print(dem)
            break