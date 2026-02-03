from flask import Flask, jsonify

app = Flask(__name__)

@app.get("/")
def root():
    return "APPBAEZ API OK"

@app.get("/health")
def health():
    return jsonify({"ok": True, "service": "appbaez-api"})

if __name__ == "__main__":
    app.run()
