from werkzeug.utils import secure_filename
import os
from flask import Flask, render_template, request, redirect, session
import sqlite3

app = Flask(__name__)
UPLOAD_FOLDER = "static/images"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.secret_key = "secret123"

cart = []

def get_products():

    conn = sqlite3.connect("store.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM products")
    rows = cursor.fetchall()

    conn.close()

    products = []

    for row in rows:
        products.append({
            "id":row[0],
            "name":row[1],
            "price":row[2],
            "image":row[3],
            "rating":row[4]
        })

    return products


@app.route("/")
def home():

    products = get_products()
    search = request.args.get("search")

    if search:
        filtered_products = []

        for product in products:
            if search.lower() in product["name"].lower():
                filtered_products.append(product)

        return render_template("index.html",
                               products=filtered_products,
                               cart_count=len(cart))

    return render_template("index.html",
                           products=products,
                           cart_count=len(cart))


@app.route("/add_to_cart/<int:product_id>")
def add_to_cart(product_id):

    products = get_products()

    for product in products:
        if product["id"] == product_id:
            cart.append(product)

    return redirect("/")


@app.route("/cart")
def view_cart():
    return render_template("cart.html", cart=cart)


@app.route("/signup", methods=["GET","POST"])
def signup():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        conn = sqlite3.connect("store.db")
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO users(username,password) VALUES (?,?)",
            (username,password)
        )

        conn.commit()
        conn.close()

        return redirect("/login")

    return render_template("signup.html")


@app.route("/login", methods=["GET","POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        conn = sqlite3.connect("store.db")
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM users WHERE username=? AND password=?",
            (username,password)
        )

        user = cursor.fetchone()

        conn.close()

        if user:
            session["user"] = username
            return redirect("/")

    return render_template("login.html")


@app.route("/logout")
def logout():

    session.pop("user",None)
    return redirect("/")


@app.route("/checkout")
def checkout():

    if "user" not in session:
        return redirect("/login")

    cart.clear()

    return render_template("checkout.html")
@app.route("/admin", methods=["GET","POST"])
def admin():

    conn = sqlite3.connect("store.db")
    cursor = conn.cursor()

    if request.method == "POST":

        name = request.form["name"]
        price = request.form["price"]
        rating = request.form["rating"]

        file = request.files["image"]

        filename = secure_filename(file.filename)

        file.save(os.path.join(app.config["UPLOAD_FOLDER"], filename))

        cursor.execute(
            "INSERT INTO products(name,price,image,rating) VALUES (?,?,?,?)",
            (name,price,filename,rating)
        )

        conn.commit()

    cursor.execute("SELECT * FROM products")
    products = cursor.fetchall()

    conn.close()

    return render_template("admin.html", products=products)
if __name__ == "__main__":
    app.run(debug=True)