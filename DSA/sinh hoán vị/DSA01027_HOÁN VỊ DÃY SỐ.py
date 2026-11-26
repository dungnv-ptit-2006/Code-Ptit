from itertools import permutations
t = int(input())
a=list(map(int,input().split()))
a.sort()
for p in permutations(a):
    print(' '.join(map(str,p)))