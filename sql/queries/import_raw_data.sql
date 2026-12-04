COPY raw_diabetes_data
FROM 'C:/ICUFlow/data/raw/diabetic_data.csv'
DELIMITER ','
CSV HEADER;

SELECT COUNT(*) FROM raw_diabetes_data;