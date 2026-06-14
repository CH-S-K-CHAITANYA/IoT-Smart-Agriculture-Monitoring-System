import React from 'react';

/**
 * PumpTimeline — Visual timeline showing pump ON/OFF periods
 * as a colored bar strip with legend.
 *
 * @param {Object} props
 * @param {Array} props.data - Array of sensor reading objects.
 */
export default function PumpTimeline({ data }) {
  if (!data || data.length === 0) return null;

  const pumpOnCount = data.filter(r => r.pumpStatus === 'ON').length;
  const pumpOnPercent = ((pumpOnCount / data.length) * 100).toFixed(1);

  return (
    <div>
      {/* Timeline bar */}
      <div className="pump-timeline">
        {data.map((reading, index) => (
          <div
            key={`pump-${index}`}
            className={`pump-bar pump-bar--${reading.pumpStatus === 'ON' ? 'on' : 'off'}`}
            title={`${reading.timeLabel} — Pump ${reading.pumpStatus} | Soil: ${reading.soilMoisture}%`}
          />
        ))}
      </div>

      {/* Legend */}
      <div className="pump-legend">
        <div className="pump-legend__item">
          <div className="pump-legend__dot pump-legend__dot--on" />
          <span>Pump ON ({pumpOnCount} readings, {pumpOnPercent}%)</span>
        </div>
        <div className="pump-legend__item">
          <div className="pump-legend__dot pump-legend__dot--off" />
          <span>Pump OFF ({data.length - pumpOnCount} readings)</span>
        </div>
      </div>
    </div>
  );
}
