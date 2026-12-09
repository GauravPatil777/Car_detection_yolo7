
import time
from ultralytics import YOLO


class CarDetector:
    """Load YOLO once and provide car-only object detection."""

    def __init__(self, model_path="yolo11n.pt"):
        """Initialize the detector and load pretrained YOLO weights."""
        self.model = YOLO(model_path)

    def detect(self, image, conf_threshold=0.35):
        """Detect cars in an image and return boxes, scores, and processing time."""
        start_time = time.perf_counter()

        results = self.model.predict(
            source=image,
            conf=conf_threshold,
            verbose=False
        )

        result = results[0]
        detections = []

        if result.boxes is not None:
            for box in result.boxes:
                class_id = int(box.cls[0].item())

                # COCO class ID 2 represents a car.
                if class_id == 2:
                    coordinates = box.xyxy[0].tolist()
                    # print(coordinates)
                    confidence = float(box.conf[0].item())

                    detections.append({
                        "box": {
                            "x1": int(coordinates[0]),
                            "y1": int(coordinates[1]),
                            "x2": int(coordinates[2]),
                            "y2": int(coordinates[3])
                        },
                        "confidence": round(confidence, 3)
                    })

        processing_time = round(
            (time.perf_counter() - start_time) * 1000, 2
        )

        return {
            "car_count": len(detections),
            "image_width": result.orig_shape[1],
            "image_height": result.orig_shape[0],
            "detections": detections,
            "processing_time_ms": processing_time
        }
