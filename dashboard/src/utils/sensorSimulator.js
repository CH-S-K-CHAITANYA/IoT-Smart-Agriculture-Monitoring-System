/**
 * =================================================================
 *  Sensor Simulator — Client-side JavaScript
 *  IoT-Enabled Smart Agriculture Monitoring System
 * =================================================================
 *
 *  Generates realistic 24-hour agricultural sensor data using
 *  mathematical models with diurnal cycles, noise, and correlations.
 *  This allows the React dashboard to work standalone without
 *  needing the Python backend or CSV files.
 * =================================================================
 */

/**
 * Generate 24 hours of simulated sensor data.
 *
 * @param {Object} config - Optional configuration overrides.
 * @param {number} config.readingsPerHour - Number of readings per hour (default 6).
 * @param {number} config.baseTemp - Average daily temperature °C (default 28).
 * @param {number} config.baseHumidity - Average daily humidity % (default 60).
 * @param {number} config.initialSoil - Starting soil moisture % (default 65).
 * @param {number} config.initialWater - Starting water level % (default 85).
 * @returns {Array<Object>} Array of sensor reading objects.
 */
export function generateSensorData(config = {}) {
  const {
    readingsPerHour = 6,
    baseTemp = 28,
    baseHumidity = 60,
    initialSoil = 65,
    initialWater = 85,
  } = config;

  const totalReadings = 24 * readingsPerHour;
  const readings = [];
  let soil = initialSoil;
  let water = initialWater;

  const baseDate = new Date(2024, 5, 15, 0, 0, 0); // June 15, 2024

  for (let i = 0; i < totalReadings; i++) {
    const minuteOffset = i * (60 / readingsPerHour);
    const timestamp = new Date(baseDate.getTime() + minuteOffset * 60 * 1000);
    const hour = minuteOffset / 60;

    // --- Temperature: sinusoidal diurnal cycle ---
    const tempAmplitude = 8;
    const tempVariation = tempAmplitude * Math.sin(
      (2 * Math.PI * (hour - 14 + 6)) / 24
    );
    let temperature = baseTemp + tempVariation + gaussianNoise(0.5);
    temperature = clamp(temperature, 10, 50);

    // --- Humidity: inversely correlated with temperature ---
    let humidity = baseHumidity - 1.5 * (temperature - baseTemp) + gaussianNoise(2);
    humidity = clamp(humidity, 20, 95);

    // --- Light: half-sine during day, near-zero at night ---
    let lightIntensity;
    if (hour >= 6 && hour <= 18) {
      const dayProgress = (hour - 6) / 12;
      const cloudFactor = 0.7 + Math.random() * 0.3;
      lightIntensity = Math.round(1000 * Math.sin(Math.PI * dayProgress) * cloudFactor);
    } else {
      lightIntensity = Math.round(Math.random() * 15);
    }
    lightIntensity = clamp(lightIntensity, 0, 1000);

    // --- Soil moisture: gradual drying with time-of-day ---
    if (hour >= 10 && hour <= 16) {
      soil -= 0.75;
    } else if (hour >= 6 && hour <= 20) {
      soil -= 0.5;
    } else {
      soil -= 0.15;
    }

    // --- Alerts (checked BEFORE pump auto-fixes values) ---
    const alerts = [];
    if (soil < 30) alerts.push('Low soil moisture');
    if (temperature > 38) alerts.push('High temperature');
    if (temperature < 15) alerts.push('Low temperature');
    if (water < 20) alerts.push('Low water level');
    if (humidity > 80) alerts.push('High humidity');

    // Random anomalies to demonstrate alert system
    if (Math.random() < 0.02) alerts.push('Sensor fault detected');
    if (Math.random() < 0.05 && temperature <= 38) alerts.push('High temperature');

    // Determine severity
    let severity = 'normal';
    if (water < 10 || temperature > 42 || alerts.includes('Sensor fault detected')) severity = 'critical';
    else if (alerts.length > 0) severity = 'warning';

    // --- Pump logic ---
    let pumpStatus = 'OFF';
    if (soil < 30 && water > 10) {
      pumpStatus = 'ON';
      soil += 3 + Math.random() * 3;
      water -= 1 + Math.random() * 1.5;
    }

    soil = clamp(soil, 0, 100);

    // --- Water level: gradual consumption ---
    water -= 0.15;
    if (Math.random() < 0.02) {
      water += 10 + Math.random() * 15; // Random refill event
    }
    water = clamp(water, 0, 100);

    readings.push({
      timestamp: formatTimestamp(timestamp),
      hour: parseFloat(hour.toFixed(2)),
      timeLabel: formatTimeLabel(timestamp),
      soilMoisture: round(soil, 1),
      temperature: round(temperature, 1),
      humidity: round(humidity, 1),
      lightIntensity,
      waterLevel: round(water, 1),
      pumpStatus,
      alerts: alerts.length > 0 ? alerts.join('; ') : 'None',
      alertCount: alerts.length,
      severity,
    });
  }

  return readings;
}

