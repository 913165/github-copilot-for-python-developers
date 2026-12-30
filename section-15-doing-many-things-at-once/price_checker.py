import asyncio
import time

from shops import PRICES, ask_price


async def check_shop(shop):
    try:
        async with asyncio.timeout(3):
            price = await ask_price(shop, "backpack")
            return shop, price, None
    except TimeoutError:
        return shop, None, "timed out"
    except Exception as error:
        return shop, None, str(error) or type(error).__name__


async def main():
    start = time.perf_counter()

    results = await asyncio.gather(*(check_shop(shop) for shop in PRICES))
    successful = sorted(
        (result for result in results if result[2] is None),
        key=lambda result: result[1],
    )
    failed = [result for result in results if result[2] is not None]

    for shop, price, _ in successful:
        print(f"{shop}: {price:.2f}")

    for shop, _, reason in failed:
        print(f"{shop}: no answer ({reason})")

    if successful:
        shop, price, _ = successful[0]
        print(f"Best price: {shop}, {price:.2f}")
    else:
        print("No prices available")

    print(f"Whole time: {time.perf_counter() - start:.1f} seconds")


if __name__ == "__main__":
    asyncio.run(main())
