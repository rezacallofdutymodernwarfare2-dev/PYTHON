#import flask,request,sqlite3,regex
from flask import Flask , request
import sqlite3
import re

app = Flask(__name__) 
#create a list -> dict
games:list[dict[str,str|int]] = []

#create 3 pattern for program
meta_pattern = r"^\d+[.]\d+$"

title_pattern = r"^[A-Za-z0-9 ]+$"

year_pattern = r"^\d{4}$"

#create a database if not exist and connect
with sqlite3.connect("games.db") as connection:
    #connection = sqlite3.connect(":memory:")
    crs = connection.cursor()
    crs.execute('''
    CREATE TABLE IF NOT EXISTS games(
    Gamed INTEGER PRIMARY KEY  AUTOINCREMENT,
    GameName TEXT NOT NULL,
    GameYear INTEGER,
    GameMeta REAL
    );''')

    
    


@app.route("/")
def home():
    with sqlite3.connect("games.db") as connection:
        crs = connection.cursor()
        crs.execute("select * from games")
        rows = crs.fetchall()
        if rows:
            return rows
    return "Nothing!!"

@app.route("/add" , methods=["POST"])
def add_game():
    title = request.form.get("title")
    year = request.form.get("year")
    meta = request.form.get("meta")

    if not re.search(title_pattern , title) or not re.search(year_pattern , year) or not re.search(meta_pattern , meta):
        
            return "data is invalid!".title()

    with sqlite3.connect("games.db") as connection:

         crs=connection.cursor()

         crs.execute("INSERT INTO games(GameName , GameMeta , GameYear) VALUES(?,?,?);" , (title,meta,year))

         connection.commit()

#    game = dict(title = title , year = year , meta = meta)
#    games.append(game)

    return "game added".title()
    
@app.route("/Search")
def search_game():
    title = request.args.get("title")
    year = request.args.get("year")
    meta = request.args.get("meta")

    if not re.search(title_pattern , title) or not re.search(year_pattern , year) or not re.search(meta_pattern , meta):
         return "Data is Invalid!"
    
    with sqlite3.connect("games.db") as connection:
         crs = connection.cursor()
         crs.execute("select * from games WHERE GameName = ? or GameYear = ? or GameMeta = ?" , (title,year,meta))
         rows = crs.fetchall()

         if rows:
              return rows
    
    return "no result!!"


app.run(debug=True)