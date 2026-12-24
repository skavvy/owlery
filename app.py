import os
import datetime
import random

import logging
from logging import Logger

from slack_bolt import App
from slack_bolt.adapter.flask import SlackRequestHandler

from slack_sdk import WebClient, models
from slack_sdk.models import views, blocks
from slack_sdk.models.blocks import RichTextElementParts

from listeners import register_listeners

logging.basicConfig(level=logging.DEBUG)

# Like Slackbot Pingwords! Except, not really.
reply_dict: dict[str, tuple[list[str],list[str]]] = {
    "clicker train": (
        ["hoot! you aren't a dog!", "*click* ohohohoho! sorry, i couldn't help myself!"],
        [":zzz: don't be too loud with that clicker... im sleeping...", ":zzz: you woke me up with that clicker... :zzz:"]
    ),
    "bark": (
        ["hoot! are you a canine of sorts?", "hoot! good boy!", "you're such a HOOT!", "oohohoho! quit LARPING, SONION!\n...am i still relevant?"],
        ["mmmmm... your barking is too loud!", "quit doing that... :zzz:"]
    ),
    "woof": (
        ["hoot! are you a canine of sorts?", "hoot! good boy!", "you're such a HOOT!"],
        ["mmmmm... your barking is too loud!", "quit doing that... :zzz:"]
    ),
    "tail": (
        ["TAIL??? as in... TAILON?? join #tailon today, i don't even CARE if it's archived by now."],
        [""]
    ),
    "tailon": (
        ["ohohoho! did you know that I come from tailon? it's tr-hoo-e!"],
        [""]
    ),
    "owlery": (
        ["owlery hoo?", "thats my name! don't wear it out!", "hoot!", "hello!", "statically typed in python, i am."],
        ["hmm..? oh... im going back to sleep... :zzz:", "don't bother me... :zzz:"]
    )
}

# Initialization
app = App(token=os.environ.get("SLACK_BOT_TOKEN"))

# Register Listeners
register_listeners(app)

from flask import Flask, request
api = Flask(__name__)
handler = SlackRequestHandler(app)

@api.route("/slack/events", methods=["POST"])
def slack_events():
    return handler.handle(request)

@app.event("message")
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