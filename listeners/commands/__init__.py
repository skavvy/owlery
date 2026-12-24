from slack_bolt import App

from .thread import owlery_thread_callback

def register(app: App):
    app.command("/owlery-thread")(owlery_thread_callback)
