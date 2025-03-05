from source.lib.user_database import UserDatabase
from passlib.context import CryptContext

db = UserDatabase()


pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
print(
    db.add_user(
        "tirtha",
        {
            "username": "tirtha",
            "hashed_password": pwd_context.hash("tirthaSE"),
            "disabled": False,
        },
    )
)
