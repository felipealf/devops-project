from __future__ import annotations

from flask import Flask, jsonify, request


def create_app() -> Flask:
    app = Flask(__name__)
    app.config["TASKS"] = {}
    app.config["NEXT_ID"] = 1

    @app.get("/health")
    def health():
        return jsonify({"status": "ok"}), 200

    @app.post("/tasks")
    def create_task():
        payload = request.get_json(silent=True) or {}
        title = str(payload.get("title", "")).strip()
        if not title:
            return jsonify({"error": "title is required"}), 400

        description = str(payload.get("description", "")).strip()
        completed = bool(payload.get("completed", False))

        task_id = app.config["NEXT_ID"]
        app.config["NEXT_ID"] += 1

        task = {
            "id": task_id,
            "title": title,
            "description": description,
            "completed": completed,
        }
        app.config["TASKS"][task_id] = task
        return jsonify(task), 201

    @app.get("/tasks")
    def list_tasks():
        tasks = sorted(app.config["TASKS"].values(), key=lambda item: item["id"])
        return jsonify(tasks), 200

    @app.get("/tasks/<int:task_id>")
    def get_task(task_id: int):
        task = app.config["TASKS"].get(task_id)
        if not task:
            return jsonify({"error": "task not found"}), 404
        return jsonify(task), 200

    @app.put("/tasks/<int:task_id>")
    @app.patch("/tasks/<int:task_id>")
    def update_task(task_id: int):
        task = app.config["TASKS"].get(task_id)
        if not task:
            return jsonify({"error": "task not found"}), 404

        payload = request.get_json(silent=True) or {}

        if "title" in payload:
            title = str(payload.get("title", "")).strip()
            if not title:
                return jsonify({"error": "title cannot be empty"}), 400
            task["title"] = title

        if "description" in payload:
            task["description"] = str(payload.get("description", "")).strip()

        if "completed" in payload:
            task["completed"] = bool(payload["completed"])

        app.config["TASKS"][task_id] = task
        return jsonify(task), 200

    @app.delete("/tasks/<int:task_id>")
    def delete_task(task_id: int):
        if task_id not in app.config["TASKS"]:
            return jsonify({"error": "task not found"}), 404
        del app.config["TASKS"][task_id]
        return "", 204

    return app


app = create_app()


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
