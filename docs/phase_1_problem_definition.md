# Phase 1: Problem Definition & Clinical Cohort Specification

## 1. Study Goals
- **Task 1:** Unplanned 30-day hospital readmission prediction (Binary Classification)
- **Task 2:** Length of Stay (LOS) prediction (Regression)

## 2. Window Definitions
- **Observation Window:** Full inpatient record prior to discharge decision ($T_{pred}$)
- **Outcome Window:** 30 days post-discharge date

## 3. Exclusion Criteria
- Encounters missing critical discharge disposition status
- Duplicate encounter logs without clinical events

## 4. Leakage Prevention Strategy
- Feature cutoffs set strictly at $T_{pred}$
- Train/Val/Test splits grouped by `patient_nbr` to avoid data contamination