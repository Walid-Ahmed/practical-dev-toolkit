"""devnotes: a tiny notes API used throughout The Practical Dev Toolkit.

Run locally:      uv run uvicorn main:app --reload
Database:         SQLite file by default; set DATABASE_URL to use Postgres, e.g.
                  postgresql+psycopg://postgres:secret@db:5432/devnotes
"""
import os

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from sqlalchemy import Column, Integer, MetaData, String, Table, create_engine, select

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///devnotes.db")

engine = create_engine(DATABASE_URL, pool_pre_ping=True)  # survive DB restarts
metadata = MetaData()
notes = Table(
    "notes",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("text", String(500), nullable=False),
)
metadata.create_all(engine)  # creates the table on first run

app = FastAPI(title="devnotes")


class NoteIn(BaseModel):
    text: str


@app.get("/health")
def health():
    return {"status": "ok", "database": engine.dialect.name}


@app.get("/notes")
def list_notes():
    with engine.connect() as conn:
        rows = conn.execute(select(notes).order_by(notes.c.id)).mappings().all()
    return [dict(r) for r in rows]


@app.post("/notes", status_code=201)
def create_note(note: NoteIn):
    with engine.begin() as conn:
        new_id = conn.execute(notes.insert().values(text=note.text)).inserted_primary_key[0]
    return {"id": new_id, "text": note.text}


@app.get("/notes/{note_id}")
def get_note(note_id: int):
    with engine.connect() as conn:
        row = conn.execute(select(notes).where(notes.c.id == note_id)).mappings().first()
    if row is None:
        raise HTTPException(status_code=404, detail="Note not found")
    return dict(row)
