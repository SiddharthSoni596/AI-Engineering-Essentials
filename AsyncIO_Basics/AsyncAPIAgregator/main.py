import asyncio
import time
from pprint import pprint
from aggregator import aggregate_async_as_complete,aggregate_async_taskGroup


async def main():
    start = time.perf_counter()
    # result = await aggregate_async()
    # result = await aggregate_async_as_complete()
    result = await aggregate_async_taskGroup()
    end = time.perf_counter()
    pprint(result)
    print(f"Total Time taken : {(end - start) : .2f}")


if __name__ == '__main__':
    asyncio.run(main())