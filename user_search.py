
def find_user(username):
    query = "SELECT * FROM users WHERE username = '" + username + "'"

    print("Executing query:", query)


if __name__ == "__main__":
    find_user("admin")
