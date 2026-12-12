import os
import smtplib
import ssl
from email.message import EmailMessage

message = EmailMessage()
message["From"] = "Orbit <team@example.com>"
message["To"] = "ada@example.com"
message["Subject"] = "Welcome to Orbit"
message.set_content("Your workspace is ready.")

host = os.environ["SENVOR_SMTP_HOST"]
port = int(os.environ["SENVOR_SMTP_PORT"])
with smtplib.SMTP(host, port, timeout=15) as smtp:
    smtp.starttls(context=ssl.create_default_context())
    smtp.login("senvor", os.environ["SENVOR_API_KEY"])
    smtp.send_message(message)
    print("Accepted by SMTP")
