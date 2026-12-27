from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>Welcome to AWS CI/CD Project!</h1>
    <p>Version 2 - Automatically deployed using GitHub Actions!</p>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)