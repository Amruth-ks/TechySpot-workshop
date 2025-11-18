import cv2
import numpy as np
import matplotlib.pyplot as plt

# FIX THE PATH - IMPORTANT
image_path = r"D:\PICZ\IMG_20201102_091408.jpg"   

# Load image
image = cv2.imread(image_path)

# Safety check
if image is None:
    print("Error: Could not load image. Check the file path.")
    exit()

# Convert to RGB for matplotlib display
image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

# Display original
plt.imshow(image)
plt.axis('off')
plt.title("Original Image")
plt.show()

# Convert to grayscale
gray = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)

# Apply Canny edge detection
edges = cv2.Canny(gray, 100, 200)

# Display results
plt.figure(figsize=(12,5))

plt.subplot(1,3,1)
plt.title('Original Image')
plt.imshow(image)
plt.axis('off')

plt.subplot(1,3,2)
plt.title('Grayscale Image')
plt.imshow(gray, cmap='gray')
plt.axis('off')

plt.subplot(1,3,3)
plt.title('Edge Detection')
plt.imshow(edges, cmap='gray')
plt.axis('off')

plt.show()
