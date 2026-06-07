# Green Color Detection — OpenCV

Real-time green color detection using a webcam built with Python and OpenCV.

## How it works
- Captures webcam feed
- Converts frame to HSV colorspace
- Creates a mask for green HSV range
- Finds contours and filters by area
- Draws bounding boxes around detected objects

## Run it
pip install opencv-python numpy
python color_detection.py

## What I learned
- HSV colorspace vs BGR
- Masking and contour detection
- Bounding boxes with OpenCV