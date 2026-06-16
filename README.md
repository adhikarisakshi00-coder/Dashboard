# NayePankh Foundation — Streamlit Dashboard

## Project Overview

This repository contains a Streamlit dashboard for the NayePankh Foundation impact metrics. The application visualizes yearly performance and program outcomes using Plotly charts, and it applies a custom dark theme with a pink accent palette.

## What Was Built

- `app.py` — main Streamlit app
- `requirements.txt` — Python dependencies for Streamlit and Plotly

The dashboard includes:

- KPI cards for funds mobilised, beneficiaries impacted, volunteers, and programs
- Fund mobilisation bar chart with a trend line
- Program beneficiary share pie chart
- Beneficiary growth line chart with secondary growth rate axis
- Gender and rural inclusion trend chart
- Monthly volunteer hours heatmap
- Beneficiary satisfaction gauge
- Program trend lines and budget vs spend bar chart
- Year-on-year growth heatmap and radar comparison
- Correlation scatter chart with satisfaction coloring

## How It Was Made

### Technology

- Python
- Streamlit for the UI and layout
- Plotly Express and Plotly Graph Objects for charts
- Pandas and NumPy for synthetic data generation and processing

### Theme and Styling

- A dark dashboard theme was implemented using custom Streamlit CSS in `app.py`
- The primary color palette was updated to pink shades and used consistently across charts and UI elements
- The app uses `st.session_state` to store theme colors and chart palette values
- `hex_to_rgba()` converts hex theme colors into RGBA strings for semi-transparent fills

### Data

- The app uses synthetic impact data for fiscal years 2019–2024
- Program-level beneficiary, budget, and spend values are generated from predefined distributions
- State-level and monthly volunteer hour data are derived from raw arrays and simple random variation

## Run Locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

Then open the URL shown by Streamlit, usually `http://localhost:8501`.

## Customization

To adjust the theme colors, edit the session defaults at the top of `app.py`:

```python
st.session_state.primary   = "#E27CA6"
st.session_state.secondary = "#F4A3C8"
st.session_state.accent    = "#F8D5E6"
```

To change chart palettes or fill opacity, update `PALETTE` and the `hex_to_rgba()` calls in `app.py`.

## Deployment

This app can be deployed on Streamlit Community Cloud or any Python web host that supports Streamlit.

1. Push the repository to GitHub
2. Create a Streamlit app on https://share.streamlit.io
3. Set the main file to `app.py`
4. Deploy
