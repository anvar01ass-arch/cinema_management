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


def delete_movie(movies):
    print("\n--- Удаление фильма ---")

    if len(movies) == 0:
        print("Фильмов пока нет, удалять нечего.")
        return

    show_movies(movies)
    id_text = input("Введите ID фильма для удаления: ").strip()
    if not id_text.isdigit():
        print("Ошибка: ID должен быть числом.")
        return

    movie_id = int(id_text)
    for movie in movies:
        if movie["id"] == movie_id:
            movies.remove(movie)
            print("Фильм «" + movie["title"] + "» удалён.")
            return

    print("Фильм с ID " + str(movie_id) + " не найден.")
