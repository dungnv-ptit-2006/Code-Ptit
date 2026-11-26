import sys

stack = []

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue

    parts = line.split()

    if parts[0] == 'PUSH':
        stack.append(int(parts[1]))
    elif parts[0] == 'POP':
        if stack:
            stack.pop()
    elif parts[0] == 'PRINT':
        if stack:
            print(stack[-1])
        else:
            print('NONE')