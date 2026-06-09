data = [
    {
        "id": "TS001",
        "name_work": "Thiết kế giao diện App",
        "name_staff": "Nguyễn Văn A",
        "about_complete": 10,
        "real_time_complete": 12,
        "gap_time": 2,
        "status": "Qúa hạn",
    },
    {
        "id": "TS002",
        "name_work": "Thiết kế",
        "name_staff": "Nguyễn Văn C",
        "about_complete": 18,
        "real_time_complete": 12,
        "gap_time": -6,
        "status": "Qúa hạn",
    },
]


def validate(function_input, function_condition):
    while True:
        try:
            value = function_input()

            check = True
            for function_check, error in function_condition:
                if not function_check(value):
                    print(f"{error}! Vui lòng nhập lại.")
                    check = False
                    break

            if check:
                return value

        except ValueError:
            print("Vui lòng nhập đúng kiểu dữ liệu")


def index_id(input_id, data):
    list_id = [id["id"] for id in data]
    if input_id in list_id:
        return list_id.index(input_id)
    else:
        return -1


def status_work(about_time, real_time):
    if about_time > real_time:
        return "Đúng tiến độ"
    else:
        return "Qúa hạn"


def show_list(data):
    for infor in data:
        print(
            f"Mã TS: {infor['id']:<10} | Tên công việc: {infor['name_work']:<20} | Nhân viên: {infor['name_staff']:<20} | Ngày dự kiến: {infor['about_complete']:<20} | Ngày thực tế: {infor['real_time_complete']:<20} | Chênh lệch {infor['gap_time']:<20} | Trạng thái tiến độ: {infor['status']}"
        )


def add_work(data):
    print("""
=================================================
             THÊM CÔNG VIỆC MỚI
=================================================
""")
    id_input = input("Mời bạn nhập id: ").strip().upper()
    index = index_id(id_input, data)
    if not id_input:
        print("Mã id không được để trống!")

    if index == -1:
        namework_input = input("Mời bạn nhập tên công việc: ").strip().title()
        if not namework_input:
            print("Tên công việc không được để trống!")
            return

        name_input = input("Mời bạn nhập nhân viên làm việc: ").strip().title()
        if not name_input:
            print("Tên nhân viên không được để trống!")
            return

        try:
            about_time = int(input("Mời bạn nhập ngày dự kiến: "))
            if about_time <= 0:
                print("Số ngày dự kiến không hợp lệ")
                return

        except ValueError:
            print("Vui lòng nhập đúng kiểu dữ liệu")

        try:
            real_time = int(input("Mời bạn nhập ngày thực tế hoàn thành: "))
            if real_time <= 0:
                print("Số ngày thực tế không hợp lệ")
                return

        except ValueError:
            print("Vui lòng nhập đúng kiểu dữ liệu")

        gap = real_time - about_time

        status = status_work(about_time, real_time)

        data.append(
            {
                "id": id_input,
                "name_work": namework_input,
                "name_staff": name_input,
                "about_complete": about_time,
                "real_time_complete": real_time,
                "gap_time": gap,
                "status": status,
            },
        )
        print("Thêm công việc thành công")

    else:
        print("id đã tồn tại")


def update_work(data):
    print("""
=================================================
             CẬP NHẬT CÔNG VIỆC 
=================================================
""")
    id_input = input("Mời bạn nhập id: ").strip().upper()
    index = index_id(id_input, data)
    if not id_input:
        print("Mã id không được để trống!")

    if index != -1:
        name_input = input("Mời bạn nhập nhân viên làm việc: ").strip().title()
        if not name_input:
            print("Tên nhân viên không được để trống!")
            return

        try:
            about_time = int(input("Mời bạn nhập ngày dự kiến: "))
            if about_time <= 0:
                print("Số ngày dự kiến không hợp lệ")
                return

        except ValueError:
            print("Vui lòng nhập đúng kiểu dữ liệu")

        try:
            real_time = int(input("Mời bạn nhập ngày thực tế hoàn thành: "))
            if real_time <= 0:
                print("Số ngày thực tế không hợp lệ")
                return

        except ValueError:
            print("Vui lòng nhập đúng kiểu dữ liệu")

        gap = real_time - about_time

        status = status_work(about_time, real_time)

        data[index]["name_staff"] = name_input
        data[index]["about_complete"] = about_time
        data[index]["real_time_complete"] = real_time
        data[index]["gap_time"] = gap
        data[index]["status"] = status

        print(f"Cập nhật công việc {id_input} thành công")

    else:
        print(f"id {id_input} không tồn tại")


def delete_work(data):
    print("""
=================================================
             XÓA CÔNG VIỆC 
=================================================
""")
    id_input = input("Mời bạn nhập id: ").strip().upper()
    index = index_id(id_input, data)
    if not id_input:
        print("Mã id không được để trống!")
        return
    if index == -1:
        print(f"Không tìm thấy id {id_input}")
    else:
        is_confirm = (
            input(
                f"Bạn có có chắc chắn muốn xóa sản phẩm có id {id_input} không? (Y/N): "
            )
            .strip()
            .upper()
        )
        if is_confirm == "Y":
            data.pop(index)
            print(f"Xóa công việc {id_input} thành công")
        else:
            print("Đã hủy thao tác xóa! ")
            return


def find_work(data):
    choice_v2 = int(
        input("""Mời bạn nhập lựa chọn phương thức tìm kiếm:
                          1. Tìm kiếm theo Mã
                          2. Tìm kiếm theo Tên """)
    )

    if choice_v2 == 1:
        find_work = input("Mời bạn tìm kiếm theo mã: ").strip().upper()
        list_find = [
            work
            for work in data
            if work["id"].startswith(find_work) or work["id"].endswith(find_work)
        ]
    elif choice_v2 == 2:
        find_work = input("Mời bạn tìm kiếm theo mã: ")
        list_find = [
            work
            for work in data
            if work["name_staff"].startswith(find_work)
            or work["name_staff"].endswith(find_work)
        ]
    else:
        print("Lựa chọn không tồn tại! ")
        return

    show_list(list_find)


def count_list(data):
    list_status_out = [work["status"] for work in data]
    count_ount = list_status_out.count("Qúa hạn")
    count_in = list_status_out.count("Đúng tiến độ")

    print(
        f"Số lượng công việc quá hạn: {count_ount} | Số lượng công việc đúng tiến độ: {count_in}"
    )


def main():
    while True:
        try:
            choice = int(
                input("""
    ==================================
                MENU
    ==================================
    1. Hiển thị danh sách công việc
    2. Thêm mới công việc
    3. Cập nhật tiến độ thực tế
    4. Xóa công việc khỏi dự án
    5. Tìm kiếm công việc
    6. Thống kê trạng thái tiến độ
    7. Thoát
    ==================================
    Mời bạn nhập lựa chọn (1 - 8): 
    """)
            )
            if choice < 1 or choice > 8:
                print("Menu không tồn tại")

            match choice:
                case 1:
                    print("=============================")
                    print("     DANH SÁCH CÔNG VIỆC     ")
                    print("=============================")
                    show_list(data)

                case 2:
                    add_work(data)

                case 3:
                    update_work(data)

                case 4:
                    delete_work(data)

                case 5:
                    find_work(data)

                case 6:
                    count_list(data)
                case 7:
                    print("Cảm ơn bạn đã sử dụng chương trình của chúng tôi! ")
                    break

        except ValueError:
            print("Vui lòng nhập đúng kiểu dữ liệu")


main()
