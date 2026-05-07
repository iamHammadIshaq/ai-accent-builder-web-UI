import speech_recognition as sr
import time

def main():
    recognizer = sr.Recognizer()

    with sr.Microphone() as mic:
        print("Adjusting for ambient noise...")
        recognizer.adjust_for_ambient_noise(mic, duration=1)  # Reduce the effect of background noise

        print("Listening... (speak now)")
        try:
            audio = recognizer.listen(mic, timeout=5, phrase_time_limit=5)  # Set reasonable timeouts
            
            # Recognize the speech
            print("Processing speech...")
            text = recognizer.recognize_google(audio, language='en-US')
            print(f"Recognized text: {text}")
            
            print("\nTranslation feature would go here in a complete implementation.")
            print("Note: Original script had translation capability but used incompatible libraries.")

        except sr.WaitTimeoutError:
            print("No speech detected within the timeout period.")
        except sr.UnknownValueError:
            print("Sorry, I could not understand the audio.")
        except sr.RequestError as e:
            print(f"Could not request results from Google Speech Recognition service; {e}")
        except Exception as e:
            print(f"An error occurred: {e}")

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"Critical error: {e}")
        print("\nMake sure you have properly installed the required packages:")
        print("pip install SpeechRecognition PyAudio") 