# UC Discovery Studio · Public research release

The dashboard serves the completed 8 December 2026 study. It reads
`outputs/reports/studio_aggregates.json` and requires no private files.

```powershell
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

The GitHub Pages launcher runs the same app in Stlite. The bundle contains
fixed study totals, frozen analysis labels summarized by cohort, binned
heatmap cells, nine analyst hypotheses and category-level agreement results.

The strict subset is nested. Small and complementary cells are withheld
across the broad and strict charts. Source is grouped as the primary complaint
platform versus all other sources. The service, source and satisfaction
selectors highlight independent distributions. The broad-only heatmap uses
percentage bands. There are no row keys, raw text, review URLs, linked audit
records, intersecting filters, or downloads.

The 20-review audit measures observed agreement. Independence was unverified.
The audit did not test positive repeat detection, and the study cannot
estimate actual 90-day retention. Opportunity scores are provisional
analyst assessments.

Streamlit Community Cloud can use `main` and `app.py` without secrets.
A signed-in Streamlit workspace with GitHub access is needed to deploy there.
