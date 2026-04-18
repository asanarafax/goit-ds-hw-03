from config.db_config import get_db

def seed_data():
    db = get_db()
    if db is None:
        print("База даних недоступна")
        return

    collection = db["cats"]

    # документ у потрібному форматі
    cat = {
        "name": "barsik",
        "age": 3,
        "features": ["ходить в капці", "дає себе гладити", "рудий"]
    }

    result = collection.insert_one(cat)
    print("Документ додано з _id:", result.inserted_id)

if __name__ == "__main__":
    seed_data()
