def clock_in(attendance_book):

    employee_id = input(
        "Nhập mã nhân viên: "
    ).strip().upper()

    for employee in attendance_book:

        if employee["id"] == employee_id:

            print(
                "Mã nhân viên đã tồn tại!"
            )

            return

    employee_name = input(
        "Nhập tên nhân viên: "
    )

    check_in_time = input(
        "Nhập giờ vào (HH:MM): "
    )

    attendance_book.append(
        {
            "id": employee_id,
            "name": employee_name,
            "times": (
                check_in_time,
                None
            )
        }
    )

    print(
        f"Thành công: Đã ghi nhận "
        f"{employee_id} chấm công vào lúc "
        f"{check_in_time}!"
    )


def clock_out(attendance_book):

    employee_id = input(
        "Nhập mã nhân viên: "
    ).strip().upper()

    checkout_time = input(
        "Nhập giờ ra (HH:MM): "
    )

    for employee in attendance_book:

        if employee["id"] == employee_id:

            old_checkin = employee["times"][0]

            employee["times"] = (
                old_checkin,
                checkout_time
            )

            print(
                f"Đã ghi nhận giờ ra "
                f"{checkout_time}"
            )

            return

    print(
        "Không tìm thấy nhân viên."
    )