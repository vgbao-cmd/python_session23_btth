from datetime import datetime as dt

def evaluate_flex_time(attendance_book):

    print(
        "\n--- ĐÁNH GIÁ FLEX-TIME ---"
    )

    for employee in attendance_book:

        employee_id = employee["id"]

        checkin = employee["times"][0]

        checkout = employee["times"][1]

        if checkout is None:

            print(
                f"{employee_id} - "
                f"Đang làm việc."
            )

            continue

        checkin_time = dt.strptime(
            checkin,
            "%H:%M"
        )

        checkout_time = dt.strptime(
            checkout,
            "%H:%M"
        )

        latest_time = dt.strptime(
            "10:00",
            "%H:%M"
        )

        if checkin_time > latest_time:

            print(
                f"{employee_id} - "
                f"Vi phạm: Đến muộn quá "
                f"90 phút."
            )

            continue

        work_duration = (
            checkout_time - checkin_time
        )

        work_hours = (
            work_duration.total_seconds()
            / 3600
        )

        if work_hours < 9:

            print(
                f"{employee_id} - "
                f"Vi phạm: Về sớm, "
                f"chưa hoàn thành đủ "
                f"9 tiếng bù giờ."
            )

        else:

            print(
                f"{employee_id} - "
                f"Hợp lệ: Hoàn thành "
                f"ca làm việc."
            )