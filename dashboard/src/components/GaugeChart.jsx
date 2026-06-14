import React from 'react';

/**
 * GaugeChart — Custom SVG semi-circular gauge with animated
 * gradient arc, value display, and threshold coloring.
 *
 * @param {Object} props
 * @param {number} props.value - Current value
 * @param {number} props.min - Minimum scale value
 * @param {number} props.max - Maximum scale value
 * @param {string} props.label - Gauge label
 * @param {string} props.unit - Unit string
 * @param {string} props.color - Primary gauge color (hex)
 * @param {string} props.gradientId - Unique ID for SVG gradient
 */
export default function GaugeChart({ value, min, max, label, unit, color, gradientId }) {
  // Gauge geometry
  const cx = 80;
  const cy = 75;
  const radius = 60;
  const startAngle = -210;    // degrees
  const endAngle = 30;        // degrees
  const totalAngle = endAngle - startAngle; // 240 degrees

  // Calculate arc path
  const circumference = 2 * Math.PI * radius;
  const arcLength = (totalAngle / 360) * circumference;

  // Calculate fill amount
  const clampedValue = Math.max(min, Math.min(max, value));
  const percent = (clampedValue - min) / (max - min);
  const fillLength = arcLength * percent;
  const emptyLength = arcLength - fillLength;

  // Convert angles to radians for start position
  const startRad = (startAngle * Math.PI) / 180;

  // SVG arc using stroke-dasharray
  const dashArray = `${fillLength} ${emptyLength}`;
  const dashOffset = 0;

  // Create arc path
  const arcStartX = cx + radius * Math.cos(startRad);
  const arcStartY = cy - radius * Math.sin(startRad);

  // Determine value color based on thresholds
  const getValueColor = () => {
    if (label.toLowerCase().includes('soil')) {
      return value < 30 ? '#ef4444' : value > 70 ? '#f59e0b' : '#10b981';
    }
    if (label.toLowerCase().includes('temp')) {
      return value > 38 ? '#ef4444' : value < 15 ? '#3b82f6' : '#10b981';
    }
    if (label.toLowerCase().includes('water')) {
      return value < 20 ? '#ef4444' : '#10b981';
    }
    return '#10b981';
  };

  // Describe the arc using an SVG path for better control
  function describeArc(cx, cy, radius, startAngle, endAngle) {
    const start = polarToCartesian(cx, cy, radius, endAngle);
    const end = polarToCartesian(cx, cy, radius, startAngle);
    const largeArcFlag = endAngle - startAngle <= 180 ? '0' : '1';
    return `M ${start.x} ${start.y} A ${radius} ${radius} 0 ${largeArcFlag} 0 ${end.x} ${end.y}`;
  }

  function polarToCartesian(cx, cy, radius, angleDeg) {
    const angleRad = ((angleDeg - 90) * Math.PI) / 180;
    return {
      x: cx + radius * Math.cos(angleRad),
      y: cy + radius * Math.sin(angleRad),
    };
  }

  const trackPath = describeArc(cx, cy, radius, -120, 120);
  const valuePath = describeArc(cx, cy, radius, -120, -120 + 240 * percent);

  return (
    <div className="gauge-card">
      <svg className="gauge-svg" viewBox="0 0 160 110">
        <defs>
          <linearGradient id={gradientId} x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stopColor={color} stopOpacity="0.6" />
            <stop offset="100%" stopColor={color} stopOpacity="1" />
          </linearGradient>
          <filter id={`glow-${gradientId}`}>
            <feGaussianBlur stdDeviation="3" result="blur" />
            <feMerge>
              <feMergeNode in="blur" />
              <feMergeNode in="SourceGraphic" />
            </feMerge>
          </filter>
        </defs>

        {/* Track (background arc) */}
        <path
          d={trackPath}
          fill="none"
          stroke="rgba(255,255,255,0.06)"
          strokeWidth="10"
          strokeLinecap="round"
        />

        {/* Filled arc */}
        {percent > 0 && (
          <path
            d={valuePath}
            fill="none"
            stroke={`url(#${gradientId})`}
            strokeWidth="10"
            strokeLinecap="round"
            filter={`url(#glow-${gradientId})`}
            style={{
              transition: 'all 1s cubic-bezier(0.4, 0, 0.2, 1)',
            }}
          />
        )}

        {/* Center value */}
        <text
          x={cx}
          y={cy - 6}
          textAnchor="middle"
          className="gauge-value-text"
          fontSize="22"
        >
          {typeof value === 'number' ? value.toFixed(value < 100 ? 1 : 0) : value}
        </text>
        <text
          x={cx}
          y={cy + 12}
          textAnchor="middle"
          className="gauge-unit-text"
          fontSize="11"
        >
          {unit}
        </text>

        {/* Min / Max labels */}
        <text x="15" y="100" fontSize="9" fill="#5a6a80" textAnchor="middle">
          {min}
        </text>
        <text x="145" y="100" fontSize="9" fill="#5a6a80" textAnchor="middle">
          {max}
        </text>
      </svg>
      <div className="gauge-label">{label}</div>
    </div>
  );
}
