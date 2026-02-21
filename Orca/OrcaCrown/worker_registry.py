# worker_registry.py

import time

class WorkerRegistry:
    def __init__(self):
        # In-memory registry
        self.workers = {}

    def register(self, worker_id, species, capabilities, pos_id):
        self.workers[worker_id] = {
            "species": species,
            "capabilities": capabilities,
            "pos_id": pos_id,
            "last_heartbeat": time.time(),
            "status": "online"
        }

    def update_heartbeat(self, worker_id):
        if worker_id in self.workers:
            self.workers[worker_id]["last_heartbeat"] = time.time()
            self.workers[worker_id]["status"] = "online"

    def get(self, worker_id):
        return self.workers.get(worker_id)

    def all_workers(self):
        return self.workers
