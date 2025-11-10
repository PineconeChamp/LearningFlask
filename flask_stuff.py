from flask import *
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import DataRequired

app = Flask(__name__)

app.config['SECRET_KEY'] = 'sylvia_is_a_war_criminal'

comments = ["Great site!", "Needs more content.", "I love the design!"]


class LoginForm(FlaskForm):
    username = StringField('username', validators=[DataRequired()])
    password = PasswordField('password', validators=[DataRequired()])
    submit = SubmitField('Login')

class RegistrationForm(FlaskForm):
    username = StringField('username', validators=[DataRequired()])
    email = StringField('email', validators=[DataRequired()])
    password = PasswordField('password', validators=[DataRequired()])
    submit = SubmitField('Register')


@app.route("/", methods=['GET'])
def home():
    return render_template("index.html", comments=comments)

@app.route("/update-content", methods=['GET', 'POST'])
def update_content():
    comment = request.form.get('Message')
    if comment:
        comments.append(comment)

    return jsonify({
        "comments": comment
    })

@app.route("/register", methods=['GET', 'POST'])
def register():
    form = RegistrationForm()
    if form.validate_on_submit():
        print(f"Registered user: {form.username.data}, Email: {form.email.data}")
        return redirect(url_for('home'))
    print(form.errors)
    return render_template("register.html", form=form)

@app.route("/login", methods=['GET', 'POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        print(f"Logged in user: {form.username.data}")
        return redirect(url_for('home'))
    print(form.errors)
    return render_template("login.html", form=form)

@app.route("/test")
def test_page():
    return render_template("test.html")

@app.route("/user/<username>", methods=['GET', 'POST'])
def user_profile(username):
    username = request.form.get('Username')
    return render_template("username.html", username=username)


if __name__ == "__main__":
    
    app.run(debug=True)