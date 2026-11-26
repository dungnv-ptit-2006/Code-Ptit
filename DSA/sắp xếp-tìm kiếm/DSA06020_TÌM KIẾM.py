t = int(input())
for _ in range(t):
    n, x = map(int, input().split())
    a = list(map(int, input().split()))

    if x in a:
        print(1)
    else:
        print(-1)