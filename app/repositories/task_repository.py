from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.task import Task


class TaskRepository:
    """Acesso ao banco de dados para a entidade Task."""

    def __init__(self, db: Session):
        self.db = db

    def listar(self, concluida: bool | None = None, prioridade: str | None = None) -> list[Task]:
        consulta = select(Task).order_by(Task.id)
        if concluida is not None:
            consulta = consulta.where(Task.concluida == concluida)
        if prioridade is not None:
            consulta = consulta.where(Task.prioridade == prioridade)
        return list(self.db.scalars(consulta).all())

    def buscar_por_id(self, task_id: int) -> Task | None:
        return self.db.get(Task, task_id)

    def criar(self, task: Task) -> Task:
        self.db.add(task)
        self.db.commit()
        self.db.refresh(task)
        return task

    def salvar(self, task: Task) -> Task:
        self.db.commit()
        self.db.refresh(task)
        return task

    def remover(self, task: Task) -> None:
        self.db.delete(task)
        self.db.commit()
