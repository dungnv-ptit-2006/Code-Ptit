n = int(input())
a = list(map(int, input().split()))

da_gap = set()
ket_qua = []

for v in a:
    if v not in da_gap:
        da_gap.add(v)
        ket_qua.append(v)

print(' '.join(map(str, ket_qua)))