# 🚦 Smart Traffic Signal Board System

> An intelligent traffic signal control system using computer vision (YOLOv8) to optimize traffic flow based on real-time vehicle density.

![Smart Traffic System Demo](docs/demo.png)

## 📖 Overview

The **Smart Traffic Signal System** solves the problem of inefficient fixed-timer traffic signals. By monitoring vehicle density in real-time using cameras, the system dynamically adjusts the green light duration for each lane. This ensures that lanes with heavier traffic get more green time, reducing congestion and waiting time.

The project consists of:
1.  **AI Controller**: A Python-based system using YOLOv8 to detect vehicles and calculate density.
2.  **Web Dashboard**: A Flask-based web application to view real-time traffic stats, logs, and signal status.

## ✨ Key Features

*   **Real-time Vehicle Detection**: Accurately detects Cars, Buses, Trucks, and Motorcycles using YOLOv8.
*   **Dynamic Signal Timing**: Automatically calculates Green Light duration (10s - 30s) based on traffic density (Low, Medium, High).
*   **Lane Logic**: Prioritizes lanes with the highest traffic density to clear congestion faster.
*   **Web Dashboard**: Visualizes traffic data, current signal status, and historical logs.
*   **Data Logging**: Records traffic statistics to CSV files for future analysis.
*   **Emergency Vehicle Ready**: Extensible architecture to support ambulance/fire truck prioritization.

## 🛠️ Tech Stack

*   **Language**: Python 3.10+
*   **Computer Vision**: OpenCV, Ultralytics YOLOv8, CVZone
*   **Web Framework**: Flask (for Dashboard)
*   **Data Handling**: Pandas, NumPy
*   **Frontend**: HTML5, Bootstrap 5, JavaScript

## 🚀 Installation

1.  **Clone the Repository**
    ```bash
    git clone https://github.com/yourusername/Smart-Traffic-Signal.git
    cd Smart-Traffic-Signal
    ```

2.  **Install Dependencies**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Setup Data**
    *   Place your video file in the `data/` folder (e.g., `data/traffic_video.mp4`).
    *   (Optional) If you have a specific webcam, you can configure it in `src/config.py`.

## 🏃‍♂️ usage

Run the system in two separate terminals:

**1. Start the Web Dashboard**
```bash
python web/app.py
```
*   Access the dashboard at: `http://127.0.0.1:5000`

**2. Start the Traffic Controller**
```bash
python main.py
```
*   A window will open showing the video feed with bounding boxes and signal limits.
*   Press `q` to quit the application.

## 🧠 System Logic

The system follows this specialized logic to control traffic:

1.  **Detection**: YOLOv8 scans the current frame for vehicles.
2.  **Counting**: Vehicles are counted within defined Regions of Interest (ROIs) for each lane.
3.  **Density Calculation**:
    *   **Low Density**: < 10 vehicles (Green time: 10s)
    *   **Medium Density**: 10-20 vehicles (Green time: 20s)
    *   **High Density**: > 20 vehicles (Green time: 30s)
4.  **Signal Switching**: The system selects the next lane with the **highest density** to turn Green, ensuring fairness and efficiency.

## 📂 Project Structure

```
Smart-Traffic-Signal/
├── data/               # Video files and status.json
├── docs/               # Documentation images
├── logs/               # CSV Traffic logs
├── src/
│   ├── config.py       # Configuration settings (paths, ROIs)
│   ├── detector.py     # YOLOv8 detection logic
│   ├── traffic_system.py # Signal timing and lane logic
│   └── utils.py        # Helper functions
├── web/
│   ├── templates/      # HTML templates
│   └── app.py          # Flask application
├── main.py             # Entry point for the traffic system
├── requirements.txt    # Python dependencies
└── README.md           # Project Documentation
```

## 🤝 Contributing

Contributions are welcome! Please open an issue or submit a pull request for any improvements.

---
*Created by [Your Name]*
