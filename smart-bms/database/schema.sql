CREATE EXTENSION IF NOT EXISTS timescaledb;

-- =========================
-- Rooms
-- =========================

CREATE TABLE rooms (
    room_id VARCHAR(30) PRIMARY KEY,

    room_name_fa VARCHAR(60) NOT NULL,

    room_type VARCHAR(30) NOT NULL
        CHECK (
            room_type IN (
                'bedroom',
                'living',
                'kitchen',
                'bathroom',
                'hallway',
                'balcony'
            )
        ),

    area_sqm NUMERIC(5,2) NOT NULL
        CHECK (area_sqm > 0)
);

-- =========================
-- Sensors
-- =========================

CREATE TABLE sensors (

    sensor_id SERIAL PRIMARY KEY,

    room_id VARCHAR(30) NOT NULL
        REFERENCES rooms(room_id)
        ON DELETE CASCADE,

    sensor_type VARCHAR(30) NOT NULL
        CHECK (
            sensor_type IN (
                'temperature',
                'humidity',
                'occupancy',
                'co2',
                'energy'
            )
        ),

    mqtt_topic VARCHAR(100) UNIQUE NOT NULL,

    unit VARCHAR(20) NOT NULL,

    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- =========================
-- Readings
-- =========================

CREATE TABLE readings (

    time TIMESTAMPTZ NOT NULL,

    sensor_id INTEGER NOT NULL
        REFERENCES sensors(sensor_id)
        ON DELETE CASCADE,

    value DOUBLE PRECISION NOT NULL
);

SELECT create_hypertable(
    'readings',
    'time',
    if_not_exists => TRUE
);

CREATE INDEX idx_readings_sensor_time
ON readings(sensor_id, time DESC);

-- =========================
-- Alerts
-- =========================

CREATE TABLE alerts (

    alert_id SERIAL PRIMARY KEY,

    sensor_id INTEGER NOT NULL
        REFERENCES sensors(sensor_id)
        ON DELETE CASCADE,

    triggered_at TIMESTAMPTZ DEFAULT NOW(),

    alert_type VARCHAR(50) NOT NULL
        CHECK (
            alert_type IN (
                'spike',
                'drift',
                'dropout',
                'threshold'
            )
        ),

    severity VARCHAR(20) NOT NULL
        CHECK (
            severity IN (
                'low',
                'medium',
                'high'
            )
        ),

    description TEXT
);