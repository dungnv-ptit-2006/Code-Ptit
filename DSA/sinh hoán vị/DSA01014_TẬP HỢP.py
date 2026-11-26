from itertools import combinations

while True:
    n, k, s = map(int, input().split())
    if n == k == s == 0:
        break

    count = 0
    for c in combinations(range(1, n + 1), k):
        if sum(c) == s:
            count += 1

    print(count)