n=int(input())
res=[]
def Try(s):
    if len(s)==n:
        if s[-1]=='6' and '88' not in s and '6666' not in s:
            res.append(s)
        return
    Try(s+'6')
    Try(s+'8')
Try('8')
for r in res:
    print(r)