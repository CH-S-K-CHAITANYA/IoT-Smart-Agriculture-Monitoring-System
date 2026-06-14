"""
=================================================================
  Sensor Simulator Module
  IoT-Enabled Smart Agriculture Monitoring System
=================================================================

  This module provides virtual sensor classes that generate
  realistic agricultural data without requiring physical hardware.
  Each sensor uses mathematical models with noise to simulate
  real-world behavior including:
    - Time-of-day variations (diurnal cycles)
    - Random sensor noise
    - Environmental correlations
    - Realistic value ranges

  Sensors Included:
    1. SoilMoistureSensor   — 0-100% soil moisture
    2. TemperatureHumiditySensor — DHT11/DHT22 simulation
    3. LightSensor          — LDR-based light intensity
    4. WaterLevelSensor     — Water tank level monitoring
    5. SensorArray          — Unified orchestrator for all sensors
=================================================================
"""

import math
import random
from datetime import datetime, timedelta


class SoilMoistureSensor:
    """
    Simulates a capacitive soil moisture sensor.

    Real-World Equivalent: Capacitive Soil Moisture Sensor v1.2
    Output Range: 0% (completely dry) to 100% (saturated/waterlogged)

    The simulation models:
    - Gradual drying over time (evaporation)
    - Sudden moisture increase when pump turns ON
    - Random noise (±3%) to mimic sensor jitter
    - Time-of-day effects (faster drying during midday)
    """

    def __init__(self, initial_moisture=65.0):
        """
        Initialize the soil moisture sensor.

        Args:
            initial_moisture (float): Starting moisture level (0-100%).
                                      Default 65% represents moderately moist soil.
        """
        self.moisture = initial_moisture
        self.min_value = 0.0
        self.max_value = 100.0
        self.noise_level = 3.0  # ±3% random noise
        self.dry_rate = 0.5     # Base drying rate per reading cycle

    def read(self, hour_of_day=12, pump_active=False):
        """
        Generate a soil moisture reading.

        Args:
            hour_of_day (int): Current hour (0-23). Affects evaporation rate.
            pump_active (bool): If True, moisture increases (irrigation happening).

        Returns:
            float: Soil moisture percentage (0-100%).
        """
        # === Evaporation Model ===
        # Soil dries faster during midday (10 AM - 4 PM) due to heat
        if 10 <= hour_of_day <= 16:
            evaporation_factor = 1.5  # 50% faster drying during peak sun
        elif 6 <= hour_of_day <= 20:
            evaporation_factor = 1.0  # Normal drying during day
        else:
            evaporation_factor = 0.3  # Slow drying at night (less evaporation)

        # Apply gradual drying
        self.moisture -= self.dry_rate * evaporation_factor

        # === Irrigation Effect ===
        # When pump is ON, moisture increases significantly
        if pump_active:
            self.moisture += random.uniform(8.0, 15.0)  # Pump adds 8-15% moisture

        # === Add Sensor Noise ===
        noise = random.gauss(0, self.noise_level * 0.3)
        reading = self.moisture + noise

        # === Clamp to valid range ===
        reading = max(self.min_value, min(self.max_value, reading))
        self.moisture = max(self.min_value, min(self.max_value, self.moisture))

        return round(reading, 1)


