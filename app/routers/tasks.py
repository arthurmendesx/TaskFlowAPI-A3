from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.repositories.task_repository import TaskRepository
from app.schemas.task import Prioridade, TaskCreate, TaskRead
from app.services.task_service import TaskService

router = APIRouter(prefix="/tasks", tags=["Tarefas"])

ERROS = {
    400: {"description": "Dados inválidos"},
    404: {"description": "Tarefa não encontrada"},
    500: {"description": "Erro interno do servidor"},
}


def get_service(db: Session = Depends(get_db)) -> TaskService:
    return TaskService(TaskRepository(db))


@router.get("", response_model=list[TaskRead], status_code=200, responses={500: ERROS[500]},
            summary="Lista tarefas")
def listar_tarefas(
    concluida: bool | None = Query(None, description="Filtra por status (true/false)"),
    prioridade: Prioridade | None = Query(None, description="Filtra por prioridade"),
    service: TaskService = Depends(get_service),
):
    tarefas = service.listar(concluida=concluida, prioridade=prioridade.value if prioridade else None)
    return tarefas


@router.get("/{task_id}", response_model=TaskRead, status_code=200, responses=ERROS,
            summary="Busca uma tarefa pelo ID")
def obter_tarefa(task_id: int, service: TaskService = Depends(get_service)):
    return service.obter(task_id)


@router.post("", response_model=TaskRead, status_code=201, responses=ERROS,
             summary="Cria uma tarefa")
def criar_tarefa(dados: TaskCreate, service: TaskService = Depends(get_service)):
    return service.criar(dados)


@router.put("/{task_id}", response_model=TaskRead, status_code=200, responses=ERROS,
            summary="Atualiza uma tarefa")
def atualizar_tarefa(task_id: int, dados: TaskCreate, service: TaskService = Depends(get_service)):
    return service.atualizar(task_id, dados)


@router.delete("/{task_id}", status_code=200, responses=ERROS, summary="Remove uma tarefa")
def remover_tarefa(task_id: int, service: TaskService = Depends(get_service)):
    service.remover(task_id)
    return {"mensagem": f"Tarefa {task_id} removida com sucesso"}
