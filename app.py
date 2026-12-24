import logging
import os

from slack_bolt import App
from slack_bolt.adapter.wsgi import SlackRequestHandler

from listeners import register_listeners

logging.basicConfig(level=logging.DEBUG)

# Initialization
app = App(token=os.environ.get("SLACK_BOT_TOKEN"))

# Register Listeners
register_listeners(app)

api = SlackRequestHandler(app)