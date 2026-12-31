import { createContext, useContext, useEffect, useState } from "react";

import api from "../services/api";

const DemoModeContext = createContext({
  demoMode: false,
  demoAccounts: [],
  repoUrl: "",
  loaded: false,
});

export function DemoModeProvider({ children }) {
  const [state, setState] = useState({
    demoMode: false,
    demoAccounts: [],
    repoUrl: "",
    loaded: false,
  });

  useEffect(() => {
    let cancelled = false;

    api
      .get("/config")
      .then((response) => {
        if (cancelled) return;
        setState({
          demoMode: Boolean(response.data.demo_mode),
          demoAccounts: response.data.demo_accounts || [],
          repoUrl: response.data.repo_url || "",
          loaded: true,
        });
      })
      .catch(() => {
        // A normal (non-demo) deployment never has this fail in a way that
        // matters — demo_mode simply stays false, which is the behaviour
        // this whole feature is a no-op for anyway.
        if (!cancelled) {
          setState((previous) => ({ ...previous, loaded: true }));
        }
      });

    return () => {
      cancelled = true;
    };
  }, []);

  return (
    <DemoModeContext.Provider value={state}>
      {children}
    </DemoModeContext.Provider>
  );
}

export function useDemoMode() {
  return useContext(DemoModeContext);
}
