import smtplib
import socket
import ssl
from email.message import EmailMessage

from components.logger import logger

hostname = socket.gethostname()


def send_email(file_path, diff, config):
    msg = EmailMessage()
    approve_url = f"https://{config['http_server']['ip_addr']}:{config['http_server']['port']}/approve?filepath={file_path}"
    rollback_url = f"https://{config['http_server']['ip_addr']}:{config['http_server']['port']}/rollback?filepath={file_path}"
    body = f"{diff}\n\nApprove: {approve_url}\nRollback: {rollback_url}"
    print(body)
    print(type(diff))
    msg.set_content(body)
    msg["Subject"] = f"!Achtung! On server {hostname} has changed config {file_path}."
    msg["From"] = config["email"]["from"]
    msg["To"] = config["email"]["to"]

    context = ssl.create_default_context()

    try:
        with smtplib.SMTP_SSL(
            config["email"]["server"], config["email"]["port"], context=context
        ) as server:
            server.login(config["email"]["from"], config["email"]["password"])
            server.sendmail(
                config["email"]["from"], config["email"]["to"], msg.as_string()
            )
        logger.info("Email sent successfully!")
    except Exception as e:
        logger.error(f"Failed to send email: {e}")
