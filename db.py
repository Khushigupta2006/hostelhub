import sqlite3

conn = sqlite3.connect(
    "hostelhub.db",
    check_same_thread=False,
    timeout=10
)
c = conn.cursor()

# ===== CHECK COLUMN =====
def column_exists(table, column):
    c.execute(f"PRAGMA table_info({table})")
    return column in [col[1] for col in c.fetchall()]

# ===== ADD COLUMN =====
def add_column_if_missing(table, column, col_type):
    if not column_exists(table, column):
        c.execute(f"ALTER TABLE {table} ADD COLUMN {column} {col_type}")

# ===== INIT =====
def init_db():

    c.execute("PRAGMA journal_mode=WAL")

    # USERS
    c.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT,
        password TEXT,
        role TEXT
    )
    """)

    # 🔥 AUTO MIGRATION
    add_column_if_missing("users", "phone", "TEXT")
    add_column_if_missing("users", "flat", "TEXT")
    add_column_if_missing("users", "trade", "TEXT")
    add_column_if_missing("users", "name", "TEXT")

    # ✅ NEW
    add_column_if_missing("users", "reg_no", "TEXT")
    add_column_if_missing("users", "emergency_contact", "TEXT")

    # COMPLAINTS
    c.execute("""
    CREATE TABLE IF NOT EXISTS complaints(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user TEXT,
        category TEXT,
        text TEXT,
        status TEXT DEFAULT 'Pending'
    )
    """)

    # LEAVES
    c.execute("""
    CREATE TABLE IF NOT EXISTS leave_requests(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user TEXT,
        from_date TEXT,
        to_date TEXT,
        reason TEXT,
        status TEXT DEFAULT 'Pending'
    )
    """)

    # LOST & FOUND
    c.execute("""
    CREATE TABLE IF NOT EXISTS lost_found(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user TEXT,
        item TEXT,
        type TEXT,
        status TEXT DEFAULT 'Pending'
    )
    """)

    # FEEDBACK
    c.execute("""
    CREATE TABLE IF NOT EXISTS feedback(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user TEXT,
        rating INTEGER,
        comment TEXT,
        status TEXT DEFAULT 'Pending'
    )
    """)

    # VISITORS
    c.execute("""
    CREATE TABLE IF NOT EXISTS visitors(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user TEXT,
        name TEXT,
        purpose TEXT,
        status TEXT DEFAULT 'Pending'
    )
    """)

    # NOTICE ✅
    c.execute("""
    CREATE TABLE IF NOT EXISTS notice(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        message TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()