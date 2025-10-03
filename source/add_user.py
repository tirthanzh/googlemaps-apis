from source.lib.user_database import UserDatabase
from passlib.context import CryptContext

db = UserDatabase()


pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
print(
    db.add_user(
        "chelsa",
        {
            "username": "chelsa",
            "hashed_password": pwd_context.hash("che1s4r4ch3l"),
            "disabled": False,
        },
    )
)
