"""
Convert black & white image to color using OpenCV DNN model.
"""

import numpy as np
import argparse
import cv2
import os

# Resolve paths relative to this script so it works from any working directory
DIR = os.path.dirname(os.path.abspath(__file__))
PROTOTXT = os.path.join(DIR, "model", "colorization_deploy_v2.prototxt")
POINTS = os.path.join(DIR, "model", "pts_in_hull.npy")
MODEL = os.path.join(DIR, "model", "colorization_release_v2.caffemodel")

# Argparser for input image
ap = argparse.ArgumentParser()
ap.add_argument("-i", "--image", type=str, required=True,
                help="path to input black and white image")
ap.add_argument("-o", "--output", type=str, default="colorized.png",
                help="path to save colorized image")
args = vars(ap.parse_args())

# Verify model file exists before attempting to load
if not os.path.exists(MODEL):
    raise FileNotFoundError(
        f"Model file not found: {MODEL}\n"
        "Please download 'colorization_release_v2.caffemodel' and place it in the model/ folder.\n"
        "See README.md for download instructions."
    )

# Load the colorization model
print("Loading model...")
net = cv2.dnn.readNetFromCaffe(PROTOTXT, MODEL)
pts = np.load(POINTS)

# Setup cluster centers as layer blobs
class8 = net.getLayerId("class8_ab")
conv8 = net.getLayerId("conv8_313_rh")
pts = pts.transpose().reshape(2, 313, 1, 1)
net.getLayer(class8).blobs = [pts.astype("float32")]
net.getLayer(conv8).blobs = [np.full([1, 313], 2.606, dtype="float32")]

# Load the input image
image = cv2.imread(args["image"])
if image is None:
    raise FileNotFoundError(f"Image not found at {args['image']}")

scaled = image.astype("float32") / 255.0
lab = cv2.cvtColor(scaled, cv2.COLOR_BGR2LAB)

resized = cv2.resize(lab, (224, 224))
L = cv2.split(resized)[0]
L -= 50

# Forward pass through the network
print("Colorizing the image...")
net.setInput(cv2.dnn.blobFromImage(L))
ab = net.forward()[0, :, :, :].transpose((1, 2, 0))

# Resize and combine channels
ab = cv2.resize(ab, (image.shape[1], image.shape[0]))
L = cv2.split(lab)[0]
colorized = np.concatenate((L[:, :, np.newaxis], ab), axis=2)
colorized = cv2.cvtColor(colorized, cv2.COLOR_LAB2BGR)
colorized = np.clip(colorized, 0, 1)
colorized = (255 * colorized).astype("uint8")

# Save the output
cv2.imwrite(args["output"], colorized)
print(f"Colorized image saved to {args['output']}")
