import os

import pymysql


def save_message(message: str, role: str) -> None:
    if role not in {"user", "assistant"}:
        raise ValueError("Invalid message role")

    connection = pymysql.connect(
        host=os.environ["DB_HOST"],
        port=int(os.environ.get("DB_PORT", "3306")),
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
        database=os.environ["DB_NAME"],
        charset="utf8mb4",
        autocommit=True,
    )

    try:
        with connection.cursor() as cursor:
            cursor.execute(
                """
                INSERT INTO messages (`timestamp`, message, role)
                VALUES (CURRENT_TIMESTAMP, %s, %s)
                """,
                (message, role),
            )
    finally:
        connection.close()
