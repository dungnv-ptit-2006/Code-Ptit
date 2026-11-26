t = int(input())
for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))
    cac_buoc = []

    for i in range(n - 1):
        for j in range(i + 1, n):
            if a[i] > a[j]:
                a[i], a[j] = a[j], a[i]
        cac_buoc.append(a.copy())

    for i in range(len(cac_buoc) - 1, -1, -1):
        print(f'Buoc {i + 1}:', *cac_buoc[i])