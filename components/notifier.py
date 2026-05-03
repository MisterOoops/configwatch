import smtplib
from email.message import EmailMessage
import socket
import ssl
from components.logger import logger

hostname = socket.gethostname()

def send_email(file_path, diff, config):
    msg = EmailMessage()
    msg.set_content(diff)
    msg['Subject'] = f"!Achtung! On server {hostname} has chenged config {file_path}."
    msg['From'] = config["email"]["from"]
    msg['To'] = config["email"]["to"]

    context = ssl.create_default_context()

    try:
        with smtplib.SMTP_SSL(config["email"]["server"], config["email"]["port"], context=context) as server:
            server.login(config["email"]["from"], config["email"]["password"])
            server.sendmail(config["email"]["from"], config["email"]["to"], msg.as_string())
        logger.info("Email sent successfully!")
    except Exception as e:
        logger.error(f"Failed to send email: {e}")