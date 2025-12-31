# from gtts import gTTS

# def speak_text(text):
#     if not text:
#         return
#     tts = gTTS(text=text, lang='en')
#     tts.save("spoken.mp3")  # No os.system call
#     print("[✅] Speech saved to 'spoken.mp3'")

from gtts import gTTS
import os
import platform
import tempfile

def speak_text(text):
    if not text:
        return

    tts = gTTS(text=text, lang='en')

    with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as fp:
        tts.save(fp.name)

        # Auto-play based on OS
        if platform.system() == "Windows":
            os.system(f'start {fp.name}')
        elif platform.system() == "Darwin":  # macOS
            os.system(f'afplay {fp.name}')
        else:  # Linux
            os.system(f'mpg123 {fp.name}')
    print(f"[✅] Speech saved to '{fp.name}' and played automatically")