import asyncio


async def greet():
    print("hello")
    await asyncio.sleep(3)
    print("welcome to aysno")
asyncio.run(greet())