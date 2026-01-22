import cv2
import time
import json
import os
from src.config import VIDEO_SOURCE, TARGET_WIDTH, TARGET_HEIGHT, LANES
from src.detector import VehicleDetector
from src.traffic_system import SignalController
from src.utils import initialize_logging, log_traffic_data, draw_text_with_background

# Shared data file for Flask Dashboard
STATUS_FILE = os.path.join('data', 'status.json')

def main():
    initialize_logging()
    
    # Initialize components
    detector = VehicleDetector()
    controller = SignalController()
    
    # Open Video Source
    cap = cv2.VideoCapture(VIDEO_SOURCE)
    
    if not cap.isOpened():
        print(f"Error: Could not open video source {VIDEO_SOURCE}")
        return

    print("Starting Smart Traffic Signal System...")
    print("Press 'q' to exit.")

    while True:
        ret, frame = cap.read()
        if not ret:
            print("Video ended. Rewinding for continuous demo...")
            cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
            continue
            
        # Resize for consistent processing speed
        frame = cv2.resize(frame, (TARGET_WIDTH, TARGET_HEIGHT))
        
        # 1. Detect Vehicles
        detections = detector.detect(frame)
        
        # 2. Update Traffic System Logic (Counts, Density, Signal)
        lanes, current_green_lane_index, remaining_time = controller.update(detections)
        
        # 3. Visualization
        # Draw all bounding boxes
        for x1, y1, x2, y2, cls, conf in detections:
            cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 255), 2)

        # Draw Lanes and Signal Status
        status_data = {'lanes': [], 'current_green': current_green_lane_index + 1, 'timer': int(remaining_time)}
        
        for i, lane in enumerate(lanes):
            # Lane color: Green if active, Red otherwise
            is_green = (i == current_green_lane_index)
            color = (0, 255, 0) if is_green else (0, 0, 255)
            
            # Draw Lane ROI Polygon
            cv2.polylines(frame, [lane.coords], True, color, 3)
            
            # Draw Stats Box
            # Calculate position for the lane text (top-left of polygon)
            label_pos = tuple(lane.coords[0]) 
            stats_text = f"{lane.name}: {lane.vehicle_count} veh ({lane.density_level})"
            draw_text_with_background(frame, stats_text, (label_pos[0], label_pos[1] - 10), bg_color=color)
            
            # Log Data (Simple periodic logging could be better, but we log every frame? No, better log on change or interval.
            # For simplicity in this demo, we'll log only when density changes or high volume, 
            # or just let the main loop run. To keep CSV small, let's log once per signal switch in real app.
            # Here, we won't spam the CSV in the loop for every frame.)

            status_data['lanes'].append({
                'id': lane.id,
                'name': lane.name,
                'count': lane.vehicle_count,
                'density': lane.density_level,
                'status': 'GREEN' if is_green else 'RED'
            })

        # Draw Global Timer
        cv2.putText(frame, f"Signal Timer: {int(remaining_time)}s", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 0, 255), 3)

        # 4. Write Status for Web Dashboard
        try:
            with open(STATUS_FILE, 'w') as f:
                json.dump(status_data, f)
        except Exception as e:
            pass # Ignore write errors for speed

        cv2.imshow("Smart Traffic Signal System", frame)
        
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
