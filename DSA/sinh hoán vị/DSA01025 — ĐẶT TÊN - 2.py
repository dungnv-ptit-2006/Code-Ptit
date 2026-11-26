from itertools import combinations
t = int(input())
for _ in range(t):
    n,k = map(int, input().split())
    a = [chr(ord('A')+i) for i in range(n)]
    for c in combinations(a,k):
        print(''.join(c))