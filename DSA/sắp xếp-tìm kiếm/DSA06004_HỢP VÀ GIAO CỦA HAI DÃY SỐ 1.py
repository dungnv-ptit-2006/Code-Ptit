t = int(input())
for _ in range(t):
    n, m = map(int, input().split())
    a = list(map(int, input().split()))
    b = list(map(int, input().split()))

    set_a = set(a)
    set_b = set(b)

    hop = sorted(set_a | set_b)
    giao = sorted(set_a & set_b)

    print(*hop)
    print(*giao)