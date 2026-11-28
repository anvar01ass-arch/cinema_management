# Модуль кинозалов (Студент №2)


def get_next_id(items):
    max_id = 0
    for item in items:
        if item["id"] > max_id:
            max_id = item["id"]
    return max_id + 1


def read_positive_number(message):
    # Возвращает положительное число или None, если ввод неверный
    text = input(message).strip()
    if not text.isdigit() or int(text) <= 0:
        return None
    return int(text)


def add_hall(halls):
    print("\n--- Добавление кинозала ---")

    name = input("Название зала: ").strip()
    if name == "":
        print("Ошибка: название зала не должно быть пустым.")
        return

    rows = read_positive_number("Количество рядов: ")
    if rows is None:
        print("Ошибка: количество рядов должно быть положительным числом.")
        return

    seats_per_row = read_positive_number("Количество мест в ряду: ")
    if seats_per_row is None:
        print("Ошибка: количество мест должно быть положительным числом.")
        return

    hall = {
        "id": get_next_id(halls),
        "name": name,
        "rows": rows,
        "seats_per_row": seats_per_row
    }
    halls.append(hall)
    print("Зал «" + name + "» добавлен с ID " + str(hall["id"]) + ".")


def show_halls(halls):
    print("\n--- Список кинозалов ---")

    if len(halls) == 0:
        print("Кинозалов пока нет.")
        return

    for hall in halls:
        capacity = hall["rows"] * hall["seats_per_row"]
        print(str(hall["id"]) + ". " + hall["name"]
              + " | Рядов: " + str(hall["rows"])
              + " | Мест в ряду: " + str(hall["seats_per_row"])
              + " | Вместимость: " + str(capacity))
