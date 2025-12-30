from flask import jsonify

def success_response(msg="Success", data=None, res_code=200):
    return jsonify({
        "status": "success",
        "message": msg,
        "data": data
    }), res_code


def error_response(msg="Error", res_code=400):
    return jsonify({
        "status": "error",
        "message": msg
    }), res_code
