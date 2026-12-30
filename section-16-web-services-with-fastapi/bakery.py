from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def home():
    return {"message": "The bakery is open."}


@app.get("/bread")
def bread():
    return {"name": "Rye bread", "price": 4.50, "left": 7}
