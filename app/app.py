from flask import Flask, Response
from prometheus_client import Gauge, generate_latest, CONTENT_TYPE_LATEST

app = Flask(__name__)

pending_requests = Gauge(
    'pending_requests',
    'Number of pending requests'
)

current_requests = 0

@app.route("/")
def home():
    global current_requests

    current_requests += 1
    pending_requests.set(current_requests)

    return f"Pending Requests: {current_requests}"

@app.route("/reset")
def reset():
    global current_requests

    current_requests = 0
    pending_requests.set(0)

    return "Counter reset"

@app.route("/metrics")
def metrics():
    return Response(
        generate_latest(),
        mimetype=CONTENT_TYPE_LATEST
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
