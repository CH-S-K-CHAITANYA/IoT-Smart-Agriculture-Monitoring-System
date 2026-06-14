import React from 'react';

/**
 * DataTable — Styled data table showing raw sensor readings
 * with pump status highlighting and alternating row styles.
 *
 * @param {Object} props
 * @param {Array} props.data - Array of sensor reading objects.
 * @param {number} props.maxRows - Maximum rows to display (default 50).
 */
export default function DataTable({ data, maxRows = 50 }) {
  if (!data || data.length === 0) return null;

  // Show latest readings first, limited to maxRows
  const tableData = [...data].reverse().slice(0, maxRows);

  return (
    <div className="data-table-wrap" style={{ maxHeight: '500px', overflowY: 'auto' }}>
      <table className="data-table">
        <thead>
          <tr>
            <th>Time</th>
            <th>Soil %</th>
            <th>Temp °C</th>
            <th>Humidity %</th>
            <th>Light (lux)</th>
            <th>Water %</th>
            <th>Pump</th>
            <th>Alerts</th>
          </tr>
        </thead>
        <tbody>
          {tableData.map((row, index) => (
            <tr key={`row-${index}`}>
              <td style={{ fontFamily: 'var(--font-mono)', fontSize: '0.75rem' }}>
                {row.timeLabel || row.timestamp}
              </td>
              <td style={{ color: row.soilMoisture < 30 ? '#ef4444' : '#e8ecf1' }}>
                {row.soilMoisture}
              </td>
              <td style={{ color: row.temperature > 38 ? '#ef4444' : '#e8ecf1' }}>
                {row.temperature}
              </td>
              <td style={{ color: row.humidity > 80 ? '#f59e0b' : '#e8ecf1' }}>
                {row.humidity}
              </td>
              <td>{row.lightIntensity}</td>
              <td style={{ color: row.waterLevel < 20 ? '#ef4444' : '#e8ecf1' }}>
                {row.waterLevel}
              </td>
              <td>
                <span className={row.pumpStatus === 'ON' ? 'pump-on' : 'pump-off'}>
                  {row.pumpStatus === 'ON' ? '🟢 ON' : '🔴 OFF'}
                </span>
              </td>
              <td style={{
                fontSize: '0.75rem',
                color: row.alerts !== 'None' ? '#f59e0b' : '#5a6a80',
                maxWidth: '200px',
                overflow: 'hidden',
                textOverflow: 'ellipsis',
                whiteSpace: 'nowrap',
              }}>
                {row.alerts}
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
