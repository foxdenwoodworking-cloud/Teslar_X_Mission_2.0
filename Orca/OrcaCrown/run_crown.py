async def main():
    # Start orchestrator API
    uvicorn_task = asyncio.create_task(
        asyncio.to_thread(
            uvicorn.run,
            "orchestrator_api:app",
            host="0.0.0.0",
            port=8000,
            reload=False
        )
    )

    # Start job source
    source = JobSource("http://localhost:8000", "alpha")
    source_task = asyncio.create_task(source.run_forever())

    # --- POS Crown Drone Spawn ---
    from pos_loader import PosConfig
    from drone_worker import DroneWorker

    pos_config = PosConfig()

    drones = [
        DroneWorker("http://localhost:8000", pos["species"], pos["id"])
        for pos in pos_config.all_pos()
    ]

    drone_tasks = [asyncio.create_task(d.run_forever()) for d in drones]
    # --- End POS Crown ---

