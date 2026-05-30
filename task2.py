def transcribe_audio(file_path):
    recognizer = sr.Recognizer()
    
    with sr.AudioFile(file_path) as source:
        # Load audio file
        audio_data = recognizer.record(source)
        try:
            # Transcribe using Google Web Speech API
            text = recognizer.recognize_google(audio_data)
            return text
        except sr.UnknownValueError:
            return "Speech could not be understood."
        except sr.RequestError as e:
            return f"Could not request results; {e}"

# Usage: Provide the path to a short .wav audio clip
# print(transcribe_audio("path_to_your_audio.wav"))