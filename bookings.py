# Модуль бронирований (Студент №4)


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
    print("\n--- Бронирование места ---")

    if len(sessions) == 0:
        print("Ошибка: сеансов пока нет, бронировать нечего.")
        return

    print("Доступные сеансы:")
    for session in sessions:
        print("  " + str(session["id"]) + ". " + session["date"]
              + " " + session["time"] + " (зал ID " + str(session["hall_id"]) + ")")

    session_text = input("ID сеанса: ").strip()
    if not session_text.isdigit():
        print("Ошибка: ID должен быть числом.")
        return
    session = find_by_id(sessions, int(session_text))
    if session is None:
        print("Ошибка: сеанс с таким ID не найден.")
        return

    hall = find_by_id(halls, session["hall_id"])
    if hall is None:
        print("Ошибка: зал этого сеанса не найден.")
        return

    customer_name = input("Имя клиента: ").strip()
    if customer_name == "":
        print("Ошибка: имя клиента не должно быть пустым.")
        return

    row_text = input("Номер ряда (1-" + str(hall["rows"]) + "): ").strip()
    if not row_text.isdigit() or int(row_text) < 1 or int(row_text) > hall["rows"]:
        print("Ошибка: такого ряда нет в этом зале.")
        return

    seat_text = input("Номер места (1-" + str(hall["seats_per_row"]) + "): ").strip()
    if not seat_text.isdigit() or int(seat_text) < 1 or int(seat_text) > hall["seats_per_row"]:
        print("Ошибка: такого места нет в этом ряду.")
        return

    row = int(row_text)
    seat = int(seat_text)
    if is_seat_taken(bookings, session["id"], row, seat):
        print("Ошибка: это место на этот сеанс уже забронировано.")
        return

    booking = {
        "id": get_next_id(bookings),
        "session_id": session["id"],
        "customer_name": customer_name,
        "row": row,
        "seat": seat
    }
    bookings.append(booking)
    print("Место забронировано. ID бронирования: " + str(booking["id"]) + ".")


def show_bookings(bookings, sessions):
    print("\n--- Список бронирований ---")

    if len(bookings) == 0:
        print("Бронирований пока нет.")
        return

    for booking in bookings:
        session = find_by_id(sessions, booking["session_id"])
        if session is None:
            when = "(сеанс не найден)"
        else:
            when = session["date"] + " " + session["time"]

        print(str(booking["id"]) + ". " + booking["customer_name"]
              + " | Сеанс " + str(booking["session_id"]) + " (" + when + ")"
              + " | Ряд " + str(booking["row"])
              + ", место " + str(booking["seat"]))


def cancel_booking(bookings):
    print("\n--- Отмена бронирования ---")

    if len(bookings) == 0:
        print("Бронирований пока нет, отменять нечего.")
        return

    id_text = input("Введите ID бронирования: ").strip()
    if not id_text.isdigit():
        print("Ошибка: ID должен быть числом.")
        return

    booking = find_by_id(bookings, int(id_text))
    if booking is None:
        print("Бронирование с ID " + id_text + " не найдено.")
        return

    bookings.remove(booking)
    print("Бронирование " + id_text + " отменено.")
