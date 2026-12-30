import asyncio


async def ask_friend():
    await asyncio.sleep(5)
    return "I am coming"


async def main():
    try:
        async with asyncio.timeout(2):
            answer = await ask_friend()
            print(answer)
    except TimeoutError:
        print("No answer, let us go without him")


asyncio.run(main())
