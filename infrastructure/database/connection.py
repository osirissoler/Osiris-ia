import sqlite3
from pathlib import Path
from sqlalchemy import create_engine


class DatabaseConnection:

    def __init__(self):
        self.database_path = (
            Path(__file__).resolve().parent.parent.parent
            / "data"
            / "osiris.db"
        )

        self.database_url = f"sqlite:///{self.database_path}"

        self.engine = create_engine(
            self.database_url,
            echo=True
        )

    def connect(self):
        return sqlite3.connect(self.database_path)

    def get_engine(self):
        return self.engine