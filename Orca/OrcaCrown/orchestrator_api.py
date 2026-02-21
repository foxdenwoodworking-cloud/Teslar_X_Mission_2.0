import time
import uuid
from typing import Dict, Any, List, Optional

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Orchestrator Crown")


# -----------------------------
# MODELS
# -----------------------------
class RegisterWorkerRequest(BaseModel):
    worker_id: str
    species: str
    pos_id: str


class HeartbeatRequest(BaseModel):
    worker_id: str


class ClaimJobRequest(BaseModel):
    worker_id: str


class CompleteJobRequest(BaseModel):
    worker_id: str
    job_id: str
    result: Dict[str, Any]


class EnqueueJobRequest(BaseModel):
    capability: str
    payload: Dict[str, Any]


# -----------------------------
# WORKER REGISTRY
# -----------------------------
class WorkerRegistry:
    def __init__(self):
        self.workers: Dict[str, Dict[str, Any]] = {}

    def register(self, worker_id: str, species: str, pos_id: str) -> None:
        self.workers[worker_id] = {
            "species": species,
            "pos_id": pos_id,
            "last_heartbeat": time.time(),
        }
        print(f"[ORCH] Registered worker {worker_id} ({species}, {pos_id})")

    def heartbeat(self, worker_id: str) -> None:
        if worker_id in self.workers:
            self.workers[worker_id]["last_heartbeat"] = time.time()
            print(f"[ORCH] Heartbeat from {worker_id}")

    def get_species(self, worker_id: str) -> Optional[str]:
        worker = self.workers.get(worker_id)
        if worker:
            return worker["species"]
        return None

    def exists(self, worker_id: str) -> bool:
        return worker_id in self.workers


# -----------------------------
# JOB QUEUE
# -----------------------------
class JobQueue:
    def __init__(self):
        self.jobs: List[Dict[str, Any]] = []

    def enqueue(self, capability: str, payload: Dict[str, Any]) -> str:
        job_id = f"job-{uuid.uuid4()}"
        job = {
            "job_id": job_id,
            "capability": capability,
            "payload": payload,
            "created_at": time.time(),
        }
        self.jobs.append(job)
        print(f"[ORCH] Enqueued job {job_id} ({capability})")
        return job_id

    def claim(self) -> Optional[Dict[str, Any]]:
        if not self.jobs:
            return None
        job = self.jobs.pop(0)
        print(f"[ORCH] Claimed job {job['job_id']}")
        return job


registry = WorkerRegistry()
job_queue = JobQueue()


# -----------------------------
# ENDPOINTS
# -----------------------------
@app.post("/register-worker")
def register_worker(req: RegisterWorkerRequest):
    registry.register(req.worker_id, req.species, req.pos_id)
    return {"ok": True}


@app.post("/heartbeat")
def heartbeat(req: HeartbeatRequest):
    registry.heartbeat(req.worker_id)
    return {"ok": True}


@app.post("/claim-job")
def claim_job(req: ClaimJobRequest):
    if not registry.exists(req.worker_id):
        print(f"[ORCH] Unknown worker tried to claim job: {req.worker_id}")
        return {"status": "unknown-worker"}

    job = job_queue.claim()
    if job is None:
        return {"status": "no-job"}

    return {
        "status": "job-assigned",
        "job_id": job["job_id"],
        "payload": job["payload"],
    }


@app.post("/complete-job")
def complete_job(req: CompleteJobRequest):
    print(f"[ORCH] Job completed by {req.worker_id}: {req.job_id}")
    print(f"[ORCH] Result: {req.result}")
    return {"ok": True}


@app.post("/enqueue-job")
def enqueue_job(req: EnqueueJobRequest):
    job_id = job_queue.enqueue(req.capability, req.payload)
    return {"ok": True, "job_id": job_id}


@app.get("/health")
def health():
    return {"status": "ok", "workers": len(registry.workers), "queued_jobs": len(job_queue.jobs)}
