
import sqlite3
def connect(): return sqlite3.connect("expense.db")

def create_tables():
    c=connect();cur=c.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY,name TEXT,email TEXT,password TEXT)")
    cur.execute("CREATE TABLE IF NOT EXISTS expenses(id INTEGER PRIMARY KEY,title TEXT,amount REAL,category TEXT)")
    c.commit();c.close()

def register_user(n,e,p):
    c=connect();c.execute("INSERT INTO users VALUES(NULL,?,?,?)",(n,e,p));c.commit();c.close()

def login_user(e,p):
    c=connect();cur=c.cursor()
    cur.execute("SELECT * FROM users WHERE email=? AND password=?",(e,p))
    return cur.fetchone()

def add_expense(t,a,cg):
    c=connect();c.execute("INSERT INTO expenses VALUES(NULL,?,?,?)",(t,a,cg));c.commit();c.close()

def get_expenses():
    c=connect();cur=c.cursor();cur.execute("SELECT * FROM expenses")
    return cur.fetchall()
