t = int(input())                                      # đọc số bộ test
for _ in range(t):                                    # lặp qua từng bộ test
    s = list(input().strip())                         # đọc xâu nhị phân, chuyển thành list ký tự

    i = len(s) - 1                                    # bắt đầu từ ký tự cuối cùng

    while i >= 0 and s[i] == '0':                     # duyệt từ phải sang trái, tìm bit '1' đầu tiên
        i -= 1                                        # gặp bit '0' thì lùi tiếp

    if i < 0:                                         # nếu không tìm được bit '1' (xâu toàn '0')
        for j in range(len(s)):                       # đổi toàn bộ thành '1' (xâu cuối cùng)
            s[j] = '1'
    else:                                             # nếu tìm được bit '1' tại vị trí i
        s[i] = '0'                                    # đổi bit '1' đó thành '0' (mượn bit)
        for j in range(i + 1, len(s)):                # các bit phía sau i
            s[j] = '1'                                # đổi thành '1' (trả lại giá trị lớn nhất)

    print(''.join(s))                                 # nối list thành chuỗi và in ra