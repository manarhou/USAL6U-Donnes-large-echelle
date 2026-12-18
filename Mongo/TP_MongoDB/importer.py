import json
from pathlib import Path
from pymongo import MongoClient

with MongoClient("mongodb://localhost:27018", serverSelectionTimeoutMS=5000) as c:
    c.admin.command("ping")
    db = c["MoviesLens"]
    for nom in ("movies", "users"):
        if db[nom].count_documents({}):
            raise SystemExit(f"{nom} non vide : ne pas réimporter")
    for nom in ("movies", "users"):
        p = Path(__file__).with_name(f"movielens_{nom}.json")
        documents = json.loads(p.read_text(encoding="utf-8"))
        resultat = db[nom].insert_many(documents)
        print(nom, len(resultat.inserted_ids))
