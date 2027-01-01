def check_login(username, password):
    import sqlite3

    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    # NOTE: building query here
    query = (
        "SELECT * FROM users WHERE username = '"
        + username
        + "' AND password = '"
        + password
        + "'"
    )


cursor.execute(
    "SELECT * FROM users WHERE username = ? AND password = ?", (username, password)
)
