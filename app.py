from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>AWS CI/CD - Assignment 5</h1>
    <h2>Containerized Flask Application</h2>
    <p>Docker + AWS CodeBuild + Amazon ECR</p>
    <p>Version: 1.0</p>
    """

@app.route("/health")
def health():
    return {"status": "healthy"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
