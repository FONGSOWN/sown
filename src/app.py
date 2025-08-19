from flasgger import Swagger
from flask import Flask

def create_app():
    app = Flask(__name__)

    # Cấu hình Flasgger
    Swagger(app, template_file='swagger_config.json')

    # ... import và đăng ký các blueprint khác ...

    return app