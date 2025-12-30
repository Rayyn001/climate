from myproject.model.climate import Climate
from myproject.app import db
from myproject.utils.wraper import success_response, error_response


def get_climate():
    data = Climate.query.all()

    result = []
    for d in data:
        result.append({
            "id_data": d.id_data,
            "id_lokasi": d.id_lokasi,
            "tanggal": str(d.tanggal),
            "suhu": float(d.suhu),
            "kelembaban": d.kelembaban,
            "curah_hujan": float(d.curah_hujan),
            "kualitas_udara": d.kualitas_udara,
            "kecepatan_angin": float(d.kecepatan_angin)
        })

    return success_response(data=result)


def create_climate(payload):
    try:
        new_data = Climate(
            id_lokasi=payload["id_lokasi"],
            tanggal=payload["tanggal"],
            suhu=payload["suhu"],
            kelembaban=payload["kelembaban"],
            curah_hujan=payload["curah_hujan"],
            kualitas_udara=payload["kualitas_udara"],
            kecepatan_angin=payload["kecepatan_angin"]
        )
        db.session.add(new_data)
        db.session.commit()
        return success_response("Data berhasil ditambahkan", res_code=201)
    except Exception as e:
        db.session.rollback()
        return error_response(str(e), 500)
