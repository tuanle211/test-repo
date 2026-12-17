def save_event(event, history=None):
    if history is None:
        history = []
    history.append(event)
    return history
