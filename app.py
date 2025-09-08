from flask import Flask, render_template, jsonify

app = Flask(__name__)

@app.get("/")
def page():
    return render_template("index.html")

@app.get("/healthz")
def health():
    return jsonify(ok=True)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

