from flask import Flask, render_template, request
import mysql.connector

app = Flask(__name__)

# Connect to MySQL
def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",          # your MySQL user
        password="Password",  # your MySQL password
        database="menu_app"   # database created earlier
    )

@app.route("/")
def menu():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM items")
    items = cur.fetchall()

    selected = None
    item_id = request.args.get("id")
    if item_id:
        cur.execute("SELECT * FROM items WHERE id=%s", (item_id,))
        selected = cur.fetchone()

    conn.close()
    return render_template("index.html", items=items, selected=selected)

if __name__ == "__main__":
    app.run(debug=True)
