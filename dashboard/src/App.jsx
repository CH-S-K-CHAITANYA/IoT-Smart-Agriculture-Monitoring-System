import React, { useState, useEffect, useMemo } from 'react';
import Header from './components/Header.jsx';
import MetricCard from './components/MetricCard.jsx';
import GaugeChart from './components/GaugeChart.jsx';
import SensorTrends from './components/SensorTrends.jsx';
import AlertFeed from './components/AlertFeed.jsx';
import PumpTimeline from './components/PumpTimeline.jsx';
import DataTable from './components/DataTable.jsx';
import {
  generateSensorData,
  generateNextReading,
  evaluateThresholds,
  computeStats,
} from './utils/sensorSimulator.js';

/**
 * App — Root component for the Smart Agriculture Dashboard.
 *
 * Orchestrates all child components, manages view state,
 * and provides simulated sensor data.
 */
export default function App() {
  // State for simulated sensor data
  const [sensorData, setSensorData] = useState(() => generateSensorData());

  // Simulate a real-time data feed by generating a new reading every 2 seconds
  useEffect(() => {
    const intervalId = setInterval(() => {
      setSensorData(prevData => {
        const lastReading = prevData[prevData.length - 1];
        const nextReading = generateNextReading(lastReading);
        
        // Append new reading and keep maximum 144 items (24 hours of 10-minute intervals)
        const newData = [...prevData, nextReading];
        if (newData.length > 144) {
          return newData.slice(newData.length - 144);
        }
        return newData;
      });
    }, 2000);

    return () => clearInterval(intervalId);
  }, []);
  const stats = useMemo(() => computeStats(sensorData), [sensorData]);
  const latest = sensorData[sensorData.length - 1];
  const thresholds = evaluateThresholds(latest);

  // View state
  const [activeView, setActiveView] = useState('dashboard');

  const views = [
    { id: 'dashboard', label: '📊 Dashboard' },
    { id: 'trends', label: '📈 Trends' },
    { id: 'alerts', label: '🚨 Alerts' },
    { id: 'data', label: '📋 Raw Data' },
  ];

  return (
    <div className="app">
      {/* ========== HEADER ========== */}
      <Header stats={stats} />

      {/* ========== VIEW TABS ========== */}
      <div className="view-tabs">
        {views.map(view => (
          <button
            key={view.id}
            className={`view-tab ${activeView === view.id ? 'view-tab--active' : ''}`}
            onClick={() => setActiveView(view.id)}
          >
            {view.label}
          </button>
        ))}
      </div>

      {/* ========== DASHBOARD VIEW ========== */}
      {activeView === 'dashboard' && (
        <>
          {/* KPI Metric Cards */}
          <div className="section-title">
            <span className="section-title__icon">📡</span>
            Real-Time Sensor Status
          </div>
          <div className="metrics-grid">
            <MetricCard
              icon="💧"
              label="Soil Moisture"
              value={latest.soilMoisture}
              unit="%"
              status={thresholds.soilMoisture}
              variant="soil"
            />
            <MetricCard
              icon="🌡️"
              label="Temperature"
              value={latest.temperature}
              unit="°C"
              status={thresholds.temperature}
              variant="temp"
            />
            <MetricCard
              icon="💦"
              label="Humidity"
              value={latest.humidity}
              unit="%"
              status={thresholds.humidity}
              variant="humidity"
            />
            <MetricCard
              icon="☀️"
              label="Light Intensity"
              value={latest.lightIntensity}
              unit=" lux"
              status={thresholds.lightIntensity}
              variant="light"
            />
            <MetricCard
              icon="🚰"
              label="Water Level"
              value={latest.waterLevel}
              unit="%"
              status={thresholds.waterLevel}
              variant="water"
            />
            <MetricCard
              icon="🔧"
              label="Pump Status"
              value={latest.pumpStatus}
              unit=""
              status={latest.pumpStatus}
              variant="pump"
            />
          </div>

          {/* Gauge Charts */}
          <div className="section-title">
            <span className="section-title__icon">🎯</span>
            Sensor Gauges
          </div>
          <div className="gauges-grid">
            <GaugeChart
              value={latest.soilMoisture}
              min={0} max={100}
              label="Soil Moisture"
              unit="%"
              color="#8b5cf6"
              gradientId="gauge-soil"
            />
            <GaugeChart
              value={latest.temperature}
              min={0} max={50}
              label="Temperature"
              unit="°C"
              color="#ef4444"
              gradientId="gauge-temp"
            />
            <GaugeChart
              value={latest.humidity}
              min={0} max={100}
              label="Humidity"
              unit="%"
              color="#3b82f6"
              gradientId="gauge-hum"
            />
            <GaugeChart
              value={latest.lightIntensity}
              min={0} max={1000}
              label="Light Intensity"
              unit="lux"
              color="#f59e0b"
              gradientId="gauge-light"
            />
            <GaugeChart
              value={latest.waterLevel}
              min={0} max={100}
              label="Water Level"
              unit="%"
              color="#06b6d4"
              gradientId="gauge-water"
            />
          </div>

          {/* Pump Timeline */}
          <div className="section-title">
            <span className="section-title__icon">🔧</span>
            Irrigation Pump Activity
          </div>
          <div className="chart-container">
            <PumpTimeline data={sensorData} />
          </div>

          {/* Quick Stats */}
          <div className="section-title">
            <span className="section-title__icon">📊</span>
            System Statistics
          </div>
          <div className="stats-grid">
            <div className="stat-item">
              <div className="stat-item__label">Total Readings</div>
              <div className="stat-item__value">{stats.totalReadings}</div>
            </div>
            <div className="stat-item">
              <div className="stat-item__label">Pump Active</div>
              <div className="stat-item__value" style={{ color: '#10b981' }}>
                {stats.pumpOnPercent}%
              </div>
            </div>
            <div className="stat-item">
              <div className="stat-item__label">Alert Events</div>
              <div className="stat-item__value" style={{ color: '#f59e0b' }}>
                {stats.alertEvents}
              </div>
            </div>
            <div className="stat-item">
              <div className="stat-item__label">Avg Temperature</div>
              <div className="stat-item__value">{stats.avgTemp}°C</div>
            </div>
            <div className="stat-item">
              <div className="stat-item__label">Avg Soil Moisture</div>
              <div className="stat-item__value">{stats.avgSoil}%</div>
            </div>
            <div className="stat-item">
              <div className="stat-item__label">Temp Range</div>
              <div className="stat-item__value" style={{ fontSize: '1.2rem' }}>
                {stats.minTemp}–{stats.maxTemp}°C
              </div>
            </div>
          </div>

          {/* Recent Alerts */}
          <div className="section-title">
            <span className="section-title__icon">🚨</span>
            Recent Alerts
          </div>
          <div className="chart-container">
            <AlertFeed data={sensorData} maxAlerts={8} />
          </div>
        </>
      )}

      {/* ========== TRENDS VIEW ========== */}
      {activeView === 'trends' && (
        <>
          <div className="section-title">
            <span className="section-title__icon">📈</span>
            24-Hour Sensor Trends
          </div>
          <SensorTrends data={sensorData} />

          <div className="section-title">
            <span className="section-title__icon">🔧</span>
            Pump Activity Timeline
          </div>
          <div className="chart-container">
            <PumpTimeline data={sensorData} />
          </div>
        </>
      )}

      {/* ========== ALERTS VIEW ========== */}
      {activeView === 'alerts' && (
        <>
          <div className="section-title">
            <span className="section-title__icon">🚨</span>
            Alert Analysis
          </div>

          {/* Alert Stats */}
          <div className="stats-grid" style={{ marginBottom: '1.5rem' }}>
            <div className="stat-item">
              <div className="stat-item__label">Total Alert Events</div>
              <div className="stat-item__value" style={{ color: '#f59e0b' }}>
                {stats.alertEvents}
              </div>
            </div>
            <div className="stat-item">
              <div className="stat-item__label">Soil Alerts</div>
              <div className="stat-item__value" style={{ color: '#8b5cf6' }}>
                {sensorData.filter(r => r.alerts.toLowerCase().includes('soil')).length}
              </div>
            </div>
            <div className="stat-item">
              <div className="stat-item__label">Temp Alerts</div>
              <div className="stat-item__value" style={{ color: '#ef4444' }}>
                {sensorData.filter(r => r.alerts.toLowerCase().includes('temp')).length}
              </div>
            </div>
            <div className="stat-item">
              <div className="stat-item__label">Water Alerts</div>
              <div className="stat-item__value" style={{ color: '#06b6d4' }}>
                {sensorData.filter(r => r.alerts.toLowerCase().includes('water')).length}
              </div>
            </div>
          </div>

          {/* Full Alert Feed */}
          <div className="chart-container">
            <AlertFeed data={sensorData} maxAlerts={50} />
          </div>
        </>
      )}

      {/* ========== RAW DATA VIEW ========== */}
      {activeView === 'data' && (
        <>
          <div className="section-title">
            <span className="section-title__icon">📋</span>
            Raw Sensor Data
          </div>

          <div className="stats-grid" style={{ marginBottom: '1.5rem' }}>
            <div className="stat-item">
              <div className="stat-item__label">Total Readings</div>
              <div className="stat-item__value">{stats.totalReadings}</div>
            </div>
            <div className="stat-item">
              <div className="stat-item__label">Pump ON Count</div>
              <div className="stat-item__value" style={{ color: '#10b981' }}>
                {stats.pumpOnCount}
              </div>
            </div>
            <div className="stat-item">
              <div className="stat-item__label">Alert Events</div>
              <div className="stat-item__value" style={{ color: '#f59e0b' }}>
                {stats.alertEvents}
              </div>
            </div>
            <div className="stat-item">
              <div className="stat-item__label">Avg Humidity</div>
              <div className="stat-item__value">{stats.avgHumidity}%</div>
            </div>
          </div>

          <div className="chart-container">
            <DataTable data={sensorData} maxRows={144} />
          </div>
        </>
      )}

      {/* ========== FOOTER ========== */}
      <footer className="footer">
        🌾 IoT-Enabled Smart Agriculture Monitoring System &nbsp;|&nbsp;
        Built by <a href="https://github.com/CH-S-K-CHAITANYA" target="_blank" rel="noreferrer">
          CH S K CHAITANYA
        </a> &nbsp;|&nbsp; React + Vite &nbsp;|&nbsp; © 2024
      </footer>
    </div>
  );
}