/**
 * Generate the next single reading based on the previous reading's state.
 *
 * @param {Object} lastReading - The previous sensor reading object.
 * @returns {Object} The new sensor reading object.
 */
export function generateNextReading(lastReading) {
  const baseTemp = 28;
  const baseHumidity = 60;

  // Parse last timestamp
  const [datePart, timePart] = lastReading.timestamp.split(' ');
  const timestamp = new Date(`${datePart}T${timePart}`);
  
  // Advance by 10 minutes
  timestamp.setMinutes(timestamp.getMinutes() + 10);
  const hour = timestamp.getHours() + timestamp.getMinutes() / 60;

  let soil = lastReading.soilMoisture;
  let water = lastReading.waterLevel;

  // --- Temperature ---
  const tempAmplitude = 8;
  const tempVariation = tempAmplitude * Math.sin(
    (2 * Math.PI * (hour - 14 + 6)) / 24
  );
  let temperature = baseTemp + tempVariation + gaussianNoise(0.5);
  temperature = clamp(temperature, 10, 50);

  // --- Humidity ---
  let humidity = baseHumidity - 1.5 * (temperature - baseTemp) + gaussianNoise(2);
  humidity = clamp(humidity, 20, 95);

  // --- Light ---
  let lightIntensity;
  if (hour >= 6 && hour <= 18) {
    const dayProgress = (hour - 6) / 12;
    const cloudFactor = 0.7 + Math.random() * 0.3;
    lightIntensity = Math.round(1000 * Math.sin(Math.PI * dayProgress) * cloudFactor);
  } else {
    lightIntensity = Math.round(Math.random() * 15);
  }
  lightIntensity = clamp(lightIntensity, 0, 1000);

  // --- Soil moisture ---
  if (hour >= 10 && hour <= 16) {
    soil -= 0.75;
  } else if (hour >= 6 && hour <= 20) {
    soil -= 0.5;
  } else {
    soil -= 0.15;
  }

  // --- Alerts (checked BEFORE pump auto-fixes values) ---
  const alerts = [];
  if (soil < 30) alerts.push('Low soil moisture');
  if (temperature > 38) alerts.push('High temperature');
  if (temperature < 15) alerts.push('Low temperature');
  if (water < 20) alerts.push('Low water level');
  if (humidity > 80) alerts.push('High humidity');

  // Random anomalies
  if (Math.random() < 0.02) alerts.push('Sensor fault detected');
  if (Math.random() < 0.05 && temperature <= 38) alerts.push('High temperature');

  // Determine severity
  let severity = 'normal';
  if (water < 10 || temperature > 42 || alerts.includes('Sensor fault detected')) severity = 'critical';
  else if (alerts.length > 0) severity = 'warning';

  // --- Pump logic ---
  let pumpStatus = 'OFF';
  if (soil < 30 && water > 10) {
    pumpStatus = 'ON';
    soil += 3 + Math.random() * 3;
    water -= 1 + Math.random() * 1.5;
  }

  soil = clamp(soil, 0, 100);

  // --- Water level ---
  water -= 0.15;
  if (Math.random() < 0.02) {
    water += 10 + Math.random() * 15; // Random refill event
  }
  water = clamp(water, 0, 100);

  return {
    timestamp: formatTimestamp(timestamp),
    hour: parseFloat(hour.toFixed(2)),
    timeLabel: formatTimeLabel(timestamp),
    soilMoisture: round(soil, 1),
    temperature: round(temperature, 1),
    humidity: round(humidity, 1),
    lightIntensity,
    waterLevel: round(water, 1),
    pumpStatus,
    alerts: alerts.length > 0 ? alerts.join('; ') : 'None',
    alertCount: alerts.length,
    severity,
  };
}

