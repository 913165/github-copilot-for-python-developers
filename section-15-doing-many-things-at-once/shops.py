import asyncio
import random

PRICES = {
    "Book Corner": {"backpack": 49.90},
    "Mega Store": {"backpack": 44.50},
    "Paper Lane": {"backpack": 52.00},
    "Old Town Shop": {"backpack": 39.99},
}


async def ask_price(shop, product):
    await asyncio.sleep(random.uniform(0.5, 2))

    if shop == "Old Town Shop":
        raise ConnectionError("shop is closed")

    return PRICES[shop][product]
