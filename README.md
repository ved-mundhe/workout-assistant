# 🏋️ Workout KNIFT - AI Workout Assistant

> **Real-Time AI Exercise Guidance, Posture Correction & Fitness Analytics powered by MediaPipe, OpenCV, and Voice Interaction.**

---

## 📌 Project Overview

**Workout KNIFT** is an intelligent workout assistant designed to track, guide, and analyze exercises in real time. Using **MediaPipe Pose** and **OpenCV**, the application extracts 33 3D body landmarks to compute real-time joint angles. By comparing live trigonometric joint trajectories against biomechanical threshold ranges, Workout KNIFT counts exercise repetitions, detects posture faults, and provides instant audio feedback via voice synthesis.

Workout KNIFT offers **dual interaction modes**:
1. **🎙️ Voice Assistant Mode**: Hands-free voice commands using `SpeechRecognition` and voice feedback via `pyttsx3`.
2. **🖥️ Pygame GUI Mode**: Graphical desktop menu interface built with `pygame-menu`.

---

## ✨ Key Features

- **🎯 Pose Landmark Extraction**: Real-time 3D landmark tracking using Google's MediaPipe Pose pipeline.
- **📐 Biomechanical Angle Analysis**: Vector angle computations using `numpy.arctan2` across key joints (shoulders, elbows, wrists, hips, knees, ankles).
- **🗣️ Audio Voice Feedback**: Real-time spoken guidance, warm-up timers, repetition counts, and posture warnings ("Move arm closer to body", "Don't swing arms backward").
- **🏋️ Exercise Suite**:
  - **Arms**: Bicep Curls & Hammer Curls.
  - **Chest & Back**: Pull-ups & Incline Dumbbell Press.
  - **Legs**: Forward Lunges.
- **📊 Visual Progress Analytics**: Matplotlib progress graphs illustrating weekly calorie expenditure and performance metrics.
- **☁️ Cloud Logging REST API**: Integrated Flask server (`App.py`) with MongoDB Atlas connectivity for persistent workout logs (reps, duration, estimated calories, average heart rate/SpO2).

---

## 📐 Biomechanical Thresholds & Logic

Workout KNIFT calculates joint angles dynamically using the vector formula:

$$\theta = \left| \operatorname{atan2}(y_C - y_B, x_C - x_B) - \operatorname{atan2}(y_A - y_B, x_A - x_B) \right| \times \frac{180}{\pi}$$

| Exercise | Target Joints / Landmarks | Rep Stage Thresholds | Form Error Detection |
| :--- | :--- | :--- | :--- |
| **Bicep Curls** | Shoulder – Elbow – Wrist | Down: $> 90^\circ$<br>Up: $< 20^\circ$ | Shoulder flare / elbow drift $> 30^\circ$ |
| **Hammer Curls** | Shoulder – Elbow – Wrist | Down: $> 160^\circ$<br>Up: $< 30^\circ$ | Excessive arm swinging $> 30^\circ$ |
| **Pull-ups** | Shoulder – Elbow – Wrist & Hip | Down: $> 160^\circ$<br>Up: $< 40^\circ$ | Back curvature / hip misalignment $> 135^\circ$ |
| **Incline Dumbbell Press** | Shoulder – Elbow – Wrist | Down: $< 100^\circ$<br>Up: $> 160^\circ$ | Excessive arm flared back $> 110^\circ$ |
| **Lunges** | Hip – Knee – Ankle | Down: $> 160^\circ$<br>Up: $< 30^\circ$ | Knee-over-toe overextension $> 30^\circ$ |

---

## 📁 Repository Structure

