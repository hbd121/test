from flask import Flask, jsonify, request, send_from_directory, abort
import json
import os
import time
from typing import List, Dict

APP_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(APP_DIR, "tasks.json")


def load_tasks() -> List[Dict]:
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return []


def save_tasks(tasks: List[Dict]) -> None:
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(tasks, f, indent=2, ensure_ascii=False)


def make_app() -> Flask:
    app = Flask(__name__, static_folder=APP_DIR, static_url_path="")

    @app.route("/")
    def index():
        return send_from_directory(APP_DIR, "test.html")

    @app.route("/test.html")
    def test_html():
        return send_from_directory(APP_DIR, "test.html")

    @app.route("/api/tasks", methods=["GET"])
    def get_tasks():
        tasks = load_tasks()
        # return newest first
        tasks_sorted = sorted(tasks, key=lambda t: t.get("timestamp", 0), reverse=True)
        return jsonify(tasks_sorted)

    @app.route("/api/tasks", methods=["POST"])
    def create_task():
        data = request.get_json(force=True)
        name = (data.get("name") or "").strip()
        description = (data.get("description") or "").strip()
        if not name:
            return jsonify({"error": "Name is required"}), 400
        tasks = load_tasks()
        task_id = int(time.time() * 1000)
        task = {
            "id": task_id,
            "name": name,
            "description": description,
            "completed": False,
            "timestamp": task_id,
        }
        tasks.append(task)
        save_tasks(tasks)
        return jsonify(task), 201

    @app.route("/api/tasks/<int:task_id>", methods=["PUT"])
    def update_task(task_id):
        data = request.get_json(force=True)
        tasks = load_tasks()
        for t in tasks:
            if t.get("id") == task_id:
                # Only update allowed fields
                if "name" in data:
                    t["name"] = (data.get("name") or "").strip()
                if "description" in data:
                    t["description"] = (data.get("description") or "").strip()
                if "completed" in data:
                    t["completed"] = bool(data.get("completed"))
                save_tasks(tasks)
                return jsonify(t)
        return jsonify({"error": "Task not found"}), 404

    @app.route("/api/tasks/<int:task_id>", methods=["DELETE"])
    def delete_task(task_id):
        tasks = load_tasks()
        new_tasks = [t for t in tasks if t.get("id") != task_id]
        if len(new_tasks) == len(tasks):
            return jsonify({"error": "Task not found"}), 404
        save_tasks(new_tasks)
        return jsonify({"status": "deleted"})

    return app


if __name__ == "__main__":
    app = make_app()
    port = int(os.environ.get("PORT", "8000"))
    app.run(host="0.0.0.0", port=port)
