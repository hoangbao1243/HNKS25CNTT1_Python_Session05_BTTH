n = int(input("Nhập số nhân viên: "))

for i in range(n):

    ten = input("Nhập tên nhân viên: ")
    ngay = int(input("Nhập số ngày làm: "))

    if ngay < 0 or ngay > 22:
        print("Dữ liệu không hợp lệ")
        continue

    if ngay == 0:
        print("Nhân viên nghỉ toàn bộ tháng")

    print("Biểu đồ ngày làm việc:")

    for x in range(1):
        for y in range(ngay):
            print("*", end="")
        print()

    if ngay >= 18:
        print("Làm việc chăm chỉ")

    elif ngay < 10:
        print("Làm việc ít")

    else:
        print("Làm việc bình thường")