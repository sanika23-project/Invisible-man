import cv2
import numpy as np
import time

print("OpenCV Version:", cv2.__version__)

# Open Camera
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

if not cap.isOpened():
    print("Camera not found!")
    exit()

print("Stand away from the camera for 3 seconds...")
time.sleep(3)

# Capture Background
ret, background = cap.read()

if not ret:
    print("Failed to capture background")
    cap.release()
    exit()

background = np.flip(background, 1)

print("Background captured!")

# Get frame dimensions
frame_height, frame_width = background.shape[:2]

# MP4 Video Writer
fourcc = cv2.VideoWriter_fourcc(*'mp4v')

out = cv2.VideoWriter(
    "invisible_cloak_output.mp4",
    fourcc,
    20.0,
    (frame_width, frame_height)
)

print("Recording started...")
print("Press ESC to stop recording.")

while True:

    ret, img = cap.read()

    if not ret:
        print("Failed to read frame")
        break

    # Mirror image
    img = np.flip(img, 1)

    # Convert BGR to HSV
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

    # Red color range 1
    lower_red1 = np.array([0, 120, 70])
    upper_red1 = np.array([10, 255, 255])

    # Red color range 2
    lower_red2 = np.array([170, 120, 70])
    upper_red2 = np.array([180, 255, 255])

    # Create masks
    mask1 = cv2.inRange(hsv, lower_red1, upper_red1)
    mask2 = cv2.inRange(hsv, lower_red2, upper_red2)

    mask = mask1 + mask2

    # Remove noise
    mask = cv2.morphologyEx(
        mask,
        cv2.MORPH_OPEN,
        np.ones((3, 3), np.uint8),
        iterations=2
    )

    # Expand cloak region
    mask = cv2.dilate(
        mask,
        np.ones((3, 3), np.uint8),
        iterations=1
    )

    # Inverse mask
    mask_inv = cv2.bitwise_not(mask)

    # Replace cloak area with background
    res1 = cv2.bitwise_and(background, background, mask=mask)

    # Keep non-cloak area from current frame
    res2 = cv2.bitwise_and(img, img, mask=mask_inv)

    # Final output
    final_output = cv2.addWeighted(res1, 1, res2, 1, 0)

    # Save video frame
    out.write(final_output)

    # Show output
    cv2.imshow("Invisible Cloak", final_output)

    key = cv2.waitKey(1)

    # ESC key to stop
    if key == 27:
        break

# Release resources
cap.release()
out.release()
cv2.destroyAllWindows()

print("Recording stopped.")
print("Video saved as: invisible_cloak_output.mp4")