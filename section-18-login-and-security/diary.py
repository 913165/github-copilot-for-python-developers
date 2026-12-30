from fastapi import FastAPI, HTTPException

app = FastAPI()

entries = {
    1: {"owner": "Emma", "text": "Today I planted flowers."},
    2: {"owner": "Jack", "text": "I went for a walk."},
    3: {"owner": "Emma", "text": "I read a good book."},
}


@app.get("/entries/{number}")
def get_entry(number: int):
    if number not in entries:
        raise HTTPException(status_code=404, detail="Entry not found")
    return entries[number]
