
import numpy as np
import matplotlib.pyplot as plt
from scipy.datasets import face

# Step 1: Load a grayscale image
image = face(gray=True)

# Step 2: Display image information
print("Image loaded successfully!")
print("Image shape:", image.shape)
print("Data type:", image.dtype)
print("Minimum pixel value:", image.min())
print("Maximum pixel value:", image.max())


# Step 2: Normalize image pixel values

# Convert image datatype from uint8 to float32
image = image.astype(np.float32)

# Normalize values between 0 and 1
image = image / 255.0

# Display normalized image information
print("\nAfter Normalization:")
print("Data type:", image.dtype)
print("Minimum pixel value:", image.min())
print("Maximum pixel value:", image.max())


# Step 3: Apply 3x3 Blur Filter

# Add padding around the image
padded_image = np.pad(
    image,
    pad_width=1,
    mode="reflect"
)

# Calculate average of 3x3 neighborhood using slicing
blurred_image = (
    padded_image[:-2, :-2] +
    padded_image[:-2, 1:-1] +
    padded_image[:-2, 2:] +

    padded_image[1:-1, :-2] +
    padded_image[1:-1, 1:-1] +
    padded_image[1:-1, 2:] +

    padded_image[2:, :-2] +
    padded_image[2:, 1:-1] +
    padded_image[2:, 2:]
) / 9.0

# Keep pixel values between 0 and 1
blurred_image = np.clip(blurred_image, 0, 1)

# Display information
print("\nAfter applying blur filter:")
print("Original image shape:", image.shape)
print("Filtered image shape:", blurred_image.shape)
print("Minimum pixel value:", blurred_image.min())
print("Maximum pixel value:", blurred_image.max())


# Step 4: Display Original and Filtered Images

# Create a figure with 1 row and 2 columns
fig, axes = plt.subplots(1, 2, figsize=(12, 6))

# Display original image
axes[0].imshow(image, cmap="gray", vmin=0, vmax=1)
axes[0].set_title("Original Grayscale Image")
axes[0].axis("off")

# Display blurred image
axes[1].imshow(blurred_image, cmap="gray", vmin=0, vmax=1)
axes[1].set_title("3x3 Blurred Image")
axes[1].axis("off")

# Adjust spacing
plt.tight_layout()

# Save the output image
plt.savefig("image_filter_result.png", dpi=300)

# Display the images
plt.show()
