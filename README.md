# Campus Canteen Sales Analysis

A Python data-analysis project that explores sales data from a campus canteen: what sells best, when the rush hours are, which days earn the most, and how students pay.

## Features
- Sample dataset generator (~12,000 orders over 6 months) so the project runs out of the box
- Cleaning + feature engineering with **pandas** (revenue, hour, weekday, month)
- 7 charts with **matplotlib**: top items, revenue by category, peak hours, weekday pattern, monthly revenue, payment mix, daily trend
- Auto-generated text summary of key insights

## Project structure
```
canteen-sales-analysis/
├── data/
│   └── canteen_sales.csv      # sales data (sample, replaceable with real data)
├── src/
│   ├── generate_data.py       # creates the sample dataset
│   └── analysis.py            # analysis + charts + summary
├── outputs/                   # generated charts and summary.txt
├── requirements.txt
└── README.md
```

## How to run
```bash
# 1. (optional) create a virtual environment
python -m venv .venv
.venv\Scripts\activate          # Windows
source .venv/bin/activate       # macOS / Linux

# 2. install dependencies
pip install -r requirements.txt

# 3. (optional) regenerate the sample data
python src/generate_data.py

# 4. run the analysis
python src/analysis.py
```
Charts and `summary.txt` appear in the `outputs/` folder.

## Using your own data
Replace `data/canteen_sales.csv` with a file that has these columns:

| column | example |
|---|---|
| order_id | 1001 |
| date | 2025-07-01 |
| time | 13:37 |
| item | Rajma Chawal |
| category | Meals |
| price | 60 |
| quantity | 1 |
| payment_method | UPI |

## Sample findings
- Meals bring in about half of all revenue; Veg Thali is the top earner
- Masala Chai sells the most units, but at Rs 10 it earns far less
- Peak rush is 12:00 to 14:00 (lunch)
- UPI is the dominant payment method (about 60%)

> The included dataset is synthetic, so these numbers are illustrative.

## Tech stack
Python 3 · pandas · matplotlib

## License
MIT
