from flask import jsonify


def success_response(message, data=None, status=200):
    response = {"message": message}

    if data:
        response["data"] = data

    return jsonify(response), status
