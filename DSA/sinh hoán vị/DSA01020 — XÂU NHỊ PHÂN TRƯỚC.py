t = int(input())
for _ in range(t):
    s = list(input().strip())
    
    i = len(s) - 1
    while i >= 0 and s[i] == '0':
        i -= 1
        
    if i < 0:
        print('1' * len(s))
    else:
        s[i] = '0'
        for j in range(i + 1, len(s)):
            s[j] = '1'
        print(''.join(s))