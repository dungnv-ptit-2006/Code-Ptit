t=int(input())
for _ in range(t):
    n=int(input())
    a=list(map(int,input().split()))
   chu_so=set()
    for i in a:
        for j in str(i):
            chu_so.add(j)
    print(' '.join(sorted(chu_so)))