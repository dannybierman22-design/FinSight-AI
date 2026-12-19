# FinSight AI

### Personal Finance & Spending Intelligence Platform

FinSight AI is a financial analytics application
that combines interactive data visualization,
machine learning, predictive analytics, and
PostgreSQL database integration.

Developed by Daniel Bierman, a Computer Information
Systems student at James Madison University
concentrating in Business Analytics.

## Features

- Interactive financial dashboard
- Income, expenses, savings, and savings rate metrics
- Monthly cash flow and spending analysis
- Machine learning transaction classification
- Statistical spending anomaly detection
- Predictive monthly spending forecasts
- Automated rule-based financial insights
- Monthly transaction filtering
- Downloadable CSV reports
- PostgreSQL and CSV demonstration modes

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| Streamlit | Interactive dashboard |
| Pandas | Data processing and analysis |
| NumPy | Numerical computing |
| Plotly | Data visualization |
| Scikit-learn | Machine learning |
| PostgreSQL | Relational database |
| SQLAlchemy | Database integration |
| Psycopg | PostgreSQL database driver |
| Git and GitHub | Version control |

## Machine Learning and Analytics

### Transaction Classification

Uses TF-IDF text vectorization and logistic
regression to classify transaction descriptions
into seven financial categories.

Trained on 42 synthetic examples and evaluated
using 14 separate synthetic test examples.

### Anomaly Detection

Uses the Interquartile Range (IQR) method to identify
unusually large expenses within spending categories.

### Spending Forecasting

Uses linear regression to forecast three months
of spending based on historical transactions.

| Evaluation Metric | Result |
|---|---:|
| Regression MAE | $93.42 |
| Average Baseline MAE | $109.29 |
| Reduction in Test Error | 14.5% |

Results are based on three held-out months of
synthetic historical data.

## Demonstration Dataset

The application includes 396 synthetic transactions
covering January through December 2025.

| Financial Metric | Amount |
|---|---:|
| Total Income | $39,000.00 |
| Total Expenses | $29,257.67 |
| Net Savings | $9,742.33 |
| Savings Rate | 25.0% |

No real personal banking information is included.

## Project Structure

```text
FinSight-AI/
├── .streamlit/
│   └── config.toml
├── data/
│   └── transactions.csv
├── app.py
├── database.py
├── categorization.py
├── anomaly_detection.py
├── forecasting.py
├── insights.py
├── generate_data.py
├── requirements.txt
├── README.md
└── LICENSE
```

## Getting Started

Clone the repository:

```bash
git clone https://github.com/dannybierman22-design/FinSight-AI.git
cd FinSight-AI
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Run the application locally:

```bash
python -m streamlit run app.py --server.address 127.0.0.1
```

The application runs in CSV demonstration mode
by default without requiring a PostgreSQL database.

## Database Security

The optional local PostgreSQL connection uses a
dedicated read-only database role. Database
credentials are supplied through an environment
variable and are not stored in the source code.

## Limitations

This is an educational analytics portfolio project.
All financial data is synthetic. Classification
and forecasting results are experimental and
not validated for real-world financial decisions.

## Author

Daniel Bierman

James Madison University

B.B.A. Computer Information Systems

Concentration: Business Analytics

Expected Graduation: May 2028