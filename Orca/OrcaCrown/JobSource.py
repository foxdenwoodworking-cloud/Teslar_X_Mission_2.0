import time
import random
import uuid

class JobSource:
    def __init__(self, orchestrator):
        self.orchestrator = orchestrator
        self.running = False

    def generate_payload(self):
        # Simple autonomous payload generator
        return {
            "text": f"auto-{uuid.uuid4().hex[:6]}",
            "value": random.randint(1, 100)
        }

    def run_forever(self, interval=3):
        self.running = True
        print("[JobSource] Autonomous job generation started")

        species_cycle = [
            "MuseDrone",
            "AlphaDrone_01",
            "BetaDrone_07",
            "GammaDrone_12",
            "SigmaDrone_44"
        ]

        i = 0
        while self.running:
            species = species_cycle[i % len(species_cycle)]
            payload = self.generate_payload()

            job_id = self.orchestrator.enqueue_job(species, payload)["job_id"]
            print(f"[JobSource] Enqueued job {job_id} for {species}")

            i += 1
            time.sleep(interval)
