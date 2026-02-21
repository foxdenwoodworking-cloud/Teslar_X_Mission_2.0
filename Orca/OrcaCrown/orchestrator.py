from webhook_dispatcher import WebhookDispatcher

class Orchestrator:
    def __init__(self, ...):
        # your existing init
        self.webhook_dispatcher = WebhookDispatcher()

    def handle_event(self, event_type: str, payload: dict):
        """Called by EventEmitter. Sends event into webhook system."""
        self.webhook_dispatcher.dispatch(event_type, payload)

