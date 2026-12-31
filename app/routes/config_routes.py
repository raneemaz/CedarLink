"""Public, read-only runtime config for the frontend.

Currently just demo mode (see app/services/demo_mode.py): whether it is on,
and — only when it is — the accounts the login page offers. Nothing here is
a secret; the demo accounts and their shared password are published on
purpose (same as GlamFit's), and the flag itself is not sensitive.
"""

from flask import Blueprint, jsonify

from app.services.demo_mode import public_config

config_bp = Blueprint("config", __name__, url_prefix="/api")


@config_bp.route("/config", methods=["GET"])
def get_config():
    return jsonify(public_config()), 200
