/*
 * =================================================================
 *  🌾 IoT-Enabled Smart Agriculture Monitoring System
 *  Arduino/ESP32 Code
 * =================================================================
 *
 *  This sketch reads data from agricultural sensors and controls
 *  an irrigation pump based on soil moisture thresholds.
 *
 *  Hardware Components:
 *    - Arduino UNO / ESP32
 *    - DHT22 (Temperature & Humidity Sensor)
 *    - Capacitive Soil Moisture Sensor (Analog)
 *    - LDR (Light Dependent Resistor) (Analog)
 *    - HC-SR04 Ultrasonic Sensor (Water Level)
 *    - Relay Module (Pump Control)
 *    - 16x2 LCD Display (Optional)
 *
 *  Pin Connections:
 *    DHT22 Data     → Pin 2
 *    Soil Moisture   → A0 (Analog)
 *    LDR            → A1 (Analog)
 *    HC-SR04 Trig   → Pin 9
 *    HC-SR04 Echo   → Pin 10
 *    Relay (Pump)   → Pin 7
 *    Status LED     → Pin 13
 *
 *  Author: CH S K CHAITANYA
 *  Project: IoT Smart Agriculture Monitoring System
 * =================================================================
 */

// ========================
// Library Includes
// ========================
#include <DHT.h>

// ========================
// Pin Definitions
// ========================
#define DHT_PIN         2       // DHT22 data pin
#define DHT_TYPE        DHT22   // DHT sensor type (DHT11 or DHT22)
#define SOIL_PIN        A0      // Soil moisture sensor analog pin
#define LDR_PIN         A1      // LDR sensor analog pin
#define TRIG_PIN        9       // Ultrasonic sensor trigger pin
#define ECHO_PIN        10      // Ultrasonic sensor echo pin
#define RELAY_PIN       7       // Relay module pin (pump control)
#define LED_PIN         13      // Built-in LED for status

// ========================
// Threshold Configuration
// ========================
// Soil Moisture Thresholds (0-100%)
#define SOIL_DRY_THRESHOLD      30      // Below this → pump ON
#define SOIL_WET_THRESHOLD      70      // Above this → pump OFF

// Temperature Thresholds (°C)
#define TEMP_LOW_THRESHOLD      15      // Below this → cold alert
#define TEMP_HIGH_THRESHOLD     38      // Above this → heat alert
#define TEMP_CRITICAL           42      // Above this → critical alert

// Humidity Thresholds (%)
#define HUMIDITY_LOW            30      // Below this → dry air alert
#define HUMIDITY_HIGH           80      // Above this → fungal risk

// Water Level Thresholds (%)
#define WATER_LOW_THRESHOLD     20      // Below this → low water warning
#define WATER_CRITICAL          10      // Below this → disable pump

// Light Thresholds
#define LIGHT_LOW               100     // Below this → low light (night)
#define LIGHT_HIGH              900     // Above this → excessive light

// Tank height in centimeters (for water level calculation)
#define TANK_HEIGHT_CM          30      // Water tank height

// ========================
// Timing Configuration
// ========================
#define READING_INTERVAL        5000    // Read sensors every 5 seconds (ms)
#define SERIAL_BAUD_RATE        9600    // Serial monitor baud rate

// ========================
// Global Variables
// ========================
DHT dht(DHT_PIN, DHT_TYPE);

// Sensor readings
float soilMoisture   = 0.0;
float temperature    = 0.0;
float humidity       = 0.0;
int   lightIntensity = 0;
float waterLevel     = 0.0;

// System state
bool  pumpActive     = false;
bool  pumpLocked     = false;  // Locked when water is critically low
int   alertCount     = 0;
unsigned long lastReadTime = 0;
int   readingNumber  = 0;

