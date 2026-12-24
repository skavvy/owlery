from logging import Logger
from slack_bolt import Ack, Respond

import datetime


def owlery_thread_callback(command, ack: Ack, respond: Respond, logger: Logger):
    try:
        ack()
        if command["user"] == "U0D03GP1UCC":
            now = datetime.datetime.now()
            awake = (now.hour < 22) and (now.hour > 6)
            if awake:
                respond(f"alright guys get in the thread :threadparrot:")
            else:
                respond(f"no. go to sleep you NERD. im TIRED. :anga:")
        respond(f"heyyyyyy you arent skavvy! :anga:")
    except Exception:
        logger.exception("Error responding to sample command")
