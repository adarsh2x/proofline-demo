
import sqlite3

def setup_database():
    connection = sqlite3.connect(":memory:")

    connection.execute("""
        CREATE TABLE users (
            id INTEGER PRIMARY KEY,
            username TEXT,
            email TEXT
        )
    """)

    connection.execute("""
        INSERT INTO users (username, email)
        VALUES ('alice', 'alice@example.com')
    """)

    connection.execute("""
        INSERT INTO users (username, email)
        VALUES ('bob', 'bob@example.com')
    """)

    return connection


def find_user(username, connection):
    query = (
        "SELECT * FROM users WHERE username = '"
        + username
        + "'"
    )

    cursor = connection.cursor()
    cursor.execute(query)

    return cursor.fetchone()


if __name__ == "__main__":
    db = setup_database()
    result = find_user("alice", db)
    print("User found:", result)
    db.close()

