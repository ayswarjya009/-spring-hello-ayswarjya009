from flask import Flask
app = Flask(__name__)

@app.route("/")
def hello():
    return "Hello World! from Ayswarjya Karmakar !!!!! Welcome to GitOps World !!!!"
