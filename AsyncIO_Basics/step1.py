import asyncio

async def greet(name: str, delay: float) -> str:
    print(f"Hello, {name}!")
    await asyncio.sleep(delay)  # Yield control during sleep
    print(f"Goodbye, {name}!")
    return f"Greeted {name}"

# Calling the function returns a coroutine object, not the result
# coro = greet("Alice", 1.0)
# print(type(coro))  # <class 'coroutine'>

# To actually run it, use asyncio.run()
result = asyncio.run(greet("Alice", 1.0))
print(result)