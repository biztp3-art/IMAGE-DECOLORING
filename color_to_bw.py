"""
Convert color image to black & white (grayscale).
"""

import cv2
import argparse
import os

# Argparser for input image
ap = argparse.ArgumentParser()
ap.add_argument("-i", "--image", type=str, required=True,
                help="path to input color image")
ap.add_argument("-o", "--output", type=str, default="bw.png",
                help="path to save black and white image")
args = vars(ap.parse_args())

# Load the input image
image = cv2.imread(args["image"])
if image is None:
    raise FileNotFoundError(f"Image not found at {args['image']}")

# Convert to grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Save the output
cv2.imwrite(args["output"], gray)
print(f"Black & white image saved to {args['output']}")
