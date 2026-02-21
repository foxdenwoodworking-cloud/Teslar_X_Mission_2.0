class WebhookDeadLetter:
    def __init__(self):
        self.entries = []

    def record(self, delivery: dict):
        self.entries.append(delivery)
