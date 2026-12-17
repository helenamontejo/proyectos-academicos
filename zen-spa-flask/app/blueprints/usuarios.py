from flask import Blueprint, render_template, request, redirect, g, flash
from ..models.user import User
from .. import db

usuarios_bp = Blueprint("usuarios", __name__, url_prefix="/usuarios")

# Middleware: load the user automatically
@usuarios_bp.url_value_preprocessor
def cargar_usuario(endpoint, values):
    if values and "id" in values:
        g.usuario = db.session.get(User, values["id"])
    else:
        g.usuario = None

# List users
@usuarios_bp.route("/")
def listar():
    usuarios = User.query.all()
    return render_template("usuarios/list.html", usuarios=usuarios)

# New item form
@usuarios_bp.route("/new")
def nuevo():
    return render_template("usuarios/new.html")

# Create user
@usuarios_bp.route("/", methods=["POST"])
def crear():
    username = request.form.get("username")
    email = request.form.get("email")
    password = request.form.get("password")
    role = request.form.get("role", "user")  # 'user' by default

    if not username or not email or not password:
        flash("Please fill in all required fields.", "error")
        return redirect("/usuarios/new")

    if User.query.filter_by(email=email).first():
        flash("A user with that email already exists.", "error")
        return redirect("/usuarios/new")

    # Create user and set the password hash
    usuario = User(username=username, email=email, role=role)
    usuario.set_password(password)

    db.session.add(usuario)
    db.session.commit()
    flash("User created successfully", "success")
    return redirect("/usuarios/")

# Show details
@usuarios_bp.route("/<string:id>")
def mostrar(id):
    if not g.usuario:
        return "User not found", 404
    return render_template("usuarios/show.html", usuario=g.usuario)

# Edit form
@usuarios_bp.route("/<string:id>/edit")
def editar(id):
    if not g.usuario:
        return "User not found", 404
    return render_template("usuarios/edit.html", usuario=g.usuario)

# Update user
@usuarios_bp.route("/<string:id>/edit", methods=["POST"])
def actualizar(id):
    if not g.usuario:
        flash("User not found", "error")
        return redirect("/usuarios/")

    username = request.form.get("username")
    email = request.form.get("email")
    password = request.form.get("password")
    role = request.form.get("role", "user")

    if not username or not email:
        flash("Username and email are required.", "error")
        return redirect(f"/usuarios/{id}/edit")

    otro = User.query.filter_by(email=email).first()
    if otro and otro.id != g.usuario.id:
        flash("A user with that email already exists.", "error")
        return redirect(f"/usuarios/{id}/edit")

    g.usuario.username = username
    g.usuario.email = email
    g.usuario.role = role

    if password:
        g.usuario.set_password(password)

    db.session.commit()
    flash("User updated successfully", "success")
    return redirect("/usuarios/")

# Delete user
@usuarios_bp.route("/<string:id>/delete", methods=["POST"])
def eliminar(id):
    if g.usuario:
        db.session.delete(g.usuario)
        db.session.commit()
        flash("User deleted successfully", "success")
    return redirect("/usuarios/")