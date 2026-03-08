from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

app = FastAPI()

# templatesフォルダを指定
templates = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    # index.htmlを呼び出し、変数を渡す
    return templates.TemplateResponse(
        "index.html",
        {"request": request, "title": "Jinja2で動いてるよaaa！"}
    )


@app.get("/hello")
async def hello():
    return "🚀 Jinja2 + HTMX の連携大成功！"
