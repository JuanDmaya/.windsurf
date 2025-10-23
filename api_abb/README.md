# api_abb

Proyecto base con FastAPI + Pydantic.

## Requisitos

Python 3.12+

## Configuración rápida

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Estructura

Ver árbol de directorios generado por el workflow.

## Desarrollo

Formateo y chequeos: pre-commit (Black, isort, Flake8, MyPy)

## Ejecución

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn api_abb.main:app --reload --app-dir "src"
```

## Endpoints

- `GET /hello` → `{"message": "Hello world"}`
