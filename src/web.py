from decimal import Decimal, InvalidOperation
from threading import Lock

from flask import (
    Flask,
    current_app,
    redirect,
    render_template,
    request,
    url_for,
)

from varasto import Varasto


def _positive_number(value):
    try:
        number = Decimal(value)
    except (InvalidOperation, TypeError, ValueError):
        return None

    if not number.is_finite() or number <= 0:
        return None

    return number


def _render_page(error=None, status=200):
    return render_template(
        "index.html",
        warehouses=current_app.config["WAREHOUSES"],
        error=error,
    ), status


def index():
    return _render_page()


def create_warehouse():
    name = request.form.get("name", "").strip()
    capacity = _positive_number(request.form.get("capacity"))

    if not name:
        return _render_page("Varaston nimi ei saa olla tyhjä.", 400)
    if capacity is None:
        return _render_page("Tilavuuden on oltava positiivinen luku.", 400)

    current_app.config["WAREHOUSES"].append({
        "name": name,
        "inventory": Varasto(capacity),
        "lock": Lock(),
    })
    return redirect(url_for("index"), code=303)


def _apply_stock_change(inventory, lock, amount, action):
    with lock:
        if action == "add":
            if amount > inventory.paljonko_mahtuu():
                return "Määrä ylittää varaston vapaan tilavuuden."
            inventory.lisaa_varastoon(amount)
        else:
            if amount > inventory.saldo:
                return "Varastossa ei ole riittävästi tavaraa."
            inventory.ota_varastosta(amount)

    return None


def change_stock(warehouse_id, action):
    warehouses = current_app.config["WAREHOUSES"]
    if warehouse_id >= len(warehouses):
        return _render_page("Varastoa ei löytynyt.", 404)

    amount = _positive_number(request.form.get("amount"))
    if amount is None:
        return _render_page("Määrän on oltava positiivinen luku.", 400)

    warehouse = warehouses[warehouse_id]
    error = _apply_stock_change(
        warehouse["inventory"], warehouse["lock"], amount, action
    )
    if error:
        return _render_page(error, 400)
    return redirect(url_for("index"), code=303)


def add_stock(warehouse_id):
    return change_stock(warehouse_id, "add")


def withdraw_stock(warehouse_id):
    return change_stock(warehouse_id, "withdraw")


def create_app():
    app = Flask(__name__)
    app.config["WAREHOUSES"] = []
    app.add_url_rule("/", view_func=index)
    app.add_url_rule(
        "/warehouses",
        view_func=create_warehouse,
        methods=["POST"],
    )
    app.add_url_rule(
        "/warehouses/<int:warehouse_id>/add",
        view_func=add_stock,
        methods=["POST"],
    )
    app.add_url_rule(
        "/warehouses/<int:warehouse_id>/withdraw",
        view_func=withdraw_stock,
        methods=["POST"],
    )
    return app
