from fastapi import FastAPI # type: ignore
from fastapi.templating import Jinja2Templates #type: ignore
from fastapi.requests import Request #type: ignore
from fastapi.staticfiles import StaticFiles #type: ignore

app = FastAPI()
templates = Jinja2Templates(directory="templates")
#app.mount("/static",StaticFiles(directory="static"), name="static")
@app.get("/")
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})
if __name__ == "__main__":
    import uvicorn # type: ignore
    uvicorn.run(app, host="127.0.0.1", port=8000, reload=True)