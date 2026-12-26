# Smart-Building-Management-System
a complete IoT telemetry pipeline that simulates a real building's sensor network, streams data in real time over MQTT, stores time-series readings in TimescaleDB, and serves analytics, alerts, forecasting, a live dashboard, and an interactive digital twin through a FastAPI backend.
Sample space: a bespoke 105 m² residential apartment (custom AutoCAD floor plan in autoCAD/) divided into 8 monitored zones — master bedroom, bedroom 2, living room, kitchen, bathroom 1, bathroom 2, hallway, balcony — covering HVAC (temperature/humidity), lighting-adjacent energy consumption, space occupancy, air quality (CO2), and energy use.

Data flow: [Sensor Simulator] --MQTT--> [Mosquitto broker] --> [Ingestion service] --> [TimescaleDB] with [FastAPI] on top serving both the [ML/analysis layer] and the [Dashboard + Digital Twin]. MQTT topic contract: bms/{room_id}/{sensor_type} (e.g. bms/kitchen/energy).

Data model (Building → Room → Sensor → Reading hierarchy): rooms, sensors (temperature / humidity / occupancy / co2 / energy, each bound to a unique MQTT topic), readings as a TimescaleDB hypertable (sensor_id + time + value), alerts (spike / drift / dropout / threshold at low–medium–high severity), plus predictions for ML forecasts (energy tomorrow, temperature next hour, CO2 forecast).

Monitored systems & KPIs: HVAC, lighting, energy consumption, occupancy, air quality — targeting (1) energy optimization from occupancy patterns, (2) predictive maintenance, (3) occupant comfort, (4) anomaly detection in consumption/sensor behavior.

Tech stack: Python · MQTT (Eclipse Mosquitto, ports 1883/9001) · TimescaleDB 2.15 on PostgreSQL 16 (port 5432, initialized from database/{init,schema,seed}.sql) · FastAPI + SQLAlchemy + psycopg2 · scikit-learn / statsmodels / Prophet · Streamlit + Plotly dashboard · pgAdmin (port 5050) · Docker Compose (docker-compose up -d brings up Mosquitto + TimescaleDB + pgAdmin).

Status: Phase 0 (domain brief) and Phase 1 (architecture, schema, repo skeleton) complete; simulator engine skeleton (per-room temperature/humidity/occupancy/CO2/energy generators, building factory, MQTT publisher) and ingestion subscriber/validator/database-writer scaffolding are in place; phases 3–7 (full pipeline + API wiring, ML notebooks, dashboard + digital twin assets, integration/deploy, documentation/portfolio) remain open per the README phase checklist.
