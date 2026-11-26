import sys

stack = []

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue

    parts = line.split()

    if parts[0] == 'push':
        stack.append(int(parts[1]))
    elif parts[0] == 'pop':
        if stack:
            stack.pop()
    elif parts[0] == 'show':
        if stack:
            print(' '.join(map(str, stack)))
        else:
            print('empty')