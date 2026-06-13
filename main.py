import cv2
import matplotlib.pyplot as plt

# Load the image
image = cv2.imread('example.jpg')

# Check if the image was loaded
if image is None:
    print("Error: Could not load image.")
    exit()

# Convert BGR to RGB for Matplotlib
image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

# Draw a circle
center = (150, 100)      # (x, y)
radius = 50              # Radius in pixels
color = (255, 0, 0)      # Red color
thickness = 3            # Border thickness

cv2.circle(image_rgb, center, radius, color, thickness)

# Display the image
plt.figure(figsize=(8, 6))
plt.imshow(image_rgb)
plt.title("Image with Circle")
plt.axis('off')
plt.show()
