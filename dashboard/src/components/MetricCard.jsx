import React from 'react';

/**
 * MetricCard — A glassmorphism KPI card that displays a sensor
 * reading with icon, label, value, unit, and status badge.
 *
 * @param {Object} props
 * @param {string} props.icon - Emoji icon
 * @param {string} props.label - Metric label
 * @param {string|number} props.value - Metric value
 * @param {string} props.unit - Unit string
 * @param {string} props.status - "normal" | "warning" | "critical" | "on" | "off"
 * @param {string} props.variant - CSS modifier class: soil, temp, humidity, light, water, pump
 */
export default function MetricCard({ icon, label, value, unit, status, variant }) {
  const statusLabel = {
    normal: 'Normal',
    warning: 'Warning',
    critical: 'Critical',
    high: 'High',
    low: 'Low',
    on: 'Active',
    off: 'Inactive',
    ON: 'Active',
    OFF: 'Inactive',
  };

  const statusClass = {
    normal: 'status--normal',
    warning: 'status--warning',
    critical: 'status--critical',
    high: 'status--warning',
    low: 'status--warning',
    on: 'status--on',
    off: 'status--off',
    ON: 'status--on',
    OFF: 'status--off',
  };

  return (
    <div className={`metric-card metric-card--${variant}`}>
      <span className="metric-card__icon">{icon}</span>
      <div className="metric-card__label">{label}</div>
      <div className="metric-card__value">
        {value}
        <span className="metric-card__unit">{unit}</span>
      </div>
      <span className={`metric-card__status ${statusClass[status] || 'status--normal'}`}>
        {statusLabel[status] || status}
      </span>
    </div>
  );
}
