"""
=================================================================
  Data Logger Module
  IoT-Enabled Smart Agriculture Monitoring System
=================================================================

  This module handles persistent data storage for sensor readings,
  pump actions, and system events. Data is saved in both CSV and
  JSON formats for easy analysis and visualization.

  Features:
    - CSV logging with automatic header generation
    - JSON logging for structured data
    - Configurable logging intervals
    - Automatic directory creation
    - Data retrieval for dashboard integration
=================================================================
"""

import os
import csv
import json
from datetime import datetime


class DataLogger:
    """
    Logs sensor data to CSV and JSON files.

    Usage:
        logger = DataLogger(data_dir="data")
        logger.log_reading(sensor_data, pump_status="ON", alerts=["Low moisture"])
        logger.save_json_report()
    """

    # CSV column headers
    CSV_HEADERS = [
        "timestamp",
        "soil_moisture",
        "temperature",
        "humidity",
        "light_intensity",
        "water_level",
        "pump_status",
        "alert_count",
        "alerts"
    ]

    def __init__(self, data_dir="data", csv_filename="sensor_readings.csv"):
        """
        Initialize the data logger.

        Args:
            data_dir (str): Directory to store log files.
            csv_filename (str): Name of the CSV log file.
        """
        self.data_dir = data_dir
        self.csv_path = os.path.join(data_dir, csv_filename)
        self.json_path = os.path.join(data_dir, "sensor_readings.json")
        self.readings = []  # In-memory storage for JSON export

        # Ensure data directory exists
        os.makedirs(data_dir, exist_ok=True)

        # Initialize CSV file with headers if it doesn't exist
        if not os.path.exists(self.csv_path):
            self._init_csv()

    def _init_csv(self):
        """Create CSV file with headers."""
        try:
            with open(self.csv_path, "w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow(self.CSV_HEADERS)
        except IOError as e:
            print(f"  ⚠️ Could not initialize CSV file: {e}")

    def log_reading(self, sensor_data, pump_status="OFF", alerts=None):
        """
        Log a single sensor reading to CSV and in-memory storage.

        Args:
            sensor_data (dict): Sensor readings from SensorArray.read_all()
            pump_status (str): "ON" or "OFF"
            alerts (list, optional): List of alert message strings.
        """
        alerts = alerts or []

        # Prepare record
        record = {
            "timestamp": sensor_data.get("timestamp",
                                          datetime.now().strftime("%Y-%m-%d %H:%M:%S")),
            "soil_moisture": sensor_data.get("soil_moisture", 0),
            "temperature": sensor_data.get("temperature", 0),
            "humidity": sensor_data.get("humidity", 0),
            "light_intensity": sensor_data.get("light_intensity", 0),
            "water_level": sensor_data.get("water_level", 0),
            "pump_status": pump_status,
            "alert_count": len(alerts),
            "alerts": "; ".join(alerts) if alerts else "None"
        }

        # Store in memory for JSON export
        self.readings.append(record)

        # Append to CSV
        self._append_csv(record)

    def _append_csv(self, record):
        """
        Append a single record to the CSV file.

        Args:
            record (dict): Data record matching CSV_HEADERS.
        """
        try:
            with open(self.csv_path, "a", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                row = [record.get(h, "") for h in self.CSV_HEADERS]
                writer.writerow(row)
        except IOError as e:
            print(f"  ⚠️ Could not write to CSV: {e}")

    def save_json_report(self):
        """
        Save all collected readings as a JSON report.

        Returns:
            str: Path to the saved JSON file.
        """
        try:
            report = {
                "project": "IoT Smart Agriculture Monitoring System",
                "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "total_readings": len(self.readings),
                "readings": self.readings
            }

            with open(self.json_path, "w", encoding="utf-8") as f:
                json.dump(report, f, indent=2, ensure_ascii=False)

            return self.json_path
        except IOError as e:
            print(f"  ⚠️ Could not save JSON report: {e}")
            return None

    def get_readings(self):
        """
        Get all readings stored in memory.

        Returns:
            list: List of reading dictionaries.
        """
        return self.readings

    def get_latest_reading(self):
        """
        Get the most recent reading.

        Returns:
            dict or None: Latest reading, or None if no readings exist.
        """
        return self.readings[-1] if self.readings else None

    def get_reading_count(self):
        """
        Get the total number of readings logged.

        Returns:
            int: Total reading count.
        """
        return len(self.readings)

    def generate_sample_data(self, output_path=None):
        """
        Generate a sample CSV data file for testing/demo purposes.

        Creates a pre-built dataset showing 24 hours of sensor data
        with realistic patterns including irrigation events.

        Args:
            output_path (str, optional): Custom output path.
                Defaults to data/sample_sensor_data.csv

        Returns:
            str: Path to the generated sample file.
        """
        import random
        from datetime import timedelta
        import math

        output_path = output_path or os.path.join(self.data_dir, "sample_sensor_data.csv")

        sample_data = []
        base_time = datetime(2024, 6, 15, 0, 0, 0)
        soil = 65.0
        water = 85.0
        pump = "OFF"

        for i in range(144):  # 24 hours × 6 readings/hour = 144 readings
            hour = i / 6.0
            ts = base_time + timedelta(minutes=i * 10)

            # Temperature: sinusoidal with peak at 2 PM
            temp = 28 + 8 * math.sin(2 * math.pi * (hour - 14 + 6) / 24)
            temp += random.gauss(0, 0.5)
            temp = round(max(10, min(50, temp)), 1)

            # Humidity: inversely correlated with temperature
            hum = 60 - 1.5 * (temp - 28) + random.gauss(0, 2)
            hum = round(max(20, min(95, hum)), 1)

            # Light: half-sine during day
            if 6 <= hour <= 18:
                light = int(1000 * math.sin(math.pi * (hour - 6) / 12)
                            * random.uniform(0.7, 1.0))
            else:
                light = random.randint(0, 15)
            light = max(0, min(1000, light))

            # Soil moisture: drying with irrigation events
            if 10 <= hour <= 16:
                soil -= 0.5 * 1.5
            elif 6 <= hour <= 20:
                soil -= 0.5
            else:
                soil -= 0.15

            # Pump logic
            if soil < 30 and water > 10:
                pump = "ON"
                soil += random.uniform(3, 5)
                water -= random.uniform(1, 2)
            else:
                pump = "OFF"

            soil = round(max(0, min(100, soil)), 1)

            # Water level
            water -= 0.15
            if random.random() < 0.02:
                water += random.uniform(10, 20)
            water = round(max(0, min(100, water)), 1)

            alert_msgs = []
            if soil < 30:
                alert_msgs.append("Low soil moisture")
            if temp > 38:
                alert_msgs.append("High temperature")
            if water < 20:
                alert_msgs.append("Low water level")
            if hum > 80:
                alert_msgs.append("High humidity")

            sample_data.append({
                "timestamp": ts.strftime("%Y-%m-%d %H:%M:%S"),
                "soil_moisture": soil,
                "temperature": temp,
                "humidity": hum,
                "light_intensity": light,
                "water_level": water,
                "pump_status": pump,
                "alert_count": len(alert_msgs),
                "alerts": "; ".join(alert_msgs) if alert_msgs else "None"
            })

        # Write to CSV
        try:
            with open(output_path, "w", newline="", encoding="utf-8") as f:
                writer = csv.DictWriter(f, fieldnames=self.CSV_HEADERS)
                writer.writeheader()
                writer.writerows(sample_data)
            return output_path
        except IOError as e:
            print(f"  ⚠️ Could not generate sample data: {e}")
            return None


# ================================================================
#  Quick Test — Run this file directly to test data logging
# ================================================================
if __name__ == "__main__":
    print("=" * 55)
    print("  📊 Data Logger — Test Run")
    print("=" * 55)

    logger = DataLogger(data_dir="data")

    # Log some test readings
    test_readings = [
        {"timestamp": "2024-06-15 10:00:00", "soil_moisture": 45.2,
         "temperature": 32.1, "humidity": 55.0, "light_intensity": 780,
         "water_level": 72.3},
        {"timestamp": "2024-06-15 10:10:00", "soil_moisture": 28.5,
         "temperature": 33.5, "humidity": 52.0, "light_intensity": 810,
         "water_level": 70.1},
    ]

    for reading in test_readings:
        alerts = []
        if reading["soil_moisture"] < 30:
            alerts.append("Low soil moisture")
        pump = "ON" if reading["soil_moisture"] < 30 else "OFF"
        logger.log_reading(reading, pump_status=pump, alerts=alerts)
        print(f"  ✅ Logged: {reading['timestamp']}")

    # Save JSON report
    json_path = logger.save_json_report()
    print(f"\n  📄 JSON report saved: {json_path}")

    # Generate sample data
    sample_path = logger.generate_sample_data()
    print(f"  📄 Sample data saved: {sample_path}")

    print(f"\n  Total readings: {logger.get_reading_count()}")
    print("\n✅ Data logger test complete!")
