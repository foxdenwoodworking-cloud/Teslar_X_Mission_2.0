import time

class WebhookRetry:
    def schedule_retry(self, delivery: dict, attempt: int):
        delay = min(2 ** attempt, 300)  # cap at 5 minutes
        return time.time() + delay
