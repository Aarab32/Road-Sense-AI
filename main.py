import os
import sys
import pandas as pd
import config.settings as settings
from src.detector import RoadDamageDetector
from src.mapper import generate_interactive_map

def main():
    print("=========================================")
    print("      ROADSENCE-AI: MAIN ENGINE          ")
    print("=========================================")
    
    # Locate video file in inputs directory
    input_files = [f for f in os.listdir(settings.INPUTS_DIR) if f.endswith(('.mp4', '.avi', '.mov'))]
    if not input_files:
        print(f"Error: Place your driving mp4 video inside: {settings.INPUTS_DIR}")
        sys.exit(1)
        
    video_file = input_files[0]
    video_path = os.path.join(settings.INPUTS_DIR, video_file)
    
    # Set route limits
    print("Enter route telemetry:")
    try:
        start_lat = float(input(f"Starting Latitude (Default: {settings.DEFAULT_START_COORDS[0]}): ") or settings.DEFAULT_START_COORDS[0])
        start_lon = float(input(f"Starting Longitude (Default: {settings.DEFAULT_START_COORDS[1]}): ") or settings.DEFAULT_START_COORDS[1])
        end_lat = float(input(f"Ending Latitude (Default: {settings.DEFAULT_END_COORDS[0]}): ") or settings.DEFAULT_END_COORDS[0])
        end_lon = float(input(f"Ending Longitude (Default: {settings.DEFAULT_END_COORDS[1]}): ") or settings.DEFAULT_END_COORDS[1])
    except ValueError:
        print("Invalid inputs. Using fallback coordinates.")
        start_lat, start_lon = settings.DEFAULT_START_COORDS
        end_lat, end_lon = settings.DEFAULT_END_COORDS
        
    start_coords = (start_lat, start_lon)
    end_coords = (end_lat, end_lon)
    
    # Initialize detection pipeline
    detector = RoadDamageDetector()
    df_detections = detector.process_video(video_path, start_coords, end_coords)
    
    # Generate database logs
    if not df_detections.empty:
        log_csv_path = os.path.join(settings.OUTPUT_LOGS_DIR, "damage_log.csv")
        df_detections.to_csv(log_csv_path, index=False)
        print(f"Saved database record to: {log_csv_path}")
        
        # Generate mapping map
        generate_interactive_map(df_detections, start_coords, end_coords)
    else:
        print("No damage was detected throughout the video clip.")

if __name__ == '__main__':
    main()
