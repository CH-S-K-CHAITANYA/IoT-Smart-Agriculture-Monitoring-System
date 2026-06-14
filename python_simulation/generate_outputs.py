"""
=================================================================
  Output Generator Module
  IoT-Enabled Smart Agriculture Monitoring System
=================================================================

  This module generates professional visualization charts and
  reports from logged sensor data. All outputs are saved to the
  outputs/ directory for GitHub uploads.

  Generated Outputs:
    1. Sensor Trends Chart     — 24h line chart for all sensors
    2. Pump Activity Timeline  — Bar chart showing ON/OFF periods
    3. Alert Distribution      — Pie chart of alert severities
    4. Sensor Correlation      — Heatmap of sensor correlations
    5. Dashboard Summary       — Combined multi-panel figure
=================================================================
"""

import os
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")  # Non-interactive backend for saving files
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from datetime import datetime


# === Premium Color Palette ===
COLORS = {
    "bg_dark": "#0f0f23",
    "bg_card": "#1a1a3e",
    "primary": "#00d4aa",
    "secondary": "#7c3aed",
    "accent": "#f59e0b",
    "danger": "#ef4444",
    "info": "#3b82f6",
    "success": "#10b981",
    "text": "#e2e8f0",
    "text_dim": "#94a3b8",
    "soil": "#8b5cf6",
    "temp": "#ef4444",
    "humidity": "#3b82f6",
    "light": "#f59e0b",
    "water": "#06b6d4",
    "pump_on": "#10b981",
    "pump_off": "#64748b",
}


def setup_plot_style():
    """Apply premium dark theme to matplotlib plots."""
    plt.rcParams.update({
        "figure.facecolor": COLORS["bg_dark"],
        "axes.facecolor": COLORS["bg_card"],
        "axes.edgecolor": COLORS["text_dim"],
        "axes.labelcolor": COLORS["text"],
        "text.color": COLORS["text"],
        "xtick.color": COLORS["text_dim"],
        "ytick.color": COLORS["text_dim"],
        "grid.color": "#2d2d5e",
        "grid.alpha": 0.5,
        "font.size": 10,
        "axes.titlesize": 14,
        "axes.labelsize": 11,
        "legend.facecolor": COLORS["bg_card"],
        "legend.edgecolor": COLORS["text_dim"],
        "legend.fontsize": 9,
    })


