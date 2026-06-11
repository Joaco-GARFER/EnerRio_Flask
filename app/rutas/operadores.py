from flask import Blueprint, render_template, request, redirect, url_for, flash
from app.repositorio import operador_dao
from app.modelos.operador import Operador

bp_operadores = Blueprint("operadores", __name__)


@bp_operadores.route("/")
def listar():
    operadores = operador_dao.obtener_todos()
    return render_template("operadores/lista.html", operadores=operadores)


@bp_operadores.route("/nuevo", methods=["GET", "POST"])
def nuevo():
    if request.method == "POST":
        operador = Operador(
            nombre=request.form.get("nombre", "").strip(),
            legajo=request.form.get("legajo", "").strip().upper(),
        )

        errores = operador.validar()
        if errores:
            for e in errores:
                flash(e, "danger")
            return render_template("operadores/formulario.html", operador=operador)

        try:
            operador_dao.guardar(operador)
            flash(f"Operador '{operador.nombre}' registrado.", "success")
            return redirect(url_for("operadores.listar"))
        except Exception as e:
            flash(f"Error: {str(e)}", "danger")
            return render_template("operadores/formulario.html", operador=operador)

    return render_template("operadores/formulario.html", operador=None)