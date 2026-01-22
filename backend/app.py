from flask import Flask, jsonify, request
from flask_cors import CORS

from adaptive_scheduler import run_adaptive_scheduler

app = Flask(__name__)
# Allow frontend (possibly served from file:// or different port) to access backend
CORS(app)


@app.route("/schedule", methods=["POST"])
def schedule():
    """
    Request JSON:
    {
      "num_processes": 5,
      "burst_min": 1,
      "burst_max": 10,
      "time_quantum": 2
    }
    All fields optional; defaults used if missing.
    """
    data = request.get_json() or {}

    num_processes = int(data.get("num_processes", 5))
    burst_min = int(data.get("burst_min", 1))
    burst_max = int(data.get("burst_max", 10))
    time_quantum = int(data.get("time_quantum", 2))

    result = run_adaptive_scheduler(
        num_processes=num_processes,
        burst_min=burst_min,
        burst_max=burst_max,
        time_quantum=time_quantum,
    )

    response = {
        "processes": result["processes"],
        "fcfs_energy": result["fcfs"]["energy"],
        "rr_energy": result["rr"]["energy"],
        "selected": result["selected"],
        "fcfs_schedule": result["fcfs"]["schedule"],
        "rr_schedule": result["rr"]["schedule"],
        "rr_timeline": result["rr"]["timeline"],
    }

    return jsonify(response)


@app.route("/")
def root():
    return jsonify({"message": "Adaptive Energy-Aware CPU Scheduler API"})


if __name__ == "__main__":
    # For local development
    app.run(debug=True, host="127.0.0.1", port=5000)
