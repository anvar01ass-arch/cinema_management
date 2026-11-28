# Модуль фильмов (Студент №1 — Team Lead)


def get_next_id(items):
    # Новый ID = самый большой ID + 1
    max_id = 0
    for item in items:
        if item["id"] > max_id:
            max_id = item["id"]
    return max_id + 1


def add_movie(movies):
    print("\n--- Добавление фильма ---")

    title = input("Название фильма: ").strip()
    if title == "":
        print("Ошибка: название не должно быть пустым.")
        return

    genre = input("Жанр: ").strip()
    if genre == "":
        genre = "Не указан"

    duration_text = input("Продолжительность (в минутах): ").strip()
    if not duration_text.isdigit() or int(duration_text) <= 0:
        print("Ошибка: продолжительность должна быть положительным числом.")
        return

    movie = {
        "id": get_next_id(movies),
        "title": title,
        "genre": genre,
        "duration": int(duration_text)
    }
    movies.append(movie)
    print("Фильм «" + title + "» добавлен с ID " + str(movie["id"]) + ".")


def show_movies(movies):
    print("\n--- Список фильмов ---")

    if len(movies) == 0:
        print("Фильмов пока нет.")
        return

    for movie in movies:
        print(str(movie["id"]) + ". " + movie["title"]
              + " | Жанр: " + movie["genre"]
              + " | " + str(movie["duration"]) + " мин.")
