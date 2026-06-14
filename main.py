"""
=================================================================
  🌾 IoT-Enabled Smart Agriculture Monitoring System
  Main Entry Point
=================================================================

  This script runs the complete smart agriculture simulation:
    1. Initializes all virtual sensors
    2. Simulates 24 hours of agricultural monitoring
    3. Applies threshold logic for irrigation decisions
    4. Generates alerts for abnormal conditions
    5. Logs all data to CSV and JSON files
    6. Generates professional visualization charts

  Usage:
    python main.py

  Output:
    - data/sensor_readings.csv       — All sensor readings
    - data/sensor_readings.json      — JSON format readings
    - data/sample_sensor_data.csv    — Pre-built sample dataset
    - data/alert_history.txt         — Complete alert log
    - outputs/sensor_trends.png      — Sensor trend charts
    - outputs/pump_activity.png      — Pump activity timeline
    - outputs/alert_distribution.png — Alert type distribution
    - outputs/sensor_correlation.png — Sensor correlation heatmap
=================================================================
"""

import os
import sys
import time
from datetime import datetime, timedelta

# Add project root to path for imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from python_simulation.sensor_simulator import SensorArray
from python_simulation.threshold_engine import ThresholdEngine
from python_simulation.alert_system import AlertSystem
from python_simulation.data_logger import DataLogger
from python_simulation.generate_outputs import generate_all_outputs


def print_header():
    """Print the application header banner."""
    print()
    print("╔" + "═" * 60 + "╗")
    print("║" + " " * 60 + "║")
    print("║   🌾 IoT-Enabled Smart Agriculture Monitoring System   ║")
    print("║" + " " * 60 + "║")
    print("║   Simulating 24-Hour Agricultural Monitoring            ║")
    print("║   Virtual Sensors | Threshold Logic | Smart Irrigation  ║")
    print("║" + " " * 60 + "║")
    print("╚" + "═" * 60 + "╝")
    print()


def print_reading(data, decision, reading_num, total_readings):
    """
    Print a formatted sensor reading to the console.

    Args:
        data (dict): Sensor reading data.
        decision (dict): Threshold engine decision result.
        reading_num (int): Current reading number.
        total_readings (int): Total number of readings.
    """
    pump = decision["pump_action"]
    pump_icon = "🟢 ON " if pump == "ON" else "🔴 OFF"

    print(f"\n  ┌─── Reading {reading_num}/{total_readings} "
          f"│ {data['timestamp']} ───┐")
    print(f"  │  💧 Soil Moisture:   {data['soil_moisture']:6.1f} %    "
          f"│ Status: {decision['sensor_status'].get('soil_moisture', 'N/A')}")
    print(f"  │  🌡️  Temperature:     {data['temperature']:6.1f} °C   "
          f"│ Status: {decision['sensor_status'].get('temperature', 'N/A')}")
    print(f"  │  💦 Humidity:        {data['humidity']:6.1f} %    "
          f"│ Status: {decision['sensor_status'].get('humidity', 'N/A')}")
    print(f"  │  ☀️  Light Intensity: {data['light_intensity']:6d} lux  "
          f"│ Status: {decision['sensor_status'].get('light_intensity', 'N/A')}")
    print(f"  │  🚰 Water Level:     {data['water_level']:6.1f} %    "
          f"│ Status: {decision['sensor_status'].get('water_level', 'N/A')}")
    print(f"  │  🔧 Pump:            {pump_icon}          "
          f"│ {decision['pump_reason']}")
    print(f"  └{'─' * 58}┘")


