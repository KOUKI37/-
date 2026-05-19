from fastapi import FastAPI,Request, Form
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse, RedirectResponse

app = FastAPI()

muscle_history = []

templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request) :
    return templates.TemplateResponse(request=request, name="index.html", context = {"history" : muscle_history})

@app.post("/add")
async def add_muscle(
    date: str = Form(...),
    menu: str = Form(...),
    weight: float = Form(...),
    reps: int = Form(...)
):

    log = {"date" : date, "menu" : menu, "weight" : weight, "reps" : reps}
    muscle_history.insert(0 , log)

    return RedirectResponse(url="/", status_code = 303)


