import pandas as pd
from pymongo import MongoClient

MONGO_URI = "mongodb+srv://admin:admin123@cluster0.zlo37kq.mongodb.net/?retryWrites=true&w=majority"


def load_data():
    client = MongoClient(MONGO_URI)
    db = client["layoffDB"]
    collection = db["layoffs"]

    data = list(collection.find({}, {"_id": 0}))
    return pd.DataFrame(data)
