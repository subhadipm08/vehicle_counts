import cv2
import numpy as np

# Load your image
image_path = r"/utils/saved_frame.jpg"  # replace with your image path
frame = cv2.imread(image_path)

# Your mask points
points = [(594, 90), (332, 102), (311, 157), (0, 587),
          (842, 571), (744, 291), (669, 173), (594, 90)]

# Convert points to NumPy array
pts = np.array(points, np.int32)
pts = pts.reshape((-1, 1, 2))

# Draw the polygon outline
cv2.polylines(frame, [pts], isClosed=True, color=(0, 255, 0), thickness=2)

# Optionally fill the polygon with semi-transparent green
overlay = frame.copy()
cv2.fillPoly(overlay, [pts], color=(0, 255, 0))
alpha = 0.3
cv2.addWeighted(overlay, alpha, frame, 1 - alpha, 0, frame)

# Display the image
cv2.imshow("Masked Image", frame)
cv2.waitKey(0)
cv2.destroyAllWindows()

# Save the result
cv2.imwrite("masked_image.jpg", frame)