def generate_sensor_trends(csv_path, output_dir="outputs"):
    """
    Generate a multi-panel sensor trends chart.

    Creates a professional 4-panel figure showing:
    - Soil Moisture over time
    - Temperature over time
    - Humidity over time
    - Light Intensity and Water Level over time

    Args:
        csv_path (str): Path to the sensor readings CSV file.
        output_dir (str): Directory to save the output chart.

    Returns:
        str: Path to the saved chart image.
    """
    setup_plot_style()
    os.makedirs(output_dir, exist_ok=True)

    # Load data
    df = pd.read_csv(csv_path)
    df["timestamp"] = pd.to_datetime(df["timestamp"])

    fig, axes = plt.subplots(2, 2, figsize=(16, 10))
    fig.suptitle("🌾 Smart Agriculture — 24-Hour Sensor Trends",
                 fontsize=18, fontweight="bold", color=COLORS["primary"],
                 y=0.98)

    # === Panel 1: Soil Moisture ===
    ax1 = axes[0, 0]
    ax1.fill_between(df["timestamp"], df["soil_moisture"],
                     alpha=0.3, color=COLORS["soil"])
    ax1.plot(df["timestamp"], df["soil_moisture"],
             color=COLORS["soil"], linewidth=2, label="Soil Moisture")
    ax1.axhline(y=30, color=COLORS["danger"], linestyle="--",
                alpha=0.7, label="Low Threshold (30%)")
    ax1.axhline(y=70, color=COLORS["success"], linestyle="--",
                alpha=0.7, label="High Threshold (70%)")
    ax1.set_title("💧 Soil Moisture (%)", fontweight="bold")
    ax1.set_ylabel("Moisture (%)")
    ax1.legend(loc="upper right")
    ax1.grid(True, alpha=0.3)
    ax1.set_ylim(0, 100)

    # === Panel 2: Temperature ===
    ax2 = axes[0, 1]
    ax2.fill_between(df["timestamp"], df["temperature"],
                     alpha=0.3, color=COLORS["temp"])
    ax2.plot(df["timestamp"], df["temperature"],
             color=COLORS["temp"], linewidth=2, label="Temperature")
    ax2.axhline(y=38, color=COLORS["danger"], linestyle="--",
                alpha=0.7, label="High Threshold (38°C)")
    ax2.axhline(y=15, color=COLORS["info"], linestyle="--",
                alpha=0.7, label="Low Threshold (15°C)")
    ax2.set_title("🌡️ Temperature (°C)", fontweight="bold")
    ax2.set_ylabel("Temperature (°C)")
    ax2.legend(loc="upper right")
    ax2.grid(True, alpha=0.3)

    # === Panel 3: Humidity ===
    ax3 = axes[1, 0]
    ax3.fill_between(df["timestamp"], df["humidity"],
                     alpha=0.3, color=COLORS["humidity"])
    ax3.plot(df["timestamp"], df["humidity"],
             color=COLORS["humidity"], linewidth=2, label="Humidity")
    ax3.axhline(y=80, color=COLORS["danger"], linestyle="--",
                alpha=0.7, label="High Threshold (80%)")
    ax3.axhline(y=30, color=COLORS["accent"], linestyle="--",
                alpha=0.7, label="Low Threshold (30%)")
    ax3.set_title("💦 Humidity (%)", fontweight="bold")
    ax3.set_ylabel("Humidity (%)")
    ax3.legend(loc="upper right")
    ax3.grid(True, alpha=0.3)
    ax3.set_ylim(0, 100)

    # === Panel 4: Light & Water Level ===
    ax4 = axes[1, 1]
    ax4_twin = ax4.twinx()

    line1 = ax4.plot(df["timestamp"], df["light_intensity"],
                     color=COLORS["light"], linewidth=2, label="Light Intensity")
    line2 = ax4_twin.plot(df["timestamp"], df["water_level"],
                          color=COLORS["water"], linewidth=2,
                          linestyle="-.", label="Water Level")

    ax4.set_title("☀️ Light & 💧 Water Level", fontweight="bold")
    ax4.set_ylabel("Light Intensity (lux)", color=COLORS["light"])
    ax4_twin.set_ylabel("Water Level (%)", color=COLORS["water"])

    # Combined legend
    lines = line1 + line2
    labels = [l.get_label() for l in lines]
    ax4.legend(lines, labels, loc="upper right")
    ax4.grid(True, alpha=0.3)

    # Format x-axis for all subplots
    for ax in axes.flat:
        ax.xaxis.set_major_formatter(mdates.DateFormatter("%H:%M"))
        ax.tick_params(axis="x", rotation=45)

    plt.tight_layout(rect=[0, 0, 1, 0.95])

    output_path = os.path.join(output_dir, "sensor_trends.png")
    plt.savefig(output_path, dpi=150, bbox_inches="tight",
                facecolor=COLORS["bg_dark"])
    plt.close()

    return output_path


def generate_pump_timeline(csv_path, output_dir="outputs"):
    """
    Generate a pump activity timeline chart.

    Shows when the irrigation pump was ON vs OFF over the
    monitoring period as a colored bar chart.

    Args:
        csv_path (str): Path to the sensor readings CSV file.
        output_dir (str): Directory to save the output chart.

    Returns:
        str: Path to the saved chart image.
    """
    setup_plot_style()
    os.makedirs(output_dir, exist_ok=True)

    df = pd.read_csv(csv_path)
    df["timestamp"] = pd.to_datetime(df["timestamp"])
    df["pump_numeric"] = (df["pump_status"] == "ON").astype(int)

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(14, 7),
                                    gridspec_kw={"height_ratios": [1, 2]})
    fig.suptitle("🔧 Irrigation Pump Activity Timeline",
                 fontsize=16, fontweight="bold", color=COLORS["primary"],
                 y=0.98)

    # === Panel 1: Pump ON/OFF Bar ===
    colors = [COLORS["pump_on"] if s == "ON" else COLORS["pump_off"]
              for s in df["pump_status"]]
    ax1.bar(range(len(df)), df["pump_numeric"], color=colors, width=1.0)
    ax1.set_ylabel("Pump State")
    ax1.set_yticks([0, 1])
    ax1.set_yticklabels(["OFF", "ON"])
    ax1.set_title("Pump ON/OFF Status", fontweight="bold")
    ax1.set_xlim(0, len(df))

    # === Panel 2: Soil Moisture with Pump Overlay ===
    ax2.fill_between(range(len(df)), df["soil_moisture"],
                     alpha=0.3, color=COLORS["soil"])
    ax2.plot(range(len(df)), df["soil_moisture"],
             color=COLORS["soil"], linewidth=1.5, label="Soil Moisture")

    # Highlight pump ON periods
    pump_on_mask = df["pump_numeric"] == 1
    if pump_on_mask.any():
        ax2.fill_between(range(len(df)), 0, 100,
                         where=pump_on_mask,
                         alpha=0.1, color=COLORS["pump_on"],
                         label="Pump Active Period")

    ax2.axhline(y=30, color=COLORS["danger"], linestyle="--",
                alpha=0.7, label="Pump ON Threshold")
    ax2.set_ylabel("Soil Moisture (%)")
    ax2.set_xlabel("Reading Number")
    ax2.set_title("Soil Moisture & Pump Correlation", fontweight="bold")
    ax2.legend(loc="upper right")
    ax2.grid(True, alpha=0.3)
    ax2.set_ylim(0, 100)

    plt.tight_layout(rect=[0, 0, 1, 0.95])

    output_path = os.path.join(output_dir, "pump_activity.png")
    plt.savefig(output_path, dpi=150, bbox_inches="tight",
                facecolor=COLORS["bg_dark"])
    plt.close()

    return output_path


