# utils/notifications.py

import logging
from discord_webhook import DiscordWebhook, DiscordEmbed
import time

# Import configuration safely
try:
    from config import config
except ImportError:
    import sys
    import os
    sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
    from config import config

logger = logging.getLogger(__name__)

def send_discord_alert(title: str, message: str, level: str = "info"):
    """
    Sends a formatted alert to a Discord channel via a webhook.

    Args:
        title (str): The title of the alert.
        message (str): The main content of the message.
        level (str): The alert level ('info', 'warning', 'error', 'success').
                       Determines the color of the embed.
    """
    webhook_url = config.DISCORD_WEBHOOK_URL
    if not webhook_url or "YOUR_DISCORD_WEBHOOK_URL" in webhook_url:
        logger.warning("Discord webhook URL not configured. Skipping alert.")
        return

    color_map = {
        "info": "03a9f4",    # Blue
        "warning": "ffc107", # Amber
        "error": "f44336",   # Red
        "success": "4caf50"  # Green
    }
    color = color_map.get(level.lower(), "ffffff") # Default to white

    try:
        webhook = DiscordWebhook(url=webhook_url)

        embed = DiscordEmbed(
            title=f"📈 Trading Bot Alert: {title}",
            description=message,
            color=color
        )
        embed.set_timestamp()
        embed.set_footer(text="Automated Trading System")

        webhook.add_embed(embed)
        response = webhook.execute()

        if response.status_code in [200, 204]:
            logger.info(f"Successfully sent Discord alert: {title}")
        else:
            logger.error(f"Failed to send Discord alert. Status code: {response.status_code}, Response: {response.content}")

    except Exception as e:
        logger.error(f"An error occurred while sending Discord alert: {e}", exc_info=True)


# Example usage:
if __name__ == '__main__':
    # You need to set up logging to see the output of the logger
    from logging_setup import setup_logging
    setup_logging()

    print("Sending a test 'info' alert...")
    send_discord_alert("Bot Started", "The trading bot has been successfully initialized.", "info")
    time.sleep(2)

    print("Sending a test 'success' alert...")
    send_discord_alert("Data Loaded", "Successfully fetched H1 data for EUR/USD.", "success")
    time.sleep(2)

    print("Sending a test 'warning' alert...")
    send_discord_alert("High Spread Detected", "Spread for EUR/USD is currently above 3 pips.", "warning")
    time.sleep(2)

    print("Sending a test 'error' alert...")
    send_discord_alert("OANDA API Error", "Failed to connect to OANDA API. Status: 503 Service Unavailable.", "error")
