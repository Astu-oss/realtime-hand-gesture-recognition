import cv2
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
import numpy as np

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()

    if not ret:
        break

    w = int(cap.get(3))
    h = int(cap.get(4))

    img = np.zeros((h, w, 3), dtype=np.uint8)
    frame1 = cv2.resize(frame, (0,0), fx=0.5, fy=0.5)
    
    frame2 = cv2.resize(frame, (0,0), fx=1, fy=0.5)
    frame3 = cv2.rotate(frame2, cv2.ROTATE_180)
    img[:h//2,:w//2] = frame1
    img[:h//2,w//2:] = frame1
    img[h//2:,:] = frame3
    cv2.imshow('Test elonagted', img)
    key = cv2.waitKey(1)
    if key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
