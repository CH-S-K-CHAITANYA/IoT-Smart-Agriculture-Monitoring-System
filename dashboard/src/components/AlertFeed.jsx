import React from 'react';

/**
 * AlertFeed — Scrollable list of alert notifications with
 * severity color coding, timestamps, and hover animations.
 *
 * @param {Object} props
 * @param {Array} props.data - Array of sensor reading objects.
 * @param {number} props.maxAlerts - Maximum alerts to display (default 15).
 */
export default function AlertFeed({ data, maxAlerts = 15 }) {
  if (!data || data.length === 0) {
    return <div className="alert-empty">✅ No alerts — all sensors within normal range!</div>;
  }

  // Filter readings that have alerts
  const alertReadings = data
    .filter(r => r.alerts !== 'None' && r.alertCount > 0)
    .slice(-maxAlerts)
    .reverse(); // Most recent first

  if (alertReadings.length === 0) {
    return <div className="alert-empty">✅ No alerts — all sensors within normal range!</div>;
  }

  return (
    <div className="alert-feed">
      {alertReadings.map((reading, index) => {
        // Determine severity from alert content
        let severity = 'warning';
        const alertText = reading.alerts.toLowerCase();
        if (alertText.includes('critical') || reading.severity === 'critical') {
          severity = 'critical';
        } else if (
          alertText.includes('low soil') ||
          alertText.includes('high temp') ||
          alertText.includes('low water')
        ) {
          severity = 'warning';
        } else {
          severity = 'info';
        }

        const severityIcons = {
          critical: '🚨',
          warning: '⚡',
          info: 'ℹ️',
        };

        return (
          <div
            key={`alert-${index}-${reading.timestamp}`}
            className={`alert-item alert-item--${severity}`}
          >
            <div className="alert-item__header">
              <span className={`alert-item__severity alert-item__severity--${severity}`}>
                {severityIcons[severity]} {severity}
              </span>
              <span className="alert-item__time">{reading.timestamp}</span>
            </div>
            <div className="alert-item__message">{reading.alerts}</div>
          </div>
        );
      })}
    </div>
  );
}
