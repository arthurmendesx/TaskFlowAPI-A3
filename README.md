# TaskFlow API — Gerenciador de Tarefas

API REST para gerenciar tarefas pessoais (to-do list), desenvolvida como A3 da disciplina **Sistemas Distribuídos e Mobile** (UNIBH).

## Integrantes

- Arthur Angonesi Mendes — RA 1261932194

## Tecnologias

- Python 3.12+ · FastAPI · Uvicorn
- SQLAlchemy (ORM) · Pydantic (validação)
- SQLite (desenvolvimento; troca para PostgreSQL via `DATABASE_URL`)
- Swagger UI (`/docs`) e ReDoc (`/redoc`) gerados pelo FastAPI
- pytest + httpx (testes)

## Arquitetura em camadas

```
Cliente (Swagger / Postman / Front)
   │
Routers       app/routers      recebe a requisição HTTP e devolve a resposta
   │
Services      app/services     regras de negócio e validações
   │
Repositories  app/repositories acesso ao banco (SQLAlchemy)
   │
Models        app/models       entidades do banco
Schemas       app/schemas      DTOs Pydantic (entrada/saída)
   │
SQLite        taskflow.db
```

Estrutura de pastas:

```
app/
├── main.py          # Inicialização do FastAPI e handlers de erro
├── database.py      # Engine, sessão e Base do SQLAlchemy
├── exceptions.py    # Exceções de domínio
├── models/          # Entidades SQLAlchemy
├── schemas/         # Schemas Pydantic (entrada/saída)
├── repositories/    # Acesso a dados
├── services/        # Regras de negócio
└── routers/         # Endpoints
tests/               # Testes automatizados
docs/                # Documento inicial do projeto
```

## Propósito da API

Gerenciar tarefas pessoais (to-do list): criar, listar, consultar, atualizar e remover tarefas, organizadas por prioridade e categoria. A API é o back-end do projeto TaskFlow, integrável a qualquer front-end que consuma JSON via HTTP.

## Forma de integração

A API expõe um contrato REST em JSON. Um cliente (front-end, aplicativo mobile ou outro serviço) envia requisições HTTP para `/tasks` e recebe respostas em JSON, com os códigos de status descritos abaixo. A especificação completa, com exemplos de requisição e resposta, está disponível no Swagger.

Exemplo com `curl`:

```bash
curl -X POST http://127.0.0.1:8000/tasks \
  -H "Content-Type: application/json" \
  -d '{"titulo": "Estudar", "prioridade": "alta"}'
```

## Principais retornos

| Situação                          | Código | Corpo                                   |
|-----------------------------------|--------|-----------------------------------------|
| Tarefa criada                     | 201    | Tarefa criada, com `id` e `criada_em`   |
| Consulta ou atualização concluída | 200    | Tarefa (ou lista de tarefas)            |
| Remoção concluída                 | 200    | `{"mensagem": "Tarefa N removida com sucesso"}` |
| Dados inválidos                   | 400    | `{"detail": [{"campo": ..., "mensagem": ...}]}` |
| Tarefa inexistente                | 404    | `{"detail": "Tarefa com id N não encontrada"}` |
| Erro interno                      | 500    | `{"detail": "Erro interno do servidor"}` |

## Front-end de demonstração

Página simples em `frontend/index.html` (HTML e JavaScript puros) que consome a API: lista tarefas com filtros, cria, conclui/reabre e exclui. Com a API rodando, abra o arquivo no navegador. No campo "URL base da API" você pode trocar `http://127.0.0.1:8000` pelo endereço publicado.

## Deploy no Render

O arquivo `render.yaml` descreve o serviço para o Render (Blueprint). Para publicar:

1. No Render, crie um novo serviço a partir deste repositório (New → Blueprint).
2. O Render instala `requirements.txt` e inicia a API com `uvicorn app.main:app --host 0.0.0.0 --port $PORT`.
3. Ao final do deploy, a URL pública aparece no painel. O Swagger fica em `<URL>/docs`.

Observações: no plano gratuito, a API entra em repouso após um tempo sem uso e leva alguns segundos para responder de novo. O SQLite fica no disco do serviço, que é apagado a cada novo deploy.

## Documentação Swagger

- Link público do Swagger: https://taskflow-api-63ob.onrender.com/docs
- Localmente: http://127.0.0.1:8000/docs (ReDoc em `/redoc`)

## Vídeo de demonstração

- Link do vídeo (2:33, sem narração): https://drive.google.com/file/d/17nCuUzmyapicqbn-TPlj-30KB7vucIQC/view?usp=sharing

## Como executar

```bash
git clone https://github.com/arthurmendesx/TaskFlowAPI-A3.git
cd TaskFlowAPI-A3
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Depois acesse:

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

Para executar os testes:

```bash
pytest -q
```

## Endpoints

| Método | Rota           | Descrição                                              | Sucesso |
|--------|----------------|--------------------------------------------------------|---------|
| GET    | `/tasks`       | Lista tarefas (filtros opcionais `concluida`, `prioridade`) | 200 |
| GET    | `/tasks/{id}`  | Busca uma tarefa pelo ID                               | 200     |
| POST   | `/tasks`       | Cria uma tarefa                                        | 201     |
| PUT    | `/tasks/{id}`  | Atualiza uma tarefa (substituição completa)            | 200     |
| DELETE | `/tasks/{id}`  | Remove uma tarefa                                      | 200     |

Exemplo de corpo (POST / PUT):

```json
{
  "titulo": "Estudar para a prova de Sistemas Distribuídos",
  "descricao": "Revisar FastAPI e status HTTP",
  "prioridade": "alta",
  "categoria": "faculdade",
  "concluida": false
}
```

## Códigos de status HTTP

| Código | Quando ocorre                                                        |
|--------|----------------------------------------------------------------------|
| 200    | Consulta, atualização ou exclusão bem-sucedida                       |
| 201    | Tarefa criada com sucesso                                            |
| 400    | Dados inválidos (ex.: título vazio, prioridade fora de baixa/media/alta) |
| 404    | Tarefa com o ID informado não existe                                 |
| 500    | Erro inesperado no servidor ou no banco                              |

## Modelo de dados

Tabela `tasks`:

| Campo      | Tipo          | Obrigatório | Observação                              |
|------------|---------------|-------------|-----------------------------------------|
| id         | INTEGER       | Sim         | Chave primária, autoincremento          |
| titulo     | VARCHAR(100)  | Sim         | Não pode ser vazio                      |
| descricao  | TEXT          | Não         | —                                       |
| prioridade | VARCHAR(10)   | Sim         | `baixa`, `media` ou `alta`              |
| categoria  | VARCHAR(50)   | Não         | Ex.: trabalho, faculdade, pessoal       |
| concluida  | BOOLEAN       | Sim         | Padrão `false`                          |
| criada_em  | DATETIME      | Sim         | Preenchido automaticamente              |

## Documentação

- [Documento inicial (descrição, tema e planejamento)](docs/documento-inicial.md)
- [Artigo (PDF)](docs/artigo-taskflow-api.pdf)
- [Documento original no Google Docs](https://docs.google.com/document/d/1B1Y4yQ8sqyuAzHpqieK9BvF2DfVWYNIEcYH4p6ioymk/edit?tab=t.0)
