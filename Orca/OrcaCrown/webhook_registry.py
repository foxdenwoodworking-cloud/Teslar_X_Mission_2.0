class WebhookRegistry:
    def __init__(self):
        # event_type → list of subscriber URLs
        self.subscribers = {}

    def add_subscriber(self, event_type: str, url: str):
        self.subscribers.setdefault(event_type, []).append(url)

    def get_subscribers(self, event_type: str):
        return self.subscribers.get(event_type, [])
