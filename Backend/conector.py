import psycopg2
from psycopg2.extras import RealDictCursor

class Database:
    def __init__(self):
        self.host = "127.0.0.1"
        self.port = "5432"
        self.database = "zoologico"
        self.user = "postgres"
        self.password = "Senha123@"

    def get_connection(self):
        return psycopg2.connect(
            host=self.host,
            port=self.port,
            database=self.database,
            user=self.user,
            password=self.password
        )

    def execute_select(self, query, params=None):
        conn = self.get_connection()
        try:
            with conn.cursor(cursor_factory=RealDictCursor) as cursor:
                cursor.execute(query, params or ())
                return cursor.fetchall()
        finally:
            conn.close()

    def execute_statement(self, query, params=None):
        conn = self.get_connection()
        try:
            with conn:
                with conn.cursor() as cursor:
                    cursor.execute(query, params or ())
        finally:
            conn.close()

    def execute_returning(self, query, params=None):

        conn = self.get_connection()

        try:

            with conn:

                with conn.cursor(
                    cursor_factory=RealDictCursor
                ) as cursor:

                    cursor.execute(query, params or ())

                    resultado = cursor.fetchone()

            return resultado

        finally:

            conn.close()
