from logging import Logger
import datetime
from slack_sdk import WebClient

def app_home_opened_callback(client: WebClient, event: dict, logger: Logger):
    # ignore the app_home_opened event for anything but the Home tab
    
    now = datetime.datetime.now()
    is_sleeping = now.hour > 22 or now.hour < 6
    view = {}
    
    if event["tab"] != "home":
        return
    try:
        if is_sleeping:
            view = {
                "type": "home",
                "blocks": [
                    {
                        "type": "section",
                        "text": {
                            "type": "mrkdwn",
                            "text": ":zzz: ugh... im tired. go to bed or smth :zzz:"
                        }
                    }
                ]
            }
        else:
            view = {
                "type": "home",
                "blocks": [
                    {
                        "type": "section",
                        "text": {
                            "type": "mrkdwn",
                            "text": "haii!! im Owlery, @<U0B9CNMH1JL>'s little helper! im kinda like cris' luna"
                        }
                    }
                ]
            }
            
        client.views_publish(
            user_id=event["user"],
            view={
                "type": "home",
                "blocks": [
                    {
                        "type": "section",
                        "text": {
                            "type": "mrkdwn",
                            "text": "lmao why are you here",
                        },
                    },
                    {
                        "type": "section",
                        "text": {
                            "type": "mrkdwn",
                            "text": "Learn how home tabs can be more useful and "
                            + "interactive <https://api.slack.com/surfaces/tabs/using|*in the documentation*>.",
                        },
                    },
                ],
            },
        )
    except Exception:
        logger.exception("Error publishing home tab")
