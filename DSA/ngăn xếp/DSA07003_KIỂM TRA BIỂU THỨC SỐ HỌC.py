t = int(input())
for _ in range(t):
    s = input().replace(" ", "")
    stack = []
    ok = False

    for c in s:
        if c == ')':
            x = stack.pop()
            has_op = False

            while x != '(':
                if x in '+-*/':
                    has_op = True
                x = stack.pop()

            if not has_op:
                ok = True
                break
        else:
            stack.append(c)

    print("Yes" if ok else "No")