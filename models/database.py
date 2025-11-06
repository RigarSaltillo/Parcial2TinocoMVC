import mysql.connector
from config.config import DB_CONFIG

def get_connection():
    """Establece la conexión a la base de datos MySQL"""
    return mysql.connector.connect(**DB_CONFIG,charset='utf8mb4',
        collation='utf8mb4_general_ci')
