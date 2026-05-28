import whisper
import os

# SET FFMPEG PATH DIRECTLY

os.environ["PATH"] += os.pathsep + r"C:\Users\Lenovo\Downloads\ffmpeg-2026-05-21-git-0857141823-essentials_build\ffmpeg-2026-05-21-git-0857141823-essentials_build\bin"

# LOAD MODEL

model = whisper.load_model("base")

def transcribe_audio(audio_path):

    result = model.transcribe(audio_path)

    return result["text"]