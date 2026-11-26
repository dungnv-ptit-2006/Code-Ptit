from collections import deque

ans = {}
q = deque(['9'])
while q:
    s = q.popleft()
    m = int(s)
    
    for i in range(1, 501):
        if i not in ans and m % i == 0:
            ans[i] = s
            
    if len(ans) == 500:
        break
        
    q.append(s + '0')
    q.append(s + '9')

t = int(input())
for _ in range(t):
    n = int(input())
    print(ans[n])