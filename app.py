from flask import Flask, render_template, request, flash
from typing import Dict, Optional, Any

app = Flask(__name__)
# ¡MUY IMPORTANTE! Cambia esto por una clave segura (usa variables de entorno en producción)
app.secret_key = "cambia_esta_clave_por_algo_muy_seguro_2026_antioquia"

def parse_positive_int(value: str, field_name: str) -> int:
    """Convierte a entero > 0. Lanza ValueError con mensaje claro."""
    if not value or not value.strip():
        raise ValueError(f"{field_name} es un campo obligatorio.")
    try:
        parsed = int(value.strip())
    except (TypeError, ValueError):
        raise ValueError(f"{field_name} debe ser un número entero válido (sin decimales ni letras).")
    if parsed <= 0:
        raise ValueError(f"{field_name} debe ser mayor a 0.")
    return parsed


def parse_non_negative_float(value: str, field_name: str) -> float:
    """Convierte a float ≥ 0. Soporta coma y punto decimal (común en Colombia)."""
    if not value or not value.strip():
        raise ValueError(f"{field_name} es un campo obligatorio.")
    # Reemplazamos coma por punto (usuarios colombianos suelen usar coma)
    cleaned = value.strip().replace(",", ".")
    try:
        parsed = float(cleaned)
    except (TypeError, ValueError):
        raise ValueError(f"{field_name} debe ser un número válido (puede usar coma o punto decimal).")
    if parsed < 0:
        raise ValueError(f"{field_name} no puede ser negativo.")
    return parsed


@app.route("/", methods=["GET", "POST"])
def index():
    resultado: Optional[Dict[str, Any]] = None
    form_data = {
        "num_vacas": "",
        "litros_por_vaca": "",
        "precio_por_litro": "",
        "gastos_diarios": "",
    }

    if request.method == "POST":
        # Capturamos y limpiamos los datos del formulario
        form_data = {k: request.form.get(k, "").strip() for k in form_data.keys()}

        try:
            num_vacas = parse_positive_int(form_data["num_vacas"], "Número de vacas")
            litros_por_vaca = parse_non_negative_float(form_data["litros_por_vaca"], "Litros por vaca al día")
            precio_por_litro = parse_non_negative_float(form_data["precio_por_litro"], "Precio por litro ($)")
            gastos_diarios = parse_non_negative_float(form_data["gastos_diarios"], "Gastos diarios ($)")

            # Cálculos (redondeamos a 2 decimales para presentación limpia)
            produccion_total = round(num_vacas * litros_por_vaca, 2)
            ingresos = round(produccion_total * precio_por_litro, 0)      # Ingresos suelen mostrarse sin decimales
            ganancia = round(ingresos - gastos_diarios, 0)

            resultado = {
                "produccion_total": produccion_total,
                "ingresos": ingresos,
                "ganancia": ganancia,
            }

            # Mensaje amigable según resultado (usando flash)
            if ganancia >= 0:
                flash("¡Buen trabajo! La operación es rentable hoy.", "success")
            else:
                flash("La operación muestra pérdida. Revisa costos o precio de venta.", "warning")

        except ValueError as e:
            flash(str(e), "error")
            # Mantenemos el error también en resultado para compatibilidad con tu HTML actual
            resultado = {"error": str(e)}
        except Exception as exc:
            # En producción: registra el error (app.logger.error(...))
            flash("Ocurrió un error inesperado. Intenta nuevamente.", "error")
            resultado = {"error": "Error interno al procesar los datos."}

    return render_template(
        "index.html",
        resultado=resultado,
        form_data=form_data,
    )


if __name__ == "__main__":
    app.run(
        debug=True,
        host="0.0.0.0",       # Permite acceso desde celular/red local (útil en finca)
        port=5000
    )