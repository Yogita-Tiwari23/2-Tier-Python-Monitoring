from flask import Flask, jsonify
import psutil
import time
from datetime import datetime
import logging
import config

app = Flask(__name__)

# Logging setup
logging.basicConfig(
    filename=config.LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

start_time = time.time()

@app.route("/")
def home():
    logging.info("Home endpoint accessed")
    return "2-Tier Python Monitoring Service Running 🚀"

@app.route("/health")
def health():
    logging.info("Health check requested")
    return jsonify({
        "status": "UP",
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })

@app.route("/metrics")
def metrics():
    uptime = round(time.time() - start_time, 2)
    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory().percent

    logging.info("Metrics endpoint accessed")

    return jsonify({
        "uptime_seconds": uptime,
        "cpu_usage_percent": cpu,
        "memory_usage_percent": memory
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=config.APP_PORT)
