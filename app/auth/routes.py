from flask import render_template, redirect, url_for, flash
from app import db
from .forms import RegistrationForm, LoginForm
from .models import User
from flask import Blueprint
from flask_login import current_user, login_user, logout_user

auth_bp = Blueprint("auth", __name__, template_folder="templates")

@auth_bp.route("/register", methods =["GET", "POST"])
def register():
    form = RegistrationForm()
    if form.validate_on_submit():
        user = User(username=form.username.data, email=form.email.data)
        user.set_password(form.password.data)
        db.session.add(user)
        db.session.commit()
        return redirect(url_for("main.hola"))
    return render_template("register.html", form=form)

@auth_bp.route("/login", methods = ["GET", "POST"])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data).first()
        if user is None or not user.check_password(form.password.data):
            flash("email o clave invalidos")
            return redirect(url_for("auth.login"))
        
        login_user( user, remember=form.remember_me.data)
        return redirect(url_for("main.hola"))

    return render_template("login.html", form=form)
@auth_bp.route("/logout", methods =["GET", "POST"])
def logout():
    logout_user()
    return redirect(url_for("main.hola"))
