from pymongo import MongoClient

c = MongoClient("mongodb://localhost:27017")

"Question 1"
# print(c.list_database_names())

"Question 2"
db = c["MoviesLens"]

"Question 3"
print(db.name)

"Question 4"
#help(db.find)

"Question 5"
print(db.movies.find_one())

"Question 6"
print(list(db.movies.find().limit(3)))

"Question 7"

print(db.movies.find_one())
print(db.users.find_one())