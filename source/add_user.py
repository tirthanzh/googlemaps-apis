from source.lib.user_database import UserDatabase
from passlib.context import CryptContext

db = UserDatabase()


pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
print(
    db.add_user(
        "daffa-ai",
        {
            "username": "daffa-ai",
            "hashed_password": pwd_context.hash("daffa-4IEnginner"),
            "disabled": False,
        },
    )
)
