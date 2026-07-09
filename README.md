# Real-Time Object Detection and Tracking using YOLOv8

## 📖 Project Overview

This project implements a **real-time object detection and tracking system** using the **YOLOv8** deep learning model and **OpenCV**. The application captures live video from a webcam, detects multiple objects, assigns a unique tracking ID to each detected object, and displays the results in real time with bounding boxes, labels, confidence scores, and tracking IDs.

---

## ✨ Features

- Real-time webcam video capture
- Object detection using the YOLOv8 pre-trained model
- Real-time object tracking with unique tracking IDs
- Bounding boxes with object labels and confidence scores
- Live display using OpenCV
- Press **Q** to exit the application

---

## 🛠️ Technologies Used

- Python 3.11
- OpenCV
- Ultralytics YOLOv8
- PyTorch

---

## 📁 Project Structure

```text
ObjectDetectionProject/
│
├── main.py
├── README.md
├── requirements.txt
├── .gitignore
├── screenshots/
│   ├── detection.png
│   └── tracking.png
└── venv/ (Not uploaded to GitHub)
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
https://github.com/bhuvikatariamnk2005-stack/ObjectDetectionProject.git
```

### 2. Open the project folder

```bash
cd ObjectDetectionProject
```

### 3. Create a virtual environment (Optional)

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows (PowerShell)**

```powershell
.\venv\Scripts\Activate.ps1
```

**Windows (Command Prompt)**

```cmd
venv\Scripts\activate
```

### 5. Install the required libraries

```bash
pip install -r requirements.txt
```

### 6. Run the project

```bash
python main.py
```

---

## 💻 Software Requirements

- Windows 10 / Windows 11
- Python 3.11 or later
- Webcam
- Visual Studio Code (Recommended)

---

## 📸 Sample Output

The application performs the following tasks:

- Captures live webcam video
- Detects multiple objects
- Tracks objects using unique IDs
- Displays bounding boxes with labels and confidence scores

### Object Detection

```markdown
![Object Detection](screenshots/detection.png)
```

### Object Tracking

```markdown
![Object Tracking](screenshots/tracking.png)
```

---

## 🚀 Future Improvements

- Custom object detection using a trained dataset
- Object counting
- Save processed videos
- GPU acceleration
- Face recognition integration
- Web application deployment

---

## 👨‍💻 Author

**Bhuvi Kataria**

Internship Project – Real-Time Object Detection and Tracking using YOLOv8

---

## 📄 License

This project is intended for educational and internship purposes.