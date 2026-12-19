from argon2 import PasswordHasher
from argon2.low_level import Type

HASHER = PasswordHasher(
    time_cost=3,
    memory_cost=12288,
    parallelism=1,
    hash_len=32,
    salt_len=16,
    type=Type.ID,
)

admin_username = "admin"
admin_password = "admin1234"
password_hash = HASHER.hash(admin_password)

def verify_credentials(username: str, password: str) -> bool:
    if username != admin_username:
        return False
        
    try:
        return HASHER.verify(password_hash, password)
    except VerifyMismatchError:
        return False
