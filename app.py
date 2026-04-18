from flask import Flask, jsonify
import os

app = Flask(__name__)

APP_ENV = os.getenv("APP_ENV", "dev")
APP_VERSION = os.getenv("APP_VERSION", "0.1.0")
APP_MESSAGE = os.getenv("APP_MESSAGE", "Hello from the GitOps demo app!")

@app.route("/")
def home():
    return f"""
    <html>
      <head>
        <title>GitOps Demo</title>
        <style>
          body {{
            font-family: Arial, sans-serif;
            margin: 40px;
            background: {"#eef7ff" if APP_ENV == "dev" else "#f6f6f6"};
          }}
          .card {{
            max-width: 700px;
            padding: 24px;
            border-radius: 12px;
            background: white;
            box-shadow: 0 2px 10px rgba(0,0,0,0.08);
          }}
          .badge {{
            display: inline-block;
            padding: 6px 12px;
            border-radius: 999px;
            font-size: 14px;
            margin-bottom: 16px;
            background: {"#dbeafe" if APP_ENV == "dev" else "#e5e7eb"};
          }}
        </style>
      </head>
      <body>
        <div class="card">
          <div class="badge">Environment: {APP_ENV}</div>
          <h1>{APP_MESSAGE}</h1>
          <p><strong>Version:</strong> {APP_VERSION}</p>
          <p>This app is running in Kubernetes via Argo CD.</p>
        </div>
      </body>
    </html>
    """

@app.route("/healthz")
def healthz():
    return "ok", 200

@app.route("/api/info")
def info():
    return jsonify({
        "environment": APP_ENV,
        "version": APP_VERSION,
        "message": APP_MESSAGE
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)