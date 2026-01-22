from ultralytics import YOLO
import cv2
import numpy as np
from .config import MODEL_PATH, CONFIDENCE_THRESHOLD, VEHICLE_CLASSES

class VehicleDetector:
    def __init__(self):
        print(f"Loading YOLO model from {MODEL_PATH}...")
        self.model = YOLO(MODEL_PATH)
        self.vehicle_classes = VEHICLE_CLASSES  # COCO indices

    def detect(self, frame):
        """
        Detects vehicles in the frame.
        Returns a list of detections: [(x1, y1, x2, y2, class_id, conf), ...]
        """
        results = self.model(frame, stream=True, verbose=False)
        detections = []

        for result in results:
            boxes = result.boxes
            for box in boxes:
                cls = int(box.cls[0])
                conf = float(box.conf[0])

                if cls in self.vehicle_classes and conf > CONFIDENCE_THRESHOLD:
                    x1, y1, x2, y2 = map(int, box.xyxy[0])
                    detections.append((x1, y1, x2, y2, cls, conf))
        
        return detections
