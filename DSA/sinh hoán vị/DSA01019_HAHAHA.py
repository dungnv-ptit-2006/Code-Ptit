t=int(input())
for _ in range(t):
    n=int(input())
    res=[]
    def Try(s):
        if len(s)==n:
            if s[-1]=='A' and 'HH' not in s:
                res.append(s)
            return
        Try(s+'A')
        Try(s+'H')

    Try(H)
    for r in res:
        print(r)