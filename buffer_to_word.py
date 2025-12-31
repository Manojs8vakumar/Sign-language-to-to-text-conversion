# # import time

# # buffer = []
# # last_letter_time = 0
# # last_letter = ""
# # INACTIVITY_TIMEOUT = 5

# # def update_buffer(letter):
# #     global buffer, last_letter_time, last_letter

# #     current_time = time.time()
# #     if letter != last_letter:
# #         buffer.append(letter)
# #         last_letter_time = current_time
# #         last_letter = letter
# #     else:
# #         last_letter_time = current_time

# # def get_word_from_buffer():
# #     if time.time() - last_letter_time > INACTIVITY_TIMEOUT:
# #         return "".join(buffer)
# #     return ""

# # def reset_buffer():
# #     global buffer, last_letter
# #     buffer = []
# #     last_letter = ""

# import time
# from collections import deque, Counter

# buffer = []
# last_letter_time = 0
# last_letter = ""
# last_finalized_word = ""
# letter_window = deque(maxlen=15)  # Store recent letters
# INACTIVITY_TIMEOUT = 5  # seconds

# def update_buffer(letter):
#     global buffer, last_letter_time, last_letter, letter_window

#     current_time = time.time()
#     letter_window.append(letter)

#     # Majority voting for letter
#     most_common = Counter(letter_window).most_common(1)
#     if most_common[0][1] >= 10 and most_common[0][0] != last_letter:
#         buffer.append(most_common[0][0])
#         last_letter = most_common[0][0]
#         last_letter_time = current_time

# def get_word_from_buffer():
#     global buffer, last_letter_time, last_finalized_word

#     if time.time() - last_letter_time > INACTIVITY_TIMEOUT:
#         word = "".join(buffer)
#         if word != last_finalized_word:
#             last_finalized_word = word
#             return word
#     return ""

# def reset_buffer():
#     global buffer, last_letter, last_finalized_word, letter_window
#     buffer = []
#     last_letter = ""
#     last_finalized_word = ""
#     letter_window.clear()


# import time
# from collections import deque, Counter

# buffer = []
# last_letter_time = 0
# last_letter = ""
# last_finalized_word = ""
# letter_window = deque(maxlen=15)  # for smoothing
# INACTIVITY_TIMEOUT = 5

# def update_buffer(letter):
#     global buffer, last_letter_time, last_letter, letter_window
#     now = time.time()

#     letter_window.append(letter)
#     most_common = Counter(letter_window).most_common(1)
#     if most_common[0][1] >= 10 and most_common[0][0] != last_letter:
#         buffer.append(most_common[0][0])
#         last_letter = most_common[0][0]
#         last_letter_time = now
#     elif most_common[0][0] == last_letter:
#         last_letter_time = now

# def get_word_from_buffer():
#     global buffer, last_letter_time, last_finalized_word
#     now = time.time()
#     if now - last_letter_time > INACTIVITY_TIMEOUT:
#         word = "".join(buffer)
#         if word != last_finalized_word:
#             last_finalized_word = word
#             return word
#     return ""

# def reset_buffer():
#     global buffer, last_letter, last_finalized_word, letter_window
#     buffer = []
#     last_letter = ""
#     last_finalized_word = ""
#     letter_window.clear()

import time
from collections import deque, Counter

buffer = []
last_letter_time = 0
last_letter = ""
last_finalized_word = ""
letter_window = deque(maxlen=15)
last_hand_seen = time.time()

INACTIVITY_APPEND = 5      # After 5 seconds of no hand → finalize letter
INACTIVITY_FINALIZE = 10   # After 10 seconds of no hand → finalize word

def hand_detected():
    """Update time when a hand is detected (called from app.py)."""
    global last_hand_seen
    last_hand_seen = time.time()

def update_buffer(letter):
    global last_letter, last_letter_time

    now = time.time()
    letter_window.append(letter)
    most_common = Counter(letter_window).most_common(1)
    if most_common and most_common[0][1] >= 5:
        candidate = most_common[0][0]
        if candidate != last_letter:
            last_letter = candidate
            last_letter_time = now
            print(f"[🔤] New stable letter: {last_letter}")

def get_word_from_buffer():
    global buffer, last_letter, last_letter_time, last_finalized_word, last_hand_seen

    now = time.time()

    # Step 1: Append stable letter after 5s of no hand
    if last_letter and (now - last_hand_seen > INACTIVITY_APPEND):
        if not buffer or buffer[-1] != last_letter:
            buffer.append(last_letter)
            print(f"[📝] Appended letter: {last_letter}")
        last_letter = ""

    # Step 2: Finalize word after 10s of no hand
    if now - last_hand_seen > INACTIVITY_FINALIZE:
        word = "".join(buffer)
        if word and word != last_finalized_word:
            last_finalized_word = word
            print(f"[✅] Final word: {word}")
            return word

    return ""

def get_current_buffer():
    return buffer

def reset_buffer():
    global buffer, last_letter, last_finalized_word, letter_window
    buffer = []
    last_letter = ""
    last_finalized_word = ""
    letter_window.clear()
    print("[🔄] Buffer reset.")
