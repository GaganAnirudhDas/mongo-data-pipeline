from pymongo import MongoClient

client = MongoClient("mongodb+srv://dasgagan1999:Gagan@cluster0.cshsfyz.mongodb.net/")
db = client["event_pipeline"]
collection = db["events"]
