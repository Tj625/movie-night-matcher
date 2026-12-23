import sqlite3
MOVIES=[{"title":"Dune","genres":["sci-fi","adventure"],"rating":8.0,"year":2021},{"title":"Amelie","genres":["romance","comedy"],"rating":8.3,"year":2001},{"title":"Spirited Away","genres":["animation","fantasy"],"rating":8.6,"year":2001},{"title":"The Dark Knight","genres":["action","drama"],"rating":9.0,"year":2008}]
def match(preferred_genres):
    pref=set(g.lower() for g in preferred_genres)
    scored=[{**m,"score":round(len(pref & set(m["genres"]))*10+m["rating"],1)} for m in MOVIES]
    return sorted(scored,key=lambda x:-x["score"])
def search(q=""): return [m for m in MOVIES if q.lower() in m["title"].lower()]
class Votes:
    def __init__(self,path=":memory:"):
        self.db=sqlite3.connect(path);self.db.execute("CREATE TABLE IF NOT EXISTS votes(title TEXT,voter TEXT,UNIQUE(title,voter))")
    def vote(self,title,voter):
        self.db.execute("INSERT OR IGNORE INTO votes VALUES(?,?)",(title,voter));self.db.commit()
    def results(self):
        return [{"title":t,"votes":c} for t,c in self.db.execute("SELECT title,COUNT(*) FROM votes GROUP BY title ORDER BY 2 DESC")]
    def winner(self):
        r=self.results();return r[0] if r else None