def generate_alert_distribution(csv_path, output_dir="outputs"):
    """
    Generate an alert distribution pie/donut chart.

    Shows the breakdown of alerts by type (soil, temperature,
    humidity, water level).

    Args:
        csv_path (str): Path to the sensor readings CSV file.
        output_dir (str): Directory to save the output chart.

    Returns:
        str: Path to the saved chart image.
    """
    setup_plot_style()
    os.makedirs(output_dir, exist_ok=True)

    df = pd.read_csv(csv_path)

    # Count alert types
    alert_types = {
        "Low Soil Moisture": 0,
        "High Temperature": 0,
        "High Humidity": 0,
        "Low Water Level": 0,
        "No Alerts": 0
    }

    for alerts_str in df["alerts"]:
        if alerts_str == "None" or pd.isna(alerts_str):
            alert_types["No Alerts"] += 1
        else:
            if "soil moisture" in str(alerts_str).lower():
                alert_types["Low Soil Moisture"] += 1
            if "temperature" in str(alerts_str).lower():
                alert_types["High Temperature"] += 1
            if "humidity" in str(alerts_str).lower():
                alert_types["High Humidity"] += 1
            if "water level" in str(alerts_str).lower():
                alert_types["Low Water Level"] += 1

    # Filter out zero counts
    filtered = {k: v for k, v in alert_types.items() if v > 0}

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    fig.suptitle("🚨 Alert Distribution Analysis",
                 fontsize=16, fontweight="bold", color=COLORS["primary"],
                 y=0.98)

    # === Donut Chart ===
    colors_list = [COLORS["soil"], COLORS["temp"], COLORS["humidity"],
                   COLORS["water"], COLORS["text_dim"]]
    colors_filtered = colors_list[:len(filtered)]

    wedges, texts, autotexts = ax1.pie(
        filtered.values(), labels=filtered.keys(),
        colors=colors_filtered, autopct="%1.1f%%",
        startangle=90, pctdistance=0.75,
        wedgeprops=dict(width=0.4, edgecolor=COLORS["bg_dark"])
    )
    for text in texts:
        text.set_color(COLORS["text"])
        text.set_fontsize(9)
    for autotext in autotexts:
        autotext.set_color(COLORS["text"])
        autotext.set_fontsize(8)
    ax1.set_title("Alert Type Distribution", fontweight="bold")

    # === Bar Chart ===
    bars = ax2.barh(list(filtered.keys()), list(filtered.values()),
                    color=colors_filtered, edgecolor=COLORS["bg_dark"],
                    height=0.5)
    ax2.set_xlabel("Count")
    ax2.set_title("Alert Frequency", fontweight="bold")
    ax2.grid(True, alpha=0.3, axis="x")

    # Add value labels on bars
    for bar, val in zip(bars, filtered.values()):
        ax2.text(bar.get_width() + 0.5, bar.get_y() + bar.get_height() / 2,
                 str(val), va="center", color=COLORS["text"], fontweight="bold")

    plt.tight_layout(rect=[0, 0, 1, 0.95])

    output_path = os.path.join(output_dir, "alert_distribution.png")
    plt.savefig(output_path, dpi=150, bbox_inches="tight",
                facecolor=COLORS["bg_dark"])
    plt.close()

    return output_path


