t = int(input())
for _ in range(t):
    gray = input().strip()
    n = len(gray)

    binary = [gray[0]]
    for i in range(1, n):
        bit = str(int(binary[i - 1]) ^ int(gray[i]))
        binary.append(bit)

    print(''.join(binary))