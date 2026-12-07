"""Public dashboard for the Urban Company research project."""
import json
from pathlib import Path

import pandas as pd
import streamlit as st

st.set_page_config(page_title="Urban Company | Discovery Engine", layout="wide")
snapshot = Path(__file__).parent / "outputs/reports/dashboard_summary.json"

st.title("AI-Powered Discovery Engine")
st.caption("Urban Company · Product Management Research · Milestone 1")
if not snapshot.is_file():
    st.error("Dashboard snapshot unavailable. Run python -m scripts.export_dashboard locally.")
    st.stop()

data = json.loads(snapshot.read_text(encoding="utf-8"))
sources = pd.DataFrame(data["sources"])
documents = pd.DataFrame(data["documents"])
link = st.column_config.LinkColumn("Source link", display_text="Open source")

overview, coverage, corporate, methods = st.tabs(
    ["Overview", "Source coverage", "Corporate documents", "Research status"]
)
with overview:
    collected, active, reports, validation = st.columns(4)
    collected.metric("Customer records", f"{data['total']:,}")
    active.metric("Customer sources", int(sources["records"].gt(0).sum()))
    reports.metric("Corporate documents", len(documents))
    validation.metric("Human validation", "Pending")

    quality = data["collection_metrics"]
    unique, duplicates, instahelp = st.columns(3)
    unique.metric("Unique reviews", f"{quality['unique_records']:,}")
    duplicates.metric("Duplicate rows", f"{quality['duplicate_records']:,}")
    instahelp.metric("Explicit InstaHelp mentions", f"{quality['instahelp_mentions']:,}")
    st.caption(f"Duplicate rows include {quality['exact_duplicate_records']} exact matches and "
               f"{quality['confirmed_near_duplicate_records']} manually confirmed near matches. "
               "InstaHelp counts include any explicit title or body mention, including mixed reviews. "
               "These checks leave all raw records in the collection.")

    st.subheader("Customer records by publication year")
    if data["first_date"]:
        st.caption(f"Publication dates from {data['first_date']} to {data['last_date']}. "
                   f"Collection snapshot through {data['collected_through']}.")
        counts = pd.DataFrame(
            sorted(data["yearly_counts"].items()), columns=["Publication year", "Customer records"]
        )
        st.bar_chart(counts, x="Publication year", y="Customer records")
    else:
        st.info("Publication dates are unavailable.")
    st.warning("The current customer sample comes from a complaints site. "
               "These records describe self-reported experiences and cannot measure 90-day repeat bookings.")

with coverage:
    st.subheader("Collection by source")
    include_empty = st.checkbox("Include sources with zero customer records", value=True)
    source_view = sources if include_empty else sources[sources["records"].gt(0)]
    st.dataframe(
        source_view, hide_index=True, width="stretch",
        column_config={"source": "Source", "url": link, "records": "Customer records", "access": "Access and limits"},
        column_order=["source", "records", "access", "url"],
    )
    st.download_button("Download source coverage CSV", source_view.to_csv(index=False),
                       "source_coverage.csv", "text/csv")
    st.subheader("Language and script coverage")
    language, scripts = st.columns(2)
    language.write("Source-provided languages")
    language.table(pd.DataFrame(data["languages"].items(), columns=["Language", "Records"]).set_index("Language"))
    scripts.write("Observed writing scripts")
    scripts.table(pd.DataFrame(data["scripts"].items(), columns=["Script", "Records"]).set_index("Script"))
    st.caption("Writing scripts alone cannot distinguish English, Hinglish, and other romanized languages.")

with corporate:
    st.subheader("Official Urban Company documents")
    if documents.empty:
        st.info("The snapshot contains no corporate documents.")
    else:
        kinds = st.multiselect("Document type", sorted(documents["kind"].unique()))
        view = documents[documents["kind"].isin(kinds)] if kinds else documents
        st.write(f"{len(view)} of {len(documents)} documents")
        st.dataframe(
            view, hide_index=True, width="stretch",
            column_config={"kind": "Document type", "url": link},
        )

with methods:
    st.subheader("Research objective")
    st.write("Increase the share of customers who complete a qualifying service booking within 90 days "
             "of their first completed core-category booking in the selected month. Exclude InstaHelp, "
             "redos, warranty claims, and refunded repeat bookings as specified in the research brief.")
    st.subheader("Milestone status")
    st.markdown(
        "- Source investigation and raw collection · Complete\n"
        "- Deduplication and relevance screening · Pending\n"
        "- Semantic AI tagging · Pending\n"
        "- Human validation · Pending"
    )
    st.write("The public dashboard uses aggregate counts, source access notes, and official corporate links.")
