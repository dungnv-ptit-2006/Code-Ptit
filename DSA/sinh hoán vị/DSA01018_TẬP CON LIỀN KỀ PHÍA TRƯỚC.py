t = int(input())
for _ in range(t):
    n, k = map(int, input().split())
    M = list(map(int, input().split()))
    
    s = ['1'] * n
    for x in M:
        s[x - 1] = '0'
        
    i = n - 2
    while i >= 0 and s[i] <= s[i + 1]:
        i -= 1
        
    if i >= 0:
        j = n - 1
        while s[j] >= s[i]:
            j -= 1
        s[i], s[j] = s[j], s[i]
        
    l, r = i + 1, n - 1
    while l < r:
        s[l], s[r] = s[r], s[l]
        l += 1
        r -= 1
        
    for idx in range(n):
        if s[idx] == '0':
            print(idx + 1, end=' ')
    print()