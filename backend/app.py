from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route('/')
def home():
    return jsonify({"message": "SafeAudit backend running"})

@app.route('/api/login', methods=['POST'])
def login():
    data = request.json
    if data['username'] == 'admin' and data['password'] == 'admin123':
        return jsonify({"token": "fake-jwt-token", "role": "admin"})
    return jsonify({"error": "Invalid credentials"}), 401

@app.route('/api/audit/list')
def audit_list():
    return jsonify([
        {"id": 1, "title": "仓储安全审计 - 万华烟台", "status": "进行中"},
        {"id": 2, "title": "运输安全审计 - XX物流", "status": "已完成"}
    ])

@app.route('/api/audit/report/<int:id>')
def report(id):
    return jsonify({
        "id": id,
        "score": 86,
        "suggestions": [
            "消防通道堆物阻塞，请7日内整改。",
            "危化品标签不清晰，请3日内修复。"
        ]
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
