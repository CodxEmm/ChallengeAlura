from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel

from chatbot import ChatbotApaFix

app = FastAPI(title="Chatbot ApaFix")
app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")

chatbot = ChatbotApaFix()


class MensajeEntrada(BaseModel):
    mensaje: str


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(request=request, name="index.html")


@app.post("/chat")
async def chat(payload: MensajeEntrada):
    respuesta = chatbot.responder(payload.mensaje)
    return {"respuesta": respuesta}
