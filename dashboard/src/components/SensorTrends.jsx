import React from 'react';
import {
  AreaChart, Area, LineChart, Line,
  XAxis, YAxis, CartesianGrid, Tooltip, Legend,
  ResponsiveContainer, ReferenceLine,
} from 'recharts';

/**
 * SensorTrends — Multi-panel Recharts visualization showing
 * 24-hour trends for all sensors with threshold reference lines.
 *
 * @param {Object} props
 * @param {Array} props.data - Array of sensor reading objects.
 */
export default function SensorTrends({ data }) {
  if (!data || data.length === 0) return null;

  // Sample data for X axis readability (every 4th point)
  const chartData = data.filter((_, i) => i % 2 === 0);

  const tooltipStyle = {
    backgroundColor: '#16163a',
    border: '1px solid rgba(255,255,255,0.07)',
    borderRadius: '10px',
    fontSize: '0.78rem',
  };

  return (
    <div className="charts-row">
      {/* Soil Moisture */}
      <div className="chart-container">
        <div className="chart-container__title">💧 Soil Moisture (%)</div>
        <ResponsiveContainer width="100%" height={250}>
          <AreaChart data={chartData}>
            <defs>
              <linearGradient id="soilGrad" x1="0" y1="0" x2="0" y2="1">
                <stop offset="5%" stopColor="#8b5cf6" stopOpacity={0.3} />
                <stop offset="95%" stopColor="#8b5cf6" stopOpacity={0} />
              </linearGradient>
            </defs>
            <CartesianGrid strokeDasharray="3 3" stroke="rgba(255,255,255,0.04)" />
            <XAxis dataKey="timeLabel" tick={{ fontSize: 10 }} interval="preserveStartEnd" />
            <YAxis domain={[0, 100]} tick={{ fontSize: 10 }} />
            <Tooltip contentStyle={tooltipStyle} />
            <ReferenceLine y={30} stroke="#ef4444" strokeDasharray="6 3" label={{ value: 'Low (30%)', fill: '#ef4444', fontSize: 10, position: 'right' }} />
            <ReferenceLine y={70} stroke="#10b981" strokeDasharray="6 3" label={{ value: 'High (70%)', fill: '#10b981', fontSize: 10, position: 'right' }} />
            <Area
              type="monotone"
              dataKey="soilMoisture"
              stroke="#8b5cf6"
              strokeWidth={2}
              fill="url(#soilGrad)"
              name="Soil Moisture %"
              dot={false}
              animationDuration={1500}
            />
          </AreaChart>
        </ResponsiveContainer>
      </div>

      {/* Temperature */}
      <div className="chart-container">
        <div className="chart-container__title">🌡️ Temperature (°C)</div>
        <ResponsiveContainer width="100%" height={250}>
          <AreaChart data={chartData}>
            <defs>
              <linearGradient id="tempGrad" x1="0" y1="0" x2="0" y2="1">
                <stop offset="5%" stopColor="#ef4444" stopOpacity={0.3} />
                <stop offset="95%" stopColor="#ef4444" stopOpacity={0} />
              </linearGradient>
            </defs>
            <CartesianGrid strokeDasharray="3 3" stroke="rgba(255,255,255,0.04)" />
            <XAxis dataKey="timeLabel" tick={{ fontSize: 10 }} interval="preserveStartEnd" />
            <YAxis domain={[10, 50]} tick={{ fontSize: 10 }} />
            <Tooltip contentStyle={tooltipStyle} />
            <ReferenceLine y={38} stroke="#ef4444" strokeDasharray="6 3" label={{ value: 'High (38°C)', fill: '#ef4444', fontSize: 10, position: 'right' }} />
            <ReferenceLine y={15} stroke="#3b82f6" strokeDasharray="6 3" label={{ value: 'Low (15°C)', fill: '#3b82f6', fontSize: 10, position: 'right' }} />
            <Area
              type="monotone"
              dataKey="temperature"
              stroke="#ef4444"
              strokeWidth={2}
              fill="url(#tempGrad)"
              name="Temperature °C"
              dot={false}
              animationDuration={1500}
            />
          </AreaChart>
        </ResponsiveContainer>
      </div>

      {/* Humidity */}
      <div className="chart-container">
        <div className="chart-container__title">💦 Humidity (%)</div>
        <ResponsiveContainer width="100%" height={250}>
          <AreaChart data={chartData}>
            <defs>
              <linearGradient id="humGrad" x1="0" y1="0" x2="0" y2="1">
                <stop offset="5%" stopColor="#3b82f6" stopOpacity={0.3} />
                <stop offset="95%" stopColor="#3b82f6" stopOpacity={0} />
              </linearGradient>
            </defs>
            <CartesianGrid strokeDasharray="3 3" stroke="rgba(255,255,255,0.04)" />
            <XAxis dataKey="timeLabel" tick={{ fontSize: 10 }} interval="preserveStartEnd" />
            <YAxis domain={[0, 100]} tick={{ fontSize: 10 }} />
            <Tooltip contentStyle={tooltipStyle} />
            <ReferenceLine y={80} stroke="#ef4444" strokeDasharray="6 3" label={{ value: 'High (80%)', fill: '#ef4444', fontSize: 10, position: 'right' }} />
            <Area
              type="monotone"
              dataKey="humidity"
              stroke="#3b82f6"
              strokeWidth={2}
              fill="url(#humGrad)"
              name="Humidity %"
              dot={false}
              animationDuration={1500}
            />
          </AreaChart>
        </ResponsiveContainer>
      </div>

      {/* Light + Water Level */}
      <div className="chart-container">
        <div className="chart-container__title">☀️ Light Intensity &amp; 🚰 Water Level</div>
        <ResponsiveContainer width="100%" height={250}>
          <LineChart data={chartData}>
            <CartesianGrid strokeDasharray="3 3" stroke="rgba(255,255,255,0.04)" />
            <XAxis dataKey="timeLabel" tick={{ fontSize: 10 }} interval="preserveStartEnd" />
            <YAxis yAxisId="light" domain={[0, 1000]} tick={{ fontSize: 10 }} />
            <YAxis yAxisId="water" orientation="right" domain={[0, 100]} tick={{ fontSize: 10 }} />
            <Tooltip contentStyle={tooltipStyle} />
            <Legend />
            <Line
              yAxisId="light"
              type="monotone"
              dataKey="lightIntensity"
              stroke="#f59e0b"
              strokeWidth={2}
              name="Light (lux)"
              dot={false}
              animationDuration={1500}
            />
            <Line
              yAxisId="water"
              type="monotone"
              dataKey="waterLevel"
              stroke="#06b6d4"
              strokeWidth={2}
              strokeDasharray="8 4"
              name="Water Level (%)"
              dot={false}
              animationDuration={1500}
            />
          </LineChart>
        </ResponsiveContainer>
      </div>
    </div>
  );
}
