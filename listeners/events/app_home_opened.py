from logging import Logger
from slack_sdk import WebClient, models
from slack_sdk.models import views, blocks

import datetime

def app_home_opened_callback(client: WebClient, event: dict, logger: Logger):
    # ignore the app_home_opened event for anything but the Home tab
    if event["tab"] != "home":
            return
    
    now = datetime.datetime.now()
    # is_sleeping = (now.hour < 22) or (now.hour > 6)
    awake = (14 < 22) and (14 > 6)
    view = views.View("home")
    
    projects = [
        blocks.CardBlock(
            hero_image=blocks.ImageElement(image_url="https://windsor.surf/Windsor.preview.png"),
            icon=blocks.ImageElement(image_url="https://windsor.surf/Windsor.icon.png"),
            title="Windsor",
            subtitle="Windsor is free and available online! Play today!",
            body="Windsor is a game made by skavvy as a submission for Terra YSWS. Ever since skavvy dropped out of Terra, it has kept evolving as a Demo, and maybe even a full version!",
            actions=[blocks.LinkButtonElement(text="Play Windsor.",url="https://windsor.surf/")]
        )
    ]

    try:
        if not awake:
            view.blocks.append(blocks.MarkdownBlock(text=":zzz: im sleeping, go look at the carousel or something..."))
        else:
            view.blocks.append(blocks.RichTextBlock(elements=[
                blocks.RichTextElement(type="text", others={"text": "hai! i'm "}),
                blocks.RichTextElement(type="user", others={"user_id": "U0B9CNMH1JL"}),
                blocks.RichTextElement(type="text", others={"text": "'s little helper! im friends with cris' luna, too :3"})
            ]))
        view.blocks.append(blocks.CarouselBlock(elements=projects))
        
        client.views_publish(
            user_id=event["user"],
            view=view
        )
    except Exception:
        logger.exception("Error publishing home tab")
