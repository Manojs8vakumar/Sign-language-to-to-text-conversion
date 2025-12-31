import cv2
import numpy as np
import tensorflow as tf
import pickle

# === Load the trained MobileNet model ===
model = tf.keras.models.load_model('model/mobilenet_model.h5')

# Load the class names
with open('class_names.pkl', 'rb') as f:
    class_names = pickle.load(f)

print("MobileNet model and class names loaded successfully!")

# Initialize webcam
cap = cv2.VideoCapture(0)

# Variables for word formation logic
word = ""
last_prediction = ""
prediction_counter = 0
confidence_threshold = 0.95  # Confidence required for stable prediction
stable_frames_req = 10       # Frames needed to confirm prediction
IMG_SIZE = (224, 224)        # MobileNetV2 default input size

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Flip the frame horizontally
    frame = cv2.flip(frame, 1)

    # Define the Region of Interest (ROI)
    roi_x1, roi_y1 = 100, 100
    roi_x2, roi_y2 = 400, 400
    cv2.rectangle(frame, (roi_x1, roi_y1), (roi_x2, roi_y2), (0, 255, 0), 2)

    # Extract and preprocess the ROI
    roi = frame[roi_y1:roi_y2, roi_x1:roi_x2]
    roi_rgb = cv2.cvtColor(roi, cv2.COLOR_BGR2RGB)  # MobileNet expects RGB
    resized = cv2.resize(roi_rgb, IMG_SIZE)         # Resize to MobileNet input size
    img_reshaped = resized.reshape(1, IMG_SIZE[0], IMG_SIZE[1], 3) / 255.0  # Normalize

    # Predict
    prediction = model.predict(img_reshaped, verbose=0)
    predicted_index = np.argmax(prediction)
    confidence = prediction[0][predicted_index]

    predicted_letter = ""
    if confidence > confidence_threshold:
        predicted_letter = class_names[predicted_index]

        # Stability logic for forming words
        if predicted_letter == last_prediction:
            prediction_counter += 1
        else:
            last_prediction = predicted_letter
            prediction_counter = 0

        if prediction_counter >= stable_frames_req:
            if not word or (len(word) > 0 and word[-1] != predicted_letter):
                word += predicted_letter
            prediction_counter = 0  # Reset after adding letter

    # Display info on screen
    cv2.putText(frame, f"Prediction: {predicted_letter} ({confidence:.2f})",
                (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
    cv2.putText(frame, f"Word: {word}",
                (10, 70), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2)

    cv2.imshow('Sign Language Predictor - MobileNet', frame)

    key = cv2.waitKey(1) & 0xFF
    if key == ord('q'):
        break
    elif key == ord('r'):
        word = ""
        last_prediction = ""
        prediction_counter = 0
        print("Word reset successfully!")
# Release resources
cap.release()
cv2.destroyAllWindows()