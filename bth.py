staff_number = int(input("Nhập số lượng nhân viên: "))
for i in range(staff_number):
    print()
    staff_name = input("Nhập tên nhân viên: ")
    working_days = int(input("Nhập số ngày làm: "))
    if working_days < 0 or working_days > 22:
        print("Dữ liệu không hợp lệ")
        continue
    if working_days == 0:
        print("Nhân viên nghỉ toàn bộ tháng")
        continue
    print(f"{staff_name}: ", end="")
    for j in range(working_days):
        print("*", end="")
    print()
    if working_days >= 18:
        print("Làm việc chăm chỉ")
    elif working_days < 10:
        print("Làm việc ít")
    else:
        print("Làm việc bình thường")