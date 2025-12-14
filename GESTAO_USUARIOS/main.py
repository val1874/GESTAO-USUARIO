from flask import Flask

from database.cliente import db
from routes.cliente import cliente_route
from routes.home import home_route

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///app.db"

db.init_app(app)

app.register_blueprint(home_route)
app.register_blueprint(cliente_route, url_prefix="/clientes")

app.run(debug=True)
