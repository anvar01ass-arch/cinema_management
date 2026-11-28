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
    print("Р¤СѓРЅРєС†РёСЏ РІ СЂР°Р·СЂР°Р±РѕС‚РєРµ.")


def show_halls(halls):
    print("Р¤СѓРЅРєС†РёСЏ РІ СЂР°Р·СЂР°Р±РѕС‚РєРµ.")
