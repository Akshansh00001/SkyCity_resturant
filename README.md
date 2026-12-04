# SkyCity Auckland Multi-Channel Analytics

Interactive Streamlit dashboard and reproducible EDA for the supplied restaurant dataset.

## Included
- `app.py` — interactive Streamlit dashboard
- `data/skycity_restaurants.csv` — supplied source dataset
- `src/run_eda.py` — reproducible validation and summary script
- `reports/Research_Paper.md` — EDA research paper
- `reports/Executive_Summary.md` — stakeholder summary
- `requirements.txt` — Python dependencies

## Run locally
Recommended: Python 3.10 or 3.11.

```bash
python -m venv venv
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

pip install -r requirements.txt
streamlit run app.py
```

## Run the EDA script
```bash
python src/run_eda.py
```

## Dashboard modules
1. Overview — total orders, market share, revenue and reported net profit.
2. Geography — subregion channel heatmap and mix.
3. Cuisine & Segment — channel mix by cuisine or business model.
4. Dependency Risk — aggregator reliance, HHI-based diversification score and downloadable risk table.
5. Data Quality — order reconciliation, missing values, duplicate IDs and share-field interpretation.

## KPI definitions
- **Channel order share:** channel orders / all four channel orders.
- **Aggregator delivery share:** (Uber Eats + DoorDash) / (Uber Eats + DoorDash + Self-Delivery).
- **Single-aggregator risk flag:** maximum(Uber Eats, DoorDash) / total delivery orders >= 70%.
- **Diversification score:** normalized inverse HHI across the four order channels, from 0 to 100. Higher means more evenly distributed.
- **In-Store reliance:** In-Store orders / all orders.

## Data interpretation
The supplied `UE_share`, `DD_share`, and `SD_share` fields represent shares within delivery orders and sum to 100%. `InStoreShare` represents share of total orders. Do not add these four supplied share fields together. The app recalculates channel shares from order counts using one common denominator.

## Important limitations
This is descriptive analysis of a supplied snapshot. It does not establish causation or provide a validated forecast. The dataset's market representativeness and financial accounting assumptions have not been independently audited.
