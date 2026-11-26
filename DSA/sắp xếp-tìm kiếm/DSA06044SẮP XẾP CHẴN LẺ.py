n = int(input())
a = list(map(int, input().split()))

# Tách phần tử ở vị trí lẻ và chẵn (đề đánh số từ 1)
le = sorted(a[0::2])         # vị trí 1, 3, 5, ... → chỉ số 0, 2, 4, ... → tăng dần
chan = sorted(a[1::2], reverse=True)  # vị trí 2, 4, 6, ... → chỉ số 1, 3, 5, ... → giảm dần

# Gộp lại
res = []
i = j = 0
for k in range(n):
    if k % 2 == 0:
        res.append(le[i]); i += 1
    else:
        res.append(chan[j]); j += 1

print(*res)