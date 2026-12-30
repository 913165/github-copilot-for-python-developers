from fastapi import FastAPI

app = FastAPI()


@app.get("/rooms")
def rooms():
    return {"free": 3, "price": 80}


@app.get("/breakfast")
def breakfast():
    eggs = 12
    guests = 0
    return {"eggs_per_guest": eggs / guests}
