# TaskFlow API — Gerenciador de Tarefas

A3 — Sistemas Distribuídos e Mobile | UNIBH

## 1. Integrantes

Arthur Angonesi Mendes — 1261932194

## 2. Tema

TaskFlow é uma API REST para gerenciar tarefas pessoais (to-do list). O usuário pode criar, listar, editar, concluir e excluir tarefas, organizadas por categoria e prioridade.

O tema foi escolhido por ser simples, direto e cobrir com facilidade todos os requisitos da atividade (CRUD completo, camadas, banco de dados e documentação).

## 3. Objetivo

Desenvolver uma API em camadas, com Python e FastAPI, que exponha operações de CRUD sobre tarefas, persistindo os dados em banco relacional e documentando os endpoints via Swagger.

## 4. Requisitos da atividade e como serão atendidos

| # | Requisito | Como será atendido |
|---|-----------|--------------------|
| 1 | Desenvolvimento de uma API | API REST "TaskFlow" |
| 2 | Múltiplas camadas, com Flask ou FastAPI | FastAPI, separada em routers → services → repositories → models |
| 3 | Ao menos uma rota GET, POST, PUT e DELETE | CRUD de `/tasks` (ver seção 7) |
| 4 | Documentação com Swagger ou similar | Swagger UI gerado pelo FastAPI em `/docs` (e ReDoc em `/redoc`) |
| 5 | Códigos de status HTTP (200, 400, 404, 500) | Tratados nos endpoints e em um handler global de erros (ver seção 8) |
| 6 | Dados armazenados em BD | SQLite (desenvolvimento) via SQLAlchemy, com opção de migrar para PostgreSQL |

## 5. Tecnologias

- Linguagem: Python 3.12
- Framework: FastAPI
- Servidor: Uvicorn
- ORM: SQLAlchemy
- Validação: Pydantic
- Banco de dados: SQLite
- Documentação: Swagger (OpenAPI, nativo do FastAPI)
- Versionamento: Git + GitHub

## 6. Arquitetura em camadas

```
Cliente (Swagger / Postman / Front)
   │
Routers         Recebe a requisição HTTP e devolve a resposta
Services        Regras de negócio e validações
Repositories    Acesso ao banco (consultas SQLAlchemy)
Models/Schemas  Entidades do banco e DTOs Pydantic
   │
SQLite
```

Estrutura de pastas prevista:

```
taskflow-api/
├── app/
│   ├── main.py          # Inicialização do FastAPI
│   ├── database.py      # Conexão e sessão do banco
│   ├── models/          # Entidades SQLAlchemy
│   ├── schemas/         # Schemas Pydantic (entrada/saída)
│   ├── repositories/    # Acesso a dados
│   ├── services/        # Regras de negócio
│   └── routers/         # Endpoints
├── requirements.txt
└── README.md
```

## 7. Endpoints planejados

| Método | Rota | Descrição | Status de sucesso |
|--------|------|-----------|-------------------|
| GET | `/tasks` | Lista todas as tarefas (filtros opcionais: status, prioridade) | 200 |
| GET | `/tasks/{id}` | Busca uma tarefa pelo ID | 200 |
| POST | `/tasks` | Cria uma nova tarefa | 201 |
| PUT | `/tasks/{id}` | Atualiza uma tarefa existente | 200 |
| DELETE | `/tasks/{id}` | Remove uma tarefa | 200 |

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

## 8. Códigos de status HTTP

| Código | Quando ocorre |
|--------|---------------|
| 200 OK | Consulta, atualização ou exclusão bem-sucedida |
| 201 Created | Tarefa criada com sucesso |
| 400 Bad Request | Dados inválidos (ex.: título vazio, prioridade fora de baixa/media/alta) |
| 404 Not Found | Tarefa com o ID informado não existe |
| 500 Internal Server Error | Erro inesperado no servidor ou no banco |

## 9. Modelo de dados

Tabela `tasks`:

| Campo | Tipo | Obrigatório | Observação |
|-------|------|-------------|------------|
| id | INTEGER | Sim | Chave primária, autoincremento |
| titulo | VARCHAR(100) | Sim | Não pode ser vazio |
| descricao | TEXT | Não | — |
| prioridade | VARCHAR(10) | Sim | baixa, media ou alta |
| categoria | VARCHAR(50) | Não | Ex.: trabalho, faculdade, pessoal |
| concluida | BOOLEAN | Sim | Padrão false |
| criada_em | DATETIME | Sim | Preenchido automaticamente |

## 10. Como executar

Ver o [README.md](../README.md) na raiz do repositório.

## 11. Repositório

Repositório público no GitHub: https://github.com/arthurmendesx/TaskFlowAPI-A3
