# 🌱 FieldOps – Operations Intelligence

**Turning Field Operations Data into Actionable Operational Insights**

FieldOps is a Python-based field operations monitoring and decision-support dashboard designed to help agricultural operations teams track field visits, monitor operational performance, identify data-quality issues, and prioritize follow-up activities.

The application combines data validation, operational analytics, and rule-based prioritization in an interactive dashboard.

## 🚀 Features

### 1. Operational Data Management
- Upload field-operation records through CSV files.
- Validate required data fields.
- Check farmer registration and field-visit records.

### 2. Automated Data Validation
- Detect missing farmer information.
- Identify duplicate farmer IDs.
- Detect invalid or missing visit dates.
- Validate field-visit statuses.
- Generate a structured data-quality issue log.

### 3. Operational Performance Dashboard
- Monitor total field records.
- Track completed and pending visits.
- Calculate visit completion rates.
- Compare village-level operational performance.

### 4. Operational Attention Queue
- Identify villages requiring operational follow-up.
- Prioritize pending and rescheduled activities.
- Generate suggested next actions using rule-based logic.

### 5. Reporting and Export
- Download validated records.
- Export data-quality issue reports.
- Analyze operational data through interactive tables and charts.

### 6. Interactive Filters
- Filter records by village.
- Filter records by visit status.
- Dynamically update dashboard metrics and analysis.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| Pandas | Data processing and validation |
| Streamlit | Interactive dashboard |
| CSV | Operational data input and reporting |

## 📂 Project Structure

```text
FieldOps/
│
├── app.py
├── farmers.csv
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### Prerequisites
- Python 3.9 or above
- pip package manager

### Step 1: Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/fieldops-operations-intelligence.git
```

### Step 2: Navigate to the project directory

```bash
cd fieldops-operations-intelligence
```

### Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run the application

```bash
streamlit run app.py
```

Open the local URL displayed in the terminal, usually:

```text
http://localhost:8501
```

## 📊 Input Dataset Format

The application expects a CSV file containing the following columns:

| Column | Description |
|---|---|
| farmer_id | Unique farmer identifier |
| farmer_name | Farmer's name |
| village | Village associated with the record |
| visit_date | Date of field visit |
| visit_status | Current visit status |

Supported visit statuses:
- Completed
- Pending
- Rescheduled

A sample dataset (`farmers.csv`) is included in the repository.

## 📈 Operational Prioritization

The dashboard uses a transparent, rule-based attention score:

`Attention Score = 2 × Pending + Rescheduled + (100 − Completion Rate %) / 25`

This illustrative heuristic helps identify villages that may require follow-up.

**Note:** The score is a demonstration mechanism and has not been validated against real operational outcomes.

## 🎯 Project Objective

The objective is to demonstrate how lightweight data-processing and analytics tools can improve operational visibility, reduce manual data-quality checks, and support informed decision-making in field-based operations.

## 🔮 Future Enhancements

- Integration with SQL databases.
- Automated scheduled reporting.
- Role-based access for field and operations teams.
- Historical performance tracking.
- AI-assisted operational report generation.
- Integration with real-time field data sources.

## ⚠️ Disclaimer

This project is an academic and portfolio prototype. The included dataset contains synthetic sample records and does not represent actual farmers, villages, or company operations.

---

**Developed by Aniruddha Jadhav**  
M.Tech Cybersecurity | Vellore Institute of Technology
