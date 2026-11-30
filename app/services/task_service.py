from app.exceptions import TaskNotFoundError
from app.models.task import Task
from app.repositories.task_repository import TaskRepository
from app.schemas.task import TaskCreate


class TaskService:
    """Regras de negócio para tarefas."""

    def __init__(self, repository: TaskRepository):
        self.repository = repository

    def listar(self, concluida: bool | None = None, prioridade: str | None = None) -> list[Task]:
        return self.repository.listar(concluida=concluida, prioridade=prioridade)

    def obter(self, task_id: int) -> Task:
        task = self.repository.buscar_por_id(task_id)
        if task is None:
            raise TaskNotFoundError(task_id)
        return task

    def criar(self, dados: TaskCreate) -> Task:
        task = Task(
            titulo=dados.titulo,
            descricao=dados.descricao,
            prioridade=dados.prioridade.value,
            categoria=dados.categoria,
            concluida=dados.concluida,
        )
        return self.repository.criar(task)

    def atualizar(self, task_id: int, dados: TaskCreate) -> Task:
        task = self.obter(task_id)
        task.titulo = dados.titulo
        task.descricao = dados.descricao
        task.prioridade = dados.prioridade.value
        task.categoria = dados.categoria
        task.concluida = dados.concluida
        return self.repository.salvar(task)

    def remover(self, task_id: int) -> None:
        task = self.obter(task_id)
        self.repository.remover(task)
