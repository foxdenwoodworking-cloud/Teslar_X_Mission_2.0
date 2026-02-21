import json
import time
import requests
import redis

from webhook_retry import WebhookRetry
from webhook_dead_letter import WebhookDeadLetter
from webhook_metrics import WebhookMetrics

class WebhookDeliveryWorker:
    def __init__(self):
        self.r = redis.Redis(host="localhost", port=6379, decode_responses=True)
        self.retry = WebhookRetry()
        self.dead = WebhookDeadLetter()
        self.metrics = WebhookMetrics()

    def run_forever(self):
        print("[WebhookDeliveryWorker] Started")
        while True:
            item = self.r.brpop("webhook:deliveries", timeout=1)
            if not item:
                continue

            _, raw = item
            delivery = json.loads(raw)

            subscriber = delivery["subscriber"]
            payload = delivery["payload"]

            try:
                resp = requests.post(subscriber, json=payload, timeout=5)
                if resp.status_code >= 200 and resp.status_code < 300:
                    self.metrics.record_delivery()
                else:
                    raise Exception("Non-200 response")
            except Exception:
                self.metrics.record_failure()
                # For now, send to dead letter
                self.dead.record(delivery)

            time.sleep(0.1)
