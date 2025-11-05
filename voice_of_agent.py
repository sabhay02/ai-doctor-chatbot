# if you dont use pipenv uncomment the following:
# from dotenv import load_dotenv
# load_dotenv()

#Step1: Setup Audio recorder (ffmpeg & portaudio)
# ffmpeg, portaudio, pyaudio
import logging
import speech_recognition as sr
from pydub import AudioSegment
from io import BytesIO
import sys

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def check_audio_devices():
    try:
        sr.Microphone.list_microphone_names()
        return True
    except Exception as e:
        logging.error(f"No microphone found: {e}")
        return False

def record_audio(file_path, timeout=20, phrase_time_limit=None):
    """
    Record audio with improved error handling and device checks
    """
    if not check_audio_devices():
        raise Exception("No microphone detected")

    recognizer = sr.Recognizer()
    
    try:
        with sr.Microphone() as source:
            # Set appropriate energy threshold
            recognizer.energy_threshold = 4000
            recognizer.dynamic_energy_threshold = True
            
            logging.info("Adjusting for ambient noise...")
            recognizer.adjust_for_ambient_noise(source, duration=2)
            logging.info("Start speaking now...")
            
            try:
                # Record the audio with timeout
                audio_data = recognizer.listen(source, timeout=timeout, phrase_time_limit=phrase_time_limit)
                logging.info("Recording complete.")
                
                # Save audio with error handling
                wav_data = audio_data.get_wav_data()
                audio_segment = AudioSegment.from_wav(BytesIO(wav_data))
                audio_segment.export(file_path, format="mp3", bitrate="128k")
                
                logging.info(f"Audio saved to {file_path}")
                return True

            except sr.WaitTimeoutError:
                logging.error("No speech detected within timeout period")
                return False
                
    except Exception as e:
        logging.error(f"Recording error: {e}")
        return False

audio_filepath="patient_voice_test_for_patient.mp3"
#record_audio(file_path=audio_filepath)

#Step2: Setup Speech to text–STT–model for transcription
import os
from groq import Groq

GROQ_API_KEY=os.environ.get("GROQ_API_KEY")
stt_model="whisper-large-v3"

def transcribe_with_groq(stt_model, audio_filepath, GROQ_API_KEY):
    client=Groq(api_key=GROQ_API_KEY)
    
    with open(audio_filepath, "rb") as audio_file:
        transcription=client.audio.transcriptions.create(
            model=stt_model,
            file=audio_file,
            language="en"
        )

    return transcription.text