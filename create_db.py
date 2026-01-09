import sqlite3
def create_db():
    con=sqlite3.connect(database=r'seed.db')
    cur=con.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS users(uid INTEGER PRIMARY KEY AUTOINCREMENT,name text,email text,gender text,contact text,dob text,doj text,pass text,utype text,address text,position text)")
    con.commit()

    cur.execute("CREATE TABLE IF NOT EXISTS pathologist(invoice INTEGER PRIMARY KEY AUTOINCREMENT,name text,contact text,desc text)")
    con.commit()

    cur.execute("CREATE TABLE IF NOT EXISTS category(cid INTEGER PRIMARY KEY AUTOINCREMENT,name text)")
    con.commit()

    cur.execute("CREATE TABLE IF NOT EXISTS treatment(tid INTEGER PRIMARY KEY AUTOINCREMENT,category text,pathologist text,treatment text,method text, quantity text, status text)")
    con.commit()
create_db()    