import random

from fastapi import FastAPI

flavors_list = ["Vanilla", "Lemon", "Mango"]

app = FastAPI(title="Ice Cream Van")


@app.get("/flavors")
def flavors():
    return flavors_list


@app.get("/today")
def today():
    return {"flavor": random.choice(flavors_list), "price": 3.50}


@app.get("/van")
def van():
    return {"street": "Market Street", "until": 18}


@app.get("/toppings")
def toppings():
    return ["Nuts", "Chocolate", "Cherry"]


@app.get("/drinks")
def drinks():
    return ["Water", "Lemonade"]
