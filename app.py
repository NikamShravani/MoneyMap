
from flask import Flask, render_template, request, redirect, url_for, session
import database

app = Flask(__name__)
app.secret_key = "secret"
database.create_tables()

@app.route("/", methods=["GET","POST"])
def login():
    if request.method=="POST":
        if database.login_user(request.form["email"], request.form["password"]):
            return redirect("/dashboard")
    return render_template("login.html")

@app.route("/register", methods=["GET","POST"])
def register():
    if request.method=="POST":
        database.register_user(request.form["name"],request.form["email"],request.form["password"])
        return redirect("/")
    return render_template("register.html")

@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")

@app.route("/expenses", methods=["GET","POST"])
def expenses():
    if request.method=="POST":
        database.add_expense(request.form["title"],request.form["amount"],request.form["category"])
    return render_template("expenses.html", expenses=database.get_expenses())

app.run(debug=True)
