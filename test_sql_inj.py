from database import login

payload = "' OR '1'='1"

result = login(payload, "WrongPassword123")

print("Login result:", result)



from database import create_user

payload = "' OR '1'='1"

result = create_user(payload, "TestPassword123")

print("Register result:", result)