from flask import Flask, request
from datetime import datetime

app = Flask(__name__)

@app.route("/")
def home():
    ip = request.remote_addr
    time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    print(f"IP: {ip} | Time: {time}")

    return """
    <h1>IP Test</h1>
    <p>Educational test website.</p>
    <p>Your visit has been logged.</p>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
