import asyncio
import time
from asyncio import Semaphore
from pprint import pprint

from aggregator import aggregate_async_as_complete,aggregate_async_taskGroup,aggregate_with_sem


async def main():
    start = time.perf_counter()
    # result = await aggregate_async()
    # result = await aggregate_async_as_complete()
    # result = await aggregate_async_taskGroup()
    result = await aggregate_with_sem(Semaphore(2))
    end = time.perf_counter()
    pprint(result)
    print(f"Total Time taken : {(end - start) : .2f}")


if __name__ == '__main__':
    asyncio.run(main())