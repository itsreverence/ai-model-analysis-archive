# AI Model Analysis

How much speed do you give up for a higher benchmark score? Does the cheapest model change when you compare input and output prices? This Python dashboard lets you explore those questions with linked model metadata, scores, throughput and pricing.

**The demo uses 24 fictional model configurations from four fictional providers.** No account or API key is required. The figures illustrate how the dashboard works and do not measure real models.

![Speed analysis with a creator filter and minimum score slider](docs/speed.png)

## Run the dashboard

Use Python 3.11 from the project root. The app creates its output directories on the first run.

```sh
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest -v
python -m streamlit run main.py --server.address=127.0.0.1
```

On Windows, use `py -3.11 -m venv .venv` followed by `.venv\Scripts\Activate.ps1` in PowerShell. Open the local URL printed by Streamlit.

## Explore the three views

1. **Speed Analysis** plots score against median output tokens per second. Select a creator and raise the minimum score to narrow the field. Hover over a point to inspect latency and individual evaluation scores.
2. **Cost Analysis** switches between input and output prices per million tokens. Both scatterplots use a logarithmic horizontal axis, so equal distances represent equal ratios.
3. **Model Rankings** orders the top ten by score, speed or price. Higher scores and throughput rank first. Lower prices rank first. Ties at the cutoff may show extra models.

| Cost Analysis | Model Rankings |
|---|---|
| [![Cost scatterplot](docs/cost.png)](docs/cost.png) | [![Ranked model bars](docs/rankings.png)](docs/rankings.png) |

## How a row reaches the charts

[Data preparation](data_preparation.py) uses pandas and NumPy to split the CSV into model information, evaluations, prices and speed. It converts dates and numeric fields, removes duplicate IDs within each table and treats zero latency as missing. The inner joins keep models with a name, a score, positive input and output prices, and positive throughput. A free model or a model with no price therefore drops out of **all three** views.

[Altair](visualizations.py) builds interactive charts from the joined rows. [Streamlit](main.py) displays them in tabs. A run also writes intermediate tables and `final.csv` to `data/processed/` and three HTML charts to `outputs/`. The HTML exports embed chart data and may load JavaScript from a CDN.

## Use a dataset you have permission to analyze

The original individual project used an October 2026 export from [Artificial Analysis](https://artificialanalysis.ai/). The app visualizes supplied measurements. It does not run inference or benchmark models itself.

1. Obtain your own data through the [API reference](https://artificialanalysis.ai/api-reference) under the [terms for your plan](https://artificialanalysis.ai/data-api). Keep credentials outside the project. The dashboard reads files and never needs your API key.
2. Export one row per configuration. For nested JSON records, use `pandas.json_normalize(records, sep="/")` on the list of model objects. Match the exact column names in [demo.csv](data/demo.csv). Keep all headers, including optional metrics with blank values. Use unique IDs, distinct display names and consistent numeric units. Source field names can change.
3. Create `data/raw/` and save the file as `data/raw/data.csv`. Restart Streamlit and check for the **Local CSV** label. This path takes priority over the demo.
4. Move your local CSV out of the project and restart to restore the demo. Keep private exports, screenshots and processed files out of shared copies. Git ignores the raw and generated directories, but a full folder ZIP can still include them.

## Project history

James Martin ([@itsreverence](https://github.com/itsreverence)) developed this individual project for Data and Information Visualization at Illinois State University in 2026. The archive retains the original data transformations and chart logic. AI assistance helped prepare the synthetic fixture, setup fixes, display adjustments, tests and documentation for this edition.
