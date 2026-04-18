from pymongo import MongoClient

def get_db():
    try:
        client = MongoClient("mongodb://localhost:27017/")
        db = client["cats_db"]  # назва бази даних
        return db
    except Exception as e:
        print("Помилка підключення до MongoDB:", e)
        return None
