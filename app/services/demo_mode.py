"""Portfolio demo mode (``DEMO_MODE=true``).

CedarLink is not a running business — it is a portfolio piece. This mirrors
the pattern in the GlamFit repo's ``includes/core/demo.php``:

  * three seeded accounts (one per role) the login page offers with a
    "Use this account" button (see ``DEMO_ACCOUNTS`` and the README's
    "Demo accounts" section, which these are drawn from),
  * a flag that blocks anything that would spoil the shared data for the
    next visitor (``demo_block``), and
  * a daily reset back to the seed (``maybe_reset``, in
    ``app/services/demo_reset.py``).

Every check here is a no-op when ``DEMO_MODE`` is off, which is the default
everywhere, including in production — this module changes behaviour only on
the one deployment that explicitly opts in.
"""

from flask import current_app, jsonify

from app import seed_data

ADMIN_EMAIL = "admin@cedarlink.demo"
DEMO_PASSWORD = "Cedar!2026"  # nosec B105

# The three accounts highlighted in the README's "Start here" table — the
# ones a portfolio visitor is steered toward, not the full seeded roster.
DEMO_ACCOUNTS = (
    {
        "role": "admin",
        "label": "Admin",
        "email": ADMIN_EMAIL,
        "password": DEMO_PASSWORD,
        "about": (
            "Store approval queue, review moderation queue, "
            "platform coupons"
        ),
    },
    {
        "role": "vendor",
        "label": "Vendor",
        "email": seed_data.STORE_SPECS[0]["vendor_email"],
        "password": DEMO_PASSWORD,
        "about": (
            f"Run {seed_data.STORE_SPECS[0]['store']} — products, "
            "opening hours, announcements, coupons, incoming orders"
        ),
    },
    {
        "role": "customer",
        "label": "Customer",
        "email": seed_data.CUSTOMER_SPECS[0]["email"],
        "password": DEMO_PASSWORD,
        "about": (
            "Browse, cart across stores, check out, track orders, "
            "saved addresses and interests"
        ),
    },
)

# The handful of accounts the "skip the verification code" shortcut and the
# login cards apply to. Every other seeded vendor/customer still goes
# through the normal emailed code (printed to the server log, since
# MAIL_SUPPRESS_SEND is on in the demo).
DEMO_ACCOUNT_EMAILS = frozenset(account["email"] for account in DEMO_ACCOUNTS)


def is_demo_mode():
    return bool(current_app.config.get("DEMO_MODE"))


def demo_guard(action):
    """``_admin_guard``-style helper (see ``app/routes/admin_routes.py``):
    a ready-made 403 response if ``action`` is blocked by demo mode, else
    ``None``. Callers return it verbatim:

        guard = demo_guard("Registration")
        if guard:
            return guard

    ``action`` reads naturally as the start of a sentence.
    """
    if not is_demo_mode():
        return None

    return jsonify({
        "message": (
            f"{action} is turned off in this portfolio demo, so the next "
            "visitor sees the same data. Try one of the demo accounts "
            "on the login page instead."
        )
    }), 403


def is_demo_account(email):
    return bool(email) and email.strip().lower() in DEMO_ACCOUNT_EMAILS


def public_config():
    """The shape served at ``GET /api/config``."""
    demo_mode = is_demo_mode()

    return {
        "demo_mode": demo_mode,
        "demo_accounts": (
            [dict(account) for account in DEMO_ACCOUNTS] if demo_mode else []
        ),
        "repo_url": current_app.config.get("DEMO_REPO_URL"),
    }
