from logging import Logger

from slack_sdk import WebClient, models
from slack_sdk.models import views, blocks
from slack_sdk.models.blocks import RichTextElementParts

import datetime

def message_sent_callback(client: WebClient, event: dict, logger: Logger):
    if event["channel_type"] != "channel":
        return
    
    if "<!channel>" in event["text"] or "<!subteam^S0CRBRKJ2B1>" in event["text"]:
        channel = event["channel"]
        client.chat_postMessage(
            channel=channel,
            text=":threadparrot:"
        )