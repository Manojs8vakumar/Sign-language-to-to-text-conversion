# import cv2

# def preprocess_image(img, target_size=(224, 224)):
#     img = cv2.resize(img, target_size)
#     img = img / 255.0
#     img = img.reshape(1, 224, 224, 3)
#     return img

import cv2
import numpy as np

def preprocess_image(img):
    """
    Preprocess the input image for MobileNetV2:
    - Resize to (224, 224)
    - Ensure 3 channels
    - Normalize to [0, 1]
    """

    if len(img.shape) == 2 or img.shape[2] == 1:
        img = cv2.cvtColor(img, cv2.COLOR_GRAY2RGB)
    elif img.shape[2] == 4: 
        img = img[:, :, :3]

    resized = cv2.resize(img, (224, 224))
    normalized = resized / 255.0
    return normalized.astype(np.float32)
