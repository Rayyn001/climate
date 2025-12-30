from flask import session
from werkzeug.security import generate_password_hash, check_password_hash
from myproject.app import db
from myproject.model.user import User


# =========================
# REGISTER USER
# =========================
def register_user(data):
    # validasi data kosong
    if not data or not data.get("username") or not data.get("password"):
        return {"message": "Data tidak lengkap"}, 400

    # cek username sudah ada
    if User.query.filter_by(username=data["username"]).first():
        return {"message": "Username sudah terdaftar"}, 400

    # cek email sudah ada
    if data.get("email") and User.query.filter_by(email=data["email"]).first():
        return {"message": "Email sudah terdaftar"}, 400

    # hash password
    hashed_password = generate_password_hash(data["password"])

    # buat user baru
    user = User(
        username=data["username"],
        email=data.get("email"),
        password=hashed_password,
        role="user"
    )

    db.session.add(user)
    db.session.commit()

    return {"message": "Register berhasil"}, 201


# =========================
# LOGIN USER
# =========================
def login_user(data):
    if not data or not data.get("username") or not data.get("password"):
        return {"message": "Username dan password wajib diisi"}, 400

    user = User.query.filter_by(username=data["username"]).first()

    # username tidak ditemukan / password salah
    if not user or not check_password_hash(user.password, data["password"]):
        return {"message": "Username atau password salah"}, 401

    # simpan session
    session["user_id"] = user.id
    session["username"] = user.username
    session["role"] = user.role

    return {"message": "Login berhasil"}, 200
