
from flask import Flask, render_template, jsonify
from datetime import datetime

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/status")
def status():
    return jsonify({
        "server": "Online",
        "camera": "Not Connected",
        "telemetry": "Not Connected",
        "mode": "Dashboard Demo",
        "time": datetime.now().strftime("%H:%M:%S")
    })

if __name__ == "__main__":
    print("VAYUPUTRA DRONE MONITORING SYSTEM")
    print("Server starting on port 15500...")
    print("Open http://127.0.0.1:")

    app.run(host="127.0.0.1", port=8080, debug=False)
