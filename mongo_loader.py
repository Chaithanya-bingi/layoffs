import pandas as pd
from pymongo import MongoClient

MONGO_URI = "mongodb+srv://admin:admin123@cluster0.zlo37kq.mongodb.net/?retryWrites=true&w=majority"


client = MongoClient(MONGO_URI)
db = client["layoffDB"]
collection = db["layoffs"]

df = pd.read_csv("data/layoffs.csv")

records = df.to_dict(orient="records")
collection.delete_many({})
collection.insert_many(records)

print("Data inserted successfully!")
