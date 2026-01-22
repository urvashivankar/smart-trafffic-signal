import os

# Paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VIDEO_PATH = os.path.join(BASE_DIR, 'data', 'traffic_video.mp4')
MODEL_PATH = 'yolov8n.pt'  # Will download automatically if not present
LOG_PATH = os.path.join(BASE_DIR, 'logs', 'traffic_data.csv')

# Camera / Video Settings
# Set to '0' for webcam, or use VIDEO_PATH for file
VIDEO_SOURCE = VIDEO_PATH 
TARGET_WIDTH = 1280
TARGET_HEIGHT = 720

# Detection Settings
CONFIDENCE_THRESHOLD = 0.5
VEHICLE_CLASSES = [2, 3, 5, 7]  # COCO indices: 2=car, 3=motorcycle, 5=bus, 7=truck

# Traffic Signal Settings
DEFAULT_GREEN_TIME = 5  # Default/Minimum green time
MAX_GREEN_TIME = 30
DENSITY_THRESHOLDS = {
    'LOW': 10,
    'MEDIUM': 20,
    'HIGH': 30
}

SIGNAL_TIMINGS = {
    'LOW': 10,
    'MEDIUM': 20,
    'HIGH': 30
}

# Lane Definitions (ROIs) for 1280x720 video
# These are placeholder coordinates - user might need to adjust based on their specific video
# Format: [(x1, y1), (x2, y2), (x3, y3), (x4, y4)] for polygon
LANES = [
    {
        'id': 1,
        'name': 'Lane 1',
        'coords': [(100, 400), (350, 400), (350, 700), (100, 700)] 
    },
    {
        'id': 2,
        'name': 'Lane 2',
        'coords': [(400, 400), (600, 400), (600, 700), (400, 700)]
    },
    {
        'id': 3,
        'name': 'Lane 3',
        'coords': [(650, 400), (900, 400), (900, 700), (650, 700)]
    },
    {
        'id': 4,
        'name': 'Lane 4',
        'coords': [(950, 400), (1200, 400), (1200, 700), (950, 700)]
    }
]

# Emergency Settings
EMERGENCY_CLASSES = [] # Add specific classes if custom model is used, e.g. 'ambulance'
