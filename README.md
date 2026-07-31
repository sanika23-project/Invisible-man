# Invisible-man
# 🧙 Invisible Cloak using OpenCV (Python)

An AI-powered Invisible Cloak project inspired by the Harry Potter invisibility cloak. This project uses **Python**, **OpenCV**, and **Computer Vision** techniques to make a red-colored cloth appear invisible in front of the webcam.

## 📌 Features

- 🎥 Real-time webcam video processing
- 🧣 Detects a red-colored cloak
- 🖼️ Replaces the cloak area with the captured background
- ⚡ Real-time invisible cloak effect
- 💻 Easy to run on any system with Python

## 🛠️ Technologies Used
- Python 3.x
- OpenCV
- NumPy
## 📂 Project Structure
Invisible-Cloak/
│
├── invisible.py
├── README.md
└── requirements.txt
## 📦 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/Invisible-Cloak.git
```

### 2. Go to Project Folder

```bash
cd Invisible-Cloak
```

### 3. Create Virtual Environment (Optional)

```bash
python -m venv .venv
```

Activate it

Windows

```bash
.venv\Scripts\activate
```

Linux/Mac

```bash
source .venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install opencv-python numpy
```

---

## ▶️ Run the Project

```bash
python invisible.py
```

---

## 📖 How It Works

1. The webcam starts.
2. The system captures the background.
3. It detects the red-colored cloak using the HSV color space.
4. The cloak region is replaced with the stored background.
5. The result creates an invisible cloak effect.

## 🎯 Algorithm

1. Capture background image.
2. Convert each video frame to HSV color space.
3. Detect the red color using two HSV ranges.
4. Remove noise using Morphological Operations.
5. Replace detected cloak pixels with background.
6. Combine background and current frame.
7. Display the invisible cloak effect.

## 📸 Output

- Webcam starts successfully.
- Background is captured.
- Red cloak becomes invisible in real-time.

## 📚 Requirements

- Python 3.8+
- OpenCV
- NumPy
- Webcam


## 🚀 Future Improvements

- Support multiple cloak colors.
- Better edge detection.
- Improved object segmentation.
- Background update in real time.
- GPU acceleration.

## 👩‍💻 Author

**Sanika Mali**

B.Tech Computer Science & Engineering

## 📄 License

This project is licensed under the MIT License.

---

⭐ If you like this project, don't forget to star the repository!
