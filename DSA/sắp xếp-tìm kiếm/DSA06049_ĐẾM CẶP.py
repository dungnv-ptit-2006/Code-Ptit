import sys
from bisect import bisect_left

input = sys.stdin.readline

t = int(input())
for _ in range(t):
    n, k = map(int, input().split())
    a = list(map(int, input().split()))
    a.sort()

    count = 0
    for i in range(n):
        # Tìm vị trí đầu tiên có a[j] >= a[i] + k
        pos = bisect_left(a, a[i] + k, i + 1)
        count += pos - i - 1

    print(count)