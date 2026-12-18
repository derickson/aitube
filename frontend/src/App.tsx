import { useState, useEffect, useCallback } from "react";
import { BrowserRouter, Routes, Route, NavLink } from "react-router-dom";

import { Timeline } from "./components/Timeline";
import { Search } from "./components/Search";
import { SearchExplain } from "./components/SearchExplain";
import { TopicFlow } from "./components/TopicFlow";
import { EmbeddingsView } from "./components/EmbeddingsView";
import { Prediction } from "./components/Prediction";
import { SubscriptionManager } from "./components/SubscriptionManager";
import { QuarantinePage } from "./components/QuarantinePage";
import { WatchTimePage } from "./components/WatchTimePage";
import { EngagementPage } from "./components/EngagementPage";
import { CategorySettingsPage } from "./components/CategorySettingsPage";
import { DetoxPage } from "./components/DetoxPage";
import { NoVideoSchedulePage } from "./components/NoVideoSchedulePage";
import { NotFound } from "./components/NotFound";
import { ThemeToggle } from "./theme/ThemeToggle";
import { SettingsMenu } from "./components/SettingsMenu";
import { getInitialTheme, applyTheme } from "./theme/theme";
import { DemoModeProvider, useDemoMode } from "./demo/DemoMode";
import { DetoxProvider, useDetox } from "./detox/Detox";
import type { Theme } from "./theme/theme";

function AppContent() {
  const [theme, setTheme] = useState<Theme>(getInitialTheme);
  const { demoMode, zenMode, noVideoMode } = useDemoMode();
  const { active: detoxActive } = useDetox();

  useEffect(() => {
    applyTheme(theme);
  }, [theme]);

  const handleToggle = useCallback((t: Theme) => setTheme(t), []);

  return (
    <>
      <header className="app-header">
        <img
          src="/aitube/images/logo.png"
          alt="AITube logo"
          className="app-logo"
          onClick={() => window.location.href = "/aitube/"}
        />
        <h1><span className="logo-ai">AI</span>Tube</h1>
        {demoMode && (
          <span className="demo-badge" title="Demo Mode: showing AI and Software content only">
            Demo
          </span>
        )}
        {zenMode && (
          <span className="demo-badge" title="Zen Mode: AI and Software content hidden">
            Zen
          </span>
        )}
        {detoxActive && (
          <NavLink to="/detox/" className="demo-badge" title="Dopamine Detox: videos won't play">
            Detox
          </NavLink>
        )}
        <nav>
          <NavLink to="/">Timeline</NavLink>
          <NavLink to="/search/">Search</NavLink>
          <NavLink to="/topic-flow/">Topic Flow</NavLink>
          <NavLink to="/embeddings/">Embeddings</NavLink>
          {/* Predictions are video-only, so there's nothing to show in No Video Mode. */}
          {!noVideoMode && <NavLink to="/prediction/">Prediction</NavLink>}
        </nav>
        <ThemeToggle theme={theme} onToggle={handleToggle} />
        <SettingsMenu />
      </header>
      <main>
        {/* Keyed on Demo/Zen/No Video Mode so flipping them remounts the current page,
            which refetches everything under the new scope. */}
        <Routes key={`${demoMode ? "demo" : zenMode ? "zen" : "full"}${noVideoMode ? "-novideo" : ""}`}>
          <Route path="/" element={<Timeline />} />
          <Route path="/search/" element={<Search />} />
          <Route path="/search-explain/" element={<SearchExplain />} />
          <Route path="/topic-flow/" element={<TopicFlow />} />
          <Route path="/embeddings/" element={<EmbeddingsView />} />
          <Route path="/prediction/" element={<Prediction />} />
          <Route path="/subscriptions/" element={<SubscriptionManager />} />
          <Route path="/add-content/" element={<SubscriptionManager />} />
          <Route path="/quarantine/" element={<QuarantinePage />} />
          <Route path="/watch-time/" element={<WatchTimePage />} />
          <Route path="/engagement/" element={<EngagementPage />} />
          <Route path="/category-settings/" element={<CategorySettingsPage />} />
          <Route path="/detox/" element={<DetoxPage />} />
          <Route path="/no-video-schedule/" element={<NoVideoSchedulePage />} />
          <Route path="*" element={<NotFound />} />
        </Routes>
      </main>
    </>
  );
}

export default function App() {
  return (
    <BrowserRouter basename="/aitube/">
      <DemoModeProvider>
        <DetoxProvider>
          <AppContent />
        </DetoxProvider>
      </DemoModeProvider>
    </BrowserRouter>
  );
}
