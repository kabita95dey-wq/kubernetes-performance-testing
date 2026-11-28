from flask import Flask, request, jsonify
import time

app = Flask(__name__)

@app.route("/api/leads", methods=["POST"])
def create_lead():
    data = request.get_json()

    time.sleep(0.1)

    return jsonify({
        "status": "success",
        "message": "Lead created successfully",
        "lead": data
    }), 201

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "healthy"}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
