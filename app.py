from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>Module 7 Generative AI Assignment</h1>
    <p>Deployment Successful on Azure 🚀</p>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)