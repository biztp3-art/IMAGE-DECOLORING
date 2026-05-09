from flask import Flask, request, render_template, send_file
import os
import subprocess
import tempfile

app = Flask(__name__)

# Folder to temporarily store uploaded files
UPLOAD_FOLDER = tempfile.gettempdir()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/convert', methods=['POST'])
def convert():
    if 'image' not in request.files:
        return "No file uploaded", 400

    image = request.files['image']
    if image.filename == '':
        return "No selected file", 400

    conversion_type = request.form.get('conversion_type')
    input_path = os.path.join(UPLOAD_FOLDER, image.filename)
    output_path = os.path.join(UPLOAD_FOLDER, f"converted_{image.filename}")

    # Save uploaded file temporarily
    image.save(input_path)

    # Call the appropriate script
    if conversion_type == 'bw_to_color':
        script = 'bw_to_color.py'
    elif conversion_type == 'color_to_bw':
        script = 'color_to_bw.py'
    else:
        return "Invalid conversion type", 400

    # Run the Python script
    subprocess.run(['python', script, '-i', input_path, '-o', output_path], check=True)

    return send_file(output_path, as_attachment=True)

if __name__ == "__main__":
    app.run(debug=True)