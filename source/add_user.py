from source.lib.user_database import UserDatabase
from passlib.context import CryptContext

db = UserDatabase()


pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
print(
    db.add_user(
        "nathan",
        {
            "username": "nathan",
            "hashed_password": pwd_context.hash("n4th4nDE"),
            "disabled": False,
        },
    )
)
