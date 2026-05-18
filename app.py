from flask import Flask, render_template, request, redirect
from datetime import date

app = Flask(__name__)

# Temporary in-memory storage (v1)
habits = []
daily_checks = {}  # { "habit_name": { "2026-05-15": True } }

@app.route("/")
def index():
    today = str(date.today())
    return render_template("index.html", habits=habits, daily_checks=daily_checks, today=today)

@app.route("/add", methods=["GET", "POST"])
def add_habit():
    if request.method == "POST":
        name = request.form["habit_name"]
        if name not in habits:
            habits.append(name)
        return redirect("/")
    return render_template("add.html")

@app.route("/check/<habit>")
def check_habit(habit):
    today = str(date.today())
    if habit not in daily_checks:
        daily_checks[habit] = {}
    daily_checks[habit][today] = True
    return redirect("/")

@app.route("/calendar/<habit>")
def calendar_view(habit):
    return render_template("calendar.html", habit=habit, checks=daily_checks.get(habit, {}))
    
if __name__ == "__main__":
    app.run(debug=True)
