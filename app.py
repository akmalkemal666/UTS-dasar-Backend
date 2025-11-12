from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Object Travel
class Travel:
    def __init__(self, id, nama, kapasitas, tujuan):
        self.id = id
        self.nama = nama
        self.kapasitas = kapasitas
        self.tujuan = tujuan

# Data sementara
armada = [
    Travel(1, "Elf Putih", 12, "Banyuwangi – Surabaya"),
    Travel(2, "Hiace", 10, "Banyuwangi – Malang")
]

# Read - tampilkan data
@app.route('/')
def index():
    return render_template('index.html', armada=armada)

# Create - tambah data
@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        id_baru = len(armada) + 1
        nama = request.form['nama']
        kapasitas = request.form['kapasitas']
        tujuan = request.form['tujuan']
        armada.append(Travel(id_baru, nama, kapasitas, tujuan))
        return redirect(url_for('index'))
    return render_template('add.html')

# Update - edit data
@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    travel = next((t for t in armada if t.id == id), None)
    if request.method == 'POST':
        travel.nama = request.form['nama']
        travel.kapasitas = request.form['kapasitas']
        travel.tujuan = request.form['tujuan']
        return redirect(url_for('index'))
    return render_template('edit.html', travel=travel)

# Delete
@app.route('/delete/<int:id>')
def delete(id):
    global armada
    armada = [t for t in armada if t.id != id]
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
