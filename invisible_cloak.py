import cv2
import numpy as np

# Initialize the camera
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error: Cannot open camera")
    exit()

# Capture the background
print("Move away from the camera. Capturing background...")
while True:
    cv2.waitKey(1000)
    ret, init_frame = cap.read()
    if ret:
        init_frame = cv2.flip(init_frame, 1)
        break

print("Background captured! Now use your RED cloth.")

# Start capturing frames
while True:
    ret, frame = cap.read()

    if not ret:
        break

    frame = cv2.flip(frame, 1)

    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # -------------------------
    # RED COLOR DETECTION
    # -------------------------

    lower_red1 = np.array([0, 120, 70])
    upper_red1 = np.array([10, 255, 255])

    lower_red2 = np.array([170, 120, 70])
    upper_red2 = np.array([180, 255, 255])

    mask1 = cv2.inRange(hsv, lower_red1, upper_red1)
    mask2 = cv2.inRange(hsv, lower_red2, upper_red2)

    mask = mask1 + mask2

    # Remove noise
    kernel = np.ones((3, 3), np.uint8)

    mask = cv2.medianBlur(mask, 5)
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
    mask = cv2.dilate(mask, kernel, iterations=2)

    mask_inv = cv2.bitwise_not(mask)

    # Current frame without red cloth
    frame_inv = cv2.bitwise_and(frame, frame, mask=mask_inv)

    # Background only where red cloth exists
    blanket_area = cv2.bitwise_and(init_frame, init_frame, mask=mask)

    # Final Output
    final = cv2.add(frame_inv, blanket_area)

    cv2.imshow("Mask", mask)
    cv2.imshow("Real-Time Invisible Cloak", final)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()