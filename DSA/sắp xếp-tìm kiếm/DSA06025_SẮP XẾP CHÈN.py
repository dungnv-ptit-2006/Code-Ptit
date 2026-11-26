n=int(input())
a=list(map(int,input().split()))
print(f'{Bước 0}:', a[0])
for i in range(1,n):
    key=a[i]
    j=i-1
    while j>=0 and a[j]>key:
        a[j+1]=a[j]
        j-=1
    a[j+1]=key
    print(f'{Bước {i}}:', *a[:i+1])