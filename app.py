import asyncio
import time
from typing import List

async def fetch_data(endpoint: str, delay: float) -> dict:
    """Simulates a non-blocking network request."""
    await asyncio.sleep(delay)
    return {"endpoint": endpoint, "status": 200, "latency": delay}

async def main() -> None:
    start = time.perf_counter()
    
    endpoints = [
        ("/users", 1.5),
        ("/orders", 1.0),
        ("/inventory", 2.0),
    ]
    
    # Schedule all coroutines to run concurrently
    tasks = [fetch_data(url, delay) for url, delay in endpoints]
    results: List[dict] = await asyncio.gather(*tasks)
    
    elapsed = time.perf_counter() - start
    print(f"Fetched {len(results)} endpoints in {elapsed:.2f}s")
    for res in results:
        print(res)

if __name__ == "__main__":
    asyncio.run(main())
