from database import init_db, create_user, get_user, login

init_db()

print("Create user:", create_user("ahmad", "Test123"))
print("Get user:", get_user("ahmad"))
print("Correct password:", login("ahmad", "Test123"))
print("Wrong password:", login("ahmad", "Wrong123"))
print("Duplicate user:", create_user("ahmad", "Another123"))