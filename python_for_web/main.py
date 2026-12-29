from fastapi import FastAPI, Form, Request
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pymongo.errors import PyMongoError

from analysis import analyze_text
from students import router

app = FastAPI(title='30 Days of Python')
app.mount('/static', StaticFiles(directory='static'), name='static')
app.include_router(router)
templates = Jinja2Templates(directory='templates')


@app.get('/')
def home(request: Request):
    tools = ['Python', 'FastAPI', 'HTML', 'CSS']
    return templates.TemplateResponse(request, 'home.html', {'tools': tools})


@app.get('/about')
def about(request: Request):
    return templates.TemplateResponse(request, 'about.html')


@app.get('/analyzer')
def show_form(request: Request):
    return templates.TemplateResponse(request, 'analyzer.html')


@app.post('/analyzer')
def analyze(request: Request, content: str = Form('')):
    result = analyze_text(content)
    return templates.TemplateResponse(request, 'result.html', {'result': result})


# One clear answer when the database cannot be reached (Day 29)
@app.exception_handler(PyMongoError)
def database_error(request: Request, error: PyMongoError):
    print('Database error:', error)
    return JSONResponse({'detail': 'The database is not available'}, status_code=503)
