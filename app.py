import os
import datetime
import random
import re

import logging
from logging import Logger

from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler

from slack_sdk import WebClient, models
from slack_sdk.models import views, blocks
from slack_sdk.models.blocks import RichTextElementParts

logging.basicConfig(level=logging.DEBUG)

skavvy_channel = "C0CDW7Q3PHC"
skavvy_user = "U0B9CNMH1JL"
skavvy_usergroup = "S0CRBRKJ2B1"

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

app = App(logger=logging.getLogger("Owlery"),name="Owlery",token=os.environ.get("SLACK_BOT_TOKEN"))

@app.message(re.compile(r".*"))
def message_handler(say, context):
    sleeping: bool    = datetime.datetime.now().hour < 22 and datetime.datetime.now().hour > 6
    message: str      = '\n'.join(context["matches"])
    user_id: str      = context["user_id"]
    client: WebClient = context["client"]
    
    for try_message in reply_dict:
        responses = reply_dict[try_message]
        if try_message == message:
            if not sleeping:
                say(responses[0])
            else:
                say(responses[1])

SocketModeHandler(app).start()