# Microsoft Defender Security Analytics

A portfolio project that simulates Microsoft Defender security logs, performs data cleaning and KPI analysis, and visualizes security insights in Power BI.

---

## Project Overview

This project demonstrates an end-to-end cybersecurity analytics workflow:

- Generate synthetic Microsoft Defender security logs using Python
- Clean and transform raw data
- Calculate security KPIs
- Create SQL analytics queries
- Build an interactive Power BI dashboard

The project simulates a Security Operations Center (SOC) environment and demonstrates data analysis techniques used for security monitoring.

---

## Technologies

- Python
- Pandas
- NumPy
- SQL
- Power BI
- Jupyter Notebook

---

## Project Structure

```
microsoft-defender-security-analytics/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│   └── 01_eda_security_logs.ipynb
│
├── src/
│   ├── generate_sample_logs.py
│   ├── etl_clean_logs.py
│   └── security_kpis.py
│
├── sql/
│   ├── create_tables.sql
│   └── analytics_queries.sql
│
├── powerbi/
│   ├── Microsoft_Defender_Security_Analytics.pbix
│   └── dashboard_screenshots/
│       └── dashboard.png
│
├── reports/
│   └── incident_summary.md
│
├── README.md
└── requirements.txt
```

---

## Dashboard Features

The Power BI dashboard includes:

- Total Security Events
- Critical Incidents
- High Severity Incidents
- Open Incidents
- Resolved Incidents
- Events by Type
- Incident Severity Distribution
- Top Affected Devices
- Incident Timeline
- Interactive Severity Filter
- Interactive Status Filter

---

## Sample Dashboard

![Dashboard](powerbi/dashboard_screenshots/dashboard_screenshot.png)

---

## Security KPIs

The project calculates several security metrics, including:

- Total security events
- Critical incidents
- High severity incidents
- Open incidents
- Resolved incidents
- Incident distribution by severity
- Incident distribution by event type
- Top affected devices

---

## Data Pipeline

```
Generate Sample Logs
        │
        ▼
Raw CSV Logs
        │
        ▼
ETL Data Cleaning
        │
        ▼
Processed Dataset
        │
        ▼
Security KPI Analysis
        │
        ▼
SQL Analytics
        │
        ▼
Power BI Dashboard
```

---

## How to Run

Clone the repository

```bash
git clone https://github.com/yourusername/microsoft-defender-security-analytics.git
```

Install dependencies

```bash
pip install -r requirements.txt
```

Generate sample logs

```bash
python src/generate_sample_logs.py
```

Clean the data

```bash
python src/etl_clean_logs.py
```

Generate KPIs

```bash
python src/security_kpis.py
```

Open the Power BI dashboard

```
powerbi/Microsoft_Defender_Security_Analytics.pbix
```

---

## Future Improvements

- Microsoft Sentinel integration
- Azure Log Analytics
- MITRE ATT&CK mapping
- Threat Intelligence enrichment
- Interactive SOC Dashboard
- Real Microsoft Defender datasets

---

## Author

Portfolio project created by **Agata Gabara**

Cybersecurity • Data Analytics • Power BI • Python • SQL
