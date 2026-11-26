from itertools import permutations
t = int(input())
for _ in range(t):
    n=int(input())
    res=[]
    for i in permutations (range(n,0,-1)):
        res.append(''.join(map(str,i)))
    print(' '.join(res))