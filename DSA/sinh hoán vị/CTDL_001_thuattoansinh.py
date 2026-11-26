n=int(input())
def Try(pos,s):
    if pos==n:
        print(" ".join(s))
        return
    if pos<n//2:
        Try(pos+1,s+["0"])
        Try(pos+1,s+["1"])
    else:
        Try(pos+1,s+[s[n-1-pos]])
Try(0,[])