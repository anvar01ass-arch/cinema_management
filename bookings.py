# ������ ������������ (������� �4)


def get_next_id(items):
    max_id = 0
    for item in items:
        if item["id"] > max_id:
            max_id = item["id"]
    return max_id + 1


def find_by_id(items, item_id):
    for item in items:
        if item["id"] == item_id:
            return item
    return None


def is_seat_taken(bookings, session_id, row, seat):
    for booking in bookings:
        if (booking["session_id"] == session_id
                and booking["row"] == row
                and booking["seat"] == seat):
            return True
    return False


def add_booking(bookings, sessions, halls):
    print("Функция в разработке.")


def show_bookings(bookings, sessions):
    print("Функция в разработке.")


def cancel_booking(bookings):
    print("Функция в разработке.")
