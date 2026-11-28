# Модуль сеансов (Студент №3)


def get_next_id(items):
    max_id = 0
    for item in items:
        if item["id"] > max_id:
            max_id = item["id"]
    return max_id + 1


def find_by_id(items, item_id):
    # Ищет словарь с нужным ID в списке, иначе возвращает None
    for item in items:
        if item["id"] == item_id:
            return item
    return None


def add_session(sessions, movies, halls):
    print("\n--- Создание сеанса ---")

    if len(movies) == 0 or len(halls) == 0:
        print("Ошибка: сначала добавьте хотя бы один фильм и один зал.")
        return

    print("Доступные фильмы:")
    for movie in movies:
        print("  " + str(movie["id"]) + ". " + movie["title"])

    movie_text = input("ID фильма: ").strip()
    if not movie_text.isdigit() or find_by_id(movies, int(movie_text)) is None:
        print("Ошибка: фильм с таким ID не найден.")
        return

    print("Доступные залы:")
    for hall in halls:
        print("  " + str(hall["id"]) + ". " + hall["name"])

    hall_text = input("ID зала: ").strip()
    if not hall_text.isdigit() or find_by_id(halls, int(hall_text)) is None:
        print("Ошибка: зал с таким ID не найден.")
        return

    date = input("Дата (ГГГГ-ММ-ДД): ").strip()
    if date == "":
        print("Ошибка: дата не должна быть пустой.")
        return

    time = input("Время (ЧЧ:ММ): ").strip()
    if time == "":
        print("Ошибка: время не должно быть пустым.")
        return

    session = {
        "id": get_next_id(sessions),
        "movie_id": int(movie_text),
        "hall_id": int(hall_text),
        "date": date,
        "time": time
    }
    sessions.append(session)
    print("Сеанс создан с ID " + str(session["id"]) + ".")


def show_sessions(sessions, movies, halls):
    print("\n--- Расписание сеансов ---")

    if len(sessions) == 0:
        print("Сеансов пока нет.")
        return

    for session in sessions:
        movie = find_by_id(movies, session["movie_id"])
        hall = find_by_id(halls, session["hall_id"])

        # Фильм могли удалить после создания сеанса
        if movie is None:
            movie_title = "(фильм удалён)"
        else:
            movie_title = movie["title"]

        if hall is None:
            hall_name = "(зал не найден)"
        else:
            hall_name = hall["name"]

        print(str(session["id"]) + ". " + movie_title
              + " | " + hall_name
              + " | " + session["date"] + " " + session["time"])
