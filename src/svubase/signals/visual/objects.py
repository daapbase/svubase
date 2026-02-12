from ultralytics import YOLO
from pathlib import Path

MODEL_NAME = "yolo26n.pt"  # or change to other version of YOLO if desired
_MODEL = YOLO(MODEL_NAME)

def detect_objects(image_path: str, conf_threshold: float = 0.25):
    results = _MODEL(image_path, conf=conf_threshold, verbose=False)
    detections = []

    for r in results:
        if r.boxes is None:
            continue
        for box in r.boxes:
            cls_id = int(box.cls[0])
            label = r.names[cls_id]
            conf = float(box.conf[0])
            detections.append({
                "label": label,
                "confidence": round(conf, 3),
                "bbox": [float(x) for x in box.xywhn[0]],
                "bbox_format": "xywh_norm",
            })
    return detections
