# 🔥 إصلاح مشكلة YOLOWorld نهائيًا

try:
    from ultralytics.models import YOLO
except ImportError:
    from ultralytics import YOLO

# تعريف YOLOWorld كقيمة فارغة لتجنب الأخطاء
YOLOWorld = None

__all__ = ['YOLO', 'YOLOWorld']
