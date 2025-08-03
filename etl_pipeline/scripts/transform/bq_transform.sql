CREATE OR REPLACE TABLE your_dataset.final_data AS
SELECT id, name, timestamp
FROM your_dataset.raw_data
WHERE name IS NOT NULL;