class TemperatureHumiditySensor:
    """
    Simulates a DHT11/DHT22 temperature and humidity sensor.

    Real-World Equivalent: DHT22 (AM2302)
    Temperature Range: -40°C to 80°C (we simulate 15°C to 45°C for agriculture)
    Humidity Range: 0% to 100% RH

    The simulation models:
    - Diurnal temperature cycle (cool morning, hot afternoon, cool night)
    - Inverse correlation between temperature and humidity
    - Seasonal base temperature variation
    - Sensor noise (±0.5°C for temp, ±2% for humidity)
    """

    def __init__(self, base_temp=28.0, base_humidity=60.0):
        """
        Initialize the temperature/humidity sensor.

        Args:
            base_temp (float): Average daily temperature in °C.
            base_humidity (float): Average daily humidity in %RH.
        """
        self.base_temp = base_temp
        self.base_humidity = base_humidity
        self.temp_noise = 0.5      # ±0.5°C noise
        self.humidity_noise = 2.0  # ±2% noise

    def read(self, hour_of_day=12):
        """
        Generate temperature and humidity readings.

        Uses a sinusoidal model for diurnal temperature variation:
        - Minimum temperature around 5-6 AM
        - Maximum temperature around 2-3 PM

        Args:
            hour_of_day (int): Current hour (0-23).

        Returns:
            tuple: (temperature_celsius, humidity_percent)
        """
        # === Temperature Model (Sinusoidal Diurnal Cycle) ===
        # Peak at ~14:00 (2 PM), minimum at ~5:00 (5 AM)
        # Using sine wave with 24-hour period, shifted to peak at hour 14
        temp_amplitude = 8.0  # ±8°C variation from base
        phase_shift = 14.0    # Peak hour
        temp_variation = temp_amplitude * math.sin(
            2 * math.pi * (hour_of_day - phase_shift + 6) / 24.0
        )

        temperature = self.base_temp + temp_variation
        temperature += random.gauss(0, self.temp_noise)

        # === Humidity Model (Inversely Correlated with Temperature) ===
        # When temperature rises, humidity typically drops
        humidity_offset = -1.5 * temp_variation  # Inverse correlation
        humidity = self.base_humidity + humidity_offset
        humidity += random.gauss(0, self.humidity_noise)

        # === Clamp to realistic ranges ===
        temperature = max(10.0, min(50.0, temperature))
        humidity = max(20.0, min(95.0, humidity))

        return round(temperature, 1), round(humidity, 1)


class LightSensor:
    """
    Simulates an LDR (Light Dependent Resistor) sensor.

    Real-World Equivalent: LDR Module / BH1750
    Output Range: 0 (complete darkness) to 1000 (bright sunlight) lux-equivalent

    The simulation models:
    - Day/night cycle with sunrise/sunset transitions
    - Cloud cover effects (random intensity variations)
    - Peak sunlight around noon
    - Gradual dawn and dusk transitions
    """

    def __init__(self, max_intensity=1000):
        """
        Initialize the light sensor.

        Args:
            max_intensity (int): Maximum light intensity value.
        """
        self.max_intensity = max_intensity
        self.noise_level = 30  # ±30 units noise

    def read(self, hour_of_day=12):
        """
        Generate a light intensity reading.

        Models sunlight as a half-sine wave during daytime hours.
        Sunrise ~6 AM, Sunset ~18:00 (6 PM).

        Args:
            hour_of_day (int): Current hour (0-23).

        Returns:
            int: Light intensity (0-1000).
        """
        # === Sunlight Model ===
        sunrise = 6.0   # 6:00 AM
        sunset = 18.0   # 6:00 PM

        if sunrise <= hour_of_day <= sunset:
            # Daytime: half-sine wave from sunrise to sunset
            day_progress = (hour_of_day - sunrise) / (sunset - sunrise)
            base_light = self.max_intensity * math.sin(math.pi * day_progress)

            # === Cloud Cover Effect ===
            # Random cloud cover reduces light by 0-30%
            cloud_factor = random.uniform(0.7, 1.0)
            light = base_light * cloud_factor
        else:
            # Nighttime: very low ambient light (moonlight, street lights)
            light = random.uniform(0, 15)

        # === Add Sensor Noise ===
        light += random.gauss(0, self.noise_level * 0.3)

        # === Clamp to valid range ===
        light = max(0, min(self.max_intensity, light))

        return int(round(light))


class WaterLevelSensor:
    """
    Simulates an ultrasonic/float water level sensor.

    Real-World Equivalent: HC-SR04 Ultrasonic Sensor / Float Switch
    Output Range: 0% (empty tank) to 100% (full tank)

    The simulation models:
    - Gradual water consumption over time
    - Increased consumption when pump is running
    - Tank refill events (simulated rain or manual refill)
    - Sensor noise (±2%)
    """

    def __init__(self, initial_level=80.0):
        """
        Initialize the water level sensor.

        Args:
            initial_level (float): Starting water level (0-100%).
        """
        self.level = initial_level
        self.consumption_rate = 0.3  # Base consumption per cycle
        self.noise_level = 2.0

    def read(self, pump_active=False):
        """
        Generate a water level reading.

        Args:
            pump_active (bool): If True, water is being consumed by pump.

        Returns:
            float: Water level percentage (0-100%).
        """
        # === Consumption Model ===
        base_consumption = self.consumption_rate

        if pump_active:
            # Pump uses more water
            base_consumption += random.uniform(1.5, 3.0)

        self.level -= base_consumption

        # === Occasional Refill (simulates rain or manual refill) ===
        # 3% chance of refill each reading cycle
        if random.random() < 0.03:
            refill_amount = random.uniform(15.0, 30.0)
            self.level += refill_amount

        # === Add Sensor Noise ===
        noise = random.gauss(0, self.noise_level * 0.3)
        reading = self.level + noise

        # === Clamp to valid range ===
        self.level = max(0.0, min(100.0, self.level))
        reading = max(0.0, min(100.0, reading))

        return round(reading, 1)


