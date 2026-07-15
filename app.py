from flask import Flask, render_template, request, redirect
from database import db
from models import Resume

from werkzeug.utils import secure_filename
import os
import threading
import webbrowser

app = Flask(__name__)

# -----------------------------
# DATABASE
# -----------------------------

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

UPLOAD_FOLDER = "static/resumes"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

db.init_app(app)

with app.app_context():
    db.create_all()

# -----------------------------
# AUTO OPEN BROWSER
# -----------------------------

def open_browser():
    webbrowser.open_new("http://127.0.0.1:5000")

# -----------------------------
# HOME
# -----------------------------

@app.route("/")
def home():
    return render_template("index.html")

# -----------------------------
# UPLOAD RESUME
# -----------------------------

@app.route("/upload", methods=["GET", "POST"])
def upload():

    if request.method == "POST":

        resume_file = request.files["resume"]

        filename = ""

        if resume_file and resume_file.filename != "":
            filename = secure_filename(resume_file.filename)
            resume_file.save(
                os.path.join(
                    app.config["UPLOAD_FOLDER"],
                    filename
                )
            )

        skills = request.form["skills"]

        score = len(skills.split(",")) * 10

        candidate = Resume(
            name=request.form["name"],
            email=request.form["email"],
            phone=request.form["phone"],
            skills=skills,
            experience=request.form["experience"],
            score=score,
            resume=filename
        )

        db.session.add(candidate)
        db.session.commit()

        return redirect("/dashboard")

    return render_template("upload.html")

# -----------------------------
# DASHBOARD
# -----------------------------

@app.route("/dashboard")
def dashboard():

    resumes = Resume.query.order_by(
        Resume.score.desc()
    ).all()

    return render_template(
        "dashboard.html",
        resumes=resumes
    )

# -----------------------------
# RUN
# -----------------------------

if __name__ == "__main__":

    threading.Timer(1.5, open_browser).start()

    app.run(debug=True)