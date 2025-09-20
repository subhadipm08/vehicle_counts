import cv2
import numpy as np

# Load your image (or a video frame)
image_path = r"saved_frame.jpg"
frame = cv2.imread(image_path)

# Your mask points
points = [(594, 90), (332, 102), (311, 157), (0, 587),
          (842, 571), (744, 291), (669, 173), (594, 90)]

# Create an empty mask (same size as frame)
mask = np.zeros(frame.shape[:2], dtype=np.uint8)  # single-channel mask

# Fill the polygon on the mask with white (255)
pts = np.array(points, np.int32)
pts = pts.reshape((-1, 1, 2))
cv2.fillPoly(mask, [pts], 255)

# Apply the mask to the frame using bitwise AND
masked_frame = cv2.bitwise_and(frame, frame, mask=mask)

# Display results
cv2.imshow("Original", frame)
cv2.imshow("Mask", mask)
cv2.imshow("Masked Frame", masked_frame)
cv2.waitKey(0)
cv2.destroyAllWindows()


