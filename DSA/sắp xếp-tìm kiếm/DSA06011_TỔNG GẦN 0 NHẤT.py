t=int(input())
for _ in range(t):
    n=int(input())
    a=list(map(int,input().split()))
    a.sort()
    res=a[0]+a[1]
    l,r=0,n-1
    while l<r:
        s=a[l]+a[r]
        if abs(s)<abs(res) or (abs(s)==abs(res) and s<res):

            res=s
        if s<0:
            l+=1
        else:
            r-=1

    print(res)
