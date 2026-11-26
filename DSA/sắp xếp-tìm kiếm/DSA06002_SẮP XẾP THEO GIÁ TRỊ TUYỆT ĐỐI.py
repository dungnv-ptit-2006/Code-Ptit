t=int(input())
for _ in range(t):
    n,x = map(int, input().split())
    a=list(map(int, input().split()))
    a.sort(key=lambda v: abs(x-v))
    print(' '.join(map(str, a)))