class SensorArray:
    """
    Orchestrates all sensors and provides unified readings.

    This class manages the complete sensor array for the smart
    agriculture system, coordinating readings from all sensors
    and returning a unified data dictionary.

    Usage:
        sensors = SensorArray()
        data = sensors.read_all(hour=14, pump_active=False)
        print(data)
        # {'timestamp': '2024-01-15 14:00:00', 'soil_moisture': 45.2,
        #  'temperature': 34.5, 'humidity': 52.1, 'light_intensity': 890,
        #  'water_level': 72.3}
    """

    def __init__(self, config=None):
        """
        Initialize all sensors with optional configuration.

        Args:
            config (dict, optional): Custom sensor configuration.
                Keys: 'initial_moisture', 'base_temp', 'base_humidity',
                      'max_light', 'initial_water_level'
        """
        config = config or {}

        self.soil_moisture = SoilMoistureSensor(
            initial_moisture=config.get("initial_moisture", 65.0)
        )
        self.temp_humidity = TemperatureHumiditySensor(
            base_temp=config.get("base_temp", 28.0),
            base_humidity=config.get("base_humidity", 60.0)
        )
        self.light = LightSensor(
            max_intensity=config.get("max_light", 1000)
        )
        self.water_level = WaterLevelSensor(
            initial_level=config.get("initial_water_level", 80.0)
        )

    def read_all(self, hour_of_day=12, pump_active=False, timestamp=None):
        """
        Read all sensors and return unified data dictionary.

        Args:
            hour_of_day (int): Current hour (0-23).
            pump_active (bool): Whether irrigation pump is running.
            timestamp (datetime, optional): Custom timestamp. If None,
                                            uses current time.

        Returns:
            dict: Unified sensor readings with keys:
                - timestamp (str)
                - soil_moisture (float)
                - temperature (float)
                - humidity (float)
                - light_intensity (int)
                - water_level (float)
        """
        # Read each sensor
        soil = self.soil_moisture.read(hour_of_day, pump_active)
        temp, hum = self.temp_humidity.read(hour_of_day)
        light = self.light.read(hour_of_day)
        water = self.water_level.read(pump_active)

        # Format timestamp
        if timestamp is None:
            timestamp = datetime.now()
        ts_str = timestamp.strftime("%Y-%m-%d %H:%M:%S")

        return {
            "timestamp": ts_str,
            "soil_moisture": soil,
            "temperature": temp,
            "humidity": hum,
            "light_intensity": light,
            "water_level": water,
        }


# ================================================================
#  Quick Test — Run this file directly to see sample sensor data
# ================================================================
if __name__ == "__main__":
    print("=" * 60)
    print("  🌾 Smart Agriculture Sensor Simulator — Test Run")
    print("=" * 60)

    sensors = SensorArray()

    # Simulate 24 hours of readings (one per hour)
    print(f"\n{'Hour':>4} | {'Soil%':>6} | {'Temp°C':>6} | {'Hum%':>5} | "
          f"{'Light':>5} | {'Water%':>6}")
    print("-" * 52)

    start_time = datetime(2024, 6, 15, 0, 0, 0)
    pump = False

    for hour in range(24):
        ts = start_time + timedelta(hours=hour)
        data = sensors.read_all(hour_of_day=hour, pump_active=pump, timestamp=ts)

        # Auto-pump logic: turn ON if soil moisture drops below 30%
        pump = data["soil_moisture"] < 30.0

        print(f"{hour:4d} | {data['soil_moisture']:6.1f} | {data['temperature']:6.1f} | "
              f"{data['humidity']:5.1f} | {data['light_intensity']:5d} | "
              f"{data['water_level']:6.1f}")

    print("\n✅ Sensor simulation test complete!")
