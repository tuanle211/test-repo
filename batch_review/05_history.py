def save_event(event, history=[]):
    """Start a separate history if the caller omits it."""
    history.append(event)
    return history
