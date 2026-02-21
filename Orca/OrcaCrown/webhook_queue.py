import json
import redis

class WebhookQueue:
    def __init__(self):
        self.r = redis.Redis(host="localhost", port=6379, decode_responses=True)

    def enqueue_delivery(self, subscriber: str, payload: dict):
        item = json.dumps({
            "subscriber": subscriber,
            "payload": payload
        })
        self.r.lpush("webhook:deliveries", item)
