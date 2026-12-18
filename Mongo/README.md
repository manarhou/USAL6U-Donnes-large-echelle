"Question 1"

from pymongo import MongoClient

c = MongoClient("mongodb://localhost:27017")
print(c.list_database_names())

['MoviesLens', 'admin', 'config', 'local']

"Question 2"
db = c["MoviesLens"]

"Question 3"
print(db.name)

"Question 4"
help(db.find)

Help on Collection in module pymongo.synchronous.collection object:

class Collection(pymongo.common.BaseObject, typing.Generic)
 |  Collection(database: 'Database[_DocumentType]', name: 'str', create: 'Optional[bool]' = False, codec_options: 'Optional[CodecOptions[_DocumentTypeArg]]' = None, read_preference: 'Optional[_ServerMode]' = None, write_concern: 'Optional[WriteConcern]' = None, read_concern: 'Optional[ReadConcern]' = None, session: 'Optional[ClientSession]' = None, **kwargs: 'Any') -> 'None'
 |
 |  A Mongo collection.
 |
 |  Method resolution order:
 |      Collection
 |      pymongo.common.BaseObject
 |      typing.Generic
:

"Question 5"
print(db.movies.find_one())

MoviesLens
{'_id': 1, 'title': 'Voyage du village 0001 (1980)', 'genres': ['Musical', 'Romance']}
<pymongo.synchronous.cursor.Cursor object at 0x78f303ff36e0>


"Question 6"
print(list(db.movies.find().limit(3)))

(.venv) manar@manar-HP-ProBook-430-G7:~/Documents/BD/Mongo$ /home/manar/Documents/BD/Mongo/.venv/bin/python /home/manar/Documents/BD/Mongo/questions.py
MoviesLens
{'_id': 1, 'title': 'Voyage du village 0001 (1980)', 'genres': ['Musical', 'Romance']}
[{'_id': 1, 'title': 'Voyage du village 0001 (1980)', 'genres': ['Musical', 'Romance']}, {'_id': 2, 'title': 'Rêve de la plage 0002 (2019)', 'genres': ['Animation', 'Western', 'Comédie']}, {'_id': 3, 'title': 'Nuit du phare 0003 (1965)', 'genres': ['Aventure', 'Documentaire', 'Fantastique']}]
(.venv) manar@manar-HP-ProBook-430-G7:~/Documents/BD/Mongo$ 