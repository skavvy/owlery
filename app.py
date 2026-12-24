import os
import datetime
import random
import re

import logging
from logging import Logger

from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler
from slack_bolt.adapter.flask import SlackRequestHandler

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
        ["hoot! are you a canine of sorts?", "hoot! good boy!", "hoot! good boy!", "you're such a HOOT!"],
        ["mmmmm... your barking is too loud!", "quit doing that... :zzz:"]
    ),
    "meow": (
        ["ohohoho! a cat!", "hello kitten!", "how cute!", "hoot! are you some kind of feline?", "ohohohoho! Hello Kitty!"],
        ["aww, a cat... :zzz:", "a cat... how snuggly... :zzz:"]
    ),
    "mew": (
        ["ohohoho! a cat!", "hello kitten!", "how cute!", "hoot! are you some kind of feline?", "ohohohoho! Hello Kitty!"],
        ["aww, a cat... :zzz:", "a cat... how snuggly... :zzz:"]
    ),
    "mrauw": (
        ["ohohoho! a cat!", "hello kitten!", "how cute!", "hoot! are you some kind of feline?", "ohohohoho! Hello Kitty!"],
        ["aww, a cat... :zzz:", "a cat... how snuggly... :zzz:"]
    ),
    "purr": (
        ["ohohoho! a cat!", "hello kitten!", "how cute!", "hoot! are you some kind of feline?", "ohohohoho! Hello Kitty!"],
        ["aww, a cat... :zzz:", "a cat... how snuggly... :zzz:"]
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
    ),
    "owlrey": (
        ["owlrey isn't my name! were you looking for a different hooting bot?", "perhaps you're looking for my friend slackbot! i'm afraid nobody here is named owlrey."],
        ["wha? what's an owlrey..? :zzz:"]
    )
}

slackapp = App(logger=logging.getLogger("Owlery"),name="Owlery",token=os.environ.get("SLACK_BOT_TOKEN"))

@slackapp.message(re.compile(f"(<!channel>|<!subteam^{skavvy_usergroup}>)"))
def channel_ping_handler(say, context):
    say(":threadparrot:")

@slackapp.event({"type": "message", "subtype": "channel_join"})
def channel_join_handler(event, say):
    if event["channel"] == skavvy_channel:
        user_id = event["user"]
        print(event)
        say(text=f"hoot! <@{user_id}> just got here, everyone say hi!", channel=event["channel"])

@slackapp.message(re.compile(r".*", flags=re.M))
def message_handler(say, context):
    
    message = ''.join(context["matches"])
    sleeping = 5 < datetime.datetime.now().hour < 23
    
    for trigger in reply_dict:
        if trigger in message:
            possible_responses = None
            
            if not sleeping:
                possible_responses = reply_dict[trigger][1]
            else:
                possible_responses = reply_dict[trigger][0]
            
            say(random.choice(possible_responses))
            

import flask

app = flask.app.Flask("owlery")
handler = SlackRequestHandler(slackapp)

@app.route("/slack/events", methods=["POST"])
def slack_events():
    return handler.handle(flask.request)