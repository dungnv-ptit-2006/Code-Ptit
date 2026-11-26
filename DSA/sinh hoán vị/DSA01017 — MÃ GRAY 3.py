t = int(input())
for _ in range(t):
    s = input().strip()
    res = s[0]
    for i in range(1, len(s)):
        if s[i] == s[i-1]:
            res += '0'
        else:
            res += '1'
    print(res)