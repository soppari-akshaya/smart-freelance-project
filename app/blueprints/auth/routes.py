
from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    flash,
    current_app
)

from flask_login import login_user, logout_user, current_user
from sqlalchemy.engine import make_url

from extensions import db
from app.models.user import User


auth_bp = Blueprint("auth", __name__)


def get_dashboard_url(role):
    if role == "client":
        return url_for("client.dashboard")

    if role == "freelancer":
        return url_for("freelancer.dashboard")

    return url_for("auth.login")


@auth_bp.route("/test")
def auth_test():
    return "Authentication blueprint is working!"


@auth_bp.route("/register", methods=["GET", "POST"])
def register():

    if current_user.is_authenticated:
        return redirect(get_dashboard_url(current_user.role))

    if request.method == "POST":

        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        role = request.form.get("role", "")

        # Validate form fields
        if not name or not email or not password or not role:
            flash("Please fill in all fields.", "danger")
            return redirect(url_for("auth.register"))

        # Validate role
        if role not in ["client", "freelancer"]:
            flash("Please select a valid role.", "danger")
            return redirect(url_for("auth.register"))

        # Validate password
        if len(password) < 8:
            flash("Password must contain at least 8 characters.", "danger")
            return redirect(url_for("auth.register"))

        # Debug: Check the database configuration used by Flask
        db_url = make_url(
            current_app.config["SQLALCHEMY_DATABASE_URI"]
        )

        print("DATABASE HOST:", db_url.host)
        print("DATABASE NAME:", db_url.database)

        # Check whether email already exists
        if User.query.filter_by(email=email).first():
            flash("This email is already registered.", "danger")
            return redirect(url_for("auth.register"))

        # Create new user
        user = User(
            name=name,
            email=email,
            role=role
        )

        user.set_password(password)

        db.session.add(user)
        db.session.commit()

        flash("Registration successful! Please log in.", "success")

        return redirect(url_for("auth.login"))

    return render_template("auth/register.html")


@auth_bp.route("/login", methods=["GET", "POST"])
def login():

    if current_user.is_authenticated:
        return redirect(get_dashboard_url(current_user.role))

    if request.method == "POST":

        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        # Debug: Check the database configuration used by Flask
        db_url = make_url(
            current_app.config["SQLALCHEMY_DATABASE_URI"]
        )

        print("LOGIN DATABASE HOST:", db_url.host)
        print("LOGIN DATABASE NAME:", db_url.database)

        user = User.query.filter_by(email=email).first()

        if user and user.check_password(password) and user.is_active:

            login_user(user)

            flash("Login successful!", "success")

            return redirect(get_dashboard_url(user.role))

        flash("Invalid email or password.", "danger")

    return render_template("auth/login.html")


@auth_bp.route("/logout")
def logout():

    logout_user()

    flash("You have been logged out.", "success")

    return redirect(url_for("auth.login"))
