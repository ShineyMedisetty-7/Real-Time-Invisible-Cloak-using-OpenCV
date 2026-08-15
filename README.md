# Real-Time Invisible Cloak using OpenCV

A real-time computer vision application built using **Python** and **OpenCV** that creates an invisible cloak effect by detecting a red-colored object and replacing it with a previously captured background.

This project demonstrates the fundamentals of image processing, color segmentation, masking, and background replacement using OpenCV.

---

## Features

- Real-time webcam processing
- Automatic background capture
- Red color detection using HSV color space
- Background replacement for invisibility effect
- Noise removal using morphological operations
- Live mask visualization
- Cross-platform support (Windows, macOS, Linux)

---

## Technologies Used

- Python 3
- OpenCV
- NumPy

---

## Computer Vision Concepts

- Image Processing
- HSV Color Space
- Color Thresholding
- Image Masking
- Morphological Transformations
- Background Subtraction
- Bitwise Operations
- Real-Time Video Processing

---

## Project Structure

```
Real-Time Invisible Cloak/
│
├── invisible_cloak.py
├── README.md
└── requirements.txt
```

---

## Installation

### Clone the repository

```bash
git clone <repository-url>
```

### Navigate to the project

```bash
cd Real-Time-Invisible-Cloak
```

### Install dependencies

```bash
pip install -r requirements.txt
```

---

## How to Run

Run the application using:

```bash
python invisible_cloak.py
```

---

## How It Works

1. The webcam starts.
2. The application captures the background without the user present.
3. Every incoming frame is converted from BGR to HSV color space.
4. The red-colored cloak is detected using HSV thresholding.
5. A binary mask is generated.
6. Morphological operations remove unwanted noise.
7. The detected cloak region is replaced with the captured background.
8. The output creates an invisible cloak effect.

---

## Usage Instructions

1. Keep the camera stable.
2. Ensure nobody is standing in front of the camera during background capture.
3. Use a plain **red cloth**.
4. Avoid wearing red clothes.
5. Use good lighting for better detection.
6. Press **Q** to exit the application.

---

## Applications

- Computer Vision Learning
- OpenCV Practice
- Image Processing Projects
- AR/VR Fundamentals
- AI Portfolio Projects
- Educational Demonstrations

---

## Future Improvements

- Automatic color calibration
- Support for multiple cloak colors
- AI-based semantic segmentation
- Background image replacement
- Video recording
- Gesture-controlled invisibility
- Streamlit web application
- Performance optimization using GPU acceleration

---



## Requirements

- Python 3.9+
- OpenCV
- NumPy
- Webcam

---

## License

This project is intended for educational and learning purposes.

---

## Author

**Shiney Medisetty**

B.Tech CSE (Artificial Intelligence & Future Technologies)

SRM University AP# Real-Time-Invisible-Cloak-using-OpenCV
