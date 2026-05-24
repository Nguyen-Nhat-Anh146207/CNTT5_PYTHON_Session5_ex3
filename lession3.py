print(" HỆ THỐNG KIỂM TRA PHÒNG HỌC ")
room = int(input("Nhập số lượng phòng học: "))
if room <= 0:
    print("Số lượng phòng học không hợp lệ")
else:
    for number in range(1, room + 1):
        print(f" Phòng học thứ {number} ")
        row = int(input("Nhập số hàng ghế: "))
        seat = int(input("Nhập số ghế trên mỗi hàng: "))
        if row <= 0 or seat<= 0:
            print("Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này")
            continue
        if row > 10 or seat > 10:
            print("Phòng quá lớn. Dừng nhập dữ liệu")
            break
        print("Sơ đồ chỗ ngồi:")
        for row in range(row):
            print("*" * seat)