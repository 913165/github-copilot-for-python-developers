import asyncio


async def make_coffee():
    print("Coffee starts")
    await asyncio.sleep(2)
    print("Coffee is ready")


async def main():
    await make_coffee()


asyncio.run(main())
