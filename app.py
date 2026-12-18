
from flask import Flask, jsonify
from datetime import datetime, timezone

app = Flask(__name__)


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "application": "Cloud Engineering API",
        "message": "Welcome to the API",
        "version": "1.0.0"
    })


@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "healthy",
        "timestamp": datetime.now(timezone.utc).isoformat()
    }), 200


@app.route("/api/status", methods=["GET"])
def api_status():
    return jsonify({
        "application": "Cloud Engineering API",
        "status": "running",
        "environment": "development"
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080, debug=False)
