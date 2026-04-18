def get_all_cats(collection):
    """Виводить усіх котів у колекції."""
    try:
        cats = collection.find()
        for cat in cats:
            print(cat)
    except Exception as e:
        print("Помилка при отриманні котів:", e)


def get_cat_by_name(collection, name):
    """Знаходить кота за ім'ям."""
    try:
        cat = collection.find_one({"name": name})
        if cat:
            print(cat)
        else:
            print("Кота з таким ім'ям не знайдено")
    except Exception as e:
        print("Помилка при пошуку кота:", e)


def update_cat_age(collection, name, new_age):
    """Оновлює вік кота за ім'ям."""
    try:
        result = collection.update_one({"name": name}, {"$set": {"age": new_age}})
        if result.modified_count > 0:
            print("Вік кота оновлено")
        else:
            print("Кота з таким ім'ям не знайдено")
    except Exception as e:
        print("Помилка при оновленні віку:", e)


def add_feature(collection, name, feature):
    """Додає нову характеристику коту за ім'ям."""
    try:
        result = collection.update_one({"name": name}, {"$push": {"features": feature}})
        if result.modified_count > 0:
            print("Характеристика додана")
        else:
            print("Кота з таким ім'ям не знайдено")
    except Exception as e:
        print("Помилка при додаванні характеристики:", e)


def delete_cat(collection, name):
    """Видаляє кота за ім'ям."""
    try:
        result = collection.delete_one({"name": name})
        if result.deleted_count > 0:
            print("Кота видалено")
        else:
            print("Кота з таким ім'ям не знайдено")
    except Exception as e:
        print("Помилка при видаленні кота:", e)


def delete_all_cats(collection):
    """Видаляє всіх котів у колекції."""
    try:
        result = collection.delete_many({})
        print(f"Видалено {result.deleted_count} котів")
    except Exception as e:
        print("Помилка при видаленні всіх котів:", e)
