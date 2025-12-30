from myproject.app import db

class Climate(db.Model):
    __tablename__ = "data_iklim"

    id_data = db.Column(db.Integer, primary_key=True)
    id_lokasi = db.Column(db.Integer, nullable=False)
    tanggal = db.Column(db.Date, nullable=False)
    suhu = db.Column(db.Numeric(5, 2), nullable=False)
    kelembaban = db.Column(db.Integer, nullable=False)
    curah_hujan = db.Column(db.Numeric(5, 2), nullable=False)
    kualitas_udara = db.Column(db.Integer, nullable=False)
    kecepatan_angin = db.Column(db.Numeric(5, 2), nullable=False)

    def __repr__(self):
        return f"<Climate {self.id_data}>"
