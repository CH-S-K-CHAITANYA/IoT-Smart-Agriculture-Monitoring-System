"""
=================================================================
  Threshold & Decision Engine
  IoT-Enabled Smart Agriculture Monitoring System
=================================================================

  This module implements the core decision-making logic for the
  smart agriculture system. It compares sensor readings against
  configurable thresholds and determines:
    - Whether to activate the irrigation pump
    - What alerts to generate
    - The severity level of each condition

  Key Features:
    - Configurable thresholds for all sensor types
    - Hysteresis logic to prevent rapid pump ON/OFF cycling
    - Multi-sensor fusion for intelligent irrigation decisions
    - Alert priority levels (INFO, WARNING, CRITICAL)
=================================================================
"""


class ThresholdEngine:
    """
    Decision engine that evaluates sensor data against thresholds.

    Implements hysteresis for pump control:
    - Pump turns ON when soil moisture drops BELOW the low threshold
    - Pump turns OFF when soil moisture rises ABOVE the high threshold
    - This prevents rapid toggling near a single threshold value

    Default Thresholds:
        Soil Moisture:  LOW=30%, HIGH=70%
        Temperature:    LOW=15°C, HIGH=38°C
        Humidity:       LOW=30%, HIGH=80%
        Light:          LOW=100, HIGH=900
        Water Level:    LOW=20%, CRITICAL=10%
    """

    # === Default Threshold Configuration ===
    DEFAULT_THRESHOLDS = {
        "soil_moisture": {
            "low": 30.0,       # Below this → soil is too dry, pump ON
            "high": 70.0,      # Above this → soil is wet enough, pump OFF
            "unit": "%",
            "label": "Soil Moisture"
        },
        "temperature": {
            "low": 15.0,       # Below this → too cold for crops
            "high": 38.0,      # Above this → heat stress risk
            "critical_high": 42.0,  # Above this → critical heat damage
            "unit": "°C",
            "label": "Temperature"
        },
        "humidity": {
            "low": 30.0,       # Below this → air too dry
            "high": 80.0,      # Above this → fungal disease risk
            "unit": "%",
            "label": "Humidity"
        },
        "light_intensity": {
            "low": 100,        # Below this → insufficient light
            "high": 900,       # Above this → excessive light
            "unit": "lux",
            "label": "Light Intensity"
        },
        "water_level": {
            "low": 20.0,       # Below this → low water warning
            "critical_low": 10.0,  # Below this → critical, stop pump
            "unit": "%",
            "label": "Water Level"
        }
    }

    def __init__(self, custom_thresholds=None):
        """
        Initialize the threshold engine.

        Args:
            custom_thresholds (dict, optional): Override default thresholds.
                Structure mirrors DEFAULT_THRESHOLDS.
        """
        # Start with defaults, override with custom values
        self.thresholds = self.DEFAULT_THRESHOLDS.copy()
        if custom_thresholds:
            for sensor, values in custom_thresholds.items():
                if sensor in self.thresholds:
                    self.thresholds[sensor].update(values)

        # === Pump State (with hysteresis) ===
        self.pump_active = False
        self.pump_locked_off = False  # True when water level is critically low

    def evaluate(self, sensor_data):
        """
        Evaluate sensor data against all thresholds.

        This is the main decision function. It checks every sensor
        reading and returns:
        1. Whether the pump should be ON or OFF
        2. A list of alerts generated
        3. A status summary for each sensor

        Args:
            sensor_data (dict): Sensor readings from SensorArray.read_all()
                Keys: soil_moisture, temperature, humidity,
                      light_intensity, water_level

        Returns:
            dict: Decision results with keys:
                - pump_action (str): "ON" or "OFF"
                - pump_reason (str): Why the pump is in this state
                - alerts (list): List of alert dicts with severity and message
                - sensor_status (dict): Status for each sensor
        """
        alerts = []
        sensor_status = {}

        # ==========================================
        # 1. WATER LEVEL CHECK (Safety First!)
        # ==========================================
        water = sensor_data.get("water_level", 50.0)
        water_thresh = self.thresholds["water_level"]

        if water <= water_thresh["critical_low"]:
            # CRITICAL: Water level dangerously low — lock pump OFF
            self.pump_locked_off = True
            sensor_status["water_level"] = "CRITICAL"
            alerts.append({
                "severity": "CRITICAL",
                "sensor": "Water Level",
                "message": f"⚠️ CRITICAL: Water level at {water}%! "
                           f"Tank nearly empty. Pump DISABLED.",
                "value": water
            })
        elif water <= water_thresh["low"]:
            sensor_status["water_level"] = "WARNING"
            alerts.append({
                "severity": "WARNING",
                "sensor": "Water Level",
                "message": f"⚡ WARNING: Water level low at {water}%. "
                           f"Consider refilling tank.",
                "value": water
            })
            # Unlock pump if water is above critical
            self.pump_locked_off = False
        else:
            sensor_status["water_level"] = "NORMAL"
            self.pump_locked_off = False

        # ==========================================
        # 2. SOIL MOISTURE CHECK (Irrigation Decision)
        # ==========================================
        soil = sensor_data.get("soil_moisture", 50.0)
        soil_thresh = self.thresholds["soil_moisture"]

        if soil <= soil_thresh["low"]:
            # Soil is too dry → Turn pump ON (if water available)
            sensor_status["soil_moisture"] = "LOW"
            if not self.pump_locked_off:
                self.pump_active = True
            alerts.append({
                "severity": "WARNING",
                "sensor": "Soil Moisture",
                "message": f"🏜️ WARNING: Soil moisture LOW at {soil}%. "
                           f"Irrigation needed!",
                "value": soil
            })
        elif soil >= soil_thresh["high"]:
            # Soil is wet enough → Turn pump OFF
            sensor_status["soil_moisture"] = "HIGH"
            self.pump_active = False
            alerts.append({
                "severity": "INFO",
                "sensor": "Soil Moisture",
                "message": f"💧 INFO: Soil moisture adequate at {soil}%. "
                           f"Pump turned OFF.",
                "value": soil
            })
        else:
            # In the normal range (hysteresis zone)
            sensor_status["soil_moisture"] = "NORMAL"

        # ==========================================
        # 3. TEMPERATURE CHECK
        # ==========================================
        temp = sensor_data.get("temperature", 25.0)
        temp_thresh = self.thresholds["temperature"]

        if temp >= temp_thresh.get("critical_high", 42.0):
            sensor_status["temperature"] = "CRITICAL"
            alerts.append({
                "severity": "CRITICAL",
                "sensor": "Temperature",
                "message": f"🔥 CRITICAL: Temperature at {temp}°C! "
                           f"Severe heat stress — crop damage likely!",
                "value": temp
            })
        elif temp >= temp_thresh["high"]:
            sensor_status["temperature"] = "HIGH"
            alerts.append({
                "severity": "WARNING",
                "sensor": "Temperature",
                "message": f"🌡️ WARNING: High temperature at {temp}°C. "
                           f"Consider shade or misting.",
                "value": temp
            })
        elif temp <= temp_thresh["low"]:
            sensor_status["temperature"] = "LOW"
            alerts.append({
                "severity": "WARNING",
                "sensor": "Temperature",
                "message": f"❄️ WARNING: Low temperature at {temp}°C. "
                           f"Frost risk for sensitive crops.",
                "value": temp
            })
        else:
            sensor_status["temperature"] = "NORMAL"

        # ==========================================
        # 4. HUMIDITY CHECK
        # ==========================================
        hum = sensor_data.get("humidity", 50.0)
        hum_thresh = self.thresholds["humidity"]

        if hum >= hum_thresh["high"]:
            sensor_status["humidity"] = "HIGH"
            alerts.append({
                "severity": "WARNING",
                "sensor": "Humidity",
                "message": f"💦 WARNING: Humidity high at {hum}%. "
                           f"Fungal disease risk!",
                "value": hum
            })
        elif hum <= hum_thresh["low"]:
            sensor_status["humidity"] = "LOW"
            alerts.append({
                "severity": "WARNING",
                "sensor": "Humidity",
                "message": f"🏜️ WARNING: Humidity low at {hum}%. "
                           f"Plants may experience transpiration stress.",
                "value": hum
            })
        else:
            sensor_status["humidity"] = "NORMAL"

        # ==========================================
        # 5. LIGHT INTENSITY CHECK
        # ==========================================
        light = sensor_data.get("light_intensity", 500)
        light_thresh = self.thresholds["light_intensity"]

        if light >= light_thresh["high"]:
            sensor_status["light_intensity"] = "HIGH"
            alerts.append({
                "severity": "INFO",
                "sensor": "Light Intensity",
                "message": f"☀️ INFO: High light intensity at {light} lux. "
                           f"Consider shade for sensitive plants.",
                "value": light
            })
        elif light <= light_thresh["low"]:
            sensor_status["light_intensity"] = "LOW"
            alerts.append({
                "severity": "INFO",
                "sensor": "Light Intensity",
                "message": f"🌙 INFO: Low light at {light} lux. "
                           f"Nighttime or heavy cloud cover.",
                "value": light
            })
        else:
            sensor_status["light_intensity"] = "NORMAL"

        # ==========================================
        # 6. FINAL PUMP DECISION
        # ==========================================
        if self.pump_locked_off:
            pump_action = "OFF"
            pump_reason = "Water level critically low — pump disabled for safety"
        elif self.pump_active:
            pump_action = "ON"
            pump_reason = f"Soil moisture below {soil_thresh['low']}% — irrigating"
        else:
            pump_action = "OFF"
            pump_reason = "Soil moisture adequate — no irrigation needed"

        return {
            "pump_action": pump_action,
            "pump_reason": pump_reason,
            "alerts": alerts,
            "sensor_status": sensor_status
        }

    def get_thresholds_summary(self):
        """
        Return a formatted summary of all current thresholds.

        Returns:
            str: Multi-line string showing all threshold values.
        """
        lines = ["=" * 50]
        lines.append("  Current Threshold Configuration")
        lines.append("=" * 50)

        for sensor, config in self.thresholds.items():
            label = config.get("label", sensor)
            unit = config.get("unit", "")
            lines.append(f"\n  {label}:")
            for key, value in config.items():
                if key not in ("unit", "label"):
                    lines.append(f"    {key}: {value} {unit}")

        lines.append("\n" + "=" * 50)
        return "\n".join(lines)


# ================================================================
#  Quick Test — Run this file directly to test threshold logic
# ================================================================
if __name__ == "__main__":
    engine = ThresholdEngine()

    print(engine.get_thresholds_summary())

    # Test with dry soil data
    test_data = {
        "soil_moisture": 25.0,
        "temperature": 39.0,
        "humidity": 85.0,
        "light_intensity": 750,
        "water_level": 45.0
    }

    print("\n📊 Test Sensor Data:", test_data)
    result = engine.evaluate(test_data)

    print(f"\n🔧 Pump: {result['pump_action']} — {result['pump_reason']}")
    print(f"\n🚨 Alerts ({len(result['alerts'])}):")
    for alert in result["alerts"]:
        print(f"  [{alert['severity']}] {alert['message']}")

    print(f"\n📈 Sensor Status: {result['sensor_status']}")
    print("\n✅ Threshold engine test complete!")
