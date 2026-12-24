from listeners import commands, events

def register_listeners(app):
    commands.register(app)
    events.register(app)
