from itertools import permutations
t = int(input())
for _ in range(t):
    n=int(input())
    res=[]
    for p in permutations(range(1,n+1)):
        res.append(''.join(map(str,p)))
    print(' '.join(res))