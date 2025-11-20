from source.lib.user_database import UserDatabase
from passlib.context import CryptContext
from json import load
db = UserDatabase()


pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

for user in load(open("temp/data/users.json", "r")):
        
    db.add_user(
        user["username"],
        {
            "username": user["username"],
            "hashed_password": pwd_context.hash(user["hashed_password"]),
            "disabled": False,
        },
    )
    print("added", user)