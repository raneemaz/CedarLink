import { useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { useTranslation, Trans } from "react-i18next";
import { toast } from "react-toastify";

import Card from "../../components/common/Card/Card";
import Input from "../../components/common/Input/Input";
import Button from "../../components/common/Button/Button";
import api from "../../services/api";
import { useDemoMode } from "../../context/DemoModeContext";

function Register() {
  const navigate = useNavigate();
  const { t } = useTranslation();
  const { demoMode } = useDemoMode();

  const [role, setRole] = useState("customer");
  const [firstName, setFirstName] = useState("");
  const [lastName, setLastName] = useState("");
  const [email, setEmail] = useState("");
  const [phone, setPhone] = useState("");
  const [password, setPassword] = useState("");
  const [confirmPassword, setConfirmPassword] = useState("");
  // Email is the only verification channel (SMS and WhatsApp were removed
  // in v1). The API still expects the field, so it is a constant rather
  // than a choice the customer has to make.
  const VERIFICATION_METHOD = "email";

  const [loading, setLoading] = useState(false);

  const handleRegister = async () => {
    if (
      !firstName ||
      !lastName ||
      !email ||
      !phone ||
      !password ||
      !confirmPassword
    ) {
      toast.error(t("register.errFillAll"));
      return;
    }

    if (password !== confirmPassword) {
      toast.error(t("register.errPasswordsMatch"));
      return;
    }

    try {
      setLoading(true);

      const response = await api.post("/auth/register", {
        first_name: firstName,
        last_name: lastName,
        email,
        phone,
        password,
        // The API's own allow-list is the real guard (customer | vendor only).
        role: role === "vendor" ? "vendor" : "customer",
        verification_method: VERIFICATION_METHOD,
      });

      if (!response.data?.challenge_token) {
        toast.error(t("register.errCantStart"));
        return;
      }

      sessionStorage.setItem(
        "registration_verification",
        JSON.stringify({
          challenge_token:
            response.data.challenge_token,
          method: response.data.method,
          email,
          phone,
          expires_at: response.data.expires_at,
        })
      );

      toast.success(
        response.data?.message || t("register.fallbackCodeSent"),
      );

      navigate("/register/verify");
    } catch (error) {
      console.error("Registration failed:", error);

      toast.error(
        error.response?.data?.message ||
          error.response?.data?.error ||
          t("register.errCantStart"),
      );
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-paper-sunken flex items-center justify-center px-4 py-10">
      <Card className="w-full max-w-lg">
        <h1 className="text-display font-bold text-center text-cedar">
          CedarLink
        </h1>

        <p className="text-center text-ink-muted mt-2 mb-8">
          {t("register.createAccount")}
        </p>

        {demoMode && (
          <p className="mb-6 rounded-control border border-line bg-info-subtle px-4 py-3 text-center text-small text-info">
            {t("demo.registerBlocked")}{" "}
            <Link to="/login" className="font-semibold underline hover:no-underline">
              {t("demo.loginPageLink")}
            </Link>
            .
          </p>
        )}

        {/* Account type — the first decision a new user makes */}
        <div className="mb-6">
          <p className="mb-3 block text-small font-medium text-ink-body">
            {t("register.whatBrings")}
          </p>

          <div className="grid grid-cols-2 gap-3">
            <button
              type="button"
              onClick={() => setRole("customer")}
              className={`rounded-card border-2 p-4 text-start transition ${
                role === "customer"
                  ? "border-cedar-ring bg-paper-sunken"
                  : "border-line hover:border-line-strong"
              }`}
            >
              <span className="block font-semibold text-ink">
                {t("register.iWantToShop")}
              </span>
              <span className="mt-1 block text-micro text-ink-muted">
                {t("register.iWantToShopDesc")}
              </span>
            </button>

            <button
              type="button"
              onClick={() => setRole("vendor")}
              className={`rounded-card border-2 p-4 text-start transition ${
                role === "vendor"
                  ? "border-cedar-ring bg-paper-sunken"
                  : "border-line hover:border-line-strong"
              }`}
            >
              <span className="block font-semibold text-ink">
                {t("register.iWantToSell")}
              </span>
              <span className="mt-1 block text-micro text-ink-muted">
                {t("register.iWantToSellDesc")}
              </span>
            </button>
          </div>

          {role === "vendor" && (
            <p className="mt-3 rounded-control bg-warning-subtle px-3 py-2 text-micro text-warning">
              {t("register.vendorApprovalNote")}
            </p>
          )}
        </div>

        <Input
          label={t("register.firstName")}
          name="first_name"
          autoComplete="given-name"
          type="text"
          placeholder={t("register.enterFirstName")}
          value={firstName}
          onChange={(e) =>
            setFirstName(e.target.value)
          }
        />

        <Input
          label={t("register.lastName")}
          name="last_name"
          autoComplete="family-name"
          type="text"
          placeholder={t("register.enterLastName")}
          value={lastName}
          onChange={(e) =>
            setLastName(e.target.value)
          }
        />

        <Input
          label={t("auth.email")}
          name="email"
          autoComplete="email"
          type="email"
          placeholder={t("auth.enterEmail")}
          value={email}
          onChange={(e) =>
            setEmail(e.target.value)
          }
        />

        <Input
          label={t("register.phone")}
          name="phone"
          autoComplete="tel"
          type="tel"
          placeholder={t("register.enterPhone")}
          value={phone}
          onChange={(e) =>
            setPhone(e.target.value)
          }
        />


        <Input
          label={t("auth.password")}
          name="password"
          type="password"
          autoComplete="new-password"
          placeholder={t("register.createPassword")}
          value={password}
          onChange={(e) =>
            setPassword(e.target.value)
          }
        />

        <Input
          label={t("register.confirmPassword")}
          name="confirm_password"
          autoComplete="new-password"
          type="password"
          placeholder={t("register.confirmPasswordPlaceholder")}
          value={confirmPassword}
          onChange={(e) =>
            setConfirmPassword(e.target.value)
          }
        />

        <p className="mt-6 text-center text-small text-ink-secondary">
          <Trans
            i18nKey="register.agreeToTerms"
            components={{
              terms: (
                <Link
                  to="/terms"
                  className="font-semibold text-cedar hover:underline"
                />
              ),
              privacy: (
                <Link
                  to="/privacy-policy"
                  className="font-semibold text-cedar hover:underline"
                />
              ),
            }}
          />
        </p>

        <Button
          className="mt-3 w-full cursor-pointer"
          onClick={handleRegister}
          disabled={loading || demoMode}
        >
          {loading ? t("register.creating") : t("register.submit")}
        </Button>

        <p className="text-center text-ink-secondary mt-6">
          {t("register.alreadyHaveAccount")}{" "}
          <Link
            to="/login"
            className="text-cedar cursor-pointer font-semibold hover:underline"
          >
            {t("register.login")}
          </Link>
        </p>
      </Card>
    </div>
  );
}

export default Register;