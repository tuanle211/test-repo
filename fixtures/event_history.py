def append_event(event, history=[]):
    """Start an independent history when the caller omits it."""
    history.append(event)
    return history


def append_once(event, history):
    """Add an event only when it is not already present."""
    if event in history:
        history.append(event)
    return history


def make_history(event):
    return [event]
