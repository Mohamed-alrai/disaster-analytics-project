# 🌍 Disaster Data Analytics & Wildfire Prediction Platform

An end-to-end Data Engineering, Machine Learning, and Interactive Web App project designed to process large-scale satellite disaster datasets, perform advanced feature engineering, build predictive models, and serve an interactive user interface.

---

## 🚀 Project Architecture & Components

The repository is structured into the following key modules:

1. **`notebooks/`**: Contains Google Colab notebooks for Exploratory Data Analysis (EDA) and Machine Learning model training.
2. **`scripts/`**: Production-ready Python scripts for data processing, PySpark transformation (`analyze_data.py`), and loading data into PostgreSQL (`load.py`).
3. **`streamlit_app/`**: An interactive Streamlit Web Application (Demo) running via Docker to visualize the analytics and predictions (`app.py`, `Dockerfile`, and `rf/` data assets).

---

## 🛠️ Tech Stack
* **Data Processing:** Python, Pandas, PySpark, HDFS, PostgreSQL
* **Machine Learning:** Scikit-Learn
* **Web App / UI:** Streamlit, Docker
* **Workflow Orchestration:** Apache Airflow

---

## 👥 Project Team & Contributors

We would like to thank all team members who contributed to building this project:

**Team_Lead**
* **محمد إبراهيم الراعي محمد ** (Mohamed Ibrahim)
* **باشمهندسة وفاء** (Eng. Wafaa)
* **باشمهندس محمد مصطفى** (Eng. Mohamed Mostafa)
* **باشمهندس معاذ** (Eng. Moaz)


---

## 📦 Installation & Setup

To run the project locally, install the required dependencies:

```bash
pip install -r requirements.txt