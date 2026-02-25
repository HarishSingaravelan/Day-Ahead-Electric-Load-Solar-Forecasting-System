CREATE TABLE IF NOT EXISTS historical_load (
    timestamp DATETIME PRIMARY KEY,
    load_mw FLOAT,
    temperature FLOAT,
    solar_ghi FLOAT
);

CREATE TABLE IF NOT EXISTS forecast_output (
    forecast_time DATETIME PRIMARY KEY,
    predicted_load_mw FLOAT,
    p10_bound FLOAT,
    p90_bound FLOAT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);