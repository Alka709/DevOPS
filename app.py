from flask import Flask
import os

app = Flask(__name__)


@app.route("/")
def home():
    message = os.getenv("MESSAGE", "Hello from Docker!")
    return f"""
    <html>
        <head>
            <title>Docker Kubernetes Lab</title>
        </head>
        <body>
            <h1>{message}</h1>
            <p>Version 2 of the Flask application is running.</p>
        </body>
    </html>
    """


@app.route("/health")
def health():
    return "OK"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

