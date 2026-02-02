#  Face & Hand Landmark Detection using MediaPipe

This project is a real-time **computer vision application** that detects and tracks **facial landmarks and hand landmarks** from live webcam video using **MediaPipe Holistic** and **OpenCV**.

The system processes each video frame, identifies key landmark points on the face and hands, visualizes them in real time, and displays the **FPS (Frames Per Second)** to measure performance.

# Key Features

-  Real-time face mesh detection (468 facial landmarks)
-  Real-time hand landmark detection (21 key points per hand)
-  Uses MediaPipe Holistic model for robust detection
-  Live webcam video processing
-  FPS counter to monitor real-time performance
-  Runs fully on CPU (no GPU required)

# How the Project Works

1. Captures live video frames from the webcam using OpenCV  
2. Converts frames to RGB format for MediaPipe processing  
3. Uses MediaPipe Holistic to detect:
   - Facial landmarks
   - Hand landmarks  
4. Draws landmarks and connections on the video frames  
5. Displays the output window with FPS information  

# Technologies Used

- Python – Core programming language  
- OpenCV – Video capture and visualization  
- MediaPipe – Pre-trained ML models for landmark detection  
- NumPy – Numerical computations  
- Time module – FPS calculation  

# 📂 Project Structure

FaceHand_Landmarks_Detection_project/
│
├── main.py # Main application file
├── requirements.txt # Project dependencies
├── README.md # Project documentation
├── .gitignore # Ignored files (venv, cache, etc.)
└── venv/ # Virtual environment (not pushed to GitHub)

# How to Run the Project

1. Clone the repository
```bash
git clone https://github.com/<your-username>/FaceHand-Landmarks-Detection.git
cd FaceHand-Landmarks-Detection

2. Create a virtual environment
python -m venv venv

3.Activate the virtual environment
venv\Scripts\Activate.ps1

4.Install dependencies
pip install -r requirements.txt

5.Run the application
python main.py



