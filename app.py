import os
import shutil
from detect import run
from flask import Flask, render_template, request, flash

ALLOWED_EXTENSIONS = {'jpg', 'jpeg', 'png', 'bmp', 'webp'}
UPLOAD_PATH = 'upload/hasil.jpg'
RESULT_PATH = 'static/hasil.jpg'

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'ganti-dengan-secret-key-aman')

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route("/", methods=["GET", "POST"])
def predict():
    if request.method == 'GET':
        return render_template("batu-classification.html")

    file = request.files.get("image")
    if not file or file.filename == '':
        flash('Tidak ada file yang dipilih.')
        return render_template("batu-classification.html")

    if not allowed_file(file.filename):
        flash('Format file tidak didukung. Gunakan JPG, PNG, atau BMP.')
        return render_template("batu-classification.html")

    try:
        os.makedirs('upload', exist_ok=True)
        os.makedirs('static', exist_ok=True)
        file.save(UPLOAD_PATH)
        run(weights='best.pt', source=UPLOAD_PATH, project='static', name='', exist_ok=True)
        # Salin hasil deteksi ke static/hasil.jpg
        detected = os.path.join('static', 'hasil.jpg')
        if not os.path.exists(detected):
            shutil.copy(UPLOAD_PATH, detected)
        return render_template("batu-classification.html", predicted=True)
    except Exception as e:
        flash(f'Terjadi kesalahan saat memproses gambar: {str(e)}')
        return render_template("batu-classification.html")

if __name__ == '__main__':
    app.run(port=1111, debug=os.environ.get('FLASK_DEBUG', 'false').lower() == 'true')

