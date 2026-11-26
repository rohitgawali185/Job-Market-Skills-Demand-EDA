# Job Market Skills Demand & Salary Analysis

**Exploratory Data Analysis | Job Trends | Skills Demand | Salary Insights | Interactive Dashboard**

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-4479A1?style=for-the-badge&logo=mysql&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Excel](https://img.shields.io/badge/Excel-217346?style=for-the-badge&logo=microsoft-excel&logoColor=white)

## Project Overview

The **Job Market Skills Demand & Salary Analysis** project focuses on exploring job market data to understand hiring trends, in-demand skills, salary patterns, employment types, industries, companies, geographic demand, and experience-level requirements.

The project uses Exploratory Data Analysis (EDA), statistical analysis, data visualization, and an interactive Streamlit dashboard to transform raw job market data into meaningful analytical findings.

The objective is to understand the evolving job market, identify valuable skills, explore salary patterns, and provide data-driven insights that can support career planning and workforce analysis.

## Business Objectives

- Analyze job posting trends over time.
- Identify the most in-demand skills in the job market.
- Explore salary patterns across job roles and experience levels.
- Compare job demand across industries.
- Analyze hiring patterns by company size.
- Explore remote, hybrid, and other employment-related trends where available.
- Identify geographic job demand.
- Analyze relationships between different numerical variables.
- Generate actionable business insights and recommendations.
- Build an interactive dashboard for exploring job market analytics.

## Project Features

### 1. Job Market Overview

- Key job market performance indicators.
- Dataset overview and analytical summaries.
- Overall job posting trends.
- Interactive dashboard navigation.

### 2. Skills Demand Analysis

- Top in-demand skills.
- Skill-wise demand analysis.
- Industry-specific skill demand.
- Skills and salary comparisons.
- Highest-paying skills analysis.

### 3. Salary Analysis

- Salary distribution analysis.
- Salary comparison by experience level.
- Salary analysis by employment type.
- Salary analysis by location.
- Remote and non-remote salary comparisons.
- Salary-related statistical analysis.

### 4. Industry Analysis

- Job demand across industries.
- Industry salary comparisons.
- Industry-specific skill requirements.
- Top industries by job demand and salary.

### 5. Company Analysis

- Job postings by company.
- Company-level hiring trends.
- Company size analysis.
- Employee and company-related analytical comparisons.

### 6. Geographic & Remote Work Analysis

- Job demand across locations.
- Remote job analysis.
- Remote employment trends.
- Geographic salary comparisons.

### 7. Statistical Analysis

- Correlation analysis.
- Salary and experience analysis.
- Statistical summaries.
- ANOVA-based analysis where applicable.
- Numerical relationship analysis.

### 8. Business Insights & Recommendations

- Key findings from exploratory analysis.
- Business-oriented interpretations.
- Data-driven recommendations.
- Supporting analytical outputs.

## Dashboard

An interactive dashboard developed using Streamlit to explore different aspects of the job market.

**Dashboard Pages:**

- Home
- Executive Dashboard
- Dataset Overview
- Skills Demand
- Salary Analysis
- Industry Analysis
- Company Analysis
- Remote & Geographic Analysis
- Business Insights
- Data Management

The dashboard provides a structured interface for exploring job market data and analytical results.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data analysis and programming |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical computations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Plotly | Interactive visualizations |
| Streamlit | Interactive analytics dashboard |
| SQL | Data querying and analytical operations |
| Excel | Data analysis and report outputs |
| Jupyter Notebook | Exploratory data analysis |
| Visual Studio Code | Development environment |
| Git | Version control |
| GitHub | Project hosting and documentation |

## Project Structure

```text
Job-Market-Skills-Demand-EDA/
│
├── dashboard/
│   ├── app.py
│   ├── assets/
│   │   └── style.css
│   ├── components/
│   │   ├── charts.py
│   │   ├── header.py
│   │   ├── kpi_cards.py
│   │   └── sidebar.py
│   ├── dashboard_pages/
│   │   ├── business_insights.py
│   │   ├── company_analysis.py
│   │   ├── data_management.py
│   │   ├── dataset_overview.py
│   │   ├── executive_dashboard.py
│   │   ├── home.py
│   │   ├── industry_analysis.py
│   │   ├── remote_geographic.py
│   │   ├── salary_analysis.py
│   │   └── skills_demand.py
│   └── utils/
│       ├── data_loader.py
│       └── helpers.py
│
├── data/
│   ├── raw/
│   │   ├── companies/
│   │   ├── jobs/
│   │   └── mappings/
│   │
│   └── processed/
│
├── documentation/
│   └── Project_Documentation.md
│
├── notebooks/
│   └── 01_Data_Inspection.ipynb
│
├── reports/
│   └── Analytical charts and visualizations
│
├── sql/
│
├── src/
│
├── .gitignore
├── requirements.txt
└── README.md
```

## Dataset

The project uses job market datasets containing information related to job postings, companies, industries, skills, benefits, salaries, employment characteristics, and related attributes.

The data is organized into raw and processed datasets to support data inspection, transformation, analysis, and dashboard development.

### Raw Data Categories

- Companies
- Job postings
- Job skills
- Job industries
- Salaries
- Benefits
- Company industries
- Company specialities
- Employee counts
- Skills and industry mappings

### Processed Data

Processed datasets and analytical outputs are organized in the `data/processed/` folder.

These files support the analysis and dashboard components.

## Data Analysis Workflow

1. Data collection and dataset organization.
2. Initial dataset inspection.
3. Data quality assessment.
4. Data cleaning and preprocessing.
5. Exploratory Data Analysis.
6. Job demand analysis.
7. Skills demand analysis.
8. Salary analysis.
9. Industry and company analysis.
10. Geographic and remote work analysis.
11. Statistical analysis.
12. Visualization development.
13. Business insights and recommendations.
14. Interactive dashboard development.

## Key Analytical Areas

| Analytical Area | Analysis |
|---|---|
| Job Trends | Job posting trends over time |
| Skills | Most demanded skills and skill-related salary analysis |
| Salaries | Salary distribution and comparative analysis |
| Experience | Salary and demand comparisons across experience levels |
| Industries | Industry-level job demand and salary analysis |
| Companies | Company hiring trends and size-related analysis |
| Geography | Location-based job demand and salary analysis |
| Remote Work | Remote job trends and comparisons |
| Statistics | Correlation and statistical analysis |
| Business Insights | Findings and actionable recommendations |

## How to Run the Project

### 1. Clone the Repository

```bash
git clone https://github.com/rohitgawali185/Job-Market-Skills-Demand-EDA.git
```

### 2. Navigate to the Project Folder

```bash
cd Job-Market-Skills-Demand-EDA
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

**Windows:**

```bash
.venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Streamlit Dashboard

```bash
streamlit run dashboard/app.py
```

The dashboard will open in your browser.

## Business Value

This project demonstrates how job market data can be explored to:

- Understand current hiring trends.
- Identify skills that are frequently required.
- Explore salary differences across experience levels.
- Compare hiring patterns across industries.
- Understand company hiring characteristics.
- Explore geographic and remote job opportunities.
- Support data-driven career and workforce decisions.

## Project Limitations

- Findings depend on the available dataset and its coverage.
- Job market patterns may change over time.
- Salary information may vary based on data availability and reporting practices.
- Statistical relationships do not necessarily indicate causation.
- Dataset representation may not cover every industry, company, location, or job role.

## About Me

**Rohit Gawali**

Aspiring Data Analyst | B.Sc. Computer Science

I am passionate about Data Analytics, data visualization, and transforming raw data into meaningful insights.

I am continuously developing my skills in Python, SQL, Excel, Power BI, statistical analysis, and practical data analytics projects.

**GitHub:** [rohitgawali185](https://github.com/rohitgawali185)

**LinkedIn:** [Connect with me](https://www.linkedin.com/in/rohit-gawali-b09540428/)

---

If you find this project interesting, feel free to explore the repository.

**Learning • Analyzing • Building • Growing**
