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
    print("Р¤СѓРЅРєС†РёСЏ РІ СЂР°Р·СЂР°Р±РѕС‚РєРµ.")


def show_sessions(sessions, movies, halls):
    print("Р¤СѓРЅРєС†РёСЏ РІ СЂР°Р·СЂР°Р±РѕС‚РєРµ.")
