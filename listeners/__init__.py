from listeners import actions, commands, events, messages, shortcuts

def register_listeners(app):
    actions.register(app)
    commands.register(app)
    events.register(app)
    messages.register(app)
    shortcuts.register(app)
