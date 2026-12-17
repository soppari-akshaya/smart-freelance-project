
from flask import Blueprint, render_template, redirect, url_for, flash
from flask_login import login_required, current_user

client_bp = Blueprint("client", __name__)


@client_bp.route("/dashboard")
@login_required
def dashboard():

    if current_user.role != "client":
        flash("You are not authorized to access this dashboard.", "danger")

        if current_user.role == "freelancer":
            return redirect(url_for("freelancer.dashboard"))

        return redirect(url_for("auth.login"))

    return render_template("client/dashboard.html")