/**
 * Evaluate thresholds for the latest reading.
 *
 * @param {Object} reading - A sensor reading object.
 * @returns {Object} Status for each sensor.
 */
export function evaluateThresholds(reading) {
  return {
    soilMoisture: reading.soilMoisture < 30 ? 'warning'
      : reading.soilMoisture > 70 ? 'high' : 'normal',
    temperature: reading.temperature > 42 ? 'critical'
      : reading.temperature > 38 ? 'warning'
      : reading.temperature < 15 ? 'warning' : 'normal',
    humidity: reading.humidity > 80 ? 'warning'
      : reading.humidity < 30 ? 'warning' : 'normal',
    lightIntensity: reading.lightIntensity < 100 ? 'low'
      : reading.lightIntensity > 900 ? 'high' : 'normal',
    waterLevel: reading.waterLevel < 10 ? 'critical'
      : reading.waterLevel < 20 ? 'warning' : 'normal',
    pump: reading.pumpStatus,
  };
}

/**
 * Compute summary statistics from readings.
 *
 * @param {Array<Object>} readings - Array of sensor readings.
 * @returns {Object} Summary statistics.
 */
export function computeStats(readings) {
  if (!readings.length) return null;

  const soilVals = readings.map(r => r.soilMoisture);
  const tempVals = readings.map(r => r.temperature);
  const humVals = readings.map(r => r.humidity);
  const waterVals = readings.map(r => r.waterLevel);
  const pumpOnCount = readings.filter(r => r.pumpStatus === 'ON').length;
  const alertReadings = readings.filter(r => r.alertCount > 0).length;

  return {
    totalReadings: readings.length,
    pumpOnCount,
    pumpOnPercent: round((pumpOnCount / readings.length) * 100, 1),
    alertEvents: alertReadings,
    avgSoil: round(average(soilVals), 1),
    avgTemp: round(average(tempVals), 1),
    avgHumidity: round(average(humVals), 1),
    avgWater: round(average(waterVals), 1),
    minTemp: round(Math.min(...tempVals), 1),
    maxTemp: round(Math.max(...tempVals), 1),
    minSoil: round(Math.min(...soilVals), 1),
    maxSoil: round(Math.max(...soilVals), 1),
  };
}

// ===========================
//  Utility Functions
// ===========================

function gaussianNoise(stddev) {
  // Box-Muller transform for Gaussian random numbers
  const u1 = Math.random();
  const u2 = Math.random();
  return stddev * Math.sqrt(-2 * Math.log(u1)) * Math.cos(2 * Math.PI * u2);
}

function clamp(val, min, max) {
  return Math.max(min, Math.min(max, val));
}

function round(val, decimals) {
  const factor = Math.pow(10, decimals);
  return Math.round(val * factor) / factor;
}

function average(arr) {
  return arr.reduce((sum, v) => sum + v, 0) / arr.length;
}

function formatTimestamp(date) {
  const y = date.getFullYear();
  const m = String(date.getMonth() + 1).padStart(2, '0');
  const d = String(date.getDate()).padStart(2, '0');
  const h = String(date.getHours()).padStart(2, '0');
  const min = String(date.getMinutes()).padStart(2, '0');
  const s = String(date.getSeconds()).padStart(2, '0');
  return `${y}-${m}-${d} ${h}:${min}:${s}`;
}

function formatTimeLabel(date) {
  const h = String(date.getHours()).padStart(2, '0');
  const min = String(date.getMinutes()).padStart(2, '0');
  return `${h}:${min}`;
}
