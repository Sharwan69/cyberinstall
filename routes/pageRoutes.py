from flask import Blueprint, redirect, render_template, send_from_directory, url_for

from config import UPLOAD_FOLDER


page_bp = Blueprint("pages", __name__)


@page_bp.get("/")
def home():
    return render_template("portal.html")


@page_bp.get("/portal")
def portal():
    return render_template("portal.html")


@page_bp.get("/admin")
def admin():
    return render_template("admin.html")


@page_bp.get("/dashboard")
def dashboard():
    return redirect(url_for("pages.admin"))


@page_bp.get("/uploads/<path:filename>")
def uploaded_file(filename):
    return send_from_directory(UPLOAD_FOLDER, filename)
