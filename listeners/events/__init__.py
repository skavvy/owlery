from slack_bolt import App

from .app_home_opened import app_home_opened_callback
from .message_sent import message_sent_callback

def register(app: App):
    app.event("app_home_opened")(app_home_opened_callback)
    app.event("message")(message_sent_callback)