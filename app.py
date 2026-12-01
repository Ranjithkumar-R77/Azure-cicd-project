from flask import Flask, jsonify
import os

app = Flask(__name__)

@app.get("/")
def home():
    return """<!doctype html><html><head><title>Azure CI/CD Demo</title>
    <style>body{font-family:Arial,sans-serif;background:#eef4ff;margin:0;display:grid;place-items:center;height:100vh}.card{background:white;padding:40px;border-radius:16px;box-shadow:0 8px 28px #0001;text-align:center}h1{color:#1769aa}</style></head>
    <body><div class="card"><h1>Azure CI/CD Pipeline</h1><p>Application deployed successfully!</p><p>Build version: <b>""" + os.getenv("APP_VERSION", "local") + "</b></p></div></body></html>"""

@app.get("/health")
def health():
    return jsonify(status="healthy"), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "8000")))
