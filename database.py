import sqlite3
from pathlib import Path

DB_PATH = Path("data/history.db")


def get_connection():
    """連上資料庫；資料表不存在時自動建立。"""
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row  # 查詢結果可以用欄位名稱取值
    conn.execute("""
        CREATE TABLE IF NOT EXISTS history_events (
            id              TEXT PRIMARY KEY,
            source          TEXT,
            month           INTEGER,
            day             INTEGER,
            year            INTEGER,
            kind            TEXT,
            region          TEXT,
            event_type      TEXT,
            title           TEXT,
            description     TEXT,
            discovery_value TEXT,
            date_type       TEXT,
            total_score     INTEGER,
            recommendation  TEXT,
            review_status   TEXT,
            review_notes    TEXT,
            source_text     TEXT,
            source_url      TEXT
        )
    """)
    return conn


def save_record(record):
    """寫入一筆資料；id 已存在時更新內容，不會重複新增。"""
    conn = get_connection()
    conn.execute("""
        INSERT OR REPLACE INTO history_events VALUES (
            :id, :source, :month, :day, :year, :kind, :region, :event_type,
            :title, :description, :discovery_value, :date_type, :total_score,
            :recommendation, :review_status, :review_notes, :source_text, :source_url
        )
    """, record)
    conn.commit()
    conn.close()


def get_reviewed_ids():
    """回傳已經人工審核過（核准或不核准）的 id。"""
    conn = get_connection()
    rows = conn.execute("""
        SELECT id FROM history_events
        WHERE review_status IN ('approved', 'rejected')
    """).fetchall()
    conn.close()
    return [row["id"] for row in rows]


def get_approved_records(month, day):
    """查詢某月某日「已核准」的資料，依總分由高到低排序。"""
    conn = get_connection()
    rows = conn.execute("""
        SELECT * FROM history_events
        WHERE month = ? AND day = ? AND review_status = 'approved'
        ORDER BY total_score DESC
    """, (month, day)).fetchall()
    conn.close()
    return [dict(row) for row in rows]
