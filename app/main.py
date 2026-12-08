from flask import Flask, jsonify, render_template, request

app = Flask(__name__)


def add(a, b):
    return a + b


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/add")
def api_add():
    a = request.args.get("a", type=float)
    b = request.args.get("b", type=float)
    if a is None or b is None:
        return jsonify(error="Enter two numbers"), 400
    return jsonify(result=add(a, b))


@app.route("/api/message")
def message():
    return jsonify(message="Hello from GitHub Actions!")


@app.route("/health")
def health():
    return jsonify(status="ok")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
