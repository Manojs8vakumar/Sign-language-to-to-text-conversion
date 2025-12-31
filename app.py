# from flask import Flask, request, jsonify
# from flask_cors import CORS
# from tensorflow.keras.models import load_model
# import numpy as np
# import cv2
# import base64
# import os
# import time
# os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'  # 0 = all, 1 = filter INFO, 2 = filter WARNING
# last_letter = ""
# repeat_count = 0
# REPEAT_THRESHOLD = 3  # Must match 3 times in a row to accept
# last_accepted_time = 0
# ACCEPT_COOLDOWN = 2  # seconds to wait before accepting new input


# from utils.mediapipe_hand import extract_hand
# from utils.preprocess import preprocess_image
# from utils.prediction import predict_letter
# from utils.buffer_to_word import update_buffer, get_word_from_buffer, reset_buffer
# from utils.text_to_speech import speak_text

# model = load_model("model/mobilenet_model.h5")

# app = Flask(__name__)
# CORS(app)

# # @app.route("/predict", methods=["POST"])
# # def predict():
# #     data = request.get_json()
# #     if "image" not in data:
# #         return jsonify({"error": "No image provided"}), 400

# #     img_data = data["image"].split(",")[1]
# #     nparr = np.frombuffer(base64.b64decode(img_data), np.uint8)
# #     frame = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

# #     hand_roi = extract_hand(frame)
# #     if hand_roi is None:
# #         return jsonify({"letter": ""})

# #     processed = preprocess_image(hand_roi)
# #     predicted_letter = predict_letter(model, processed)

# #     update_buffer(predicted_letter)

# #     return jsonify({"letter": predicted_letter})

# @app.route("/predict", methods=["POST"])
# def predict(): 
#     try:
#         data = request.get_json()
#         print("[📨] Incoming /predict data:", data)

#         if "image" not in data:
#             return jsonify({"error": "No image provided"}), 400

#         img_data = data["image"].split(",")[1]
#         nparr = np.frombuffer(base64.b64decode(img_data), np.uint8)
#         frame = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

#         hand_roi = extract_hand(frame)
#         if hand_roi is None:
#             return jsonify({"letter": ""})

#         processed = preprocess_image(hand_roi)
#         predicted_letter = predict_letter(model, processed)

#         update_buffer(predicted_letter)

#         return jsonify({"letter": predicted_letter})
#     except Exception as e:
#         print("[❌] /predict error:", e)
#         return jsonify({"error": str(e)}), 500



# @app.route("/word", methods=["GET"])
# def get_word():
#     word = get_word_from_buffer()
#     return jsonify({"word": word})


# # @app.route("/speak", methods=["POST"])
# # def speak():
# #     data = request.get_json()
# #     word = data.get("word", "")
# #     speak_text(word)
# #     reset_buffer()
# #     return jsonify({"status": "spoken"})

# @app.route("/speak", methods=["POST"])
# def speak():
#     try:
#         data = request.get_json()
#         print("[📨] Incoming /speak data:", data)

#         if not data or "word" not in data:
#             return jsonify({"error": "Missing 'word'"}), 400

#         word = data["word"].strip()
#         if not word:
#             return jsonify({"error": "Empty word received"}), 400

#         print(f"[🔊] Attempting to speak: {word}")
#         speak_text(word)  # may fail inside here
#         reset_buffer()
#         return jsonify({"status": "spoken"})
#     except Exception as e:
#         print("[❌] /speak error:", e)
#         return jsonify({"error": str(e)}), 500


# if __name__ == "__main__":
#     app.run(debug=True)

# from flask import Flask, request, jsonify
# from flask_cors import CORS
# from tensorflow.keras.models import load_model
# import numpy as np
# import cv2
# import base64
# import os
# import time

# # Silence TensorFlow warnings
# os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'

# # Debounce and timing logic
# last_letter = ""
# repeat_count = 0
# REPEAT_THRESHOLD = 2
# last_accepted_time = 0
# ACCEPT_COOLDOWN = 1.5  # seconds

# # === Import from your utils folder ===
# from utils.mediapipe_hand import extract_hand
# from utils.preprocess import preprocess_image
# from utils.prediction import predict_letter
# from utils.buffer_to_word import update_buffer, get_word_from_buffer, reset_buffer
# from utils.text_to_speech import speak_text

# # Load your trained MobileNetV2 model
# model = load_model("model/mobilenet_model.h5")

# # Flask app
# app = Flask(__name__)
# CORS(app)

# @app.route("/predict", methods=["POST"])
# def predict():
#     global last_letter, repeat_count, last_accepted_time

#     try:
#         data = request.get_json()
#         if "image" not in data:
#             return jsonify({"error": "No image provided"}), 400

#         img_data = data["image"].split(",")[1]
#         nparr = np.frombuffer(base64.b64decode(img_data), np.uint8)
#         frame = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

