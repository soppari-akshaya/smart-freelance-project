
from flask import Blueprint, render_template, redirect, url_for, flash
from flask_login import login_required, current_user

freelancer_bp = Blueprint("freelancer", __name__)


@freelancer_bp.route("/dashboard")
@login_required
def dashboard():

    if current_user.role != "freelancer":
        flash("You are not authorized to access this dashboard.", "danger")

        if current_user.role == "client":
            return redirect(url_for("client.dashboard"))

        return redirect(url_for("auth.login"))

    return render_template("freelancer/dashboard.html")
