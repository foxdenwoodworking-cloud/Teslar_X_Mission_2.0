import asyncio
import os
import tempfile
import uuid

import aiohttp

from tiktok_config import get_tiktok_config_for_pos
from tiktok_client import TikTokClient  # adjust if your client lives elsewhere

from capability_registry import CapabilityRegistry
from species_capabilities import SPECIES_CAPABILITIES


class DroneWorker:
    def __init__(self, orchestrator_url, species, pos_id):
        self.url = orchestrator_url
        self.worker_id = str(uuid.uuid4())
        self.species = species
        self.pos_id = pos_id

        self.registry = CapabilityRegistry()

        # TikTok client (only for tiktok species)
        self.tiktok_client = None
        if self.species == "tiktok":
            cfg = get_tiktok_config_for_pos(self.pos_id)
            if cfg:
                self.tiktok_client = TikTokClient(
                    access_token=cfg.access_token,
                    account_id=cfg.account_id
                )

        # Load capabilities for this species
        self.load_capabilities()

    def _log(self, msg: str):
        print(f"[{self.species}][{self.pos_id}][{self.worker_id}] {msg}")

    async def register(self, session):
        await session.post(f"{self.url}/register-worker", json={
            "worker_id": self.worker_id,
            "species": self.species,
            "pos_id": self.pos_id
        })

    async def heartbeat(self, session):
        await session.post(f"{self.url}/heartbeat", json={
            "worker_id": self.worker_id
        })

    async def claim_job(self, session):
        resp = await session.post(f"{self.url}/claim-job", json={
            "worker_id": self.worker_id
        })
        return await resp.json()

    async def complete_job(self, session, job_id, result):
        await session.post(f"{self.url}/complete-job", json={
            "worker_id": self.worker_id,
            "job_id": job_id,
            "result": result
        })

    async def run_forever(self):
        async with aiohttp.ClientSession() as session:
            await self.register(session)

            while True:
                await self.heartbeat(session)

                job = await self.claim_job(session)
                if job.get("status") == "job-assigned":
                    job_id = job["job_id"]
                    payload = job["payload"]

                    # Look up capability by name and execute if present
                    cap_name = payload.get("capability")
                    if cap_name:
                        func = self.registry.get(cap_name)
                        if func:
                            await func(payload)
                            await self.complete_job(session, job_id, {"ok": True, "payload": payload})
                        else:
                            await self.complete_job(session, job_id, {"ok": False, "error": "unknown-capability"})
                    else:
                        # Fallback: just simulate work
                        await asyncio.sleep(1)
                        await self.complete_job(session, job_id, {"ok": True})

                await asyncio.sleep(1)

    def load_capabilities(self):
        caps = SPECIES_CAPABILITIES.get(self.species, [])
        for cap in caps:
            func = getattr(self, cap, None)
            if func:
                self.registry.register(cap, func)

    # --- TikTok Capabilities ---

    async def generate_content(self, payload):
        """
        payload may include: topic, product_id, style, length, etc.
        For now, just simulate content text.
        """
        topic = payload.get("topic", "default topic")
        self._log(f"[TikTok] Generating content for topic: {topic}")
        await asyncio.sleep(0.5)  # simulate work
        payload["script"] = f"Short TikTok script about: {topic}"

    async def assemble_video(self, payload):
        """
        In a real system, you’d stitch clips, overlays, etc.
        Here we just simulate a video file path.
        """
        self._log("[TikTok] Assembling video")
        await asyncio.sleep(0.5)

        tmp_dir = tempfile.gettempdir()
        video_path = os.path.join(tmp_dir, f"{self.pos_id}_video.mp4")
        payload["video_path"] = video_path

    async def generate_caption(self, payload):
        script = payload.get("script", "")
        self._log("[TikTok] Generating caption")
        await asyncio.sleep(0.2)
        payload["caption"] = script[:150] or "Default caption"

    async def optimize_hashtags(self, payload):
        topic = payload.get("topic", "general")
        self._log(f"[TikTok] Optimizing hashtags for topic: {topic}")
        await asyncio.sleep(0.2)
        payload["hashtags"] = ["#fyp", "#viral", f"#{topic.replace(' ', '')}"]

    async def schedule_post(self, payload):
        """
        For now, we just log the intended schedule.
        Later you can persist schedule to DB or queue.
        """
        when = payload.get("scheduled_for", "now")
        self._log(f"[TikTok] Scheduling post for: {when}")
        await asyncio.sleep(0.1)

    async def post_tiktok(self, payload):
        if not self.tiktok_client:
            self._log("[TikTok] No TikTok client configured for this POS")
            return

        video_path = payload.get("video_path")
        caption = payload.get("caption", "")
        hashtags = payload.get("hashtags", [])

        full_caption = caption + " " + " ".join(hashtags)
        self._log(f"[TikTok] Posting video: {video_path}")

        res = await self.tiktok_client.upload_video(video_path, full_caption)
        self._log(f"[TikTok] Post result: {res}")

    async def pull_tiktok_analytics(self, payload):
        if not self.tiktok_client:
            self._log("[TikTok] No TikTok client configured for analytics")
            return

        self._log("[TikTok] Pulling analytics")
        res = await self.tiktok_client.get_analytics()
        self._log(f"[TikTok] Analytics: {res}")

    # --- Marketplace Capabilities ---

    async def sync_inventory(self, payload):
        pass

    async def update_prices(self, payload):
        pass

    async def refresh_listings(self, payload):
        pass

    async def pull_marketplace_analytics(self, payload):
        pass

    # --- Storefront Capabilities ---

    async def update_products(self, payload):
        pass

    async def ingest_orders(self, payload):
        pass

    async def notify_customers(self, payload):
        pass

    async def pull_storefront_analytics(self, payload):
        pass

    # --- API / Analytics Capabilities ---

    async def poll_api(self, payload):
        pass

    async def transform_data(self, payload):
        pass

    async def emit_webhook(self, payload):
        pass

    async def write_db(self, payload):
        pass

    async def write_file(self, payload):
        pass
if __name__ == "__main__":
    worker = DroneWorker(
        orchestrator_url="http://localhost:8080",
        species="tiktok",   # or "marketplace", "storefront", etc.
        pos_id="POS-001"
    )

    asyncio.run(worker.run_forever())
