from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
import json

app = FastAPI()

templates = Jinja2Templates(directory="templates")

def load_jobs():
    with open("jobs.json", "r", encoding="utf-8") as f:
        return json.load(f)

@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    jobs = load_jobs()
    return templates.TemplateResponse(request, "index.html", {"jobs": jobs})
