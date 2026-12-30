import asyncio
import time


def big_report():
    time.sleep(3)
    print("The report is ready")


async def clock():
    for second in range(1, 4):
        await asyncio.sleep(1)
        print("Clock:", second)


async def report():
    await asyncio.to_thread(big_report)


async def main():
    await asyncio.gather(clock(), report())


asyncio.run(main())
