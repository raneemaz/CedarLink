"""Portfolio demo mode (DEMO_MODE) — docs/decisions/0037-portfolio-demo-mode.md.

Covers: GET /api/config reports the flag correctly; the three highlighted
demo accounts skip the 2FA challenge only while the flag is on; every
action demo_guard() protects is blocked while it is on and unaffected
while it is off (the default, and every other test in the suite already
proves "off" is a no-op end to end).
"""

import pytest

from app.services.demo_mode import DEMO_ACCOUNTS

CONFIG_URL = "/api/config"
LOGIN_URL = "/api/auth/login"
REGISTER_URL = "/api/auth/register"
PASSWORD_RESET_REQUEST_URL = "/api/auth/password-reset/request"
PASSWORD_RESET_CONFIRM_URL = "/api/auth/password-reset/confirm"

DEMO_PASSWORD = "Cedar!2026"  # nosec B105


@pytest.fixture()
def demo_mode(app):
    app.config["DEMO_MODE"] = True
    yield
    app.config["DEMO_MODE"] = False


def _login(client, email, password=DEMO_PASSWORD):
    return client.post(LOGIN_URL, json={"email": email, "password": password})


# --------------------------------------------------------------------------- #
# GET /api/config
# --------------------------------------------------------------------------- #

def test_config_reports_demo_mode_off_by_default(client):
    response = client.get(CONFIG_URL)

    assert response.status_code == 200
    body = response.get_json()
    assert body["demo_mode"] is False
    assert body["demo_accounts"] == []


def test_config_lists_the_three_demo_accounts_when_on(client, demo_mode):
    response = client.get(CONFIG_URL)

    assert response.status_code == 200
    body = response.get_json()
    assert body["demo_mode"] is True

    emails = {account["email"] for account in body["demo_accounts"]}
    assert emails == {account["email"] for account in DEMO_ACCOUNTS}
    assert all(account["password"] for account in body["demo_accounts"])
    assert body["repo_url"]


# --------------------------------------------------------------------------- #
# Login: the 2FA skip applies only to the highlighted accounts, only
# while DEMO_MODE is on.
# --------------------------------------------------------------------------- #

def test_demo_account_skips_two_factor_when_demo_mode_on(
    client, make_user, demo_mode
):
    admin_email = next(
        a["email"] for a in DEMO_ACCOUNTS if a["role"] == "admin"
    )
    make_user("admin", email=admin_email, password=DEMO_PASSWORD)

    response = _login(client, admin_email)

    assert response.status_code == 200
    body = response.get_json()
    assert "access_token" in body
    assert "verification_required" not in body


def test_demo_account_still_requires_two_factor_when_demo_mode_off(
    client, make_user
):
    admin_email = next(
        a["email"] for a in DEMO_ACCOUNTS if a["role"] == "admin"
    )
    make_user("admin", email=admin_email, password=DEMO_PASSWORD)

    response = _login(client, admin_email)

    assert response.status_code == 202
    assert response.get_json()["verification_required"] is True


def test_non_demo_account_still_requires_two_factor_when_demo_mode_on(
    client, customer, demo_mode
):
    response = _login(
        client, customer.email, customer.plain_password
    )

    assert response.status_code == 202
    assert response.get_json()["verification_required"] is True


# --------------------------------------------------------------------------- #
# Everything demo_guard() protects
# --------------------------------------------------------------------------- #

def test_registration_is_blocked_when_demo_mode_on(client, demo_mode):
    response = client.post(
        REGISTER_URL,
        json={
            "first_name": "New",
            "last_name": "Visitor",
            "email": "visitor@test.local",
            "password": "Passw0rd!",
            "phone": "+961 3 000 000",
            "role": "customer",
            "verification_method": "email",
        },
    )

    assert response.status_code == 403
    assert "message" in response.get_json()


def test_registration_works_when_demo_mode_off(client):
    response = client.post(
        REGISTER_URL,
        json={
            "first_name": "New",
            "last_name": "Visitor",
            "email": "visitor2@test.local",
            "password": "Passw0rd!",
            "phone": "+961 3 000 001",
            "role": "customer",
            "verification_method": "email",
        },
    )

    assert response.status_code == 201


def test_password_reset_request_is_blocked_when_demo_mode_on(
    client, customer, demo_mode
):
    response = client.post(
        PASSWORD_RESET_REQUEST_URL, json={"email": customer.email}
    )

    assert response.status_code == 403


def test_password_reset_confirm_is_blocked_when_demo_mode_on(
    client, demo_mode
):
    response = client.post(
        PASSWORD_RESET_CONFIRM_URL,
        json={
            "challenge_token": "anything",
            "code": "000000",
            "new_password": "Brand-New-Passw0rd",
        },
    )

    assert response.status_code == 403


def test_change_password_is_blocked_when_demo_mode_on(
    client, auth, customer, demo_mode
):
    response = client.put(
        f"/api/users/{customer.id}/password",
        json={
            "current_password": customer.plain_password,
            "new_password": "Brand-New-Passw0rd",
            "confirm_password": "Brand-New-Passw0rd",
        },
        headers=auth(customer),
    )

    assert response.status_code == 403


def test_email_change_is_blocked_when_demo_mode_on(
    client, auth, customer, demo_mode
):
    response = client.put(
        f"/api/users/{customer.id}",
        json={
            "first_name": customer.first_name,
            "last_name": customer.last_name,
            "email": "changed@test.local",
            "phone": customer.phone,
        },
        headers=auth(customer),
    )

    assert response.status_code == 403


def test_profile_update_without_an_email_change_is_not_blocked(
    client, auth, customer, demo_mode
):
    """demo_guard only fires on an actual email change (ADR 0037)."""
    response = client.put(
        f"/api/users/{customer.id}",
        json={
            "first_name": "Still",
            "last_name": "Allowed",
            "email": customer.email,
            "phone": customer.phone,
        },
        headers=auth(customer),
    )

    assert response.status_code == 200


def test_two_factor_setup_is_blocked_when_demo_mode_on(
    client, auth, customer, demo_mode
):
    response = client.post(
        f"/api/users/{customer.id}/2fa/setup",
        json={"method": "email"},
        headers=auth(customer),
    )

    assert response.status_code == 403


def test_deactivate_account_is_blocked_when_demo_mode_on(
    client, auth, customer, demo_mode
):
    response = client.post(
        f"/api/users/{customer.id}/deactivate",
        json={"current_password": customer.plain_password},
        headers=auth(customer),
    )

    assert response.status_code == 403


def test_delete_account_is_blocked_when_demo_mode_on(
    client, auth, customer, demo_mode
):
    response = client.delete(
        f"/api/users/{customer.id}",
        json={"current_password": customer.plain_password},
        headers=auth(customer),
    )

    assert response.status_code == 403


def test_product_image_upload_is_blocked_when_demo_mode_on(
    client, auth, product, demo_mode
):
    vendor = product.store.owner

    response = client.post(
        f"/api/products/{product.id}/images",
        headers=auth(vendor),
    )

    assert response.status_code == 403


def test_admin_suspend_user_is_blocked_when_demo_mode_on(
    client, auth, admin, customer, demo_mode
):
    response = client.patch(
        f"/api/admin/users/{customer.id}/suspend",
        headers=auth(admin),
    )

    assert response.status_code == 403


def test_admin_delete_store_is_blocked_when_demo_mode_on(
    client, auth, admin, store, demo_mode
):
    response = client.delete(
        f"/api/admin/stores/{store.id}",
        headers=auth(admin),
    )

    assert response.status_code == 403
