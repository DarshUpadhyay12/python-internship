from flask import Flask, request, jsonify
from apscheduler.schedulers.background import BackgroundScheduler
from plyer import notification
from datetime import datetime

app = Flask(__name__)

scheduler = BackgroundScheduler()
scheduler.start()

todos = []

def send_notification(task):
    notification.notify(
        title="🔔 Todo Reminder",
        message=task,
        timeout=10
    )

@app.route("/")
def home():
    return "Todo Notification App Running"

@app.route("/add", methods=["POST"])
def add_task():
    data = request.get_json()

    task = data["task"]
    reminder_time = data["reminder"]  # format: YYYY-MM-DD HH:MM

    run_time = datetime.strptime(reminder_time, "%Y-%m-%d %H:%M")

    scheduler.add_job(
        send_notification,
        "date",
        run_date=run_time,
        args=[task]
    )

    todos.append(data)
    return jsonify({"message": "Task added with reminder"})

@app.route("/todos", methods=["GET"])
def get_todos():
    return jsonify(todos)

if __name__ == "__main__":
    app.run(debug=True)
