import os
import webbrowser
from datetime import datetime

from dotenv import load_dotenv

from core.engine import VoiceEngine
from core.intent_parser import parse_intent

from services.weather import get_weather
from services.email_service import send_email
from services.reminders import set_reminder, parse_duration
from services.knowledge_base import get_answer

from utils.logger import setup_logger
from utils.command_loader import load_commands


load_dotenv()


logger = setup_logger()

assistant_name = os.getenv(
    "ASSISTANT_NAME",
    "Nova"
)

voice = VoiceEngine(logger)

custom_commands = load_commands()


def reminder_callback(message):
    print("\n" + "=" * 50)

    voice.speak(message)

    print("=" * 50)


def handle_custom_command(text):
    for command, data in custom_commands.items():

        if text == command.lower():

            response = data.get(
                "response",
                "Executing your custom command."
            )

            action = data.get("action")

            voice.speak(response)

            if action:
                webbrowser.open(action)

            return True

    return False


def handle_intent(intent, data):

    # Greeting
    if intent == "greeting":

        hour = datetime.now().hour

        if hour < 12:
            greeting = "Good morning"

        elif hour < 18:
            greeting = "Good afternoon"

        else:
            greeting = "Good evening"

        voice.speak(
            f"{greeting}! I am {assistant_name}. "
            "How can I help you?"
        )

    # Time
    elif intent == "time":

        current_time = datetime.now().strftime(
            "%I:%M %p"
        )

        voice.speak(
            f"The current time is {current_time}."
        )

    # Date
    elif intent == "date":

        current_date = datetime.now().strftime(
            "%A, %d %B %Y"
        )

        voice.speak(
            f"Today is {current_date}."
        )

    # Web search
    elif intent == "search":

        query = data.get("query")

        if query:

            voice.speak(
                f"Searching the web for {query}."
            )

            url = (
                "https://www.google.com/search?q="
                + query.replace(" ", "+")
            )

            webbrowser.open(url)

    # Weather
    elif intent == "weather":

        city = data.get("city")

        voice.speak(
            "Getting the latest weather information."
        )

        result = get_weather(city)

        voice.speak(result)

    # Reminder
    elif intent == "reminder":

        duration_text = data.get(
            "duration",
            ""
        )

        message = data.get(
            "message",
            "your reminder"
        )

        seconds = parse_duration(
            duration_text
        )

        if seconds is None:

            voice.speak(
                "I could not understand the reminder duration. "
                "Please say something like "
                "remind me in 5 minutes to drink water."
            )

        else:

            set_reminder(
                seconds,
                message,
                reminder_callback
            )

            voice.speak(
                f"Okay. I will remind you in "
                f"{duration_text} to {message}."
            )

    # Email
    elif intent == "email":

        receiver = data.get("receiver")
        content = data.get("content")

        voice.speak(
            f"I am preparing an email for {receiver}."
        )

        subject = "Voice Assistant Message"

        result = send_email(
            receiver,
            subject,
            content
        )

        voice.speak(result)

    # Knowledge
    elif intent == "knowledge":

        question = data.get(
            "question",
            ""
        )

        answer = get_answer(question)

        voice.speak(answer)

    # Unknown
    elif intent == "unknown":

        voice.speak(
            "I did not understand that command. "
            "You can ask me to tell the time, "
            "search the web, check weather, "
            "set a reminder, send an email, "
            "or answer a knowledge question."
        )


def main():

    voice.speak(
        f"Hello! I am {assistant_name}, "
        "your voice assistant."
    )

    voice.speak(
        "Say hello, ask for the time, "
        "search the web, check the weather, "
        "set a reminder, or say goodbye to exit."
    )

    while True:

        text = voice.listen()

        if not text:
            continue

        # Check custom commands first
        if handle_custom_command(text):
            continue

        intent, data = parse_intent(text)

        if intent == "exit":

            voice.speak(
                "Goodbye! Have a great day."
            )

            break

        handle_intent(
            intent,
            data
        )


if __name__ == "__main__":
    main()