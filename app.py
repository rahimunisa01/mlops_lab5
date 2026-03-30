from flask import Flask
import datetime

app = Flask(__name__)

@app.route('/')
def home():
    return "Cloud Run App by Rahimunisa 🚀"

@app.route('/time')
def time():
    return f"Current server time: {datetime.datetime.now()}"

@app.route('/health')
def health():
    return {"status": "running"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
