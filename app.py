from flask import Flask, request, render_template
import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password=os.getenv("MYSQL_PASSWORD"),
    database="blood_donation"
)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/submit", methods=["POST"])
def submit():
    name = request.form["name"]
    phone = request.form["phone"]
    age = request.form["age"]
    gender = request.form["gender"]
    blood_group = request.form["blood_group"]
    location = request.form["location"]
    email = request.form["email"]

    cursor = db.cursor()

    query = """
        INSERT INTO donors
        (name, phone, age, gender, blood_group, location, email)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    """

    values = (name, phone, age, gender, blood_group, location, email)

    cursor.execute(query, values)
    db.commit()

    cursor.close()

    return "Donor registration successful!"

if __name__ == "__main__":
    app.run(debug=True)