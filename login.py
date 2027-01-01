def check_login(username, password):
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
<<<<<<< HEAD
    cursor.execute(query)
=======
    cursor.execute(query)
    result = cursor.fetchone()
    return result is not None


# trigger inline-suggestion test
>>>>>>> 91aa107a53f693929405258dea115f7f6f9b5457
