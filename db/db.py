import sys
import pathlib
import pymysql
sys.path.append(str(pathlib.Path(__file__).parent.parent))
from config.settings import database_settings as config





def get_db_connection():
    return pymysql.connect(
        host=config.host,
        user=config.db_user,
        password=config.db_password,
        db=config.db_name,
        port=config.port
    )

db_connection = get_db_connection()

def test_db_connection():
    db_connection = get_db_connection()

    try:
        with db_connection.cursor() as cursor:
            cursor.execute("SELECT * FROM products LIMIT 1;")
            result = cursor.fetchone()
            print("MySQL version:", result)

    finally:
        db_connection.close()


if __name__ == "__main__":
    test_db_connection()