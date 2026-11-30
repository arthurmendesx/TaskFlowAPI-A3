class TaskNotFoundError(Exception):
    """Lançada quando uma tarefa com o ID informado não existe."""

    def __init__(self, task_id: int):
        self.task_id = task_id
        super().__init__(f"Tarefa com id {task_id} não encontrada")
