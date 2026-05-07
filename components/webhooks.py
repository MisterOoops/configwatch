import requests
from components.logger import logger

def send_webhook(diff, config):
    webhook_url = config["webhooks"]["urls"]
    headers = config["webhooks"]["headers"]
    payload = config["webhooks"]["payload"]
    data = "".join(diff)
    payload["text"] = data

    for url in webhook_url:
        response = requests.post(url, headers=headers, json=payload)

        if response.status_code == 200:
            logger.info("Webhook sent successfully!")
        else:
            logger.error(f"Failed to send webhook. Status code: {response.status_code}")