import ultralytics
print('ultralytics', ultralytics.__version__)
print('has YOLO', hasattr(ultralytics, 'YOLO'))
print('has YOLOWorld', hasattr(ultralytics, 'YOLOWorld'))
print('has RTDETR', hasattr(ultralytics, 'RTDETR'))
print('has SAM', hasattr(ultralytics, 'SAM'))
print([n for n in dir(ultralytics) if n.lower().startswith(('yolo','sam','rtdetr'))])
