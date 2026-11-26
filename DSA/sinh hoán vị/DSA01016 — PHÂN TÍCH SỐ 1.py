t = int(input())
for _ in range(t):
    n = int(input())
    S = []
    
    def Try(k, tong, s):
        for i in range(k, 0, -1):
            if tong == n:
                S.append("(" + s[:-1] + ")")
                return
            elif tong < n:
                Try(i, tong + i, s + str(i) + " ")
                
    Try(n, 0, "")
    print(" ".join(S))