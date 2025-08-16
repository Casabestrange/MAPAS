from flask import render_template, redirect, url_for, flash
from app import db, login_manager
from .forms import RegistrationForm, LoginForm
from .models import User
from . import bp
from flask_login import current_user, login_user, logout_user



@bp.route("/register", methods =["GET", "POST"])
def register():
    form = RegistrationForm()
    if form.validate_on_submit():
        user = User(username=form.username.data, email=form.email.data)
        user.set_password(form.password.data)
        db.session.add(user)
        db.session.commit()
        return redirect(url_for("main.hola"))
    return render_template("register.html", form=form)

# app/auth/routes.py

@bp.route("/login", methods = ["GET", "POST"])
def login():
    # Si el usuario ya está logueado, lo redirigimos al inicio
    if current_user.is_authenticated:
        return redirect(url_for('main.hola'))

    form = LoginForm()
    if form.validate_on_submit():
        # 1. Buscamos al usuario en la base de datos PRIMERO.
        user = User.query.filter_by(email=form.email.data).first()

        # 2. AHORA, comprobamos si el usuario existe Y si la contraseña es correcta.
        if user is None or not user.check_password(form.password.data):
            flash("Email o contraseña inválidos", 'danger') # Añadimos categoría de error
            return redirect(url_for("auth.login"))
        
        # 3. Si todo es correcto, iniciamos la sesión.
        login_user(user, remember=form.remember_me.data)
        return redirect(url_for("main.hola"))

    return render_template("login.html", form=form)
    return render_template("login.html", form=form)
@bp.route("/logout", methods =["GET", "POST"])
def logout():
    logout_user()
    return redirect(url_for("main.hola"))
