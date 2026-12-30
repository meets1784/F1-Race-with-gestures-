# 🏎️ Gesture-Controlled F1 Racing

Control a racing game using your hands instead of a traditional keyboard!

This project uses **Python, OpenCV and MediaPipe** to track hand movements through a webcam and translate them into keyboard commands in real time.

## ✨ Features

- Real-time hand tracking using a webcam.
- Gesture-based steering.
- Hand-distance-based acceleration and braking.
- Smooth steering using angle smoothing.
- Steering calibration.
- Automatic keyboard key release when hands are not detected.

## 🎮 Controls

| Hand Gesture | Keyboard Action |
|---|---|
| Tilt hands right | D (Steer Right) |
| Tilt hands left | A (Steer Left) |
| Move hands apart | W (Accelerate) |
| Bring hands closer | S (Brake) |
| Press C | Calibrate steering |
| Press ESC | Exit application |

## 🛠️ Technologies Used

- Python 3.12
- OpenCV
- MediaPipe
- NumPy
- Pynput

## 📋 Requirements

- Windows computer
- Python 3.12
- Working webcam
- Racing game that supports WASD keyboard controls

## 🚀 Installation

**1. Clone the repository**

```bash
git clone https://github.com/YOUR_USERNAME/gesture-controlled-f1.git
cd gesture-controlled-f1
```

**2. Create a virtual environment**

```bash
python -m venv .venv
```

**3. Activate the environment**

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

**4. Install dependencies**

```bash
python -m pip install -r requirements.txt
```

**5. Run the project**

```bash
python F1.py
```

## 🎯 How It Works

1. The webcam captures live video.
2. MediaPipe detects two hands.
3. The application tracks both wrist positions.
4. The angle between the wrists determines steering direction.
5. The distance between the wrists determines acceleration or braking.
6. Pynput sends the corresponding keyboard commands to the racing game.

## 🔧 Configuration

You can adjust these values inside `F1.py`:

```python
STEERING_DEADZONE = 9
SMOOTHING_FACTOR = 0.75
ACCEL_DISTANCE = 150
BRAKE_DISTANCE = 100
```

Adjust these thresholds according to your webcam position and hand movements.

## 📌 Future Improvements

- Add support for more hand gestures.
- Improve steering sensitivity.
- Add a graphical calibration interface.
- Support additional racing games.
- Improve gesture recognition and control accuracy.

## 👨‍💻 Author

**Meet Shah**

GitHub: https://github.com/meets1784

---

*Built as a hands-on computer vision and Python project.*