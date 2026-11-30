from unittest.mock import patch

PAYLOAD = {
    "titulo": "Estudar para a prova de Sistemas Distribuídos",
    "descricao": "Revisar FastAPI e status HTTP",
    "prioridade": "alta",
    "categoria": "faculdade",
    "concluida": False,
}


def criar(client, **extra):
    return client.post("/tasks", json={**PAYLOAD, **extra})


def test_post_cria_tarefa_com_201(client):
    resposta = criar(client)
    assert resposta.status_code == 201
    corpo = resposta.json()
    assert corpo["id"] == 1
    assert corpo["titulo"] == PAYLOAD["titulo"]
    assert corpo["prioridade"] == "alta"
    assert "criada_em" in corpo


def test_get_lista_todas_com_200(client):
    criar(client)
    criar(client, titulo="Outra", prioridade="baixa", concluida=True)
    assert len(client.get("/tasks").json()) == 2


def test_get_filtra_por_status_e_prioridade(client):
    criar(client)
    criar(client, titulo="Outra", prioridade="baixa", concluida=True)
    assert len(client.get("/tasks", params={"concluida": True}).json()) == 1
    assert len(client.get("/tasks", params={"prioridade": "alta"}).json()) == 1


def test_get_por_id_200_e_404(client):
    criar(client)
    assert client.get("/tasks/1").status_code == 200
    resposta = client.get("/tasks/999")
    assert resposta.status_code == 404


def test_put_atualiza_tarefa_200(client):
    criar(client)
    resposta = client.put("/tasks/1", json={**PAYLOAD, "concluida": True, "prioridade": "baixa"})
    assert resposta.status_code == 200
    assert resposta.json()["concluida"] is True
    assert resposta.json()["prioridade"] == "baixa"


def test_put_inexistente_retorna_404(client):
    assert client.put("/tasks/42", json=PAYLOAD).status_code == 404


def test_delete_remove_tarefa_200_e_depois_404(client):
    criar(client)
    assert client.delete("/tasks/1").status_code == 200
    assert client.get("/tasks/1").status_code == 404
    assert client.delete("/tasks/1").status_code == 404


def test_dados_invalidos_retornam_400(client):
    assert client.post("/tasks", json={**PAYLOAD, "titulo": "   "}).status_code == 400
    assert client.post("/tasks", json={**PAYLOAD, "prioridade": "urgente"}).status_code == 400
    assert client.post("/tasks", json={"descricao": "sem título"}).status_code == 400
    assert client.get("/tasks", params={"prioridade": "x"}).status_code == 400


def test_erro_inesperado_retorna_500(client):
    with patch("app.services.task_service.TaskService.listar", side_effect=RuntimeError("falha")):
        resposta = client.get("/tasks")
    assert resposta.status_code == 500
    assert resposta.json() == {"detail": "Erro interno do servidor"}


def test_swagger_disponivel(client):
    assert client.get("/docs").status_code == 200
    assert client.get("/openapi.json").status_code == 200
