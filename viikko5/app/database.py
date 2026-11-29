import os

import pymysql


def get_connection():
    return pymysql.connect(
        host=os.environ["DB_HOST"],
        port=int(os.environ.get("DB_PORT", "3306")),
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
        database=os.environ["DB_NAME"],
        charset="utf8mb4",
        autocommit=True,
    )

def save_message(message: str, role: str, conversation_id: str) -> None:
    if role not in {"user", "assistant"}:
        raise ValueError("Invalid message role")

    connection = get_connection()

    try:
        with connection.cursor() as cursor:
            cursor.execute(
                """
                INSERT INTO messages (`time`, message, role, conversation_id)
                VALUES (CURRENT_TIMESTAMP, %s, %s, %s)
                """,
                (message, role, conversation_id),
            )
    finally:
        connection.close()

def load_messages(conversation_id: str) -> list[dict]:
    connection = get_connection()
    try:
        with connection.cursor(pymysql.cursors.DictCursor) as cursor:
            cursor.execute(
                """
                SELECT `time`, message, role
                FROM messages
                WHERE conversation_id = %s
                ORDER BY `time` ASC
                """,
                (conversation_id,),
            )
            return cursor.fetchall()
    finally:
        connection.close()
