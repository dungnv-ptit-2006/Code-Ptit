n = int(input())
a = list(map(int, input().split()))

cac_buoc = []

for i in range(n - 1):
    min_idx = i
    for j in range(i + 1, n):
        if a[j] < a[min_idx]:
            min_idx = j
    a[i], a[min_idx] = a[min_idx], a[i]
    cac_buoc.append(a.copy())

for i in range(len(cac_buoc) - 1, -1, -1):
    print(f'Buoc {i + 1}:', *cac_buoc[i])