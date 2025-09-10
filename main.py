from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from pymongo import MongoClient
from urllib.parse import quote_plus
import uvicorn

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")

username = "kartikeynegi2002_db_user"
password = quote_plus("Morning@0000")
uri = f"mongodb+srv://{username}:{password}@mycluster.tbh4tap.mongodb.net/notes"
client = MongoClient(uri)
db = client.notes


@app.get("/", response_class=HTMLResponse)
async def read_item(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
