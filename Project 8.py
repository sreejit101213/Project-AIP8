import cv2
import numpy as np
import matplotlib.pyplot as plt

# Load the image
image = cv2.imread("minion party.jpg")

# Check if image loaded properly
if image is None:
    print("Error: Image not found.")
    exit()

# Convert image to grayscale
gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Display grayscale image
plt.imshow(gray_image, cmap='gray')
plt.title("Grayscale Image")
plt.axis("off")
plt.show()

# Crop the image
cropped_image = image[100:300, 200:400]

# Display cropped image
plt.imshow(cv2.cvtColor(cropped_image, cv2.COLOR_BGR2RGB))
plt.title("Cropped Image")
plt.axis("off")
plt.show()

# Rotate the image
height, width = image.shape[:2]
center = (width // 2, height // 2)

rotation_matrix = cv2.getRotationMatrix2D(center, 45, 1.0)
rotated_image = cv2.warpAffine(image, rotation_matrix, (width, height))

# Display rotated image
plt.imshow(cv2.cvtColor(rotated_image, cv2.COLOR_BGR2RGB))
plt.title("Rotated Image")
plt.axis("off")
plt.show()

# Increase brightness
brightness_matrix = np.ones(image.shape, dtype="uint8") * 50
brightened_image = cv2.add(image, brightness_matrix)

# Display brightened image
plt.imshow(cv2.cvtColor(brightened_image, cv2.COLOR_BGR2RGB))
plt.title("Brightened Image")
plt.axis("off")
plt.show()

# Save outputs
cv2.imwrite("../output_images/grayscale.jpg", gray_image)
cv2.imwrite("../output_images/cropped.jpg", cropped_image)
cv2.imwrite("../output_images/rotated.jpg", rotated_image)
cv2.imwrite("../output_images/brightened.jpg", brightened_image)

# Documentation paragraph
print("""
The image was converted to grayscale to create a monochrome effect.
A cropped section was created to focus on the main subject.
The image was also rotated by 45 degrees and brightened to give it a more vibrant appearance.
""")