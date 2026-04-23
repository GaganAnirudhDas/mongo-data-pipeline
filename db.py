from pymongo import MongoClient

client = MongoClient("mongodb+srv://<username>:<password>@cluster0.cshsfyz.mongodb.net/")
db = client["event_pipeline"]
collection = db["events"]
