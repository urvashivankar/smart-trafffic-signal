import time
import cv2
import numpy as np
from .config import DENSITY_THRESHOLDS, SIGNAL_TIMINGS, DEFAULT_GREEN_TIME, MAX_GREEN_TIME, LANES

class TrafficLane:
    def __init__(self, lane_id, name, coords):
        self.id = lane_id
        self.name = name
        self.coords = np.array(coords, np.int32)
        self.vehicle_count = 0
        self.density_level = 'LOW'
        self.required_green_time = DEFAULT_GREEN_TIME

    def update_count(self, detections):
        """
        Updates the vehicle count based on detections within the lane's ROI.
        detections: list of (x1, y1, x2, y2, cls, conf)
        """
        count = 0
        for x1, y1, x2, y2, cls, conf in detections:
            # Check center point of the box
            cx, cy = (x1 + x2) // 2, (y1 + y2) // 2
            
            # Check if center point is inside the lane polygon
            # measureDist=False returns +1 if inside, -1 if outside, 0 if on contour
            result = cv2.pointPolygonTest(self.coords, (cx, cy), False)
            if result >= 0:
                count += 1
        
        self.vehicle_count = count
        self._calculate_density()

    def _calculate_density(self):
        """Determines density level and required green time."""
        if self.vehicle_count < DENSITY_THRESHOLDS['LOW']:
            self.density_level = 'LOW'
            self.required_green_time = SIGNAL_TIMINGS['LOW']
        elif self.vehicle_count < DENSITY_THRESHOLDS['MEDIUM']:
            self.density_level = 'MEDIUM'
            self.required_green_time = SIGNAL_TIMINGS['MEDIUM']
        else:
            self.density_level = 'HIGH'
            self.required_green_time = SIGNAL_TIMINGS['HIGH']

class SignalController:
    def __init__(self):
        self.lanes = [TrafficLane(l['id'], l['name'], l['coords']) for l in LANES]
        self.current_green_lane_index = 0 # Start with Lane 1
        self.start_time = time.time()
        self.current_duration = DEFAULT_GREEN_TIME
        self.state = 'GREEN' # GREEN, RED (Yellow can be added for transition)

    def update(self, detections):
        """Updates all lanes with new detections and manages signal state."""
        # 1. Update counts for all lanes
        for lane in self.lanes:
            lane.update_count(detections)

        # 2. Check timer
        elapsed = time.time() - self.start_time
        remaining = max(0, self.current_duration - elapsed)

        if remaining == 0:
            self._switch_signal()

        return self.lanes, self.current_green_lane_index, remaining

    def _switch_signal(self):
        """Selects the next lane based on highest density."""
        # Find lane with max vehicle count (excluding current one to avoid starvation if we wanted round robin, 
        # but pure density logic might pick same lane if we don't careful. 
        # For simplicity, we cycle round robin but skip/shorten empty lanes? 
        # OR usually strict max density:
        
        # Simple Logic: Round Robin, but set TIME based on density.
        # Strict Max Density can lead to starvation of low traffic lanes. 
        # Project Requirement says: "Select the lane with the highest density to get green signal first."
        # This implies a dynamic order.
        
        # Let's find the lane with the highest count that isn't the current one (to force switch)
        # OR just find highest count among all waiting lanes.
        
        # Simple approach for stability: Move to next lane in sequence, but setting time based on ITS density.
        # Dynamic approach: Pick max density among others.
        
        # Let's implement: Pick max density from the OTHER lanes.
        candidates = [l for i, l in enumerate(self.lanes) if i != self.current_green_lane_index]
        # Sort by count desc
        candidates.sort(key=lambda x: x.vehicle_count, reverse=True)
        
        next_lane = candidates[0]
        
        # If all valid candidates are empty, might just go to next in sequence or stay. 
        # Let's go to next_lane.
        
        self.current_green_lane_index = self.lanes.index(next_lane)
        self.current_duration = next_lane.required_green_time
        self.start_time = time.time()
        self.state = 'GREEN'
        
        print(f"Switching to {next_lane.name} | Density: {next_lane.density_level} | Duration: {self.current_duration}s")
