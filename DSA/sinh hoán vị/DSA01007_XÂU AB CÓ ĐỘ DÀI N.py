t=int(input())
for _ in range(t):
    n=int(input())
    res=[]
    def Try(p):
        if len(p)==n:
            res.append(p)
            return
        Try(p+'A')
        Try(p+'B')
    Try('')
    print(' '.join(res))