def generate_correlation_heatmap(csv_path, output_dir="outputs"):
    """
    Generate a sensor correlation heatmap.

    Shows how different sensor readings correlate with each other,
    helping identify relationships (e.g., temp vs humidity inverse
    correlation).

    Args:
        csv_path (str): Path to the sensor readings CSV file.
        output_dir (str): Directory to save the output chart.

    Returns:
        str: Path to the saved chart image.
    """
    setup_plot_style()
    os.makedirs(output_dir, exist_ok=True)

    df = pd.read_csv(csv_path)

    # Select numeric sensor columns
    sensor_cols = ["soil_moisture", "temperature", "humidity",
                   "light_intensity", "water_level"]
    correlation = df[sensor_cols].corr()

    # Pretty labels
    labels = ["Soil\nMoisture", "Temperature", "Humidity",
              "Light\nIntensity", "Water\nLevel"]

    fig, ax = plt.subplots(figsize=(8, 7))
    fig.suptitle("📊 Sensor Correlation Heatmap",
                 fontsize=16, fontweight="bold", color=COLORS["primary"],
                 y=0.98)

    # Create heatmap
    im = ax.imshow(correlation.values, cmap="RdYlGn", vmin=-1, vmax=1,
                   aspect="auto")

    # Add colorbar
    cbar = plt.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
    cbar.ax.yaxis.set_tick_params(color=COLORS["text"])
    cbar.outline.set_edgecolor(COLORS["text_dim"])
    plt.setp(plt.getp(cbar.ax.axes, "yticklabels"), color=COLORS["text"])

    # Add labels
    ax.set_xticks(range(len(labels)))
    ax.set_yticks(range(len(labels)))
    ax.set_xticklabels(labels, fontsize=9)
    ax.set_yticklabels(labels, fontsize=9)

    # Add correlation values in cells
    for i in range(len(labels)):
        for j in range(len(labels)):
            val = correlation.values[i, j]
            text_color = "white" if abs(val) > 0.5 else COLORS["text"]
            ax.text(j, i, f"{val:.2f}", ha="center", va="center",
                    color=text_color, fontsize=11, fontweight="bold")

    ax.set_title("Pearson Correlation Between Sensors", fontweight="bold",
                 pad=10)

    plt.tight_layout(rect=[0, 0, 1, 0.95])

    output_path = os.path.join(output_dir, "sensor_correlation.png")
    plt.savefig(output_path, dpi=150, bbox_inches="tight",
                facecolor=COLORS["bg_dark"])
    plt.close()

    return output_path


def generate_all_outputs(csv_path, output_dir="outputs"):
    """
    Generate all visualization outputs at once.

    Args:
        csv_path (str): Path to the sensor readings CSV file.
        output_dir (str): Directory to save all outputs.

    Returns:
        list: Paths to all generated output files.
    """
    print("\n" + "=" * 55)
    print("  📊 Generating Visualization Outputs...")
    print("=" * 55)

    outputs = []

    # 1. Sensor Trends
    path = generate_sensor_trends(csv_path, output_dir)
    print(f"  ✅ Sensor trends chart:    {path}")
    outputs.append(path)

    # 2. Pump Activity
    path = generate_pump_timeline(csv_path, output_dir)
    print(f"  ✅ Pump activity timeline: {path}")
    outputs.append(path)

    # 3. Alert Distribution
    path = generate_alert_distribution(csv_path, output_dir)
    print(f"  ✅ Alert distribution:     {path}")
    outputs.append(path)

    # 4. Correlation Heatmap
    path = generate_correlation_heatmap(csv_path, output_dir)
    print(f"  ✅ Correlation heatmap:    {path}")
    outputs.append(path)

    print(f"\n  📁 All {len(outputs)} outputs saved to: {output_dir}/")
    print("=" * 55)

    return outputs


# ================================================================
#  Quick Test — Run this file directly to generate sample outputs
# ================================================================
if __name__ == "__main__":
    from data_logger import DataLogger

    print("=" * 55)
    print("  📊 Output Generator — Test Run")
    print("=" * 55)

    # Generate sample data first
    logger = DataLogger(data_dir="data")
    sample_path = logger.generate_sample_data()
    print(f"  📄 Sample data generated: {sample_path}")

    # Generate all outputs
    if sample_path:
        generate_all_outputs(sample_path, output_dir="outputs")

    print("\n✅ Output generation test complete!")
