import asyncio

def normal():
    print("Normal function call ")
    return "normal"

async def asyncCall():
    print("Async function call")
    return "async call"

# print(normal())
#
# print(asyncCall())

async def main():
    result = await asyncCall()
    print(result)

async def inspect_loop():
    loop = asyncio.get_running_loop()
    print(f"Loop: {loop}")
    print(f"Running: {loop.is_running()}")
    print(f"Closed: {loop.is_closed()}")

asyncio.run(inspect_loop())


