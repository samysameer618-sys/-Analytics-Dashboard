# Hotel Booking Analytics Dashboard

An interactive Streamlit dashboard for exploring hotel booking data and presenting booking patterns through filters, KPIs, and visualizations.

## Features
- Filter booking records by arrival year and month.
- View booking volume, countries represented, average daily rate (ADR), and special-request metrics.
- Explore average ADR by country, market-segment share, monthly booking trends, and geographic patterns.
- Inspect correlations between selected numeric columns.
- Download the filtered dataset as CSV.

## Technology
Python · Streamlit · Pandas · NumPy · Matplotlib · Seaborn · Plotly

## Run locally
1. Clone this repository and open its folder.
2. Create and activate a Python virtual environment.
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Start the dashboard:
   ```bash
   streamlit run app.py
   ```

The app expects `hotels (1).csv` and `12.png` in the repository root. The dataset is included in this repository.

## Notes
This is a portfolio analytics project. The market-segment chart category counts have been corrected; visual and data results should still be validated against the source dataset before business use.
