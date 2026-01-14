from dotenv import load_dotenv
load_dotenv()

from os import getenv

from redis import StrictRedis
import json


class UserDatabase:
    def __init__(self):
        self.db = StrictRedis(host=getenv("REDIS_HOST"), port=int(getenv("REDIS_PORT")), password=getenv("REDIS_PASS") if getenv("REDIS_PASS") else None)
        # self.db = StrictRedis(host="192.168.107.50", port=6379, db=3, password="ZUycE4QoziUXQRl")

    def keymake(self, key: str):
        return f"googlemaps-public-users_{key}"

    def keyparse(self, key: str):
        return key.split("googlemaps-public-users_")[1]

    def get_user(self, username: str):
        val = self.db.get(self.keymake(username))
        if val:
            return json.loads(val.decode("utf-8"))
        return None

    def set_user(self, username: str, data: dict):
        return self.db.set(self.keymake(username), json.dumps(data))

    def add_user(self, username: str, data: dict):
        if self.db.exists(self.keymake(username)):
            return False
        return self.db.set(self.keymake(username), json.dumps(data))

    def remove_user(self, username: str):
        return self.db.delete(self.keymake(username))
