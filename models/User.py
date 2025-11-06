from models.database import get_connection
from werkzeug.security import generate_password_hash, check_password_hash

def get_by_username(username,pasword):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("select idUser, UserName, Paswor , IsAdministrator from user where UserName = %s and paswor = %s ",(username, pasword))
    user = cursor.fetchone()
    conn.close()
    return user

    