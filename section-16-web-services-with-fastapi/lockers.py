from fastapi import FastAPI, HTTPException

app = FastAPI()

LOCKERS = {
    1: {"code": "4711", "parcel": "books"},
    2: {"code": "8080", "parcel": None},
}


@app.post("/lockers/{number}/open")
def open_locker(number: int, code: str):
    if number not in LOCKERS:
        raise HTTPException(status_code=404, detail="Locker not found")
    if code != LOCKERS[number]["code"]:
        raise HTTPException(status_code=403, detail="Incorrect code")
    if LOCKERS[number]["parcel"] is None:
        raise HTTPException(status_code=409, detail="Locker is empty")
    parcel = LOCKERS[number]["parcel"]
    LOCKERS[number]["parcel"] = None
    return {"parcel": parcel}
