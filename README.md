# AI Workout Assistant with real time guidance

---

**AI workout Assistant** is a system designed to track, analyze and guide exercises in real time. Using **MediaPipe Pose** and **OpenCV**, the application extracts 33 3D body landmarks to compute real-time joint angles. By comparing live joint trajectories and movements, the system counts exercise repetitions, detects posture faults, and provides instant audio feedback.

System offers two **interaction modes**:
1. **Voice Mode**: Hands-free voice commands using `SpeechRecognition` and voice feedback via `pyttsx3`.
2. **Pygame GUI Mode**: Graphical desktop menu interface built with `pygame-menu`.

---

## Key Features

- **Pose Landmark Extraction**: Real-time 3D landmark(joints) tracking using Google's MediaPipe Pose pipeline.
- **Angle Analysis**: Vector angle computations using `numpy.arctan2` across key joints (shoulders, elbows, wrists, hips, knees, ankles).
- **Voice Feedback**: Real-time spoken guidance, repetition counts, and posture warnings ("Move arm closer to body", "Don't swing arms backward").
- **Exercises currently available**:
  - **Arms**: Bicep Curls & Hammer Curls.
  - **Chest & Back**: Pull-ups & Incline Dumbbell Press.
  - **Legs**: Forward Lunges.
- **Progress Analytics**: Matplotlib progress graphs illustrating weekly calorie expenditure and performance metrics.
- **Cloud Logging REST API**: Integrated Flask server (`App.py`) with MongoDB Atlas connectivity for persistent workout logs (reps, duration, estimated calories).

---

## Repository Structure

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

### Prerequisites

- **Python**: Version `3.8` or higher installed.
- **Webcam**: Functional USB or built-in webcam.
- **Audio Output & Microphone**: Required for Voice Assistant mode.

---

## Usage

### Running the AI Workout Assistant

Launch the main application from your terminal:

```bash
python Main.py
```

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

