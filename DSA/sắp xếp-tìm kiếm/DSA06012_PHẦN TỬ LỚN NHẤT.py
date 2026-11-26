t = int(input())

for _ in range(t):
    n, k = map(int, input().split())
    a = list(map(int, input().split()))

    # Sắp xếp mảng theo thứ tự giảm dần
    a.sort(reverse=True)

    # Lấy k phần tử đầu tiên (là k phần tử lớn nhất)
    ket_qua = a[:k]

    # In ra các phần tử cách nhau bởi dấu cách
    print(*ket_qua)