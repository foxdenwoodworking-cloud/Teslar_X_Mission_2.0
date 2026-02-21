class WebhookMetrics:
    def __init__(self):
        self.deliveries = 0
        self.failures = 0

    def record_delivery(self):
        self.deliveries += 1

    def record_failure(self):
        self.failures += 1
