from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

app = FastAPI()

# Mount static folder
app.mount("/static", StaticFiles(directory="static"), name="static")

# Setup templates
templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("dashboard.html", {"request": request, "title": "Dashboard"})

@app.get("/catalog", response_class=HTMLResponse)
async def catalog(request: Request):
    return templates.TemplateResponse("course_catalog.html", {"request": request, "title": "Course Catalog"})

@app.get("/paths", response_class=HTMLResponse)
async def paths(request: Request):
    return templates.TemplateResponse("learning_paths.html", {"request": request, "title": "Learning Paths"})

@app.get("/resources", response_class=HTMLResponse)
async def resources(request: Request):
    return templates.TemplateResponse("resource_library.html", {"request": request, "title": "Resource Library"})

@app.get("/forums", response_class=HTMLResponse)
async def forums(request: Request):
    return templates.TemplateResponse("discussion_forums.html", {"request": request, "title": "Discussion Forums"})

@app.get("/progress", response_class=HTMLResponse)
async def progress(request: Request):
    return templates.TemplateResponse("progress_tracker.html", {"request": request, "title": "Progress Tracker"})

@app.get("/settings", response_class=HTMLResponse)
async def settings(request: Request):
    return templates.TemplateResponse("settings_profile.html", {"request": request, "title": "Settings/Profile"})
