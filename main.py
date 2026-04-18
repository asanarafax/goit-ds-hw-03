from config.db_config import get_db
from utils import crud

def main():
    db = get_db()
    if db is None:
        print("Не вдалося підключитися до бази даних")
        return

    collection = db["cats"]

    while True:
        print("\n--- Меню ---")
        print("1. Показати всіх котів")
        print("2. Знайти кота за ім'ям")
        print("3. Оновити вік кота")
        print("4. Додати характеристику коту")
        print("5. Видалити кота за ім'ям")
        print("6. Видалити всіх котів")
        print("7. Вихід")

        choice = input("Оберіть дію: ")

        if choice == "1":
            crud.get_all_cats(collection)
        elif choice == "2":
            name = input("Введіть ім'я кота: ")
            crud.get_cat_by_name(collection, name)
        elif choice == "3":
            name = input("Введіть ім'я кота: ")
            new_age = int(input("Введіть новий вік: "))
            crud.update_cat_age(collection, name, new_age)
        elif choice == "4":
            name = input("Введіть ім'я кота: ")
            feature = input("Введіть нову характеристику: ")
            crud.add_feature(collection, name, feature)
        elif choice == "5":
            name = input("Введіть ім'я кота: ")
            crud.delete_cat(collection, name)
        elif choice == "6":
            crud.delete_all_cats(collection)
        elif choice == "7":
            print("Вихід з програми...")
            break
        else:
            print("Невірний вибір, спробуйте ще раз.")

if __name__ == "__main__":
    main()

