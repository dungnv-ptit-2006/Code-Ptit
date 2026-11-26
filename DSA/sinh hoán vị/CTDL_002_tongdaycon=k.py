n, k = map(int, input().split())
v = [0] + list(map(int, input().split()))
f = [False] * (n + 1)
ans = []

def check():
    total = 0
    for i in range(1, n + 1):
        if f[i]:
            total += v[i]
    if total == k:
        ans.append(f[:])

def Try(i):
    for j in range(2):
        f[i] = (j == 1)
        if i == n:
            check()
        else:
            Try(i + 1)

Try(1)

for mask in ans:
    row = []
    for j in range(1, n + 1):
        if mask[j]:
            row.append(str(v[j]))
    print(' '.join(row))
print(len(ans))