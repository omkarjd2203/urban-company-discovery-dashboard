# UC Discovery Studio

Part 1 · AI-Powered Product Discovery & Opportunity Intelligence

From this project directory, install requirements and start the local preview.

```powershell
python -m pip install -r requirements.txt
python -m streamlit run app.py --server.port 8503
```

Open http://localhost:8503/ or visit [UC Discovery Studio](https://uc-discovery-studio.streamlit.app/).

## Explore the research

Overview connects the research inventory, findings, evidence landscape, comparison matrix and eight discovery questions. Customer Insights opens the detailed question index. Customer Expectations & Needs, Retention Intelligence and Service & Category Analysis provide deeper analysis.

Opportunity Explorer presents the registry, supporting tags and relationship hypotheses. Compare Opportunities aligns two to four candidates. Evidence Explorer searches released labels. Ask AI uses deterministic retrieval. Human-AI Validation, Evidence Log and Methodology & Limitations document the research process.

See the [Part 1 evidence log](docs/PART1_LOG.md).

## Data and verification

The runtime uses outputs/reports/studio_aggregates.json, outputs/reports/opportunity_sensitivity.csv and docs/PART1_LOG.md. Historical raw agreement and the complaint inventory are documented constants verified against the original log and collection summary. The separate collection summary is excluded from the browser package.

Independent highlights do not change the active denominator. The published heatmap supports category and pain-point selection. No private rows, free-text reviews or inferred intersections are required.
