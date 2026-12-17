from flask import Flask, render_template
from flask_login import LoginManager

from config import Config
from modules.module1_authentication import db
from modules.module1_authentication.models import User
from modules.module2_product_management.models import Product
from modules.module2_product_management.routes import product
from modules.module1_authentication.routes import auth


app = Flask(__name__)

# Load configuration
app.config.from_object(Config) 

# Initialize database
db.init_app(app)

# Register authentication module
app.register_blueprint(auth)
app.register_blueprint(product)

# Initialize Flask-Login
login_manager = LoginManager()
login_manager.login_view = 'auth.login'
login_manager.login_message = 'Please login to access this page.'
login_manager.init_app(app)


# Load logged-in user
@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))


# Homepage
@app.route('/')
def home():
    return render_template('index.html')


# Run application
if __name__ == '__main__':

    with app.app_context():
        db.create_all()

    app.run(debug=True)