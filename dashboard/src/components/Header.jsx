import React from 'react';

/**
 * Header component — Dashboard banner with gradient title,
 * system status badges, and animated glow background.
 */
export default function Header({ stats }) {
  return (
    <header className="header">
      <h1 className="header__title">🌾 Smart Agriculture Monitor</h1>
      <p className="header__subtitle">
        IoT-Enabled Real-Time Agricultural Monitoring &amp; Irrigation Control System
      </p>
      <div className="header__badges">
        <span className="header__badge header__badge--live">
          System Active
        </span>
        <span className="header__badge header__badge--sensors">
          📡 5 Sensors Online
        </span>
        <span className="header__badge header__badge--readings">
          📊 {stats?.totalReadings || 144} Readings
        </span>
      </div>
    </header>
  );
}
