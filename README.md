# Image Decoloring

A Python web application that converts images between color and black & white using OpenCV's deep learning colorization model.

---

## 📥 Download Required Model File

This project requires a large model file (~123 MB) that is **not included** in the repository due to GitHub's 100 MB file size limit.

**File:** `model/colorization_release_v2.caffemodel`

**Download from (choose one):**
- [Official release — EECS Berkeley](http://eecs.berkeley.edu/~rich.zhang/projects/2016_colorization/files/demo_v2/colorization_release_v2.caffemodel)
- [Direct mirror — Dropbox / Google Drive](#) ← *(upload your copy and update this link)*

**After downloading**, place the file here:

```
Image decoloring/
└── model/
    └── colorization_release_v2.caffemodel   ← put it here
```

> The other model files (`colorization_deploy_v2.prototxt`, `pts_in_hull.npy`) are already included in the repo.

---

## Features

- **B&W → Color** — Colorizes grayscale images using a pretrained Caffe deep learning model
- **Color → B&W** — Converts color images to grayscale
- **Web UI** — Flask-based browser interface for easy use

---

## Project Structure

```
Image decoloring/
├── model/
│   ├── colorization_deploy_v2.prototxt     # Model architecture
│   ├── colorization_release_v2.caffemodel  # ⚠ Download manually (see above)
│   └── pts_in_hull.npy                     # Color cluster centers
├── templates/
│   └── index.html                          # Web UI
├── server.py                               # Flask web server
├── bw_to_color.py                          # CLI: B&W → Color
├── color_to_bw.py                          # CLI: Color → B&W
└── requirements.txt
```

---

## Installation

```bash
pip install -r requirements.txt
```

---

## Usage

### Web Interface

```bash
python server.py
```

Open your browser at `http://127.0.0.1:5000`, upload an image, and choose the conversion direction.

### Command Line

**Convert B&W to color:**
```bash
python bw_to_color.py -i input.jpg -o output_colorized.png
```

**Convert color to B&W:**
```bash
python color_to_bw.py -i input.jpg -o output_bw.png
```

---

## Requirements

- Python 3.7+
- OpenCV (`cv2`) with DNN support
- Flask
- NumPy

Install with:
```bash
pip install opencv-python flask numpy
```
