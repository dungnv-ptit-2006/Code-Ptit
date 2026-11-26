t = int(input())
for _ in range(t):
    n, k = map(int, input().split())
    a = list(map(int, input().split()))

    i = k - 1
    while i >= 0 and a[i] == n - k + i + 1:
        i -= 1

    if i < 0:
        for j in range(k):
            a[j] = j + 1
    else:
        a[i] += 1
        for j in range(i + 1, k):
            a[j] = a[j - 1] + 1

    print(*a)