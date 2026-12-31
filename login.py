import sqlite3


def check_login(username, password):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    query = (
        "SELECT * FROM users WHERE username = '"
        + username
        + "' AND password = '"
        + password
        + "'"
    )
    cursor.execute(query)
    result = cursor.fetchone()
    return result is not None


# trigger inline-suggestion test
