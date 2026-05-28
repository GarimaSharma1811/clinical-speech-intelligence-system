from pyannote.audio import Pipeline

pipeline = Pipeline.from_pretrained(
    "pyannote/speaker-diarization"
)

def diarize_audio(audio_path):

    diarization = pipeline(audio_path)

    results = []

    for turn, _, speaker in diarization.itertracks(yield_label=True):

        results.append({

            "start": round(turn.start, 2),
            "end": round(turn.end, 2),
            "speaker": speaker

        })

    return results