// ========================
// Setup Function
// ========================
void setup() {
    // Initialize serial communication
    Serial.begin(SERIAL_BAUD_RATE);

    // Initialize DHT sensor
    dht.begin();

    // Configure pin modes
    pinMode(SOIL_PIN, INPUT);
    pinMode(LDR_PIN, INPUT);
    pinMode(TRIG_PIN, OUTPUT);
    pinMode(ECHO_PIN, INPUT);
    pinMode(RELAY_PIN, OUTPUT);
    pinMode(LED_PIN, OUTPUT);

    // Ensure pump is OFF at startup
    digitalWrite(RELAY_PIN, LOW);
    digitalWrite(LED_PIN, LOW);

    // Print startup banner
    printBanner();

    // Small delay for sensor stabilization
    delay(2000);

    Serial.println(F("✅ System initialized. Starting monitoring..."));
    Serial.println(F("================================================\n"));
}

// ========================
// Main Loop
// ========================
void loop() {
    unsigned long currentTime = millis();

    // Check if it's time for a new reading
    if (currentTime - lastReadTime >= READING_INTERVAL) {
        lastReadTime = currentTime;
        readingNumber++;

        // Step 1: Read all sensors
        readSensors();

        // Step 2: Evaluate thresholds and control pump
        evaluateThresholds();

        // Step 3: Display readings on serial monitor
        printReadings();

        // Step 4: Generate alerts
        generateAlerts();

        Serial.println();  // Blank line between readings
    }
}

// ========================
// Sensor Reading Functions
// ========================

/**
 * Read all sensor values.
 * Converts raw analog readings to meaningful units.
 */
void readSensors() {
    // --- Read Temperature & Humidity (DHT22) ---
    humidity = dht.readHumidity();
    temperature = dht.readTemperature();  // Celsius

    // Check if DHT reading failed
    if (isnan(humidity) || isnan(temperature)) {
        Serial.println(F("⚠️ DHT sensor read failed! Using last values."));
        // Keep previous values (don't update)
    }

    // --- Read Soil Moisture (Analog) ---
    // Raw value: 0 (wet) to 1023 (dry) for capacitive sensor
    int rawSoil = analogRead(SOIL_PIN);
    // Map to percentage: 0% = dry, 100% = wet
    soilMoisture = map(rawSoil, 1023, 0, 0, 100);
    soilMoisture = constrain(soilMoisture, 0, 100);

    // --- Read Light Intensity (LDR) ---
    // Raw value: 0 (dark) to 1023 (bright)
    int rawLight = analogRead(LDR_PIN);
    lightIntensity = map(rawLight, 0, 1023, 0, 1000);

    // --- Read Water Level (Ultrasonic HC-SR04) ---
    waterLevel = readWaterLevel();
}

/**
 * Read water level using HC-SR04 ultrasonic sensor.
 * Measures distance to water surface and calculates fill percentage.
 *
 * Returns: Water level as percentage (0-100%)
 */
float readWaterLevel() {
    // Send ultrasonic pulse
    digitalWrite(TRIG_PIN, LOW);
    delayMicroseconds(2);
    digitalWrite(TRIG_PIN, HIGH);
    delayMicroseconds(10);
    digitalWrite(TRIG_PIN, LOW);

    // Measure echo duration
    long duration = pulseIn(ECHO_PIN, HIGH, 30000);  // 30ms timeout

    // Calculate distance in cm
    float distance = (duration * 0.034) / 2.0;

    // Convert distance to water level percentage
    // If distance == 0, sensor error → use tank height (empty reading)
    if (distance <= 0 || distance > TANK_HEIGHT_CM) {
        distance = TANK_HEIGHT_CM;
    }

    // Water level = inverse of distance to surface
    float level = ((TANK_HEIGHT_CM - distance) / TANK_HEIGHT_CM) * 100.0;
    level = constrain(level, 0, 100);

    return level;
}

// ========================
// Threshold & Pump Control
// ========================

/**
 * Evaluate sensor readings against thresholds.
 * Controls the irrigation pump with hysteresis logic.
 */
