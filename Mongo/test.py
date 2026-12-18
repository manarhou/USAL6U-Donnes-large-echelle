from pymongo import MongoClient

c = MongoClient("mongodb://localhost:27017")
db = c["MoviesLens"]
print(db.users.find_one())
print(db.users.count_documents({"age":{"$gte":18}}))

