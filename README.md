# ICUFlow — Clinical Data Lakehouse & Readmission Prediction

## Project Overview

ICUFlow is a healthcare analytics project that integrates Data Engineering and Machine Learning to identify patients at risk of hospital readmission within 30 days.

The project focuses on transforming raw hospital encounter records into structured, model-ready data through a multi-layer data architecture.

## Objectives

- Develop a structured healthcare data pipeline.
- Perform data cleaning, transformation and feature engineering.
- Identify factors associated with hospital readmission.
- Develop and evaluate machine learning classification models.
- Establish a foundation for future patient deterioration prediction.

## Technology Stack

- Python
- PostgreSQL
- SQL
- Pandas
- NumPy
- Scikit-learn
- Jupyter Notebook
- Git and GitHub

## Data Architecture

**Bronze Layer:** Raw hospital encounter data ingestion.

**Silver Layer:** Data cleaning, missing value handling, transformation and feature engineering.

**Gold Layer:** Readmission cohort creation, patient-disjoint splitting and model-ready features.

**Machine Learning Layer:** Model training, evaluation and feature importance analysis.

## Dataset

Diabetes 130-US Hospitals for Years 1999–2008, obtained from the UCI Machine Learning Repository.

Dataset: https://archive.ics.uci.edu/dataset/296/

## Machine Learning Models

- Majority-Class Baseline
- Logistic Regression
- Random Forest

## Preliminary Validation Results

| Metric | Logistic Regression | Random Forest |
|---|---:|---:|
| F1-score | 0.2837 | 0.2965 |
| ROC-AUC | 0.6678 | 0.6801 |
| Average Precision | 0.2256 | 0.2360 |

Random Forest demonstrated comparatively better performance across the preliminary validation metrics.

## Project Structure

- `docs/` — Project documentation and data dictionary
- `sql/` — Database creation, transformation and feature engineering
- `python/` — Data preprocessing, model training and evaluation
- `scripts/` — Data engineering utilities
- `requirements.txt` — Python dependencies

## Key Features

- Bronze–Silver–Gold data architecture
- SQL-based feature engineering
- Patient history and utilization analysis
- Patient-disjoint data splitting
- Imbalanced classification
- Model comparison and threshold analysis
- Permutation feature importance

## Project Status

Under active development.

The initial data engineering pipeline and baseline machine learning experiments have been implemented. Further validation and advanced predictive modelling are planned.

## Future Scope

- Comprehensive data leakage and timing audit
- Final test-set evaluation
- Advanced machine learning and deep learning models
- Patient deterioration prediction using longitudinal clinical data
- Interactive healthcare analytics dashboard
- End-to-end pipeline automation

## Disclaimer

This project is developed for academic and research purposes. It is not intended for clinical diagnosis or medical decision-making.