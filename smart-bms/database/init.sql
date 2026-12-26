CREATE EXTENSION IF NOT EXISTS timescaledb;

\i /docker-entrypoint-initdb.d/schema.sql

\i /docker-entrypoint-initdb.d/seed.sql