import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.database import init_db
from app.exceptions import TaskNotFoundError
from app.routers import tasks

logger = logging.getLogger("taskflow")


@asynccontextmanager
async def lifespan(_: FastAPI):
    init_db()
    yield


app = FastAPI(
    title="TaskFlow API",
    description="API REST para gerenciamento de tarefas pessoais (A3 - Sistemas Distribuídos e Mobile, UNIBH).",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # demonstração: permite o front-end local consumir a API
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(tasks.router)


@app.exception_handler(TaskNotFoundError)
async def tarefa_nao_encontrada(_: Request, exc: TaskNotFoundError):
    return JSONResponse(status_code=404, content={"detail": str(exc)})


@app.exception_handler(RequestValidationError)
async def dados_invalidos(_: Request, exc: RequestValidationError):
    erros = [
        {"campo": ".".join(str(parte) for parte in erro["loc"]), "mensagem": erro["msg"]}
        for erro in exc.errors()
    ]
    return JSONResponse(status_code=400, content={"detail": erros})


@app.exception_handler(Exception)
async def erro_interno(_: Request, exc: Exception):
    logger.exception("Erro inesperado: %s", exc)
    return JSONResponse(status_code=500, content={"detail": "Erro interno do servidor"})


@app.get("/", tags=["Status"], summary="Verifica se a API está no ar")
def raiz():
    return {"mensagem": "TaskFlow API online", "documentacao": "/docs"}