```
Workout KNIFT/
│
├── Main.py              # Application entry point (Voice & GUI selection)
├── App.py               # Flask REST API server for MongoDB data logging
├── data.csv             # CSV data log for weekly workout calories
├── requirements.txt     # Python project dependencies
├── .env.example         # Template for environment variables (MongoDB URI)
├── .gitignore           # Git ignore configuration
│
├── Angle/               # Geometric angle calculation module
│   ├── Angle.py         # arctan2 3-point angle logic
│   └── __init__.py
│
├── Arms/                # Arm exercise module (Bicep Curls, Hammer Curls)
│   ├── Arms.py          # Arm execution threads & state manager
│   ├── Workout.py       # MediaPipe CV loops for Bicep & Hammer curls
│   ├── voice.py         # Audio feedback handler for arm exercises
│   └── __init__.py
│
├── Chest/               # Chest & Back module (Pull-ups, Dumbbell Press)
│   ├── Chest.py         # Chest execution manager
│   ├── Workout.py       # MediaPipe CV loops for Pull-ups & Incline Press
│   ├── voice.py         # Audio feedback handler for chest exercises
│   └── __init__.py
│
├── Legs/                # Leg exercise module (Lunges)
│   ├── Legs.py          # Leg execution manager
│   ├── Workout.py       # MediaPipe CV loop for Lunges
│   ├── voice.py         # Audio feedback handler for leg exercises
│   └── __init__.py
│
├── Audio/               # Centralized Text-to-Speech & Speech Recognition
│   ├── Audio.py         # pyttsx3 speaking & Google speech listener
│   └── __init__.py
│
├── Graph/               # Progress visualization module
│   ├── graph.py         # Matplotlib calorie progress plotting
│   └── __init__.py
│
├── Menu/                # Voice-based menu navigation
│   ├── menu.py          # Interactive voice navigation system
│   └── __init__.py
│
└── Py_games/            # Pygame Graphical User Interface
    ├── menu.py          # Pygame-menu desktop application
    └── __init__.py
```

---

## 🚀 Getting Started

### Prerequisites

- **Python**: Version `3.8` or higher installed.
- **Webcam**: Functional USB or built-in webcam.
- **Audio Output & Microphone**: Required for Voice Assistant mode.

### ⚙️ Installation & Setup

1. **Clone the Repository**:
   ```bash
   git clone https://github.com/your-username/Workout-KNIFT.git
   cd Workout-KNIFT
   ```

2. **Create & Activate Virtual Environment**:
   - **Windows (PowerShell)**:
     ```powershell
     python -m venv venv
     .\venv\Scripts\Activate.ps1
     ```
   - **Linux / macOS**:
     ```bash
     python3 -m venv venv
     source venv/bin/activate
     ```

3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure Environment Variables**:
   Copy `.env.example` to `.env` and set your MongoDB Atlas connection string:
   ```bash
   cp .env.example .env
   ```

---

## 💻 Usage

### Running the AI Workout Assistant

Launch the main application from your terminal:

```bash
python Main.py
```

Upon launching:
1. The assistant greets you and asks if you prefer **Voice** or **Menu** mode.
2. In **Voice Mode**: State your name and command (e.g., *"Arm Workout"*, *"Leg Workout"*, *"Progress"*).
3. In **Menu Mode**: A graphical window opens where you can click buttons to choose workouts or view your progress graph.

### Running the Flask REST API Server (Optional)

To start the backend analytics server for logging workout sessions to MongoDB:

```bash
python App.py
```

The Flask server listens at `http://127.0.0.1:5000` with the following endpoints:
- `POST /add`: Save workout session metrics (duration, reps, calories burnt, heart rate, SpO2).
- `GET /extract`: Retrieve workout logs.

---

## 🛠️ Built With

- **[OpenCV](https://opencv.org/)** - Real-time computer vision frame processing.
- **[MediaPipe](https://mediapipe.dev/)** - High-fidelity human pose landmark tracking.
- **[Pygame](https://www.pygame.org/) & [pygame-menu](https://pygame-menu.readthedocs.io/)** - Desktop GUI rendering.
- **[SpeechRecognition](https://pypi.org/project/SpeechRecognition/) & [pyttsx3](https://pypi.org/project/pyttsx3/)** - Voice command parsing and speech synthesis.
- **[Matplotlib](https://matplotlib.org/) & [NumPy](https://numpy.org/)** - Data manipulation and progress plotting.
- **[Flask](https://flask.palletsprojects.com/) & [PyMongo](https://pymongo.readthedocs.io/)** - Cloud backend & MongoDB database connectivity.

---

## 📄 License

Distributed under the MIT License. See `LICENSE` for more information.
