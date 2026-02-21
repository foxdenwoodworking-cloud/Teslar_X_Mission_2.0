import asyncio
import aiohttp
import uuid

class JobSource:
    def __init__(self, orchestrator_url, species):
        self.url = orchestrator_url
        self.species = species

    async def run_forever(self):
        async with aiohttp.ClientSession() as session:
            while True:
                job_id = str(uuid.uuid4())
                payload = {"value": "example"}

                await session.post(
                    f"{self.url}/enqueue-job",
                    json={
                        "job_id": job_id,
                        "payload": payload,
                        "species": self.species
                    }
                )

                await asyncio.sleep(2)
