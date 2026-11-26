n, k = map(int, input().split())
res = []

def Try(s):
    if len(s) == n:
        if s.count('A' * k) == 1 and 'A' * (k + 1) not in s:
            res.append(s)
        return
    Try(s + 'A')
    Try(s + 'B')

Try('')
print(len(res))
for x in res:
    print(x)