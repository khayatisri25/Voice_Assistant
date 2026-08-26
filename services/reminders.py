import threading
import time


def set_reminder(seconds, message, callback):
    def reminder_task():
        time.sleep(seconds)

        callback(
            f"Reminder: {message}"
        )

    thread = threading.Thread(
        target=reminder_task,
        daemon=True
    )

    thread.start()


def parse_duration(text):
    text = text.lower().strip()

    number = None
    unit = None

    words = text.split()

    for i, word in enumerate(words):
        try:
            number = float(word)

            if i + 1 < len(words):
                unit = words[i + 1]

            break

        except ValueError:
            continue

    if number is None or unit is None:
        return None

    if "second" in unit:
        return int(number)

    if "minute" in unit:
        return int(number * 60)

    if "hour" in unit:
        return int(number * 3600)

    return None