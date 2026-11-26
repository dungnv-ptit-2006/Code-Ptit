t=int(input())
for _ in range(t):
    n,x= map(int, input().split())
    a=list(map(int, input().split()))
    dem=a.count(x)
    if dem==0:
        print(-1)
    else:
        print(dem)