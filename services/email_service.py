import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from dotenv import load_dotenv

load_dotenv()


def send_email(receiver, subject, message):
    sender = os.getenv("EMAIL_ADDRESS")
    password = os.getenv("EMAIL_PASSWORD")
    smtp_server = os.getenv("EMAIL_SMTP_SERVER", "smtp.gmail.com")
    smtp_port = int(os.getenv("EMAIL_SMTP_PORT", "587"))

    if not sender or not password:
        return "Email configuration is not complete."

    try:
        email = MIMEMultipart()

        email["From"] = sender
        email["To"] = receiver
        email["Subject"] = subject

        email.attach(MIMEText(message, "plain"))

        server = smtplib.SMTP(smtp_server, smtp_port)

        server.starttls()

        server.login(sender, password)

        server.sendmail(
            sender,
            receiver,
            email.as_string()
        )

        server.quit()

        return "Email sent successfully."

    except Exception as error:
        return f"I could not send the email. Error: {error}"