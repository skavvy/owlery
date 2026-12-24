from logging import Logger

from slack_sdk import WebClient, models
from slack_sdk.models import views, blocks
from slack_sdk.models.blocks import RichTextElementParts

import datetime, random

from . import replies

def message_sent_callback(client: WebClient, event: dict, logger: Logger):
    if event["channel_type"] != "channel":
        return
    
    channel = event["channel"]
    
    now = datetime.datetime.now()
    awake = (now.hour < 22) and (now.hour > 6)
    
    if "<!channel>" in event["text"] or "<!subteam^S0CRBRKJ2B1>" in event["text"]:
        client.chat_postMessage(
            channel=channel,
            text=":threadparrot:"
        )
        return
    
    for message in replies.reply_dict:
        print(message)
        responses = replies.reply_dict[message]
        if message in event["text"]:
            if awake:
                client.chat_postMessage(
                    channel=channel,
                    text=random.choice(responses[0])
                )
            else:
                if responses[1] == [""]:
                    continue
                client.chat_postMessage(
                    channel=channel,
                    text=random.choice(responses[1])
                )
            break