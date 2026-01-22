import cv2
import csv
import os
import datetime
from .config import LOG_PATH

def initialize_logging():
    """Creates the CSV log file with headers if it doesn't exist."""
    if not os.path.exists(os.path.dirname(LOG_PATH)):
        os.makedirs(os.path.dirname(LOG_PATH), exist_ok=True)
        
    if not os.path.exists(LOG_PATH):
        with open(LOG_PATH, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['Timestamp', 'Lane', 'Vehicle_Count', 'Signal_Status'])

def log_traffic_data(lane_id, count, status):
    """Logs traffic data to CSV."""
    with open(LOG_PATH, 'a', newline='') as f:
        writer = csv.writer(f)
        writer.writerow([datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S'), 
                         f'Lane {lane_id}', count, status])

def draw_text_with_background(img, text, pos, font_scale=0.6, thickness=1, text_color=(255, 255, 255), bg_color=(0, 0, 0)):
    """Helper to draw text with a background box for better visibility."""
    font = cv2.FONT_HERSHEY_SIMPLEX
    (w, h), _ = cv2.getTextSize(text, font, font_scale, thickness)
    x, y = pos
    cv2.rectangle(img, (x, y - h - 5), (x + w, y + 5), bg_color, -1)
    cv2.putText(img, text, pos, font, font_scale, text_color, thickness)
