from flask import Blueprint, render_template, request, redirect, url_for, flash
from app.repositorio import equipo_dao
from app.modelos.equipo import Equipo
from app.repositorio.recorrida_dao import obtener_historial_equipo

bp_equipos = Blueprint("equipos", __name__)


@bp_equipos.route("/")
def listar():
    equipos = equipo_dao.obtener_todos()
    return render_template("equipos/lista.html", equipos=equipos)


@bp_equipos.route("/nuevo", methods=["GET", "POST"])
def nuevo():
    if request.method == "POST":
        equipo = Equipo(
            codigo=request.form.get("codigo", "").strip().upper(),
            nombre=request.form.get("nombre", "").strip(),
            tipo=request.form.get("tipo", "").strip() or None,
            ubicacion=request.form.get("ubicacion", "").strip() or None,
        )

        errores = equipo.validar()

        if errores:
            for error in errores:
                flash(error, "danger")
            return render_template("equipos/formulario.html", equipo=equipo)

        try:
            equipo_dao.guardar(equipo)
            flash(f"Equipo '{equipo.nombre}' creado correctamente.", "success")
            return redirect(url_for("equipos.listar"))
        except Exception as e:
            flash(f"Error al guardar: {str(e)}", "danger")
            return render_template("equipos/formulario.html", equipo=equipo)

    return render_template("equipos/formulario.html", equipo=None)


@bp_equipos.route("/<int:equipo_id>")
def detalle(equipo_id: int):
    equipo = equipo_dao.obtener_por_id(equipo_id)

    if not equipo:
        flash("Equipo no encontrado.", "warning")
        return redirect(url_for("equipos.listar"))

    historial = obtener_historial_equipo(equipo_id)

    return render_template(
        "equipos/detalle.html",
        equipo=equipo,
        historial=historial
    )


@bp_equipos.route("/<int:equipo_id>/baja", methods=["POST"])
def dar_de_baja(equipo_id: int):
    equipo = equipo_dao.obtener_por_id(equipo_id)

    if equipo:
        equipo_dao.dar_de_baja(equipo_id)
        flash(f"Equipo '{equipo.nombre}' dado de baja.", "info")
    else:
        flash("Equipo no encontrado.", "warning")

    return redirect(url_for("equipos.listar"))