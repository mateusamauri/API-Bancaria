# 🏦 API Bancária

API REST de contas bancárias desenvolvida em **Python** com **FastAPI**, com validação de dados via **Pydantic** e testes com **Pytest**.

## 📋 Funcionalidades

| Método | Rota | Descrição |
|---|---|---|
| `GET` | `/` | Mensagem de boas-vindas |
| `GET` | `/contas` | Lista as contas cadastradas |
| `POST` | `/contas` | Cria uma nova conta (Pessoa Física ou Jurídica) |

## 🛠️ Tecnologias

- Python 3
- FastAPI + Uvicorn
- Pydantic (modelos de requisição e resposta)
- Pytest

## ▶️ Como executar

```bash
# Instalar as dependências
pip install -r requirements.txt

# Subir a API
python main.py
```

A API fica disponível em `http://127.0.0.1:8000` e a documentação interativa (Swagger) em `http://127.0.0.1:8000/docs`.

## 🧪 Testes

```bash
pytest
```

## 📁 Estrutura

```
API-Bancaria/
├── contas/
│   └── routers/
│       └── contas.py   # Rotas e modelos de contas
├── test/               # Testes automatizados
├── main.py             # Ponto de entrada da aplicação
└── requirements.txt
```
