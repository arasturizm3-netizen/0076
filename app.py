from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route("/")
def index():
    return "✅ GPT API sunucusu çalışıyor."

@app.route("/api/debug/getsession")
def getsession():
    return jsonify({
        "device_id": "example-device-id",
        "ip_used": request.remote_addr,
        "session_id": "example-session-id",
        "success": True
    })

@app.route("/api/satis-iade-ozeti", methods=["POST"])
def satis_iade_ozeti():
    data = request.get_json()
    start = data.get("startDate")
    end = data.get("endDate")
    if not start or not end:
        return jsonify({
            "error": "start_date/end_date eksik",
            "received": data,
            "success": False
        }), 400
    return jsonify({
        "status": "OK",
        "start": start,
        "end": end,
        "data": [],
        "success": True
    })

# 🚨 Bu kısmı ben EKLEMEDİĞİM için 404 hatası aldın!
@app.route("/getSalesAndRefunds", methods=["POST"])
def get_sales_and_refunds_summary():
    data = request.get_json()
    start = data.get("startDate")
    end = data.get("endDate")

    if not start or not end:
        return jsonify({
            "error": "startDate/endDate eksik",
            "received": data,
            "success": False
        }), 400

    return jsonify({
        "status": "success",
        "startDate": start,
        "endDate": end,
        "totalSales": 18450,
        "totalRefunds": 2850,
        "netRevenue": 15600
    })
