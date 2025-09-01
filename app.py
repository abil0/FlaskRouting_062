from flask import Flask, render_template, request
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TEMPLATE_DIR = os.path.join(BASE_DIR, "templates")

app = Flask(__name__, template_folder=TEMPLATE_DIR)

@app.route('/')
def index():
    return render_template("login.html")

@app.route('/login', methods=["POST"])
def login():
    username = request.form.get("username")
    password = request.form.get("password")

    if username == "abil" and password == "123":
        return f"Selamat datang tuan, {username}!"
    else:
        return "Login gagal, coba lagi."

if __name__ == "__main__":
    app.run(debug=True)


