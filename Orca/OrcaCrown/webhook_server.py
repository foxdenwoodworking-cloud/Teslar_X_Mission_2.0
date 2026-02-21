from fastapi import FastAPI
from webhook_dispatcher import WebhookDispatcher

app = FastAPI()
dispatcher = WebhookDispatcher()

@app.post("/events")
def receive_event(event: dict):
    dispatcher.dispatch(event["type"], event["payload"])
    return {"status": "ok"}
