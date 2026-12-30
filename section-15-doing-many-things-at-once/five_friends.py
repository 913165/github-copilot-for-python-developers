import asyncio


async def ask_friend(name):
    await asyncio.sleep(1)
    if name == "Jack":
        raise ConnectionError("phone is off")
    return f"{name} is coming"


async def main():
    names = ["Emma", "Jack", "Olivia", "Noah", "Lily"]
    tasks = [ask_friend(name) for name in names]
    results = await asyncio.gather(*tasks, return_exceptions=True)
    for result in results:
        print(repr(result))


asyncio.run(main())
