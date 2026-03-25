# Speech recognition
import speech_recognition as sr
# Audio recording
import sounddevice as sd
# Audio processing
import numpy as np

def record_audio(duration=5, samplerate=16000):
    """Record audio for a specific duration"""
    print("start recording...")
    recording = sd.rec(int(duration * samplerate),
                       samplerate=samplerate,
                       channels=1, # mono audio
                       dtype='int16')
    sd.wait()
    return recording.tobytes() # convert array to bytes

r = sr.Recognizer()

def transcribe(audio_bytes, samplerate=16000):
    """Convert audio to text (auto-detect: English + Arabic)"""
    if audio_bytes is None:
        print("there is no audio ")
        return None

    audio_data = sr.AudioData(audio_bytes, samplerate, sample_width=2)

    try:
        # try English first
        text = r.recognize_google(audio_data, language="en-US") # type: ignore
        print("Detected Language: English")
        return text

    except sr.UnknownValueError:
        try:
            # if failed, try Arabic
            text = r.recognize_google(audio_data, language="ar-EG") # type: ignore
            print("Detected Language: Arabic")
            return text

        except sr.UnknownValueError:
            print("no speech detected or could not understand the audio.")

    except sr.RequestError as e:
        print(f"wrong api call {e}")
    except Exception as e:
        print(f"unexpected error occurred: {e}")

    return None


if __name__ == "__main__":
    audio_bytes = record_audio()
    text = transcribe(audio_bytes)
    if text:
        print(f"text: {text}")
    else:
        print("could not transcribe the audio.")