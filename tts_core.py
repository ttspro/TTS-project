
from TTS.api import TTS

# Load the model once
tts = TTS(model_name="tts_models/en/ljspeech/glow-tts", progress_bar=False, gpu=False)

def _demo_tts_to_wav(text: str, wav_path: str):
    """
    Generate speech from text and save to a WAV file.
    """
    tts.tts_to_file(text=text, file_path=wav_path)
