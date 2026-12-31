import Card from "../../components/common/Card/Card";
import Input from "../../components/common/Input/Input";
import Button from "../../components/common/Button/Button";
import { useState } from "react";
import { useNavigate, Link } from "react-router-dom";
import { useTranslation } from "react-i18next";
import { toast } from "react-toastify";

import api from "../../services/api";
import { useAuth } from "../../context/AuthContext";
import { useDemoMode } from "../../context/DemoModeContext";

function Login() {
  const { t } = useTranslation();
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");

  const [twoFactorRequired, setTwoFactorRequired] = useState(false);
  const [challengeToken, setChallengeToken] = useState("");
  const [challengeMethod, setChallengeMethod] = useState("");
  const [verificationCode, setVerificationCode] = useState("");
  const [useRecoveryCode, setUseRecoveryCode] = useState(false);

  const [loading, setLoading] = useState(false);
  const [resending, setResending] = useState(false);

  const [deactivated, setDeactivated] = useState(false);
  const [reactivating, setReactivating] = useState(false);

  const navigate = useNavigate();
  const { login } = useAuth();
  const { demoMode, demoAccounts } = useDemoMode();

  const redirectUser = (user) => {
    if (!user) {
      navigate("/");
      return;
    }

    if (user.role === "admin") {
      navigate("/admin");
    } else if (user.role === "vendor") {
      navigate("/vendor/store");
    } else {
      navigate("/");
    }
  };

  const handleLogin = async (overrideEmail, overridePassword) => {
    const loginEmail = overrideEmail ?? email;
    const loginPassword = overridePassword ?? password;

    if (!loginEmail || !loginPassword) {
      toast.error(t("login.errEnterBoth"));
      return;
    }

    try {
      setLoading(true);
      setDeactivated(false);

      const response = await api.post("/auth/login", {
        email: loginEmail,
        password: loginPassword,
      });

      if (response.data.verification_required) {
        setChallengeToken(response.data.challenge_token);
        setChallengeMethod(response.data.method);
        setTwoFactorRequired(true);

        toast.info(t("login.infoVerificationRequired"));
        return;
      }

      const userData = response.data.user || response.data;
      const accessToken = response.data.access_token || response.data.token;
      const refreshToken = response.data.refresh_token || null;

      if (!userData) {
        toast.error(t("login.errUserInfoMissing"));
        return;
      }

      login(userData, accessToken, refreshToken);

      toast.success(t("login.toastSuccess"));
      redirectUser(userData);
    } catch (error) {
      if (error.response?.data?.account_deactivated) {
        setDeactivated(true);
        toast.info(
          error.response.data.message || t("login.deactivatedTitle"),
        );
        return;
      }

      toast.error(
        error.response?.data?.message ||
          error.message ||
          t("login.fallbackFailed"),
      );
    } finally {
      setLoading(false);
    }
  };

  const handleDemoLogin = (account) => {
    setEmail(account.email);
    setPassword(account.password);
    handleLogin(account.email, account.password);
  };

  const handleReactivate = async () => {
    setReactivating(true);
    try {
      const response = await api.post("/auth/reactivate", {
        email,
        password,
      });
      toast.success(
        response.data?.message || t("login.reactivatedFallback"),
      );
      setDeactivated(false);
      await handleLogin();
    } catch (error) {
      toast.error(
        error.response?.data?.message || t("login.reactivateError"),
      );
    } finally {
      setReactivating(false);
    }
  };

  const handleVerifyTwoFactor = async () => {
    if (!verificationCode) {
      toast.error(
        useRecoveryCode
          ? t("login.errEnterRecovery")
          : t("login.errEnterCode"),
      );
      return;
    }

    try {
      setLoading(true);

      const response = await api.post("/auth/2fa/verify", {
        challenge_token: challengeToken,
        code: verificationCode,
        use_recovery_code: useRecoveryCode,
      });

      const userData = response.data.user || response.data;
      const accessToken = response.data.access_token || response.data.token;
      const refreshToken = response.data.refresh_token || null;

      if (!userData) {
        toast.error(t("login.errVerifyUserInfoMissing"));
        return;
      }

      login(userData, accessToken, refreshToken);

      toast.success(t("login.toastVerifySuccess"));
      redirectUser(userData);
    } catch (error) {
      toast.error(
        error.response?.data?.message ||
          error.message ||
          t("login.fallbackVerifyFailed"),
      );
    } finally {
      setLoading(false);
    }
  };

  const handleResendCode = async () => {
    if (!challengeToken) {
      toast.error(t("login.errSessionMissing"));
      return;
    }

    try {
      setResending(true);

      const response = await api.post("/auth/2fa/resend", {
        challenge_token: challengeToken,
      });

      if (response.data.challenge_token) {
        setChallengeToken(response.data.challenge_token);
      }

      toast.success(response.data.message || t("login.fallbackResend"));
    } catch (error) {
      toast.error(
        error.response?.data?.message ||
          error.message ||
          t("login.fallbackResend"),
      );
    } finally {
      setResending(false);
    }
  };

  const handleBackToLogin = () => {
    setTwoFactorRequired(false);
    setChallengeToken("");
    setChallengeMethod("");
    setVerificationCode("");
    setUseRecoveryCode(false);
  };

  // "totp" means an authenticator app: the code is generated on the
  // device, so there is nothing to resend and nothing to check an inbox
  // for. Anything else is a delivered code (currently email).
  const isAuthenticatorChallenge = challengeMethod === "totp";

  if (twoFactorRequired) {
    return (
      <main className="min-h-screen bg-paper-sunken flex items-center justify-center px-4 py-8">
        <Card className="w-full max-w-md p-6 sm:p-8">
          <h1 className="text-title sm:text-title font-bold text-center text-cedar">
            {t("auth.twoFactorTitle")}
          </h1>

          <p className="text-center text-small text-ink-muted mt-2 mb-6">
            {useRecoveryCode
              ? t("login.promptRecovery")
              : isAuthenticatorChallenge
                ? t("login.promptCodeTotp")
                : t("login.promptCode")}
          </p>

          <Input
            label={
              useRecoveryCode
                ? t("auth.recoveryCode")
                : t("auth.verificationCode")
            }
            type="text"
            name="verificationCode"
            autoComplete="one-time-code"
            placeholder={
              useRecoveryCode
                ? t("auth.enterRecoveryCode")
                : t("auth.enterVerificationCode")
            }
            value={verificationCode}
            onChange={(e) => setVerificationCode(e.target.value)}
          />

          <Button
            className="w-full cursor-pointer mt-2"
            onClick={handleVerifyTwoFactor}
            disabled={loading}
          >
            {loading ? t("auth.verifying") : t("auth.verify")}
          </Button>

          {!useRecoveryCode && !isAuthenticatorChallenge && (
            <button
              type="button"
              onClick={handleResendCode}
              disabled={resending}
              className="w-full mt-4 text-small text-cedar font-semibold hover:underline disabled:opacity-50"
            >
              {resending ? t("auth.sending") : t("auth.resendCode")}
            </button>
          )}

          <button
            type="button"
            onClick={() => {
              setVerificationCode("");
              setUseRecoveryCode(!useRecoveryCode);
            }}
            className="w-full mt-3 text-small text-ink-secondary hover:underline"
          >
            {useRecoveryCode
              ? t("login.useCodeInstead")
              : t("login.useRecoveryInstead")}
          </button>

          <button
            type="button"
            onClick={handleBackToLogin}
            className="w-full mt-5 text-small text-ink-muted hover:underline"
          >
            {t("auth.backToLogin")}
          </button>
        </Card>
      </main>
    );
  }

  return (
    <main className="min-h-screen bg-paper-sunken flex items-center justify-center px-4 py-8">
      <Card className="w-full max-w-md p-6 sm:p-8">
        <h1 className="text-title sm:text-display font-bold text-center text-cedar">
          CedarLink
        </h1>

        <p className="text-center text-small text-ink-muted mt-1 mb-6">
          {t("auth.appTagline")}
        </p>

        <Input
          label={t("auth.email")}
          type="email"
          name="email"
          autoComplete="username"
          placeholder={t("auth.enterEmail")}
          value={email}
          onChange={(e) => setEmail(e.target.value)}
        />

        <Input
          label={t("auth.password")}
          type="password"
          name="password"
          autoComplete="current-password"
          placeholder={t("auth.enterPassword")}
          value={password}
          onChange={(e) => setPassword(e.target.value)}
        />

        <Button
          className="w-full cursor-pointer mt-2"
          onClick={() => handleLogin()}
          disabled={loading || reactivating}
        >
          {loading ? t("login.loggingIn") : t("login.button")}
        </Button>

        <p className="text-center text-small mt-3">
          <Link
            to="/forgot-password"
            className="text-cedar cursor-pointer font-semibold hover:underline"
          >
            {t("login.forgotPassword")}
          </Link>
        </p>

        {demoMode && demoAccounts.length > 0 && (
          <div className="mt-6 rounded-control border border-line bg-paper-sunken p-4">
            <p className="text-center text-small font-semibold text-ink-secondary">
              {t("demo.loginTitle")}
            </p>

            <div className="mt-3 flex flex-col gap-2">
              {demoAccounts.map((account) => (
                <button
                  key={account.email}
                  type="button"
                  onClick={() => handleDemoLogin(account)}
                  disabled={loading}
                  aria-label={t("demo.useAccountAria", {
                    role: account.label,
                  })}
                  className="flex items-center justify-between gap-3 rounded-control border border-line bg-paper-raised px-4 py-2.5 text-start transition hover:border-cedar disabled:cursor-not-allowed disabled:opacity-60"
                >
                  <span>
                    <span className="block text-small font-semibold text-ink">
                      {account.label}
                    </span>
                    <span className="block text-small text-ink-muted">
                      {account.about}
                    </span>
                  </span>

                  <span className="shrink-0 rounded-pill bg-cedar px-3 py-1.5 text-small font-semibold text-on-cedar">
                    {t("demo.useAccount")}
                  </span>
                </button>
              ))}
            </div>
          </div>
        )}

        {deactivated && (
          <div className="mt-4 rounded-control border border-warning-border bg-warning-subtle p-4 text-small">
            <p className="font-medium text-warning">
              {t("login.deactivatedTitle")}
            </p>
            <p className="mt-1 text-warning-muted">
              {t("login.deactivatedBody")}
            </p>
            <button
              type="button"
              onClick={handleReactivate}
              disabled={reactivating}
              className="mt-3 cursor-pointer rounded-control bg-warning-muted px-4 py-2 text-small font-semibold text-on-warning transition hover:bg-warning-muted disabled:opacity-60"
            >
              {reactivating
                ? t("login.reactivating")
                : t("login.reactivate")}
            </button>
          </div>
        )}

        <p className="text-center text-small text-ink-secondary mt-5">
          {t("login.noAccount")}{" "}
          <Link
            to="/register"
            className="text-cedar cursor-pointer font-semibold hover:underline"
          >
            {t("login.register")}
          </Link>
        </p>
      </Card>
    </main>
  );
}

export default Login;
