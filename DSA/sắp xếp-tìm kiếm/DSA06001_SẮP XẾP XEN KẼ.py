t= int(input())
for _ in range(t):
    n= int(input())
    a= list(map(int, input().split()))
    a.sort()
    res=[]
    l,r=0,n-1
    while l<=r:
    
        if l==r:
            res.append(a[l])
        else
            res.append(a[l])
            res.append(a[r])
        l+=1
        r-=1
    print(' '.join(map(str, res)))