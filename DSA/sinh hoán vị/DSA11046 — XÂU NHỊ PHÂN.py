t = int(input())
for _ in range(t):
    n = int(input())
    res = []
    for i in range(2**n):
        res.append(bin(i)[2:].zfill(n))
    print(" ".join(res))