import asyncio
import random
import time


async def send_letter(number, semaphore):
    async with semaphore:
        await asyncio.sleep(random.uniform(0.5, 1.5))
        print(f"Letter {number} sent")


async def main():
    start = time.perf_counter()
    semaphore = asyncio.Semaphore(3)

    await asyncio.gather(
        *(send_letter(number, semaphore) for number in range(1, 11))
    )

    print(f"Whole time: {time.perf_counter() - start:.1f} seconds")


asyncio.run(main())
