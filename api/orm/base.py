import sqlite3

class SQLCommands:
    conn: sqlite3.Connection
    TABLE_NAME: str

    def __init__(self, conn: sqlite3.Connection, table_name:str):
        self.conn = conn
        self.cursor = self.conn.cursor()
        self.TABLE_NAME = table_name
    
    async def select_data(self, condition=None, params=None):
        query = f"SELECT * FROM {self.TABLE_NAME}"
        if condition:
            query += f" WHERE {condition}"
        self.cursor.execute(query, params or ())
        return self.cursor.fetchall()
        
    async def insert_data(self, data: dict):
        columns = ', '.join(data.keys())
        placeholders = ', '.join(['?'] * len(data))
        query = f"INSERT INTO {self.TABLE_NAME} ({columns}) VALUES ({placeholders})"
        print(query)  # For debugging
        self.cursor.execute(query, list(data.values()))
        self.conn.commit()

    async def update_data(self, set_values, condition, params=None):
        set_str = ', '.join([f"{key} = ?" for key in set_values.keys()])
        values = list(set_values.values())
        query = f"UPDATE {self.TABLE_NAME} SET {set_str} WHERE {condition}"
        self.cursor.execute(query, values + (params or ()))
        self.conn.commit()

    async def delete_data(self, condition, params=None):
        query = f"DELETE FROM {self.TABLE_NAME} WHERE {condition}"
        self.cursor.execute(query, params or ())
        self.conn.commit()

    async def close_connection(self):
        self.conn.close()

class SQLORM(SQLCommands):
    TABLE_NAME:str

    def __init__(self, conn: sqlite3.Connection, table_name:str):
        super().__init__(conn, table_name)
        self.TABLE_NAME = table_name

    async def get_all(self) -> dict:
        return await super().select_data()
        
    async def get(self, entry_id: int) -> dict:
        return await super().select_data(f"id = {entry_id}")
       
    async def insert(self, entry_infos:dict) -> int:
        return await super().insert_data(entry_infos)

    async def update(self, entry_id: int, entry_new_infos: dict) -> int:
        return await super().update_data(entry_new_infos, f"id = {entry_id}")

    async def delete(self, entry_id: int) -> int:
        return await super().delete_data(f"id = {entry_id}")

    async def empty(self) -> int:
        return await super().delete_data("*")
        
    async def exists(self, entry_id:int) -> bool:
        return await self.get(entry_id) is not None