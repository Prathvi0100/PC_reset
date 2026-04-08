from flask import Flask, request, render_template, redirect, url_for
import os
import shutil
from datetime import datetime

app = Flask(__name__)

# Directory to manage
BASE_DIR = 'path_to_your_directory'  # Change this to your desired path

def get_file_attributes(filepath):
    stat_info = os.stat(filepath)
    return {
        'size': stat_info.st_size,
        'permissions': oct(stat_info.st_mode)[-3:],
        'modified_time': datetime.fromtimestamp(stat_info.st_mtime).strftime('%Y-%m-%d %H:%M:%S')
    }

@app.route('/')
def index():
    files = os.listdir(BASE_DIR)
    file_info = {file: get_file_attributes(os.path.join(BASE_DIR, file)) for file in files}
    return render_template('file_manager.html', files=file_info)

@app.route('/create', methods=['POST'])
def create_file():
    filename = request.form['filename']
    open(os.path.join(BASE_DIR, filename), 'a').close()
    return redirect(url_for('index'))

@app.route('/delete/<filename>', methods=['POST'])
def delete_file(filename):
    os.remove(os.path.join(BASE_DIR, filename))
    return redirect(url_for('index'))

@app.route('/copy', methods=['POST'])
def copy_file():
    source = request.form['source']
    destination = request.form['destination']
    shutil.copy(os.path.join(BASE_DIR, source), os.path.join(BASE_DIR, destination))
    return redirect(url_for('index'))

@app.route('/move', methods=['POST'])
def move_file():
    source = request.form['source']
    destination = request.form['destination']
    shutil.move(os.path.join(BASE_DIR, source), os.path.join(BASE_DIR, destination))
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
