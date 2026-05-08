from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "Hello, World! Your Python app is live."

@app.route("/health")
def health():
    return "heath=active"

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5051)
