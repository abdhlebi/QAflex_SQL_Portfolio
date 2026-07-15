import sqlite3


class DatabaseConnection:

    DATABASE_NAME = "qaflex_database.db"

    def connect(self):

        return sqlite3.connect(
            self.DATABASE_NAME
        )

    def execute_query(self, query):

        connection = self.connect()

        cursor = connection.cursor()

        cursor.execute(query)

        result = cursor.fetchall()

        connection.close()

        return result