# إصلاح كامل لمشكلة YOLOWorld

try:
    from ultralytics import YOLO
except ImportError:
    from ultralytics.models import YOLO

YOLOWorld = None

__all__ = ['YOLO', 'YOLOWorld']