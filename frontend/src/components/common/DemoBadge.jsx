import { useState } from "react";
import { useTranslation } from "react-i18next";

import { useDemoMode } from "../../context/DemoModeContext";

/**
 * "Portfolio demo, data resets daily" — shown app-wide while DEMO_MODE is
 * on (see app/services/demo_mode.py), same spirit as GlamFit's
 * demo_inject_badge(). A no-op render on every other deployment.
 */
function DemoBadge() {
  const { t } = useTranslation();
  const { demoMode, repoUrl } = useDemoMode();
  const [dismissed, setDismissed] = useState(false);

  if (!demoMode || dismissed) {
    return null;
  }

  return (
    <div className="fixed inset-x-0 bottom-0 z-50 border-t border-line bg-info-subtle">
      <div className="mx-auto flex max-w-screen-2xl flex-wrap items-center justify-center gap-x-3 gap-y-1 px-4 py-2 text-small text-info">
        <span>
          <strong className="font-semibold">{t("demo.badgeTitle")}</strong>
          {" "}
          {t("demo.badgeBody")}
        </span>

        {repoUrl && (
          <a
            href={repoUrl}
            target="_blank"
            rel="noopener noreferrer"
            className="font-semibold underline hover:no-underline"
          >
            {t("demo.badgeRepoLink")}
          </a>
        )}

        <button
          type="button"
          onClick={() => setDismissed(true)}
          aria-label={t("demo.badgeDismiss")}
          className="ml-1 text-ink-muted hover:text-ink"
        >
          &times;
        </button>
      </div>
    </div>
  );
}

export default DemoBadge;
