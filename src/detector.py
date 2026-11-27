import os
import cv2
import pandas as pd
from datetime import datetime
from ultralytics import YOLO
import config.settings as settings

class RoadDamageDetector:
    def __init__(self):
        print(f"Loading model weights from: {settings.WEIGHTS_PATH}")
        self.model = YOLO(settings.WEIGHTS_PATH)
        
    def process_video(self, video_path, start_coords, end_coords):
        cap = cv2.VideoCapture(video_path)
        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
        
        start_lat, start_lon = start_coords
        end_lat, end_lon = end_coords
        
        detections_log = []
        frame_idx = 0
        captured_count = 0
        
        print("Starting inference run...")
        while cap.isOpened():
            ret, frame = cap.read()
            if not ret:
                break
                
            # Evaluate 2 frames per second to save processing power on local drives
            if frame_idx % int(max(1, fps / 2)) == 0:
                fraction = frame_idx / max(1, total_frames - 1)
                curr_lat = start_lat + fraction * (end_lat - start_lat)
                curr_lon = start_lon + fraction * (end_lon - start_lon)
                
                results = self.model.predict(source=frame, conf=settings.CONFIDENCE_THRESHOLD, imgsz=640, verbose=False)
                result = results[0]
                
                if len(result.boxes) > 0:
                    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                    annotated_frame = result.plot()
                    
                    # Overlay metadata
                    info_text = f"GPS: {curr_lat:.6f}, {curr_lon:.6f} | Time: {timestamp}"
                    cv2.putText(annotated_frame, info_text, (15, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
                    
                    primary_class = self.model.names[int(result.boxes[0].cls[0])]
                    snapshot_filename = f"SNAP_{primary_class}_{timestamp}_{frame_idx}.jpg"
                    snapshot_path = os.path.join(settings.OUTPUT_SNAPSHOTS_DIR, snapshot_filename)
                    
                    # Save high-res snapshot
                    cv2.imwrite(snapshot_path, annotated_frame)
                    captured_count += 1
                    
                    detections_log.append({
                        "Filename": snapshot_filename,
                        "Class": primary_class,
                        "Latitude": curr_lat,
                        "Longitude": curr_lon,
                        "Confidence": float(result.boxes[0].conf[0]),
                        "Timestamp": timestamp
                    })
                    
            frame_idx += 1
            
        cap.release()
        print(f"Processing Complete. Generated {captured_count} snapshots.")
        return pd.DataFrame(detections_log)
