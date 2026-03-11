from flask import Flask, render_template, request, redirect
from datetime import datetime
import json
import os

app = Flask(__name__)

DATA_FILE = "feed_data.json"

if not os.path.exists(DATA_FILE):
    with open(DATA_FILE, "w") as f:
        json.dump([], f)


def load_data():
    with open(DATA_FILE, "r") as f:
        return json.load(f)


def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f)


@app.route("/", methods=["GET", "POST"])
def home():
    data = load_data()

    if request.method == "POST":
        pet_name = request.form["pet_name"]
        feed_time = request.form["feeding_time"]

        data.append({
            "pet": pet_name,
            "time": feed_time,
            "status": "Pending"
        })

        save_data(data)
        return redirect("/")

    current_time = datetime.now().strftime("%H:%M")

    for item in data:
        if item["status"] == "Pending" and current_time >= item["time"]:
            item["status"] = "Alert"

    save_data(data)

    return render_template("index.html", data=data)


@app.route("/complete/<int:index>")
def complete(index):
    data = load_data()
    if 0 <= index < len(data):
        data[index]["status"] = "Completed"
        save_data(data)
    return redirect("/")


@app.route("/clear")
def clear():
    save_data([])
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)
