
# Sales Performance Analytics Dashboard

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)
![Scikit Learn](https://img.shields.io/badge/Scikit--Learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)

## Executive Overview

The Sales Performance Analytics Dashboard is an interactive business intelligence and data analytics application designed to transform raw sales data into actionable business insights.

The platform integrates sales performance monitoring, regional analytics, product analysis, sales representative evaluation, and predictive revenue forecasting within a centralized analytical interface.

It demonstrates the practical application of Python, data analytics, data visualization, and machine learning in business decision-making.

## Live Application

**Live Demo:** [Launch Sales Dashboard](YOUR_STREAMLIT_URL)

**Source Code:** [GitHub Repository](https://github.com/sohamladdha1530/sales-dashboard)

## Business Objectives

- Centralize sales performance monitoring.
- Identify revenue trends and growth opportunities.
- Evaluate regional and product-level performance.
- Measure sales representative productivity.
- Support data-driven business decisions.
- Demonstrate predictive revenue forecasting.
- Simplify the interpretation of complex sales datasets.

## Core Features

### 1. Executive Dashboard

A centralized overview of essential business performance indicators:

- Total Revenue
- Total Orders
- Average Order Value
- Total Units Sold
- Active Sales Representatives
- Monthly Revenue Trends

### 2. Sales Overview

- Historical revenue analysis.
- Top five products ranked by revenue.
- Regional revenue contribution.
- Interactive data visualizations.

### 3. Regional Analytics

- Revenue comparison across geographical regions.
- Monthly regional performance heatmap.
- Detailed regional summary tables.
- Identification of high-performing sales regions.

### 4. Sales Representative Performance

- Sales representative leaderboard.
- Individual revenue contribution.
- Order and sales performance analysis.
- Average order value comparison.
- Detailed performance reporting.

### 5. Predictive Revenue Forecasting

- Machine learning-based revenue forecasting.
- Three-month revenue projections.
- Linear regression model.
- Historical versus predicted revenue visualization.
- Non-negative revenue predictions.

### 6. Dynamic Data Management

- Custom CSV dataset upload.
- Built-in synthetic sample dataset.
- Interactive sidebar filters.
- Filtered dataset preview.
- Reset to default sample data.
- Data validation and error handling.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Streamlit | Interactive web application |
| Pandas | Data processing and analysis |
| NumPy | Numerical computation |
| Plotly | Interactive data visualization |
| Scikit-learn | Predictive analytics |
| Pytest | Unit testing |
| Git | Version control |
| GitHub | Source code management |

## System Architecture

```mermaid
flowchart TD
    A[Sales Dataset / CSV Upload] --> B[Data Loading and Validation]
    B --> C[Data Processing and Filtering]
    C --> D[Business Metrics Engine]
    D --> E[Interactive Visualizations]
    D --> F[Machine Learning Forecasting]
    E --> G[Streamlit Dashboard]
    F --> G
    G --> H[Business Insights]
```

The application follows a modular architecture that separates data processing, business metrics, visualization, application state, and user interface components.

## Project Structure

```text
sales-dashboard/
|
|-- app.py
|-- requirements.txt
|-- generate_sample_data.py
|-- .gitignore
|
|-- data/
|   |-- raw/
|       |-- sales_data.csv
|
|-- pages/
|   |-- 1_Overview.py
|   |-- 2_Regional_Analysis.py
|   |-- 3_Rep_Performance.py
|   |-- 4_Forecasting.py
|
|-- src/
|   |-- __init__.py
|   |-- charts.py
|   |-- data_loader.py
|   |-- filters.py
|   |-- metrics.py
|   |-- state.py
|
|-- tests/
|   |-- test_metrics.py
|
|-- README.md
|-- LICENSE
```

## Dataset Specification

The application includes a synthetic sales dataset for demonstration and analytical evaluation.

| Field | Description |
|---|---|
| order_id | Unique order identifier |
| date | Transaction date |
| region | Geographical sales region |
| sales_rep | Sales representative |
| product | Product name |
| quantity | Number of units sold |
| unit_price | Price per unit |
| revenue | Total transaction revenue |

The included sample-data generator produces 2,000 synthetic sales records covering multiple regions, products, and sales representatives.

No confidential corporate sales data is required to demonstrate the application.

## Machine Learning Methodology

The forecasting module uses a Linear Regression model implemented with Scikit-learn.

### Forecasting Workflow

1. Aggregate historical sales into monthly revenue totals.
2. Convert monthly observations into numerical time indices.
3. Train the linear regression model.
4. Generate revenue predictions for the next three months.
5. Restrict predicted revenue to non-negative values.
6. Visualize historical and forecasted revenue.

The model requires at least three months of historical observations.

### Model Limitations

The forecasting model is intended for demonstration purposes. It does not explicitly account for seasonality, market fluctuations, external economic factors, or promotional campaigns.

Forecasts should not be treated as validated financial projections.

## Installation and Setup

### Prerequisites

- Python
- Git
- pip package manager

### Clone the Repository

```bash
git clone https://github.com/sohamladdha1530/sales-dashboard.git
cd sales-dashboard
```

### Create a Virtual Environment

```bash
python -m venv venv
```

### Activate the Virtual Environment

Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

Linux / macOS:

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Launch the Application

```bash
python -m streamlit run app.py
```

Access the application at:

```text
http://localhost:8501
```

### Generate Sample Data (Optional)

```bash
python generate_sample_data.py
```

## Software Testing

The project includes unit tests for business metric calculations.

Execute the test suite using:

```bash
python -m pytest tests/ -v
```

## Business Applications

The dashboard demonstrates analytical workflows relevant to:

- Retail and e-commerce analytics
- Sales operations management
- Business intelligence
- Revenue monitoring
- Regional performance evaluation
- Sales team management
- Predictive business analytics

## Future Development Roadmap

- Database integration using PostgreSQL.
- Automated sales data ingestion.
- Role-based authentication.
- Advanced time-series forecasting.
- Automated report generation.
- Real-time business performance monitoring.
- REST API integration.
- Containerization using Docker.
- Continuous integration and deployment.

## Project Status

Portfolio and demonstration application.

The project demonstrates functional business analytics and predictive modeling concepts. Production deployment would require additional security, scalability, testing, and model validation.

## Developer

**Soham Laddha**

Project Focus: Software Development, Business Intelligence,
Data Analytics and Machine Learning.

GitHub: [sohamladdha1530](https://github.com/sohamladdha1530)

## License and Copyright

Copyright © 2026 Soham Laddha.

All Rights Reserved for original copyrighted contributions.

This project is publicly available for demonstration,
educational review, and professional portfolio evaluation.

Unauthorized reproduction, redistribution, modification,
or commercial exploitation of original copyrighted
components is prohibited except as permitted by applicable
law or GitHub's Terms of Service.

Third-party libraries remain subject to their respective
licenses.

---

**Sales Performance Analytics Dashboard**

Transforming Sales Data into Actionable Business Intelligence.
