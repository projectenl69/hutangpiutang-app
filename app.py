from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy
import os

app = Flask(__name__)

# Konfigurasi database
basedir = os.path.abspath(os.path.dirname(__file__))
db_path = os.path.join(basedir, "database.db")
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + db_path
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Model database
class Hutang(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nama = db.Column(db.String(100), nullable=False)
    jumlah = db.Column(db.Integer, nullable=False)

# Buat database jika belum ada
with app.app_context():
    db.create_all()

@app.route("/")
def index():
    data = Hutang.query.all()
    return render_template("index.html", data=data)

@app.route("/tambah", methods=["GET", "POST"])
def tambah():
    if request.method == "POST":
        nama = request.form["nama"]
        jumlah = request.form["jumlah"]
        entry = Hutang(nama=nama, jumlah=int(jumlah))
        db.session.add(entry)
        db.session.commit()
        return redirect("/")
    return render_template("tambah.html")
@app.route("/hapus/<int:id>")
def hapus(id):
    hutang = Hutang.query.get_or_404(id)
    db.session.delete(hutang)
    db.session.commit()
    return redirect("/")

@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit(id):
    hutang = Hutang.query.get_or_404(id)
    if request.method == "POST":
        hutang.nama = request.form["nama"]
        hutang.jumlah = int(request.form["jumlah"])
        db.session.commit()
        return redirect("/")
    return render_template("edit.html", hutang=hutang)

if __name__ == "__main__":
    app.run(debug=True)
