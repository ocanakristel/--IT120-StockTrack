"""Repository pattern: database operations are isolated from the API."""
import os
import sqlite3
from abc import ABC, abstractmethod
from contextlib import contextmanager


class ProductRepository(ABC):
    @abstractmethod
    def list(self): ...
    @abstractmethod
    def get(self, product_id): ...
    @abstractmethod
    def add(self, product): ...
    @abstractmethod
    def update(self, product_id, product): ...
    @abstractmethod
    def delete(self, product_id): ...


class SQLProductRepository(ProductRepository):
    """One implementation, supporting PostgreSQL and a local SQLite test mode."""
    def __init__(self, database_url=None, sqlite_path=None):
        self.database_url = database_url
        self.sqlite_path = sqlite_path or 'stocktrack.db'
        self.marker = '%s' if database_url else '?'

    @contextmanager
    def connection(self):
        if self.database_url:
            import psycopg
            from psycopg.rows import dict_row
            conn = psycopg.connect(self.database_url, row_factory=dict_row)
        else:
            conn = sqlite3.connect(self.sqlite_path)
            conn.row_factory = sqlite3.Row
        try:
            yield conn
            conn.commit()
        except Exception:
            conn.rollback()
            raise
        finally:
            conn.close()

    def initialize(self):
        identity = 'INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY' if self.database_url else 'INTEGER PRIMARY KEY AUTOINCREMENT'
        with self.connection() as conn:
            conn.execute(f'''CREATE TABLE IF NOT EXISTS products (
                id {identity}, name VARCHAR(100) NOT NULL,
                category VARCHAR(60) NOT NULL, quantity INTEGER NOT NULL CHECK (quantity >= 0),
                reorder_level INTEGER NOT NULL CHECK (reorder_level >= 0),
                unit_price_cents INTEGER NOT NULL CHECK (unit_price_cents >= 0)
            )''')

    def list(self):
        with self.connection() as conn:
            return [dict(row) for row in conn.execute('SELECT * FROM products ORDER BY name, id').fetchall()]

    def get(self, product_id):
        with self.connection() as conn:
            row = conn.execute(f'SELECT * FROM products WHERE id = {self.marker}', (product_id,)).fetchone()
            return dict(row) if row else None

    @staticmethod
    def values(product):
        return tuple(product[k] for k in ('name', 'category', 'quantity', 'reorder_level', 'unit_price_cents'))

    def add(self, product):
        markers = ', '.join([self.marker] * 5)
        with self.connection() as conn:
            row = conn.execute(f'''INSERT INTO products (name, category, quantity, reorder_level, unit_price_cents)
                VALUES ({markers}) RETURNING *''', self.values(product)).fetchone()
            return dict(row)

    def update(self, product_id, product):
        m = self.marker
        with self.connection() as conn:
            row = conn.execute(f'''UPDATE products SET name={m}, category={m}, quantity={m},
                reorder_level={m}, unit_price_cents={m} WHERE id={m} RETURNING *''',
                (*self.values(product), product_id)).fetchone()
            return dict(row) if row else None

    def delete(self, product_id):
        with self.connection() as conn:
            return conn.execute(f'DELETE FROM products WHERE id={self.marker}', (product_id,)).rowcount > 0


def create_repository():
    return SQLProductRepository(os.getenv('DATABASE_URL'), os.getenv('SQLITE_PATH'))
