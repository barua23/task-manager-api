from flask import Blueprint, request, jsonify
from flask_jwt_extended import (
    jwt_required,
    get_jwt_identity,
    get_jwt,
)
from app import db

from .models import Task, User

tasks_bp = Blueprint("tasks", __name__)


def _get_current_user():
    user_id = get_jwt_identity()
    try:
        user_id = int(user_id) 
    except (TypeError, ValueError):
        pass
    return User.query.get(user_id)



@tasks_bp.get("")
@jwt_required()
def list_tasks():
    """List tasks (with optional pagination and filtering)
    ---
    tags:
      - tasks
    parameters:
      - name: page
        in: query
        schema:
          type: integer
      - name: per_page
        in: query
        schema:
          type: integer
      - name: completed
        in: query
        schema:
          type: string
          description: "true/false to filter by completion status"
    responses:
      200:
        description: List of tasks
    """
    current_user = _get_current_user()
    claims = get_jwt()
    is_admin = claims.get("role") == "admin"

    page = request.args.get("page", default=1, type=int)
    per_page = request.args.get("per_page", default=10, type=int)
    completed = request.args.get("completed")

    query = Task.query
    if not is_admin:
        query = query.filter_by(user_id=current_user.id)

    if completed is not None:
        if completed.lower() in ("true", "1"):
            query = query.filter_by(completed=True)
        elif completed.lower() in ("false", "0"):
            query = query.filter_by(completed=False)

    pagination = query.order_by(Task.created_at.desc()).paginate(
        page=page, per_page=per_page, error_out=False
    )
    tasks = [t.to_dict() for t in pagination.items]

    return jsonify(
        {
            "tasks": tasks,
            "page": pagination.page,
            "per_page": pagination.per_page,
            "total": pagination.total,
            "pages": pagination.pages,
        }
    ), 200


@tasks_bp.get("/<int:task_id>")
@jwt_required()
def get_task(task_id):
    """Get a specific task
    ---
    tags:
      - tasks
    parameters:
      - name: task_id
        in: path
        required: true
        schema:
          type: integer
    responses:
      200:
        description: Task details
      403:
        description: Not authorized
      404:
        description: Task not found
    """
    current_user = _get_current_user()
    claims = get_jwt()
    is_admin = claims.get("role") == "admin"

    task = Task.query.get_or_404(task_id)

    if not is_admin and task.user_id != current_user.id:
        return jsonify({"message": "not authorized to view this task"}), 403

    return jsonify(task.to_dict()), 200


@tasks_bp.post("")
@jwt_required()
def create_task():
    """Create a new task
    ---
    tags:
      - tasks
    requestBody:
      required: true
      content:
        application/json:
          schema:
            type: object
            properties:
              title:
                type: string
              description:
                type: string
    responses:
      201:
        description: Task created
      400:
        description: Missing title
    """
    current_user = _get_current_user()
    data = request.get_json() or {}

    title = data.get("title")
    description = data.get("description", "")

    if not title:
        return jsonify({"message": "title is required"}), 400

    task = Task(
        title=title,
        description=description,
        owner=current_user,
    )
    db.session.add(task)
    db.session.commit()

    return jsonify(task.to_dict()), 201


@tasks_bp.put("/<int:task_id>")
@jwt_required()
def update_task(task_id):
    """Update a task
    ---
    tags:
      - tasks
    parameters:
      - name: task_id
        in: path
        required: true
        schema:
          type: integer
    requestBody:
      required: true
      content:
        application/json:
          schema:
            type: object
            properties:
              title:
                type: string
              description:
                type: string
              completed:
                type: boolean
    responses:
      200:
        description: Task updated
      403:
        description: Not authorized
      404:
        description: Task not found
    """
    current_user = _get_current_user()
    claims = get_jwt()
    is_admin = claims.get("role") == "admin"

    task = Task.query.get_or_404(task_id)
    if not is_admin and task.user_id != current_user.id:
        return jsonify({"message": "not authorized to update this task"}), 403

    data = request.get_json() or {}

    if "title" in data:
        task.title = data["title"]
    if "description" in data:
        task.description = data["description"]
    if "completed" in data:
        task.completed = bool(data["completed"])

    db.session.commit()
    return jsonify(task.to_dict()), 200


@tasks_bp.delete("/<int:task_id>")
@jwt_required()
def delete_task(task_id):
    """Delete a task
    ---
    tags:
      - tasks
    parameters:
      - name: task_id
        in: path
        required: true
        schema:
          type: integer
    responses:
      204:
        description: Task deleted
      403:
        description: Not authorized
      404:
        description: Task not found
    """
    current_user = _get_current_user()
    claims = get_jwt()
    is_admin = claims.get("role") == "admin"

    task = Task.query.get_or_404(task_id)
    if not is_admin and task.user_id != current_user.id:
        return jsonify({"message": "not authorized to delete this task"}), 403

    db.session.delete(task)
    db.session.commit()
    return "", 204

