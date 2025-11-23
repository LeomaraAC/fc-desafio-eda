from typing import Union, List
import psycopg2
import environment

class Database:
    def __init__(self):
        self.__pg_host = environment.DB_HOST
        self.__pg_port = environment.DB_PORT
        self.__pg_user = environment.DB_USER
        self.__pg_password = environment.DB_PASSWORD
        self.__pg_database = environment.DB_NAME

    def get_connection(self):
        return psycopg2.connect(
                user=self.__pg_user, password=self.__pg_password, host=self.__pg_host,
                port=self.__pg_port, database=self.__pg_database
            )
    
    def get_one(self, sql: str, params: list) -> Union[dict, None]:
        connection = self.get_connection()
        try:
            import psycopg2.extras
            cursor = connection.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
            cursor.execute(sql, params)
            result = cursor.fetchone()
            cursor.close()
            return dict(result) if result else None
        except Exception as error:
            connection.rollback()
            connection.close()
            raise error

    def get_all(self, sql: str, params: list) -> List[dict]:
        connection = self.get_connection()
        try:
            cursor = connection.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
            cursor.execute(sql, params)
            results = cursor.fetchall()
            cursor.close()
            return [dict(result) for result in results]
        except Exception as error:
            connection.rollback()
            connection.close()
            raise error

    def save(self, sql: str, params: list) -> None:
        connection = self.get_connection()
        try:
            cursor = connection.cursor()
            cursor.execute(sql, params)
            connection.commit()
            cursor.close()
        except Exception as error:
            connection.rollback()
            connection.close()
            raise error

    def insert_get_id(self, sql: str, params: list) -> int:
        connection = self.get_connection()
        try:
            cursor = connection.cursor()
            cursor.execute(sql, params)
            connection.commit()
            register_inserted = cursor.fetchone()
            cursor.close()
            return register_inserted[0]
        except Exception as error:
            connection.rollback()
            connection.close()
            raise error
