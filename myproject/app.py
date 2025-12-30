from flask import (
    Flask, render_template, redirect,
    url_for, request, session,
    flash, jsonify
)
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_cors import CORS
from werkzeug.security import generate_password_hash, check_password_hash
import feedparser
import os
OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY")

from datetime import datetime
import requests
from datetime import datetime

OPENWEATHER_API_KEY ="8425f73562a229b3fcbe24d2397bb5b3"
import pytz
from datetime import datetime

WIB = pytz.timezone("Asia/Jakarta")



app = Flask(__name__)
CORS(app)
app.secret_key = "climalive-secret-key"

app.config["SQLALCHEMY_DATABASE_URI"] = "mysql+pymysql://root:@localhost:3306/db_climate"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)
migrate = Migrate(app, db)

# =====================
# MODELS
# =====================
class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(100), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)


class Location(db.Model):
    __tablename__ = "location"

    id_lokasi = db.Column(db.Integer, primary_key=True)
    nama_lokasi = db.Column(db.String(100), nullable=False)


class DataIklim(db.Model):
    __tablename__ = "data_iklim"

    id = db.Column(db.Integer, primary_key=True)
    id_lokasi = db.Column(db.Integer, db.ForeignKey("location.id_lokasi"))
    suhu = db.Column(db.Float)
    kualitas_udara = db.Column(db.String(50))
    waktu = db.Column(db.DateTime)

    lokasi = db.relationship("Location", backref="data_iklim")

class LaporanBencana(db.Model):
    __tablename__ = "laporan_bencana"

    id = db.Column(db.Integer, primary_key=True)
    nama_pelapor = db.Column(db.String(100))
    lokasi = db.Column(db.String(100))
    jenis_laporan = db.Column(db.String(100))
    kondisi_cuaca = db.Column(db.String(100))


# =====================
# ROUTES
# =====================
@app.route("/")
def index():
    return render_template("index.html")


# -------- REGISTER --------
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        email = request.form.get("email")
        password = request.form.get("password")
        conf = request.form.get("conf_password")

        if password != conf:
            flash("Password tidak sama", "error")
            return redirect(url_for("register"))

        if User.query.filter_by(email=email).first():
            flash("Email sudah terdaftar", "error")
            return redirect(url_for("register"))

        user = User(
            email=email,
            password=generate_password_hash(password)
        )
        db.session.add(user)
        db.session.commit()

        flash("Registrasi berhasil, silakan login", "success")
        return redirect(url_for("login"))  # ← otomatis ke login

    return render_template("register.html")


# -------- LOGIN --------
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        user = User.query.filter_by(email=email).first()

        if user and check_password_hash(user.password, password):
            session["user_id"] = user.id
            session["email"] = user.email
            return redirect(url_for("dashboard"))

        flash("Email atau password salah", "danger")
        return redirect(url_for("login"))

    return render_template("login.html")


# -------- LOGOUT --------
@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


# -------- DASHBOARD --------
@app.route("/dashboard")
def dashboard():
    if "user_id" not in session:
        return redirect(url_for("login"))
    return render_template("dashboard.html", email=session["email"])


# -------- PROFIL --------
@app.route("/profil")
def profil():
    if "user_id" not in session:
        return redirect(url_for("login"))
    return render_template("profil.html")


# -------- CONTACT --------
@app.route("/contact", methods=["GET", "POST"])
def contact():
    if "user_id" not in session:
        return redirect(url_for("login"))

    if request.method == "POST":
        nama = request.form.get("nama")
        lokasi = request.form.get("lokasi")
        jenis = request.form.get("jenis")
        cuaca = request.form.get("cuaca")

        if not nama or not lokasi or not jenis or not cuaca:
            flash("Semua field wajib diisi", "danger")
            return redirect(url_for("contact"))

        laporan = LaporanBencana(
            nama_pelapor=nama,
            lokasi=lokasi,
            jenis_laporan=jenis,
            kondisi_cuaca=cuaca
        )

        db.session.add(laporan)
        db.session.commit()

        flash("Laporan berhasil dikirim", "success")
        return redirect(url_for("dashboard"))

    return render_template("contact.html")

# =====================
# RSS CNN – BANJIR
# =====================
@app.route("/proxy/artikel-banjir")
def proxy_artikel_banjir():
    feed = feedparser.parse("https://www.cnnindonesia.com/rss")

    keywords = [
        "banjir", "hujan", "cuaca",
        "iklim", "badai", "angin",
        "rob", "longsor"
    ]

    posts = []
    for entry in feed.entries:
        text = (entry.title + entry.get("summary", "")).lower()
        if any(k in text for k in keywords):
            posts.append({
                "title": entry.title,
                "description": entry.get("summary", ""),
                "link": entry.link
            })
        if len(posts) == 5:
            break

    return jsonify({"data": {"posts": posts}})


# =====================
# API CUACA KALBAR
# =====================

KALBAR_KOTA = {
    "Pontianak": {"lat": 0.0263, "lon": 109.3425},
    "Singkawang": {"lat": 0.9060, "lon": 108.9872},
    "Ketapang": {"lat": -1.8590, "lon": 109.9710},
    "Sanggau": {"lat": 0.1310, "lon": 110.6000},
    "Mempawah": {"lat": 0.2300, "lon": 109.1860},
    "Bengkayang": {"lat": 0.8200, "lon": 109.4770},
    "Landak": {"lat": 0.4260, "lon": 109.7590}
}
@app.route("/api/cuaca-kalbar")
def cuaca_kalbar():
    data = {}

    for kota, c in KALBAR_KOTA.items():
        try:
            res = requests.get(
                "https://api.openweathermap.org/data/2.5/weather",
                params={
                    "lat": c["lat"],
                    "lon": c["lon"],
                    "appid": OPENWEATHER_API_KEY,
                    "units": "metric",
                    "lang": "id"
                },
                timeout=5
            )

            if res.status_code != 200:
                raise Exception(res.text)

            j = res.json()

            data[kota] = {
                "suhu": round(j["main"]["temp"], 1),
                "kondisi": j["weather"][0]["description"].capitalize(),
                "waktu": datetime.fromtimestamp(
                    j["dt"],
                    WIB
                ).strftime("%H:%M:%S")
            }

        except Exception as e:
            print("ERROR", kota, e)
            data[kota] = {
                "suhu": "--",
                "kondisi": "Gagal ambil data",
                "waktu": "-"
            }

    return jsonify(data)
