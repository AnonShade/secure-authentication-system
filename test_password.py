from password_manager import hash_password, verify_password

password = "MySecurePassword123"

pass_hash, salt = hash_password(password)

correct = verify_password(password, salt, pass_hash)

wrong = verify_password("WrongPassword123", salt, pass_hash)

pass_hash2, salt2 = hash_password(password)

print("Correct password:", correct)
print("Wrong password:", wrong)
print("Different salts:", salt != salt2)
print("Different hashes:", pass_hash != pass_hash2)