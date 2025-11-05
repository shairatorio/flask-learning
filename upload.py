from app import app
from flask import render_template, request
from werkzeug.utils import secure_filename

@app.route('/upload')  # route to display upload form
def show_upload_form():
    return render_template('upload.html')

@app.route('/uploader', methods=['GET','POST'])  # route to handle file upload
def upload_file():
    if request.method == 'POST':
        f = request.files['file']
        f.save(secure_filename(f.filename))  # save file securely
        return 'File uploaded successfully'