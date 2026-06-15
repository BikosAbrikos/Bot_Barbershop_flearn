import aiosqlite
from config import DATABASE_PATH


async def init_db() -> None:
    async with aiosqlite.connect(DATABASE_PATH) as db:
        await db.execute("""
            CREATE TABLE IF NOT EXISTS appointments (
                id          INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id     INTEGER NOT NULL,
                username    TEXT,
                full_name   TEXT NOT NULL,
                phone       TEXT NOT NULL,
                barber      TEXT NOT NULL,
                appt_time   TEXT NOT NULL,
                created_at  TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        await db.commit()


async def save_appointment(
    user_id: int,
    username: str | None,
    full_name: str,
    phone: str,
    barber: str,
    appt_time: str,
) -> None:
    async with aiosqlite.connect(DATABASE_PATH) as db:
        await db.execute(
            """
            INSERT INTO appointments (user_id, username, full_name, phone, barber, appt_time)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (user_id, username, full_name, phone, barber, appt_time),
        )
        await db.commit()


async def get_all_appointments() -> list[tuple]:
    async with aiosqlite.connect(DATABASE_PATH) as db:
        async with db.execute(
            """
            SELECT id, full_name, phone, barber, appt_time, created_at
            FROM appointments
            ORDER BY created_at DESC
            """
        ) as cursor:
            return await cursor.fetchall()
