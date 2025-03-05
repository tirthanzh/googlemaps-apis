from source.lib.user_database import UserDatabase
from passlib.context import CryptContext

db = UserDatabase()


pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
print(
    db.add_user(
        "salsabila",
        {
            "username": "salsabila",
            "hashed_password": pwd_context.hash("s4ls4b!l4DS"),
            "disabled": False,
        },
    )
)
