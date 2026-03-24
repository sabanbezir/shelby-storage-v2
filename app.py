from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os
import uuid

# Flask'a ana dizini (.) şablon klasörü olarak kullanmasını söylüyoruz
app = Flask(__name__, template_folder='.')
CORS(app)

UPLOAD_FOLDER = 'uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

# --- ANA SAYFA ---
@app.route('/')
def index():
    # Mevcut dizindeki index.html dosyasını doğrudan gönderir
    return send_from_directory(os.getcwd(), 'index.html')

@app.route('/status', methods=['GET'])
def status():
    return jsonify({"status": "online", "system": "Shelby-V2"})

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return jsonify({"error": "Dosya yok"}), 400
    file = request.files['file']
    if file.filename == '':
        return jsonify({"error": "Dosya adı boş"}), 400

    ext = file.filename.split('.')[-1]
    unique_name = f"{uuid.uuid4().hex[:10]}.{ext}"
    file_path = os.path.join(app.config['UPLOAD_FOLDER'], unique_name)
    file.save(file_path)
    
    # URL oluştururken portu da ekleyelim
    return jsonify({
        "status": "success",
        "url": f"http://{request.host}/download/{unique_name}"
    })

@app.route('/download/<filename>', methods=['GET'])
def download_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
