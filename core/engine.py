import speech_recognition as sr
import pyttsx3


class VoiceEngine:

    def __init__(self, logger=None):
        self.recognizer = sr.Recognizer()

        self.engine = pyttsx3.init()

        self.engine.setProperty(
            "rate",
            170
        )

        self.engine.setProperty(
            "volume",
            1.0
        )

        self.logger = logger

    def speak(self, text):
        print(f"Assistant: {text}")

        if self.logger:
            self.logger.info(f"Assistant: {text}")

        self.engine.say(text)
        self.engine.runAndWait()

    def listen(self):
        with sr.Microphone() as source:

            print("\nListening...")

            self.recognizer.adjust_for_ambient_noise(
                source,
                duration=0.5
            )

            try:
                audio = self.recognizer.listen(
                    source,
                    timeout=5,
                    phrase_time_limit=10
                )

            except sr.WaitTimeoutError:
                self.speak("I did not hear anything. Please try again.")
                return None

        try:
            print("Recognizing...")

            text = self.recognizer.recognize_google(
                audio
            )

            print(f"You: {text}")

            if self.logger:
                self.logger.info(f"User: {text}")

            return text.lower()

        except sr.UnknownValueError:

            self.speak(
                "Sorry, I could not understand you. "
                "Please repeat."
            )

            return None

        except sr.RequestError:

            self.speak(
                "There is a problem with the speech recognition service."
            )

            return None