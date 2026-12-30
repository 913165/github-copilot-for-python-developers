import asyncio
import time


async def make_coffee():
    print("Coffee starts")
    await asyncio.sleep(2)
    print("Coffee is ready")


async def fry_eggs():
    print("Eggs start")
    await asyncio.sleep(3)
    print("Eggs are ready")


async def make_toast():
    print("Toast starts")
    await asyncio.sleep(1)
    print("Toast is ready")


async def main():
    start = time.perf_counter()

    async with asyncio.TaskGroup() as group:
        group.create_task(make_coffee())
        group.create_task(fry_eggs())
        group.create_task(make_toast())

    print(f"Whole time: {time.perf_counter() - start:.1f} seconds")


asyncio.run(main())
