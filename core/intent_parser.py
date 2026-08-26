import re


def parse_intent(text):
    text = text.lower().strip()

    if not text:
        return "unknown", {}

    # Greeting
    if any(word in text for word in [
        "hello",
        "hi",
        "hey",
        "good morning",
        "good afternoon",
        "good evening"
    ]):
        return "greeting", {}

    # Exit
    if any(phrase in text for phrase in [
        "exit",
        "quit",
        "stop",
        "goodbye",
        "close assistant"
    ]):
        return "exit", {}

    # Time
    if "time" in text:
        return "time", {}

    # Date
    if "date" in text or "today" in text:
        return "date", {}

    # Weather
    if "weather" in text or "temperature" in text:
        city_match = re.search(
            r"(?:weather|temperature)\s+(?:in|at|for)\s+(.+)",
            text
        )

        if city_match:
            return "weather", {
                "city": city_match.group(1).strip()
            }

        return "weather", {}

    # Web search
    search_match = re.search(
        r"(?:search|google|look up)\s+(?:for\s+)?(.+)",
        text
    )

    if search_match:
        return "search", {
            "query": search_match.group(1).strip()
        }

    # Reminder
    reminder_match = re.search(
        r"(?:remind me|set a reminder)\s+(?:in\s+)?(.+?)\s+to\s+(.+)",
        text
    )

    if reminder_match:
        return "reminder", {
            "duration": reminder_match.group(1).strip(),
            "message": reminder_match.group(2).strip()
        }

    # Email
    email_match = re.search(
        r"send email to ([^\s]+@[^\s]+)\s+(.+)",
        text
    )

    if email_match:
        receiver = email_match.group(1)
        remaining = email_match.group(2)

        return "email", {
            "receiver": receiver,
            "content": remaining
        }

    # Knowledge
    if any(phrase in text for phrase in [
        "what is",
        "who is",
        "explain",
        "tell me about",
        "define"
    ]):
        return "knowledge", {
            "question": text
        }

    return "unknown", {
        "text": text
    }