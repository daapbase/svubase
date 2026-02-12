# svubase

svubase is an experimental deterministic engine for converting raw video into structured **Semantic Video Units (SVUs)**.

It decomposes unstructured video into time-segmented units enriched with:

- Visual motion signals
- Structural image metrics (edges, blur, entropy)
- Audio activity detection
- Frame-level object detection (via Ultralytics YOLO)
- Quality indicators
- Structured JSON bundle artifacts

This project is research-oriented and designed as a foundational layer for structured video representation.

---

## What is an SVU?

An SVU (Semantic Video Unit) is a deterministic, time-bounded segment of video enriched with structured signals.

Each SVU contains:

- `svu_id`
- `video_id`
- `start_time`
- `end_time`
- `duration_ms`
- Representative keyframe
- Audio signals
- Visual signals
- Delta changes from previous unit
- Quality scores
- Object detections

svubase transforms raw video into a machine-readable structured bundle.

---

## Installation

### 1. Clone the repository

```
git clone https://github.com/<your-username>/svubase.git
cd svubase
```

### 2. Create a virtual environment

```
python -m venv .venv
```

Activate:

Windows:
```
.venv\Scripts\activate
```

Mac/Linux:
```
source .venv/bin/activate
```

### 3. Install in editable mode

```
pip install -e .
```

### 4. Install ffmpeg

`ffmpeg` must be installed and available in your system PATH.

Verify:

```
ffmpeg -version
```

---

## Usage

Ingest a video into SVU bundle format:

```
svubase ingest path/to/video.mp4
```

Output will be written to:

```text
out/<video_id>/
├── frames/
│   ├── frame_00000.jpg
│   ├── frame_00001.jpg
│   └── ...
├── audio.wav
├── svus.json
└── manifest.json
```

---

## Output Artifacts

### frames/

Extracted frames (default 1 FPS sampling).

Used for:
- Motion computation
- Edge density
- Blur detection
- Entropy calculation
- Object detection
- Keyframe representation

---

### audio.wav

Mono 16kHz extracted audio track.

Used for:
- Audio activity detection
- Silence ratio computation
- Audio quality estimation

---

### svus.json

Primary structured output.

Each SVU contains:

- Temporal boundaries
- Motion score
- Edge density
- Blur score
- Color entropy
- Camera change signal
- Audio ratio
- Silence ratio
- Delta changes
- Quality metrics
- YOLO-based object detections

This file is the machine-readable representation of the video.

---

### manifest.json

Bundle metadata including:

- Bundle version
- SVU schema version
- Source video information
- Duration
- FPS
- Producer metadata
- Creation timestamp

---

## Object Detection

svubase uses Ultralytics YOLO models for frame-level object detection.

Default model:

```
yolo26n.pt
```

Ultralytics automatically downloads the model if not present locally.

Detection output includes:

- Object label
- Confidence score
- Normalized bounding box (xywh format)

Currently detection runs on representative keyframes per SVU.

---

## Experimental Status

This project is:

- Experimental
- Research-oriented
- Not optimized for production workloads
- Subject to schema evolution

It is intended as a structured video processing foundation.

---

## Roadmap Ideas

- Pluggable detection backends
- Transcript integration
- Scene classification
- Embedding-based indexing
- Multi-resolution sampling
- Video-native memory stores

---

## License

This project is licensed under the MIT License.
