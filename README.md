# UC Discovery Studio · Public aggregate release

Run from a clean checkout:

```powershell
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

The app reads the existing approved JSON snapshot and requires only
Streamlit and pandas. The GitHub Pages launcher runs the same app in the
browser using Stlite. Views show fixed public-cohort distributions. Searches
and selectors act on approved summaries, chart dimensions, and opportunity
hypotheses. There are no row-level records, intersecting filters or downloads.

The snapshot's audit status is dated. It records a frozen 20-review audit
and zero manual labels, so the public app displays no agreement percentage.
The opportunity chart ranks the approved shortlist by equal cited support.

For Streamlit Community Cloud, select this GitHub repository, branch `main`
and entry point `app.py` in the authorized Streamlit account. No secrets
are required. Verify the assigned URL and anonymous access after deployment.
[Community Cloud deployment guide](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/deploy)
