from __future__ import annotations

import logging
import os
from time import time

from flask import Flask, jsonify, request


def configure_logging() -> None:
    logging.basicConfig(
        level=os.getenv("LOG_LEVEL", "INFO"),
        format="%(asctime)s %(levelname)s %(name)s %(message)s",
    )


def create_app() -> Flask:
    configure_logging()
    app = Flask(__name__)
    logger = logging.getLogger("task-manager")

    app.config["TASKS"] = {}
    app.config["NEXT_ID"] = 1

    @app.before_request
    def before_request():
        request.start_time = time()

    @app.after_request
    def after_request(response):
        duration_ms = round((time() - request.start_time) * 1000, 2)
        logger.info(
            "request method=%s path=%s status=%s duration_ms=%s",
            request.method,
            request.path,
            response.status_code,
            duration_ms,
        )
        return response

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
    app_port = int(os.getenv("APP_PORT", "5000"))
    app.run(host="0.0.0.0", port=app_port, debug=False)
