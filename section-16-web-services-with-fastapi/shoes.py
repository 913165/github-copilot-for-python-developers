from fastapi import FastAPI

app = FastAPI()

SHOES = {
    1: {"name": "Runner", "color": "red", "price": 55},
    2: {"name": "Walker", "color": "blue", "price": 80},
    3: {"name": "Boot", "color": "red", "price": 120},
    4: {"name": "Sandal", "color": "green", "price": 30},
}


@app.get("/shoes")
def all_shoes(color: str = None, max_price: float = None):
    result = []
    for shoe in SHOES.values():
        if color is not None and shoe["color"] != color:
            continue
        if max_price is not None and shoe["price"] > max_price:
            continue
        result.append(shoe)
    return result


@app.get("/shoes/sale")
def sale():
    return {"discount": 20, "until": "Sunday"}


@app.get("/shoes/{number}")
def one_shoe(number: int):
    return SHOES[number]
