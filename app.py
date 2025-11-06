from flask import Flask
from controllers.task_controller import task_blueprint
from controllers.auth import auth  
import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
TEMPLATES_DIR = os.path.join(BASE_DIR, 'views', 'templates')
STATIC_DIR = os.path.join(BASE_DIR, 'static')

app = Flask(__name__, template_folder=TEMPLATES_DIR, static_folder=STATIC_DIR)
app.register_blueprint(auth)

app.secret_key = "clave_secreta_flask_mvc"

# Configuración adicional opcional
app.config['SERVER_NAME'] = 'localhost:5000'
app.config['APPLICATION_ROOT'] = '/'
app.config['PREFERRED_URL_SCHEME'] = 'http'

# Registrar blueprints
app.register_blueprint(task_blueprint)


if __name__ == "__main__":
    app.run(debug=True)
