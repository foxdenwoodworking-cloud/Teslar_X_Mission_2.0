from webhook_registry import WebhookRegistry
from webhook_queue import WebhookQueue

class WebhookDispatcher:
    def __init__(self):
        self.registry = WebhookRegistry()
        self.queue = WebhookQueue()

    def dispatch(self, event_type: str, payload: dict):
        subscribers = self.registry.get_subscribers(event_type)
        for sub in subscribers:
            self.queue.enqueue_delivery(sub, payload)
