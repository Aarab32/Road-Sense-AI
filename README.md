# RoadSense-AI

RoadSense-AI analyzes a road video for damage using a YOLO model, saves annotated snapshots and a CSV log, and generates an interactive map of detections.

## Requirements

- Python and pip
- A compatible YOLO weights file at `weights/best.pt`
- A road video in `inputs/` (`.mp4`, `.avi`, or `.mov`)
- A CARTO basemaps API key to display the map background

## Setup

Run these commands from the project directory in PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Request a CARTO basemaps API key at [carto.com/basemaps](https://carto.com/basemaps/), then open `.env` and set:

```text
CARTO_API_KEY=your_actual_key
```

Keep `.env` private. It is ignored by Git; `.env.example` is the safe template to include in a repository. The generated HTML map contains the key in its tile URL, so do not publish or commit that HTML file with the key embedded. The generated map file is ignored by `.gitignore`.

## Input files

Place the model weights and video here:

```text
weights/
└── best.pt
inputs/
└── your_video.mp4
```

The program processes the first supported video it finds in `inputs/`. Keep only one video there if you want to control which file is selected.

## Run

```powershell
python main.py
```

When prompted, enter the starting and ending latitude/longitude in decimal degrees. Press Enter at each prompt to use the default coordinates near New Delhi. The program linearly interpolates locations between those endpoints; it does not read GPS telemetry from the video.

The detector samples approximately two frames per second and uses a confidence threshold of `0.40`. If detections are found, it writes:

```text
outputs/
├── logs/
│   └── damage_log.csv
├── maps/
│   └── interactive_damage_map.html
└── snapshots/
    └── annotated detection images
```

The CSV and map use fixed filenames and are overwritten when a run with detections completes. Snapshots are saved as separate image files. If no damage is detected, the program does not write a new CSV or map; any files from an earlier run may remain.

Open `outputs/maps/interactive_damage_map.html` in a browser to view the route and detection markers. The map background is provided by CARTO and requires an internet connection.

## Project layout

```text
config/settings.py   Project paths, defaults, and environment configuration
src/detector.py      Video sampling and YOLO inference
src/mapper.py        Interactive Folium map generation
main.py              Application entry point
requirements.txt     Python dependencies
.env.example         Safe environment-variable template
```