def run_simulation():
    """
    Run the complete 24-hour agriculture monitoring simulation.

    This function:
    1. Creates virtual sensors
    2. Simulates 144 readings over 24 hours (every 10 minutes)
    3. Evaluates thresholds and controls pump
    4. Logs data and generates alerts
    5. Produces visualization charts

    Returns:
        dict: Simulation summary statistics.
    """
    print_header()

    # ==========================================
    # STEP 1: Initialize Components
    # ==========================================
    print("  📡 Initializing system components...")
    print("  " + "─" * 50)

    # Create sensor array with default config
    sensors = SensorArray(config={
        "initial_moisture": 65.0,   # Start with moderately moist soil
        "base_temp": 28.0,          # Average temperature 28°C
        "base_humidity": 60.0,      # Average humidity 60%
        "max_light": 1000,          # Max light intensity
        "initial_water_level": 85.0 # Start with 85% water tank
    })
    print("  ✅ Sensor Array initialized (5 virtual sensors)")

    # Create threshold engine
    engine = ThresholdEngine()
    print("  ✅ Threshold Engine initialized")
    print(engine.get_thresholds_summary())

    # Create alert system
    alert_sys = AlertSystem(log_file="data/alert_history.txt")
    print("  ✅ Alert System initialized")

    # Create data logger
    logger = DataLogger(data_dir="data", csv_filename="sensor_readings.csv")
    print("  ✅ Data Logger initialized")

    # ==========================================
    # STEP 2: Run Continuous Simulation
    # ==========================================
    print("\n" + "=" * 60)
    print("  🚀 Starting Continuous Simulation...")
    print("  📊 Generating readings continuously until terminated (Ctrl+C)")
    print("=" * 60)

    start_time = datetime(2024, 6, 15, 0, 0, 0)
    pump_on_count = 0
    total_alerts = 0
    i = 0

    try:
        while True:
            # Calculate current time
            current_time = start_time + timedelta(minutes=i * 10)
            hour = current_time.hour + current_time.minute / 60.0

            # Read all sensors
            data = sensors.read_all(
                hour_of_day=int(hour),
                pump_active=engine.pump_active,
                timestamp=current_time
            )

            # Evaluate thresholds and make decisions
            decision = engine.evaluate(data)

            # Process alerts
            alert_messages = [a["message"] for a in decision["alerts"]]
            if decision["alerts"]:
                alert_sys.process_alerts(
                    decision["alerts"],
                    timestamp=data["timestamp"],
                    display=False  # Don't spam console with every alert
                )
                total_alerts += len(decision["alerts"])

            # Log data
            logger.log_reading(
                data,
                pump_status=decision["pump_action"],
                alerts=alert_messages
            )

            # Track pump usage
            if decision["pump_action"] == "ON":
                pump_on_count += 1

            # Print every reading since we are running slowly
            print_reading(data, decision, i + 1, "∞")

            # Show alerts for this reading
            if decision["alerts"]:
                print("  🚨 Alerts:")
                for alert in decision["alerts"]:
                    severity = alert["severity"]
                    print(f"     [{severity}] {alert['message']}")

            i += 1
            time.sleep(2)  # Wait 2 seconds between simulated readings

    except KeyboardInterrupt:
        print("\n\n  ⚠️ Simulation interrupted by user. Generating final reports...")
    
    total_readings = i

    # ==========================================
    # STEP 3: Save Data & Generate Reports
    # ==========================================
    print("\n" + "=" * 60)
    print("  💾 Saving Data & Generating Reports...")
    print("=" * 60)

    # Save JSON report
    json_path = logger.save_json_report()
    print(f"  ✅ JSON report saved:  {json_path}")
    print(f"  ✅ CSV data saved:     data/sensor_readings.csv")

    # Export alert history
    alert_count = alert_sys.export_history("data/alert_history_report.txt")
    print(f"  ✅ Alert history:      data/alert_history_report.txt "
          f"({alert_count} alerts)")

    # Generate sample data for dashboard
    sample_path = logger.generate_sample_data()
    print(f"  ✅ Sample data:        {sample_path}")

    # Print alert summary
    alert_sys.print_summary()

    # ==========================================
    # STEP 4: Generate Visualization Outputs
    # ==========================================
    csv_path = "data/sensor_readings.csv"
    if os.path.exists(csv_path):
        generate_all_outputs(csv_path, output_dir="outputs")
    else:
        print("  ⚠️ CSV file not found. Skipping chart generation.")

    # ==========================================
    # STEP 5: Print Simulation Summary
    # ==========================================
    pump_percentage = (pump_on_count / total_readings) * 100 if total_readings > 0 else 0

    print("\n" + "╔" + "═" * 60 + "╗")
    print("║" + " " * 60 + "║")
    print("║   📊 SIMULATION SUMMARY                                 ║")
    print("║" + " " * 60 + "║")
    print(f"║   Total Readings:     {total_readings:>6}                          ║")
    print(f"║   Duration:           24 hours                          ║")
    print(f"║   Reading Interval:   10 minutes                        ║")
    print(f"║   Pump ON Periods:    {pump_on_count:>6} "
          f"({pump_percentage:.1f}%)                    ║")
    print(f"║   Total Alerts:       {total_alerts:>6}                          ║")
    print(f"║   Critical Alerts:    "
          f"{alert_sys.alert_counts['CRITICAL']:>6}                          ║")
    print(f"║   Warning Alerts:     "
          f"{alert_sys.alert_counts['WARNING']:>6}                          ║")
    print(f"║   Info Alerts:        "
          f"{alert_sys.alert_counts['INFO']:>6}                          ║")
    print("║" + " " * 60 + "║")
    print("╚" + "═" * 60 + "╝")

    print("\n  📁 Output Files Generated:")
    print("  " + "─" * 45)
    print("  📄 data/sensor_readings.csv")
    print("  📄 data/sensor_readings.json")
    print("  📄 data/sample_sensor_data.csv")
    print("  📄 data/alert_history.txt")
    print("  📄 data/alert_history_report.txt")
    print("  📊 outputs/sensor_trends.png")
    print("  📊 outputs/pump_activity.png")
    print("  📊 outputs/alert_distribution.png")
    print("  📊 outputs/sensor_correlation.png")

    print("\n  🎯 Next Steps:")
    print("  " + "─" * 45)
    print("  1. Run the dashboard:  cd dashboard && npm run dev")
    print("  2. Open browser at:    http://localhost:5173")
    print("  3. View outputs in:    outputs/ folder")
    print("  4. Upload to GitHub:   See docs/PROOF_BUILDING_STRATEGY.md")

    print("\n  ✅ Simulation complete! 🌾\n")

    return {
        "total_readings": total_readings,
        "pump_on_count": pump_on_count,
        "pump_percentage": pump_percentage,
        "total_alerts": total_alerts,
        "critical_alerts": alert_sys.alert_counts["CRITICAL"],
        "warning_alerts": alert_sys.alert_counts["WARNING"],
        "info_alerts": alert_sys.alert_counts["INFO"],
    }


# ================================================================
#  Entry Point
# ================================================================
if __name__ == "__main__":
    try:
        summary = run_simulation()
    except Exception as e:
        print(f"\n  ❌ Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
