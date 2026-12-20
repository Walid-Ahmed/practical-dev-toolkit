# devnotes

A tiny notes API used as the running example in *The Practical Dev Toolkit*.

```bash
uv sync                                  # create .venv and install everything
uv run uvicorn main:app --reload         # http://127.0.0.1:8000/docs
uv run pytest                            # run the tests

cp .env.example .env                     # Docker: set the database password
docker compose up --build                # app + Postgres
```
