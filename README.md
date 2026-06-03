# 🛡️ SOC Threat Monitor: Network Intrusion Detection Pipeline

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://soc-threat-monitor-ngt7avabyzarohasmdssja.streamlit.app)

## Project Overview
This project is an automated Security Operations Center (SOC) dashboard built to detect malicious network traffic. It utilizes a Machine Learning pipeline to analyze bulk server logs and identify cyber attacks in real-time. 

## The "Zero-Day" Methodology & Evaluation
To ensure the model performs in real-world cybersecurity environments, I implemented a strict holdout testing methodology using the **NSL-KDD dataset**.

* **Internal Validation (99.9% Accuracy):** The model was trained using an 80/20 stratified split on the primary training data. The Random Forest pipeline successfully mapped known attack signatures with near-perfect precision.
* **Zero-Day Threat Testing:** In cybersecurity, the true test of a system is how it handles unseen threats. For the web application, I completely held back the `KDDTest+` dataset, which intentionally contains **14 brand-new attack types** that the model was never trained on. The web app successfully generalizes to identify these anomalous payloads.

## Methodology & Tech Stack
* **Language/Libraries:** Python, Pandas, Scikit-Learn, Streamlit
* **Feature Engineering:** Automated a `ColumnTransformer` and `OneHotEncoder` directly into the ML Pipeline to handle missing or unseen network protocols (`handle_unknown='ignore'`) without crashing the system.
* **Model:** Random Forest Classifier (100 estimators), chosen for its ability to handle non-linear network features and prioritize high recall for malicious payloads.
* **Front-End:** A Streamlit-powered SOC dashboard that color-codes and isolates actionable threat data for analysts.

## How to Test the App
1. Open the live web app (link at the top of this page).
2. Download the `KDDTest+.csv` file located in this repository.
3. Upload the CSV to the dashboard to run a live bulk-analysis threat report.
