from functools import wraps
import requests
from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from werkzeug.security import check_password_hash

from models.User import (
     get_by_username )

auth = Blueprint('auth', __name__)

@auth.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form["inptusername"]
        password = request.form["inptpassword"]
        print(username,password)
        # Obtener el valor del reCAPTCHA del formulario
        recaptcha_response = request.form.get('g-recaptcha-response')
        # Verificar que los campos no estén vacíos
        if not username or not password:
            flash('Por favor ingrese usuario y contraseña', 'error')
            return render_template('auth/login.html')
        
        
 # Verificar reCAPTCHA
        if not recaptcha_response:
            flash('Por favor complete el reCAPTCHA', 'error')
            return render_template('auth/login.html')
        

        secret_key = '6LcxUwEsAAAAAMfJ1PHcbzyqtGilch--s2bQ8wG-'  # Reemplaza con tu clave secreta
        r = requests.post('https://www.google.com/recaptcha/api/siteverify', data={
            'secret': secret_key,
            'response': recaptcha_response
        })

        
        resultado = r.json()
        if not resultado.get('success'):
            flash('❌ Verificación reCAPTCHA fallida. Intenta de nuevo.', 'error')
            return render_template('auth/login.html')


        # Obtener usuario
        user = get_by_username(username, password)
        
        # Si no hay usuario
        if user is None:
            flash('Usuario o contraseña incorrectos', 'error')
            return render_template('auth/login.html')
        print(user)
        # Si el usuario existe, guardar datos en sesión
        session['idUser'] = user['idUser']  # ID del usuario
        session['UserName'] = user['UserName']  # Nombre del usuario
        session['IsAdministrator'] =bool(int(user.get('IsAdministrator', 0)))  # Asumiendo que is_administrator es el 4to campo
        
        # Mensaje según tipo de usuario
        #if session['IsAdministrator']:
        #    flash(f'Bienvenido Administrador {user[1]}!', 'success')
        #else:
        #    flash(f'Bienvenido {user[1]}!', 'success')
            
        return redirect(url_for('tasks.index_Admin'))
        
    # Si es GET, mostrar formulario
    return render_template('auth/login.html')

@auth.route('/logout')
def logout():
    session.clear()
    flash('Has cerrado sesión', 'info')
    return redirect(url_for('tasks.index'))

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not session.get('idUser'):
            flash('Por favor inicia sesión para acceder', 'error')
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    return decorated_function