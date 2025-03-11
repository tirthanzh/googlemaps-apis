from lib.user_database import UserDatabase
from passlib.context import CryptContext

db = UserDatabase()


pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
print(
    db.add_user(
        "mudik_pipeline",
        {
            "username": "mudik_pipeline",
            "hashed_password": pwd_context.hash("p1p3l1n3mud1k"),
            "disabled": False,
        },
    )
)
