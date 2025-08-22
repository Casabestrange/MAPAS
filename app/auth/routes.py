from flask import render_template, redirect, url_for, flash, current_app
from app import db, login_manager
from .forms import RegistrationForm, LoginForm
from .models import User
from . import bp
from flask_login import current_user, login_user, logout_user
from app import oauth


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

@bp.route("/login/google")
def google_login():
    if current_app.config["DEBUG"]:
        redirect_uri = url_for("auth.google_callback", _external=True, _scheme="http")
    else:
        # Fuerza la URL exacta que tienes en Google Cloud Console
        redirect_uri = "https://rn-a-p-a.onrender.com/google/callback"
    
    print(f"Redirect URI: {redirect_uri}")
    return oauth.google.authorize_redirect(redirect_uri)

@bp.route("/google/callback")
def google_callback():
    token = oauth.google.authorize_access_token()
    user_info = token.get("userinfo")
    if user_info:
        user = User.query.filter_by(email=user_info["email"]).first()
        
        if not user:
            username_from_email = user_info["email"].split("@")[0]
            user = User(
                email=user_info["email"],
                username=username_from_email
                ) #creando el nuevo usuario desde google    
            db.session.add(user)
            db.session.commit()
            
        login_user(user, remember=True)
        return redirect(url_for("main.hola"))
    return redirect(url_for("auth.login"))

@bp.route("/debug/env")
def debug_env():
    return {
        'google_client_id': current_app.config.get('GOOGLE_CLIENT_ID', 'NOT_SET'),
        'google_client_secret': bool(current_app.config.get('GOOGLE_CLIENT_SECRET')),
        'debug_mode': current_app.config['DEBUG']
    }
