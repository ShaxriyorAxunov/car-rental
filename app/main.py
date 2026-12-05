"""Avtomobil ijarasi API (Car Rental) - DevOps midterm loyihasi.

Obyektlar: car (mashina), booking (bron), payment (to'lov), maintenance (texnik xizmat).
Ma'lumotlar xotirada saqlanadi (demo uchun).
"""
import os
from datetime import date

from flask import Flask, jsonify, request

CAR_STATUSES = ("available", "rented", "maintenance")


def create_app():
    app = Flask(__name__)
    db = {"cars": {}, "bookings": {}, "payments": {}, "maintenance": {}}
    ids = {"cars": 1, "bookings": 1, "payments": 1, "maintenance": 1}

    def next_id(kind):
        value = ids[kind]
        ids[kind] += 1
        return value

    def error(message, code):
        return jsonify(error=message), code

    def body():
        return request.get_json(silent=True) or {}

    # ---------- health ----------
    @app.get("/health")
    def health():
        return jsonify(status="ok", version=os.getenv("APP_VERSION", "1.2.0"))

    # ---------- cars ----------
    @app.get("/cars")
    def list_cars():
        status = request.args.get("status")
        cars = [c for c in db["cars"].values() if status is None or c["status"] == status]
        return jsonify(cars)

    @app.post("/cars")
    def create_car():
        data = body()
        model = str(data.get("model", "")).strip()
        plate = str(data.get("plate", "")).strip().upper()
        price = data.get("daily_price")
        if not model or not plate:
            return error("model va plate majburiy", 400)
        if not isinstance(price, (int, float)) or price <= 0:
            return error("daily_price musbat son bo'lishi kerak", 400)
        if any(c["plate"] == plate for c in db["cars"].values()):
            return error("bu davlat raqami allaqachon mavjud", 409)
        car = {"id": next_id("cars"), "model": model, "plate": plate,
               "daily_price": price, "status": "available"}
        db["cars"][car["id"]] = car
        return jsonify(car), 201

    @app.get("/cars/<int:car_id>")
    def get_car(car_id):
        car = db["cars"].get(car_id)
        return jsonify(car) if car else error("mashina topilmadi", 404)

    # ---------- bookings ----------
    def parse_dates(data):
        try:
            start = date.fromisoformat(str(data.get("start_date")))
            end = date.fromisoformat(str(data.get("end_date")))
        except ValueError:
            return None, None
        return start, end

    def overlaps(car_id, start, end):
        for b in db["bookings"].values():
            if b["car_id"] != car_id or b["status"] == "cancelled":
                continue
            b_start = date.fromisoformat(b["start_date"])
            b_end = date.fromisoformat(b["end_date"])
            if start < b_end and b_start < end:
                return True
        return False

    @app.get("/bookings")
    def list_bookings():
        return jsonify(list(db["bookings"].values()))

    @app.post("/bookings")
    def create_booking():
        data = body()
        car = db["cars"].get(data.get("car_id"))
        customer = str(data.get("customer", "")).strip()
        if car is None:
            return error("mashina topilmadi", 404)
        if not customer:
            return error("customer majburiy", 400)
        start, end = parse_dates(data)
        if start is None or end <= start:
            return error("sanalar noto'g'ri (YYYY-MM-DD, end_date > start_date)", 400)
        if car["status"] == "maintenance":
            return error("mashina texnik xizmatda", 409)
        if overlaps(car["id"], start, end):
            return error("bu sanalarda mashina band", 409)
        days = (end - start).days
        booking = {"id": next_id("bookings"), "car_id": car["id"], "customer": customer,
                   "start_date": start.isoformat(), "end_date": end.isoformat(),
                   "days": days, "total_price": days * car["daily_price"],
                   "status": "pending", "paid": False}
        db["bookings"][booking["id"]] = booking
        return jsonify(booking), 201

    @app.get("/bookings/<int:booking_id>")
    def get_booking(booking_id):
        booking = db["bookings"].get(booking_id)
        return jsonify(booking) if booking else error("bron topilmadi", 404)

    @app.post("/bookings/<int:booking_id>/cancel")
    def cancel_booking(booking_id):
        booking = db["bookings"].get(booking_id)
        if booking is None:
            return error("bron topilmadi", 404)
        if booking["paid"]:
            return error("to'langan bronni bekor qilib bo'lmaydi", 409)
        booking["status"] = "cancelled"
        return jsonify(booking)

    # ---------- payments ----------
    @app.post("/payments")
    def create_payment():
        data = body()
        booking = db["bookings"].get(data.get("booking_id"))
        if booking is None:
            return error("bron topilmadi", 404)
        if booking["status"] == "cancelled":
            return error("bekor qilingan bron", 409)
        if booking["paid"]:
            return error("bron allaqachon to'langan", 409)
        if data.get("amount") != booking["total_price"]:
            return error(f"summa {booking['total_price']} bo'lishi kerak", 400)
        method = data.get("method", "card")
        if method not in ("card", "cash"):
            return error("method: card yoki cash", 400)
        payment = {"id": next_id("payments"), "booking_id": booking["id"],
                   "amount": data["amount"], "method": method}
        db["payments"][payment["id"]] = payment
        booking["paid"] = True
        booking["status"] = "confirmed"
        return jsonify(payment), 201

    @app.get("/payments")
    def list_payments():
        return jsonify(list(db["payments"].values()))

    # ---------- maintenance ----------
    @app.post("/cars/<int:car_id>/maintenance")
    def start_maintenance(car_id):
        car = db["cars"].get(car_id)
        if car is None:
            return error("mashina topilmadi", 404)
        if car["status"] == "maintenance":
            return error("mashina allaqachon texnik xizmatda", 409)
        description = str(body().get("description", "")).strip()
        if not description:
            return error("description majburiy", 400)
        record = {"id": next_id("maintenance"), "car_id": car_id,
                  "description": description, "open": True}
        db["maintenance"][record["id"]] = record
        car["status"] = "maintenance"
        return jsonify(record), 201

    @app.post("/maintenance/<int:record_id>/close")
    def close_maintenance(record_id):
        record = db["maintenance"].get(record_id)
        if record is None:
            return error("yozuv topilmadi", 404)
        record["open"] = False
        db["cars"][record["car_id"]]["status"] = "available"
        return jsonify(record)

    @app.get("/maintenance")
    def list_maintenance():
        return jsonify(list(db["maintenance"].values()))

    return app


app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "5000")))
