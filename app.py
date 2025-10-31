from flask import Flask, send_from_directory, jsonify, request
from flask_cors import CORS
import os

# تحديد مكان ملفات الواجهة
app = Flask(__name__, static_folder="../frontend", static_url_path="/")
CORS(app)

# 1️⃣ عرض صفحة الواجهة الأساسية
@app.route('/')
def serve_index():
    return send_from_directory(app.static_folder, 'index.html')

# 2️⃣ عرض أي ملف من الفرونت إند (CSS, JS, صور)
@app.route('/<path:path>')
def serve_static_files(path):
    return send_from_directory(app.static_folder, path)

# 3️⃣ API مثال لتسجيل الدخول
@app.route('/api/login', methods=['POST'])
def login():
    data = request.get_json()
    email = data.get("email")
    password = data.get("password")

    if email == "admin@gmail.com" and password == "123456":
        return jsonify({"status": "success", "message": "Login successful!"})
    else:
        return jsonify({"status": "error", "message": "Invalid credentials"}), 401

# 4️⃣ تشغيل السيرفر
if __name__ == "__main__":
    app.run(debug=True)
