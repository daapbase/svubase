import json
import cv2
from pathlib import Path

def validate_bundle(bundle: Path):
    if not bundle.exists():
        raise ValueError(f"Bundle does not exist: {bundle}")

    if not (bundle / "svus.json").exists():
        raise ValueError(f"Invalid bundle (missing svus.json): {bundle}")

    if not (bundle / "frames").exists():
        raise ValueError(f"Invalid bundle (missing frames/): {bundle}")
    
def normalize_bbox(bbox, image_shape):
    """
    Normalize bbox to pixel xyxy.
    Supports:
    - dict {x1,y1,x2,y2}
    - list [x1,y1,x2,y2]
    - list normalized xywh
    """
    h, w = image_shape[:2]

    # ---- CASE 1: dict bbox ----
    if isinstance(bbox, dict):
        return (
            int(bbox["x1"]),
            int(bbox["y1"]),
            int(bbox["x2"]),
            int(bbox["y2"]),
        )

    # ---- CASE 2: list bbox ----
    bbox = [float(x) for x in bbox]

    # normalized xywh
    if bbox[2] <= 1.0 and bbox[3] <= 1.0:
        xc, yc, bw, bh = bbox
        xc *= w
        yc *= h
        bw *= w
        bh *= h
        x1 = xc - bw / 2
        y1 = yc - bh / 2
        x2 = xc + bw / 2
        y2 = yc + bh / 2

    # absolute xyxy
    elif bbox[2] > bbox[0] and bbox[3] > bbox[1]:
        x1, y1, x2, y2 = bbox

    # absolute xywh
    else:
        xc, yc, bw, bh = bbox
        x1 = xc - bw / 2
        y1 = yc - bh / 2
        x2 = xc + bw / 2
        y2 = yc + bh / 2

    return int(x1), int(y1), int(x2), int(y2)


def draw_boxes_cmd(args):
    bundle_dir = Path(args.bundle)
    validate_bundle(bundle_dir)

    with open(bundle_dir / "svus.json") as f:
        svus = json.load(f)

    svu = next((s for s in svus if s["svu_id"] == args.svu), None)
    if svu is None:
        raise ValueError(f"SVU not found: {args.svu}")

    frame_path = bundle_dir / svu["keyframes"][0]
    image = cv2.imread(str(frame_path))
    if image is None:
        raise ValueError(f"Failed to load image: {frame_path}")

    objects = svu.get("annotations", {}).get("objects", [])
    if not objects:
        print(f"[WARN] No objects found for {args.svu}")

    for obj in objects:
        x1, y1, x2, y2 = normalize_bbox(obj["bbox"], image.shape)
        label = obj.get("label", "object")

        cv2.rectangle(image, (x1, y1), (x2, y2), (0, 255, 0), 2)
        cv2.putText(
            image,
            label,
            (x1, max(0, y1 - 5)),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.5,
            (0, 255, 0),
            1,
        )

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    cv2.imwrite(str(out_path), image)

    print(f"[OK] Saved annotated frame → {out_path}")
