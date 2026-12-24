from logging import Logger

from slack_sdk import WebClient, models
from slack_sdk.models import views, blocks
from slack_sdk.models.blocks import RichTextElementParts

import datetime

from listeners.events.blocks import home_block

def app_home_opened_callback(client: WebClient, event: dict, logger: Logger):
    # ignore the app_home_opened event for anything but the Home tab
    if event["tab"] != "home":
            return
    
    now = datetime.datetime.now()
    # is_sleeping = (now.hour < 22) or (now.hour > 6)
    awake = (now.hour < 22) and (now.hour > 6)

    try:
        view = None
        
        if not awake:
            view = home_block.sleeping()
        else:
            view = home_block.awake()
        
        client.views_publish(
            user_id=event["user"],
            view=view
        )
    except Exception:
        logger.exception("Error publishing home tab")
