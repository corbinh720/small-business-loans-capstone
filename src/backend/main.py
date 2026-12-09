
"""API for aggregate census tract data, not individual lending decisions."""
import csv
import os
import sqlite3
from contextlib import asynccontextmanager, contextmanager
from pathlib import Path

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict, Field

ROOT = Path(__file__).resolve().parents[2]
SEED = ROOT / 'data' / 'tracts.csv'


class Tract(BaseModel):
    model_config = ConfigDict(extra='forbid')
    tract_id: str = Field(pattern=r'^\d{11}$')
    county: str = Field(min_length=1, max_length=80)
    state: str = 'Georgia'
    year: int = Field(ge=2025, le=2025)
    population: int | None = Field(default=None, ge=0)
    median_income: float | None = Field(default=None, ge=0)
    loan_score: int = Field(ge=0, le=100)
    loan_growth: float
    business_growth: float
    inclusive_growth_score: int = Field(ge=0, le=100)
    minority_women_share: float = Field(ge=0, le=100)


FIELDS = tuple(Tract.model_fields)


@contextmanager
def db():
    path = os.getenv('DB_PATH', str(ROOT / 'tracts.db'))
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    try:
        with conn:
            yield conn
    finally:
        conn.close()


def insert(conn, record):
    marks = ','.join('?' for _ in FIELDS)
    conn.execute(
        f'INSERT INTO tracts VALUES ({marks})',
        tuple(record.model_dump().values())
    )


def initialize():
    with db() as conn:
        conn.execute(
            'CREATE TABLE IF NOT EXISTS tracts ('
            'tract_id TEXT PRIMARY KEY, county TEXT, state TEXT, '
            'year INTEGER, population INTEGER, median_income REAL, '
            'loan_score INTEGER, loan_growth REAL, '
            'business_growth REAL, inclusive_growth_score INTEGER, '
            'minority_women_share REAL)'
        )
        conn.execute(
            'CREATE INDEX IF NOT EXISTS county_idx ON tracts(county)'
        )
        conn.execute(
            'CREATE TABLE IF NOT EXISTS metadata (seeded INTEGER)'
        )

        if not conn.execute('SELECT * FROM metadata').fetchone():
            with SEED.open() as file:
                for row in csv.DictReader(file):
                    insert(
                        conn,
                        Tract(**{k: v or None for k, v in row.items()})
                    )

            conn.execute('INSERT INTO metadata VALUES (1)')


@asynccontextmanager
async def lifespan(app):
    initialize()
    yield


app = FastAPI(title='Small Business Loans', lifespan=lifespan)


def require_write_access():
    if os.getenv('READ_ONLY', 'false').lower() == 'true':
        raise HTTPException(403, 'Public API is read-only')


@app.get('/')
def home():
    return {'message': 'Aggregate small business lending data'}


@app.get('/health')
def health():
    with db() as conn:
        conn.execute('SELECT 1')

    return {'status': 'ok'}


@app.get('/tracts')
def list_tracts(county: str | None = None):
    with db() as conn:
        sql = 'SELECT * FROM tracts'

        if county:
            rows = conn.execute(
                sql + ' WHERE county=?',
                (county,)
            )
        else:
            rows = conn.execute(sql)

        return [dict(row) for row in rows]


@app.get('/tracts/{tract_id}')
def get_tract(tract_id: str):
    with db() as conn:
        row = conn.execute(
            'SELECT * FROM tracts WHERE tract_id=?',
            (tract_id,)
        ).fetchone()

    if row is None:
        raise HTTPException(404, 'Tract not found')

    return dict(row)


@app.post('/tracts', status_code=201)
def create(record: Tract):
    require_write_access()

    try:
        with db() as conn:
            insert(conn, record)
    except sqlite3.IntegrityError:
        raise HTTPException(409, 'Duplicate tract')

    return record


@app.put('/tracts/{tract_id}')
def update(tract_id: str, record: Tract):
    require_write_access()

    if tract_id != record.tract_id:
        raise HTTPException(400, 'ID mismatch')

    with db() as conn:
        result = conn.execute(
            'DELETE FROM tracts WHERE tract_id=?',
            (tract_id,)
        )

        if not result.rowcount:
            raise HTTPException(404, 'Tract not found')

        insert(conn, record)

    return record


@app.delete('/tracts/{tract_id}')
def delete(tract_id: str):
    require_write_access()

    with db() as conn:
        result = conn.execute(
            'DELETE FROM tracts WHERE tract_id=?',
            (tract_id,)
        )

        if not result.rowcount:
            raise HTTPException(404, 'Tract not found')

    return {'deleted': tract_id}


@app.get('/counties')
def counties():
    return sorted({row['county'] for row in list_tracts()})


@app.get('/rankings')
def rankings():
    return sorted(
        list_tracts(),
        key=lambda row: -row['loan_score']
    )


@app.get('/statistics')
def statistics():
    rows = list_tracts()

    groups = {
        c: [r['loan_score'] for r in rows if r['county'] == c]
        for c in counties()
    }

    means = {
        c: sum(v) / len(v)
        for c, v in groups.items()
    }

    return {
        'count': len(rows),
        'county_means': means,
        'county_counts': {
            c: len(v) for c, v in groups.items()
        },
        'tract_mean': sum(r['loan_score'] for r in rows) / len(rows)
        if rows else None,
        'equal_county_mean': sum(means.values()) / len(means)
        if means else None
    }
