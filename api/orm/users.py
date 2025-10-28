from sys import path
path.append('../classes')
from base import SQLORM
from user import User

class UsersORM(SQLORM):
    TABLE_NAME = "users"
    
    def __init__(self, conn):
        super().__init__(conn, self.TABLE_NAME)

    # def insert(self, user_infos: dict) -> int:
    #     # Make sure the dictionary contains all required fields
    #     required_fields = ['email', 'name', 'password']  # Add other required fields here
    #     for field in required_fields:
    #         if field not in user_infos:
    #             raise ValueError(f"Missing required field: {field}")

    #     # Ensure the user_infos dictionary only contains the required fields
    #     filtered_user_infos = {field: user_infos[field] for field in required_fields}

    #     return super().insert_data(user_infos)

    def hash_password(self, plain_password: str) -> str:
        salt = os.urandom(32)
        key = hashlib.pbkdf2_hmac(
            'sha256',
            plain_password.encode('utf-8'),
            salt,
            100000
        )
        hashed_password = salt + key
        return hashed_password.hex()

    async def is_admin(self, id_user:int) -> bool:
        response = await super().select_data(f"id = {id_user}", "is_admin")
        return response[0]["is_admin"]