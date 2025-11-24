from flask import Flask, render_template, request, redirect, url_for
import requests
from flask_login import LoginManager, login_user, logout_user, login_required, current_user, UserMixin

app = Flask(__name__)
app.config['SECRET_KEY'] = "your_secret_key"

BASE_URL = "https://jsonplaceholder.typicode.com"

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

users_db = [
    {'userName': "user123", 'password': "password1"},
    {'userName': "user456", 'password': "password2"}
]

class User(UserMixin):
    def __init__(self, username):
        self.id = username


@login_manager.user_loader
def load_user(username):
    for user in users_db:
        if user['userName'] == username:
            return User(username)
        else:
            return None    



@app.route('/')
def home():
    return "Home Page"

@app.route('/users')
@login_required
def users():
    try:
        respone = requests.get(f'{BASE_URL}/users/')
        users = respone.json()
        return render_template('users.html', data = users)
    except Exception as e:
        return render_template('error.html', error = e)


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('user_name')
        password = request.form.get('password')

        for user in users_db:
            if user['userName'] == username and user['password'] == password:
                user = User(username)
                login_user(user)
                return redirect(url_for('users'))
            else:
                return render_template('error.html', error='invalid credentials')    

    else:
        return render_template('login.html')


@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('login'))


if __name__ == '__main__':
    app.run(debug=True)