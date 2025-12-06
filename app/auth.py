# app/auth.py
from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token
from . import db
from .models import User

auth_bp = Blueprint("auth", __name__)

@auth_bp.post("/register")
def register():
    """User registration endpoint"""
    data = request.get_json() or {}

    username = data.get("username")
    password = data.get("password")

    # 1) Validate input
    if not username or not password:
        return jsonify({"message": "username and password are required"}), 400

    # 2) Check if user already exists
    if User.query.filter_by(username=username).first():
        return jsonify({"message": "username already exists"}), 400

    # 3) Create user
    user = User(username=username)
    user.set_password(password)
    db.session.add(user)
    db.session.commit()

    # 4) Return response
    return jsonify({"message": "user created successfully"}), 201


@auth_bp.post("/login")
def login():
    """User login endpoint"""
    data = request.get_json() or {}

    username = data.get("username")
    password = data.get("password")

    if not username or not password:
        return jsonify({"message": "username and password are required"}), 400

    user = User.query.filter_by(username=username).first()
    if not user or not user.check_password(password):
        return jsonify({"message": "invalid username or password"}), 401

    additional_claims = {"role": user.role}
    access_token = create_access_token(identity=str(user.id), additional_claims=additional_claims)


    return jsonify({"access_token": access_token}), 200
