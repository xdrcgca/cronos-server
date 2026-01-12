# -*- coding: utf-8 -*-
from flask import Flask, request, jsonify
from datetime import datetime

app = Flask(__name__)

# Diccionario en memoria para almacenar estados de las PCs
# Estructura: {"PC-01": {"status": "active", "last_seen": "12:30:05", "user": "Nico"}}
db_online = {}

@app.route('/update', methods=['POST'])
def update_status():
    data = request.json
    pc_id = data.get("pc_id")
    if pc_id:
        db_online[pc_id] = {
            "status": data.get("status"),
            "user": data.get("user", "None"),
            "last_seen": datetime.now().strftime("%H:%M:%S")
        }
        return jsonify({"result": "ok"}), 200
    return jsonify({"result": "error"}), 400

@app.route('/get_all', methods=['GET'])
def get_all():
    return jsonify(db_online), 200

if __name__ == '__main__':
    # Puerto 5000 por defecto
    app.run(host='0.0.0.0', port=5000)