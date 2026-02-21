class EventEmitter:
    def __init__(self, orchestrator):
        self.orchestrator = orchestrator

    def emit(self, event_type: str, payload: dict):
        """Workers call this. Orchestrator handles the rest."""
        self.orchestrator.handle_event(event_type, payload)
