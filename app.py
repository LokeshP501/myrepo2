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



# code 2

import functools
import time
from typing import Callable, Any

def retry(max_attempts: int = 3, delay: float = 0.5) -> Callable:
    """Retries a function if it raises an exception."""
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            last_exception = None
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as exc:
                    last_exception = exc
                    print(f"[Attempt {attempt}/{max_attempts}] Failed: {exc}")
                    time.sleep(delay)
            raise RuntimeError(f"All {max_attempts} attempts failed.") from last_exception
        return wrapper
    return decorator

@retry(max_attempts=3, delay=0.2)
def unstable_network_call(threshold: float) -> str:
    import random
    if random.random() < threshold:
        raise ConnectionError("Temporary timeout")
    return "Success!"

if __name__ == "__main__":
    print(unstable_network_call(0.7))