#         hand_roi = extract_hand(frame)
#         if hand_roi is None:
#             print("[🚫] No hand detected.")
#             return jsonify({"letter": ""})

#         processed = preprocess_image(hand_roi)
#         predicted_letter = predict_letter(model, processed, threshold=0.85)

#         if predicted_letter == "":
#             print("[⚠️] Low confidence / unknown gesture.")
#             return jsonify({"letter": ""})

#         print(f"[🔤] Predicted: {predicted_letter}")

#         if predicted_letter == last_letter:
#             repeat_count += 1
#         else:
#             repeat_count = 1
#             last_letter = predicted_letter

#         if repeat_count >= REPEAT_THRESHOLD and (time.time() - last_accepted_time) > ACCEPT_COOLDOWN:
#             update_buffer(predicted_letter)
#             last_accepted_time = time.time()
#             print(f"[✅] Accepted letter: {predicted_letter}")
#             return jsonify({"letter": predicted_letter})

#         return jsonify({"letter": ""})

#     except Exception as e:
#         print("[❌] /predict error:", e)
#         return jsonify({"error": str(e)}), 500

# @app.route("/word", methods=["GET"])
# def get_word():
#     word = get_word_from_buffer()
#     print(f"[📘] Word sent: {word}")
#     return jsonify({"word": word})

# @app.route("/speak", methods=["POST"])
# def speak():
#     try:
#         data = request.get_json()
#         word = data.get("word", "").strip()
#         if not word:
#             return jsonify({"error": "Empty word"}), 400

#         print(f"[🔊] Speaking: {word}")
#         speak_text(word)
#         reset_buffer()
#         return jsonify({"status": "spoken"})
#     except Exception as e:
#         print("[❌] /speak error:", e)
#         return jsonify({"error": str(e)}), 500

# if __name__ == "__main__":
#     app.run(debug=True)

from flask import Flask, request, jsonify
from flask_cors import CORS
from tensorflow.keras.models import load_model
import numpy as np
import cv2
import base64
import os
import time

# Silence TensorFlow warnings
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'

# Debounce and timing logic
last_letter = ""
repeat_count = 0
REPEAT_THRESHOLD = 2
last_accepted_time = 0
ACCEPT_COOLDOWN = 1.5  # seconds

# === Import from your utils folder ===
from utils.mediapipe_hand import extract_hand
from utils.preprocess import preprocess_image
from utils.prediction import predict_letter
from utils.buffer_to_word import (
    update_buffer,
    get_word_from_buffer,
    reset_buffer,
    hand_detected,              # ✅ ADDED
)
from utils.text_to_speech import speak_text

# Load your trained MobileNetV2 model
# model = load_model("model/mobilenet_model.h5") // trained with freezing layers 
# model = load_model("model/mobilenet_model_fulltrain.h5") //full training
model = load_model("model/mobilenet_model.h5")  
# Flask app
app = Flask(__name__)
CORS(app)

@app.route("/predict", methods=["POST"])
def predict():
    global last_letter, repeat_count, last_accepted_time

    try:
        data = request.get_json()
        if "image" not in data:
            return jsonify({"error": "No image provided"}), 400

        img_data = data["image"].split(",")[1]
        nparr = np.frombuffer(base64.b64decode(img_data), np.uint8)
        frame = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

        hand_roi = extract_hand(frame)
        if hand_roi is None:
            print("[🚫] No hand detected.")
            return jsonify({"letter": ""})

        hand_detected()  # ✅ CRUCIAL: Update last_hand_seen

        processed = preprocess_image(hand_roi)
        predicted_letter = predict_letter(model, processed, threshold=0.85)

        if predicted_letter == "":
            print("[⚠️] Low confidence / unknown gesture.")
            return jsonify({"letter": ""})

        print(f"[🔤] Predicted: {predicted_letter}")

        if predicted_letter == last_letter:
            repeat_count += 1
        else:
            repeat_count = 1
            last_letter = predicted_letter

        if repeat_count >= REPEAT_THRESHOLD and (time.time() - last_accepted_time) > ACCEPT_COOLDOWN:
            update_buffer(predicted_letter)
            last_accepted_time = time.time()
            print(f"[✅] Accepted letter: {predicted_letter}")
            return jsonify({"letter": predicted_letter})

        return jsonify({"letter": ""})

    except Exception as e:
        print("[❌] /predict error:", e)
        return jsonify({"error": str(e)}), 500

@app.route("/word", methods=["GET"])
def get_word():
    word = get_word_from_buffer()
    print(f"[📘] Word sent: {word}")
    return jsonify({"word": word})

@app.route("/speak", methods=["POST"])
def speak():
    try:
        data = request.get_json()
        word = data.get("word", "").strip()
        if not word:
            return jsonify({"error": "Empty word"}), 400

        print(f"[🔊] Speaking: {word}")
        speak_text(word)
        reset_buffer()
        return jsonify({"status": "spoken"})
    except Exception as e:
        print("[❌] /speak error:", e)
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)
