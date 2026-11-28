CREATE TABLE IF NOT EXISTS incidents (
    incident_id VARCHAR(30) PRIMARY KEY,
    incident_date DATE NOT NULL,
    incident_time TIME NOT NULL,
    area VARCHAR(100) NOT NULL,
    incident_type VARCHAR(100) NOT NULL,
    latitude DOUBLE PRECISION,
    longitude DOUBLE PRECISION,
    source VARCHAR(100)
);

-- Example aggregate query: count synthetic reported incidents by area.
SELECT area, COUNT(*) AS reported_incident_count
FROM incidents
GROUP BY area
ORDER BY reported_incident_count DESC;

-- Example time-pattern query.
SELECT EXTRACT(HOUR FROM incident_time) AS hour,
       COUNT(*) AS reported_incident_count
FROM incidents
GROUP BY hour
ORDER BY hour;
