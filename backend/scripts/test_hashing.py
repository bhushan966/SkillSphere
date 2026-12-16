from app.security.hashing import hash_password
from app.security.hashing import verify_password

password = "SkillSphere@123"

hashed = hash_password(password)

print("Original:", password)
print("Hash:", hashed)

print("Correct Password:", verify_password(password, hashed))
print("Wrong Password:", verify_password("wrong-password", hashed))