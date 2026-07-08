import sqlite3
from typing import Optional, Dict, Any, List

DB_PATH = "./data/appetite.db"

def get_conn():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_conn()
    cur = conn.cursor()
    try:
        cur.executescript(open('./appetite-triage_create_tables.sql','r',encoding='utf-8').read())
        conn.commit()
    except Exception:
        # If the schema file is missing, ensure table exists minimal
        cur.execute('''CREATE TABLE IF NOT EXISTS naics_records (naics_code TEXT PRIMARY KEY)''')
        conn.commit()
    conn.close()

def get_by_naics(code: str) -> Optional[Dict[str, Any]]:
    conn = get_conn()
    cur = conn.cursor()
    cur.execute('SELECT * FROM naics_records WHERE naics_code = ?', (code,))
    row = cur.fetchone()
    conn.close()
    return dict(row) if row else None

def query_multiple(codes: List[str]) -> List[Dict[str, Any]]:
    if not codes:
        return []
    conn = get_conn()
    q = 'SELECT * FROM naics_records WHERE naics_code IN ({})'.format(','.join('?' for _ in codes))
    cur = conn.cursor()
    cur.execute(q, codes)
    rows = cur.fetchall()
    conn.close()
    return [dict(r) for r in rows]

def all_records() -> List[Dict[str, Any]]:
    conn = get_conn()
    cur = conn.cursor()
    cur.execute('SELECT * FROM naics_records')
    rows = cur.fetchall()
    conn.close()
    return [dict(r) for r in rows]
