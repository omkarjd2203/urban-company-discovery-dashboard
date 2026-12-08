"""Public dashboard for the Urban Company research project."""
import json
from pathlib import Path

import pandas as pd
import streamlit as st

st.set_page_config(page_title="UC Discovery Studio", layout="wide")
snapshot = Path(__file__).parent / "outputs/reports/dashboard_summary.json"

st.markdown("""<style>
h1, h2, h3 { color: #142B45 !important; }
[data-testid="stSidebar"] { background: #FFFFFF; border-right: 1px solid #E2E8F0; }
[data-testid="stMetricValue"] { color: #0F766E; }
[data-testid="stCaptionContainer"] { color: #64748B; }
[data-testid="stMainBlockContainer"] { padding-top: 2.25rem; }
</style>""", unsafe_allow_html=True)
st.title("UC Discovery Studio")
st.caption("AI-Powered Retention Intelligence")
if (Path(__file__).parent / "data/analysis/research.sqlite3").is_file():
    from src.research_dashboard import render

    render()
    st.stop()

st.info("Increase 90-day repeat bookings.")
if not snapshot.is_file():
    st.error("Dashboard snapshot unavailable. Run python -m scripts.export_dashboard locally.")
    st.stop()

data = json.loads(snapshot.read_text(encoding="utf-8"))
sources = pd.DataFrame(data["sources"])
documents = pd.DataFrame(data["documents"])
link = st.column_config.LinkColumn("Source link", display_text="Open source")

overview, coverage, corporate, methods = st.tabs(
    ["Executive Overview", "Source coverage", "Corporate documents", "Research Quality"]
)
with overview:
    research = data.get("research", {})
    if research.get("studio_findings"):
        st.subheader("Research findings")
        for finding in research["studio_findings"]:
            with st.container(border=True):
                st.markdown(f"**{finding['headline']}**")
                st.caption(f"{finding['count']}/{finding['denominator']} mapped reviews · {finding['strength']}")
                st.write(finding["implication"])
    collected, active, reports, validation = st.columns(4)
    collected.metric("Customer records", f"{data['total']:,}")
    active.metric("Customer sources", int(sources["records"].gt(0).sum()))
    reports.metric("Corporate documents", len(documents))
    validation.metric("Human validation", data.get("research", {}).get("human_validation", "Pending"))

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
    research = data.get("research")
    if not research:
        st.info("Semantic AI tagging and human validation are pending.")
    else:
        state = research["state"]
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Screened records", f"{state['screened']}/{state['total']}")
        c2.metric("Eligible AI-mapped", state["eligible_mapped"])
        c3.metric("Pending records", state["pending"])
        c4.metric("Failed records", state["failed"])
        st.caption(f"Aggregate snapshot updated {research['as_of']}. "
                   f"Human validation {research['human_validation']}. "
                   f"{research['manual_labeled']}/{research['golden_count']} manual labels saved.")
        st.dataframe(pd.DataFrame(state["states"].items(), columns=["Disposition", "Records"]), hide_index=True)
        if state["pending"] or state["failed"]:
            st.info("Mapping coverage is provisional while screening completes.")
        available_charts = {name: rows for name, rows in research["charts"].items() if rows}
        if available_charts:
            chart = st.selectbox("Mapped cohort chart", list(available_charts))
            frame = pd.DataFrame(available_charts[chart])
            st.bar_chart(frame, x="label", y="records", horizontal=True)
            st.dataframe(frame.rename(columns={"label": "Label", "records": "Records",
                                              "denominator": "Eligible mapped denominator"}), hide_index=True)
        if research["cluster_sizes"]:
            st.subheader("Semantic cluster sizes")
            st.bar_chart(pd.DataFrame({"Cluster": [str(i) for i in range(1, len(research["cluster_sizes"]) + 1)],
                                       "Eligible reviews": research["cluster_sizes"]}),
                         x="Cluster", y="Eligible reviews")
            st.caption(f"{research['synthesized_themes']} clusters have evidence-cited synthesis.")
        if research.get("public_themes"):
            st.subheader("Themes and opportunity hypotheses")
            st.dataframe(pd.DataFrame(research["public_themes"]).rename(columns={
                "theme": "Theme", "opportunity_hypothesis": "Hypothesis to test",
                "cluster_reviews": "Cluster reviews", "cited_support": "Cited support",
                "eligible_denominator": "Eligible reviews",
            }), hide_index=True, width="stretch")
            st.caption("Cluster membership and cited support are separate denominators. See the local evidence explorer for review excerpts.")
        if research.get("shortlist"):
            st.subheader("Reviewed customer-side opportunities")
            st.dataframe(pd.DataFrame(research["shortlist"]).rename(columns={
                "theme": "Opportunity", "hypothesis": "Hypothesis to test",
                "cited_support": "Cited supporting reviews", "eligible_reviews": "Eligible denominator",
            }), hide_index=True, width="stretch")
            st.caption("Cited support is a lower bound. These hypotheses require primary research.")
        st.caption(research["display_limit"])
    st.write("Public reviews are self-selected and cannot establish Urban Company's 90-day repeat-booking rate.")
