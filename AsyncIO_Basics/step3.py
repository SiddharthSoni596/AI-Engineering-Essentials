
import asyncio
import time
import logging

# Configure logger
logging.basicConfig(
    level=logging.INFO,
    format="%(relativeCreated)10.3f ms | %(levelname)-8s | %(message)s"
)

logger = logging.getLogger(__name__)


async def say_after(delay: int, msg: str):
    logger.info(f"[say_after] Invocation: {msg}")
    logger.info(f"[say_after] Sleeping for {delay}s: {msg}")
    await asyncio.sleep(delay)
    logger.info(f"[say_after] Resumed after {delay}s: {msg}")
    logger.info(f"[say_after] Returning: {msg}")
    return msg


async def concurrent():
    start = time.perf_counter()
    logger.info("[concurrent] Creating Task 1")
    task1 = asyncio.create_task(
        say_after(2, "Two Second")
    )
    logger.info("[concurrent] Creating Task 2")
    task2 = asyncio.create_task(
        say_after(3, "Three Second")
    )
    logger.info("[concurrent] Both tasks scheduled")

    res1 = await task1
    logger.info(f"[concurrent] Result 1: {res1}")

    res2 = await task2
    logger.info(f"[concurrent] Result 2: {res2}")

    elapsed = time.perf_counter() - start
    logger.info(f"[concurrent] Total execution: {elapsed:.2f}s")
    await asyncio.sleep(3)



#
# async def sequential():
#     start = time.perf_counter()
#     res1 = await say_after(2, "Two Second, Sequential")
#     print("Res1 : ",res1)
#     res2 = await say_after(3, "Three Second, Sequential")
#     print("Res2 : ", res2)
#     elapsed = time.perf_counter() - start
#     print(f"Sequential: {elapsed:.2f}s")

if __name__ == '__main__':
    # asyncio.run(sequential())
    asyncio.run(concurrent())

