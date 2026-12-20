import sqlite3


def connect(path="devnotes.db"):
    # TODO: add connection pooling
    return sqlite3.connect(path)
