n, k = map(int, input().split())
a = list(map(int, input().split()))

cnt = 0

def Try(i, d):
    global cnt
    if d == k:
        cnt += 1
        return
    for j in range(i, n):
        if d == 0 or a[j] > a[i - 1]:
            Try(j + 1, d + 1)

Try(0, 0)
print(cnt)
