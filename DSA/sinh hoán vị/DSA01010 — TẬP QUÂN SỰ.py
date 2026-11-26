t = int(input())
for _ in range(t):
    n, k = map(int, input().split())
    a = list(map(int, input().split()))
    
    b = a.copy()
    i = k - 1
    while i >= 0 and b[i] == n - k + i + 1:
        i -= 1
        
    if i < 0:
        print(k)
    else:
        b[i] += 1
        for j in range(i + 1, k):
            b[j] = b[j - 1] + 1
        print(k - len(set(a) & set(b)))