void evaluateThresholds() {
    alertCount = 0;

    // --- Water Level Safety Check ---
    if (waterLevel <= WATER_CRITICAL) {
        // CRITICAL: Lock pump OFF to protect from dry running
        pumpLocked = true;
        pumpActive = false;
    } else {
        pumpLocked = false;
    }

    // --- Soil Moisture → Pump Decision ---
    if (!pumpLocked) {
        if (soilMoisture <= SOIL_DRY_THRESHOLD) {
            // Soil too dry → Turn pump ON
            pumpActive = true;
        } else if (soilMoisture >= SOIL_WET_THRESHOLD) {
            // Soil wet enough → Turn pump OFF
            pumpActive = false;
        }
        // If between thresholds, maintain current state (hysteresis)
    }

    // --- Apply Pump State ---
    if (pumpActive && !pumpLocked) {
        digitalWrite(RELAY_PIN, HIGH);  // Pump ON
        digitalWrite(LED_PIN, HIGH);    // LED ON (visual indicator)
    } else {
        digitalWrite(RELAY_PIN, LOW);   // Pump OFF
        digitalWrite(LED_PIN, LOW);     // LED OFF
    }
}

// ========================
// Display Functions
// ========================

/**
 * Print formatted sensor readings to serial monitor.
 */
void printReadings() {
    Serial.print(F("┌─── Reading #"));
    Serial.print(readingNumber);
    Serial.println(F(" ─────────────────────────────────┐"));

    Serial.print(F("│  💧 Soil Moisture:   "));
    Serial.print(soilMoisture, 1);
    Serial.print(F(" %"));
    printStatus(soilMoisture, SOIL_DRY_THRESHOLD, SOIL_WET_THRESHOLD, true);

    Serial.print(F("│  🌡️ Temperature:     "));
    Serial.print(temperature, 1);
    Serial.print(F(" °C"));
    printStatus(temperature, TEMP_LOW_THRESHOLD, TEMP_HIGH_THRESHOLD, false);

    Serial.print(F("│  💦 Humidity:        "));
    Serial.print(humidity, 1);
    Serial.print(F(" %"));
    printStatus(humidity, HUMIDITY_LOW, HUMIDITY_HIGH, false);

    Serial.print(F("│  ☀️ Light Intensity: "));
    Serial.print(lightIntensity);
    Serial.println(F(" lux"));

    Serial.print(F("│  🚰 Water Level:     "));
    Serial.print(waterLevel, 1);
    Serial.print(F(" %"));
    if (waterLevel <= WATER_CRITICAL) {
        Serial.println(F("  [CRITICAL]"));
    } else if (waterLevel <= WATER_LOW_THRESHOLD) {
        Serial.println(F("  [LOW]"));
    } else {
        Serial.println(F("  [OK]"));
    }

    Serial.print(F("│  🔧 Pump Status:     "));
    if (pumpLocked) {
        Serial.println(F("🔒 LOCKED OFF (Low Water)"));
    } else if (pumpActive) {
        Serial.println(F("🟢 ON (Irrigating)"));
    } else {
        Serial.println(F("🔴 OFF"));
    }

    Serial.println(F("└────────────────────────────────────────────┘"));
}

/**
 * Print status indicator based on value and thresholds.
 */
void printStatus(float value, float low, float high, bool invertLogic) {
    if (invertLogic) {
        // For soil moisture: low value = bad
        if (value <= low) {
            Serial.println(F("  [LOW ⚠️]"));
        } else if (value >= high) {
            Serial.println(F("  [HIGH]"));
        } else {
            Serial.println(F("  [OK ✅]"));
        }
    } else {
        if (value <= low) {
            Serial.println(F("  [LOW ⚠️]"));
        } else if (value >= high) {
            Serial.println(F("  [HIGH ⚠️]"));
        } else {
            Serial.println(F("  [OK ✅]"));
        }
    }
}

// ========================
// Alert Generation
// ========================

/**
 * Check thresholds and print alert messages.
 */
