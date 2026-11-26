t= int(input())
a= list(map(int, input().split()))
x= int(input())
kq=[]
for i in a:
    if i!=x:
        kq.append(i)
print(' '.join(map(str, kq)))