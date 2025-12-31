# import numpy as np

# def predict_letter(model, processed_img, threshold=0.85):
#     predictions = model.predict(processed_img)
#     confidence = np.max(predictions[0])
#     index = np.argmax(predictions[0])
#     class_labels = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")  # Must match training label order

#     if confidence < threshold:
#         return ""  # Ignore low confidence predictions
#     return class_labels[index]

import numpy as np

def predict_letter(model, processed_img, threshold=0.85):
    if processed_img.shape != (224, 224, 3):
        raise ValueError("Input image must be 224x224x3")

    img = np.expand_dims(processed_img, axis=0)
    predictions = model.predict(img)
    confidence = np.max(predictions[0])
    index = np.argmax(predictions[0])
    class_labels = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")

    if confidence < threshold:
        return ""
    return class_labels[index]
