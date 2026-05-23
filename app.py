from flask import Flask, request, send_from_directory
from werkzeug.utils import secure_filename
import os

app = Flask(__name__)
UPLOAD_FOLDER = "cloud_storage"

@app.route("/upload", methods=["POST"])
def upload_file():
    file = request.files['file']
    filename = secure_filename(file.filename)
    file.save(os.path.join(UPLOAD_FOLDER, filename))
    return {"message": "Súbor bol nahraný"}


@app.route("/files", methods=["GET"])
def get_files():
    files = os.listdir(UPLOAD_FOLDER)
    return {"files": files}


@app.route("/files/<filename>", methods=["GET"])
def download_file(filename):
    filepath = os.path.join(UPLOAD_FOLDER, filename)
    if not os.path.exists(filepath):
        return {"error": "Súbor neexistuje"}, 404
    return send_from_directory(
        UPLOAD_FOLDER,
        filename,
        as_attachment=True
    )

if __name__ == "__main__":
    app.run(debug=True)