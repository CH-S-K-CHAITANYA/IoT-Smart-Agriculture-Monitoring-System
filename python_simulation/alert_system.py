"""
=================================================================
  Alert System Module
  IoT-Enabled Smart Agriculture Monitoring System
=================================================================

  This module handles alert generation, formatting, console display
  with color coding, and alert history management.

  Alert Severity Levels:
    - INFO     (Blue)    → Informational, no action needed
    - WARNING  (Yellow)  → Attention needed, take preventive action
    - CRITICAL (Red)     → Immediate action required!

  Features:
    - Color-coded console output using colorama
    - Alert history with timestamps
    - Alert statistics (count by severity)
    - Export alerts to text file
=================================================================
"""

import os
from datetime import datetime

try:
    from colorama import init, Fore, Back, Style
    init(autoreset=True)
    COLOR_AVAILABLE = True
except ImportError:
    # If colorama is not installed, use plain text
    COLOR_AVAILABLE = False


class AlertSystem:
    """
    Manages alert generation, display, and history logging.

    Usage:
        alert_sys = AlertSystem()
        alert_sys.process_alerts(alerts_from_threshold_engine)
        alert_sys.print_summary()
    """

    # === Severity Color Mapping ===
    SEVERITY_COLORS = {
        "INFO": Fore.CYAN if COLOR_AVAILABLE else "",
        "WARNING": Fore.YELLOW if COLOR_AVAILABLE else "",
        "CRITICAL": Fore.RED if COLOR_AVAILABLE else "",
    }

    SEVERITY_ICONS = {
        "INFO": "ℹ️ ",
        "WARNING": "⚡",
        "CRITICAL": "🚨",
    }

    def __init__(self, log_file=None):
        """
        Initialize the alert system.

        Args:
            log_file (str, optional): Path to save alert log.
                If None, alerts are only displayed in console.
        """
        self.alert_history = []
        self.log_file = log_file
        self.alert_counts = {"INFO": 0, "WARNING": 0, "CRITICAL": 0}

    def process_alerts(self, alerts, timestamp=None, display=True):
        """
        Process a list of alerts from the ThresholdEngine.

        Args:
            alerts (list): List of alert dicts from ThresholdEngine.evaluate()
                Each alert has: severity, sensor, message, value
            timestamp (str, optional): Override timestamp for the alerts.
            display (bool): If True, print alerts to console.
        """
        if not alerts:
            return

        ts = timestamp or datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        for alert in alerts:
            severity = alert.get("severity", "INFO")
            sensor = alert.get("sensor", "Unknown")
            message = alert.get("message", "")
            value = alert.get("value", None)

            # Create enriched alert record
            record = {
                "timestamp": ts,
                "severity": severity,
                "sensor": sensor,
                "message": message,
                "value": value
            }

            # Store in history
            self.alert_history.append(record)

            # Update counts
            if severity in self.alert_counts:
                self.alert_counts[severity] += 1

            # Display in console
            if display:
                self._display_alert(record)

            # Write to log file
            if self.log_file:
                self._write_to_log(record)

    def _display_alert(self, record):
        """
        Display a single alert with color coding in the console.

        Args:
            record (dict): Alert record with timestamp, severity, message.
        """
        severity = record["severity"]
        icon = self.SEVERITY_ICONS.get(severity, "  ")
        color = self.SEVERITY_COLORS.get(severity, "")
        reset = Style.RESET_ALL if COLOR_AVAILABLE else ""

        formatted = (
            f"  {color}{icon} [{severity:>8}] "
            f"{record['timestamp']} | "
            f"{record['message']}{reset}"
        )
        print(formatted)

    def _write_to_log(self, record):
        """
        Append an alert record to the log file.

        Args:
            record (dict): Alert record to log.
        """
        try:
            # Ensure directory exists
            log_dir = os.path.dirname(self.log_file)
            if log_dir:
                os.makedirs(log_dir, exist_ok=True)

            with open(self.log_file, "a", encoding="utf-8") as f:
                f.write(
                    f"[{record['timestamp']}] "
                    f"[{record['severity']:>8}] "
                    f"[{record['sensor']}] "
                    f"{record['message']}\n"
                )
        except IOError as e:
            print(f"  ⚠️ Could not write to log file: {e}")

    def get_recent_alerts(self, count=10):
        """
        Get the most recent alerts.

        Args:
            count (int): Number of recent alerts to return.

        Returns:
            list: Most recent alert records.
        """
        return self.alert_history[-count:]

    def get_alerts_by_severity(self, severity):
        """
        Filter alerts by severity level.

        Args:
            severity (str): "INFO", "WARNING", or "CRITICAL"

        Returns:
            list: Alerts matching the given severity.
        """
        return [a for a in self.alert_history if a["severity"] == severity]

    def print_summary(self):
        """Print a summary of all alerts generated during the session."""
        total = sum(self.alert_counts.values())

        print("\n" + "=" * 55)
        print("  📊 Alert Summary")
        print("=" * 55)
        print(f"  Total Alerts:    {total}")

        for severity in ["CRITICAL", "WARNING", "INFO"]:
            count = self.alert_counts[severity]
            icon = self.SEVERITY_ICONS.get(severity, "")
            color = self.SEVERITY_COLORS.get(severity, "")
            reset = Style.RESET_ALL if COLOR_AVAILABLE else ""
            bar = "█" * min(count, 30)
            print(f"  {color}{icon} {severity:>8}: {count:4d}  {bar}{reset}")

        print("=" * 55)

    def export_history(self, filepath):
        """
        Export complete alert history to a text file.

        Args:
            filepath (str): Output file path.

        Returns:
            int: Number of alerts exported.
        """
        try:
            export_dir = os.path.dirname(filepath)
            if export_dir:
                os.makedirs(export_dir, exist_ok=True)

            with open(filepath, "w", encoding="utf-8") as f:
                f.write("=" * 70 + "\n")
                f.write("  IoT Smart Agriculture — Alert History Report\n")
                f.write(f"  Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                f.write("=" * 70 + "\n\n")

                for record in self.alert_history:
                    f.write(
                        f"[{record['timestamp']}] "
                        f"[{record['severity']:>8}] "
                        f"[{record['sensor']:<18}] "
                        f"{record['message']}\n"
                    )

                f.write(f"\n{'=' * 70}\n")
                f.write(f"  Total: {len(self.alert_history)} alerts\n")
                f.write(f"  CRITICAL: {self.alert_counts['CRITICAL']}\n")
                f.write(f"  WARNING:  {self.alert_counts['WARNING']}\n")
                f.write(f"  INFO:     {self.alert_counts['INFO']}\n")
                f.write(f"{'=' * 70}\n")

            return len(self.alert_history)
        except IOError as e:
            print(f"  ⚠️ Could not export alerts: {e}")
            return 0

    def clear_history(self):
        """Clear all alert history and reset counts."""
        self.alert_history.clear()
        self.alert_counts = {"INFO": 0, "WARNING": 0, "CRITICAL": 0}


# ================================================================
#  Quick Test — Run this file directly to test alert system
# ================================================================
if __name__ == "__main__":
    print("=" * 55)
    print("  🚨 Alert System — Test Run")
    print("=" * 55)

    alert_sys = AlertSystem()

    # Simulate some alerts
    test_alerts = [
        {
            "severity": "WARNING",
            "sensor": "Soil Moisture",
            "message": "🏜️ WARNING: Soil moisture LOW at 25%. Irrigation needed!",
            "value": 25.0
        },
        {
            "severity": "CRITICAL",
            "sensor": "Temperature",
            "message": "🔥 CRITICAL: Temperature at 43°C! Severe heat stress!",
            "value": 43.0
        },
        {
            "severity": "INFO",
            "sensor": "Light Intensity",
            "message": "🌙 INFO: Low light at 50 lux. Nighttime.",
            "value": 50
        },
        {
            "severity": "WARNING",
            "sensor": "Humidity",
            "message": "💦 WARNING: Humidity high at 88%. Fungal risk!",
            "value": 88.0
        },
    ]

    print("\n  Processing test alerts...\n")
    alert_sys.process_alerts(test_alerts)
    alert_sys.print_summary()
    print("\n✅ Alert system test complete!")
