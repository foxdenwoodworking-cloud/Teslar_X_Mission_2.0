from event_emitter import EventEmitter

class WorkerRuntime:
    def __init__(self, orchestrator, species):
        self.orchestrator = orchestrator
        self.species = species
        self.emitter = EventEmitter(orchestrator)


    def complete_job(self, job_id, result):
        # Your existing logic here...

        # Emit event into the webhook system
        self.emitter.emit("job_completed", {
            "worker": self.species,
            "job_id": job_id,
            "result": result
        })