void generateAlerts() {
    bool hasAlerts = false;

    // Soil Moisture Alerts
    if (soilMoisture <= SOIL_DRY_THRESHOLD) {
        Serial.print(F("  🚨 ALERT: Soil moisture LOW ("));
        Serial.print(soilMoisture, 1);
        Serial.println(F("%)! Irrigation activated."));
        hasAlerts = true;
        alertCount++;
    }

    // Temperature Alerts
    if (temperature >= TEMP_CRITICAL) {
        Serial.print(F("  🔥 CRITICAL: Extreme temperature ("));
        Serial.print(temperature, 1);
        Serial.println(F("°C)! Crop damage risk!"));
        hasAlerts = true;
        alertCount++;
    } else if (temperature >= TEMP_HIGH_THRESHOLD) {
        Serial.print(F("  ⚡ WARNING: High temperature ("));
        Serial.print(temperature, 1);
        Serial.println(F("°C). Consider shade/misting."));
        hasAlerts = true;
        alertCount++;
    } else if (temperature <= TEMP_LOW_THRESHOLD) {
        Serial.print(F("  ❄️ WARNING: Low temperature ("));
        Serial.print(temperature, 1);
        Serial.println(F("°C). Frost risk!"));
        hasAlerts = true;
        alertCount++;
    }

    // Humidity Alerts
    if (humidity >= HUMIDITY_HIGH) {
        Serial.print(F("  💦 WARNING: High humidity ("));
        Serial.print(humidity, 1);
        Serial.println(F("%). Fungal disease risk!"));
        hasAlerts = true;
        alertCount++;
    } else if (humidity <= HUMIDITY_LOW) {
        Serial.print(F("  🏜️ WARNING: Low humidity ("));
        Serial.print(humidity, 1);
        Serial.println(F("%). Transpiration stress."));
        hasAlerts = true;
        alertCount++;
    }

    // Water Level Alerts
    if (waterLevel <= WATER_CRITICAL) {
        Serial.print(F("  🚨 CRITICAL: Water level CRITICAL ("));
        Serial.print(waterLevel, 1);
        Serial.println(F("%)! Pump disabled!"));
        hasAlerts = true;
        alertCount++;
    } else if (waterLevel <= WATER_LOW_THRESHOLD) {
        Serial.print(F("  ⚡ WARNING: Water level low ("));
        Serial.print(waterLevel, 1);
        Serial.println(F("%). Refill tank."));
        hasAlerts = true;
        alertCount++;
    }

    if (!hasAlerts) {
        Serial.println(F("  ✅ All sensors normal. No alerts."));
    }
}

// ========================
// Startup Banner
// ========================

/**
 * Print the startup banner with project info.
 */
void printBanner() {
    Serial.println();
    Serial.println(F("╔══════════════════════════════════════════════╗"));
    Serial.println(F("║                                              ║"));
    Serial.println(F("║  🌾 Smart Agriculture Monitoring System      ║"));
    Serial.println(F("║     IoT-Enabled Sensor & Irrigation Control  ║"));
    Serial.println(F("║                                              ║"));
    Serial.println(F("╠══════════════════════════════════════════════╣"));
    Serial.println(F("║  Sensors:                                    ║"));
    Serial.println(F("║    DHT22  → Temperature & Humidity           ║"));
    Serial.println(F("║    Soil   → Capacitive Moisture Sensor       ║"));
    Serial.println(F("║    LDR    → Light Intensity                  ║"));
    Serial.println(F("║    HC-SR04→ Water Level (Ultrasonic)         ║"));
    Serial.println(F("║  Output:                                     ║"));
    Serial.println(F("║    Relay  → Water Pump Control               ║"));
    Serial.println(F("║    LED    → Status Indicator                 ║"));
    Serial.println(F("╠══════════════════════════════════════════════╣"));
    Serial.println(F("║  Thresholds:                                 ║"));
    Serial.print(F("║    Soil Dry:  < "));
    Serial.print(SOIL_DRY_THRESHOLD);
    Serial.println(F("%  → Pump ON              ║"));
    Serial.print(F("║    Soil Wet:  > "));
    Serial.print(SOIL_WET_THRESHOLD);
    Serial.println(F("%  → Pump OFF             ║"));
    Serial.print(F("║    Temp High: > "));
    Serial.print(TEMP_HIGH_THRESHOLD);
    Serial.println(F("°C → Heat Alert           ║"));
    Serial.print(F("║    Water Low: < "));
    Serial.print(WATER_LOW_THRESHOLD);
    Serial.println(F("%  → Low Water Alert      ║"));
    Serial.println(F("╚══════════════════════════════════════════════╝"));
    Serial.println();
}
