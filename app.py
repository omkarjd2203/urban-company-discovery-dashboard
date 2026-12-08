"""Public UC Discovery Studio backed by the existing aggregate snapshot."""
import json
from pathlib import Path

import pandas as pd
import streamlit as st

SNAPSHOT = Path(__file__).parent / "outputs/reports/dashboard_summary.json"
NAVY = "#173451"
TEAL = "#087F73"
RUST = "#B56B40"
PAGES = (
    "Executive overview", "Customer intelligence", "Comparative analysis",
    "Retention intelligence", "Opportunity lab", "Evidence explorer",
    "Ask the research engine", "Validation & methodology",
)

st.set_page_config(page_title="UC Discovery Studio", layout="wide")
st.markdown("""
<style>
.block-container{max-width:1280px;padding-top:2.3rem}
.hero{background:#173451;border-radius:14px;color:white;padding:1.3rem 1.6rem;margin-bottom:1rem}
.hero h1{color:white;margin:0;font-size:1.9rem;padding:0}
.hero p{color:#D8E5EF;margin:.5rem 0 0}
[data-testid="stMetric"]{background:white;border:1px solid #DFE6ED;border-radius:12px;padding:1rem}
[data-testid="stSidebar"]{border-right:1px solid #DFE6ED}
</style>
""", unsafe_allow_html=True)

snapshot = json.loads(SNAPSHOT.read_text(encoding="utf-8"))
research = snapshot["research"]
cohort = research["state"]["eligible_mapped"]
findings = research["studio_findings"]
opportunities = research["shortlist"]
audit_size = research["golden_count"]
audit_labeled = research["manual_labeled"]
snapshot_date = research["as_of"][:10]

with st.sidebar:
    st.title("UC Discovery Studio")
    st.caption("Independent Urban Company customer research")
    page = st.radio("Navigation", PAGES)
    st.divider()
    st.caption("Public aggregate snapshot · " + snapshot_date)

st.markdown(
    f'<div class="hero"><h1>{page}</h1><p>Urban Company customer research</p></div>',
    unsafe_allow_html=True,
)
st.caption(f"Analytical cohort · {cohort} mapped complaint reviews. Counts describe this sample.")


def chart_rows(dimension):
    rows = research["charts"][dimension]
    displayed = [{"Label": item["label"].capitalize(), "Records": item["records"]}
                 for item in rows if item["records"] >= 5]
    if dimension == "Service category":
        smaller = sum(item["records"] for item in rows if item["records"] < 5)
        if smaller >= 5:
            displayed.append({"Label": "Other service categories", "Records": smaller})
    return pd.DataFrame(displayed)


def distribution(dimension, color=TEAL):
    st.bar_chart(chart_rows(dimension), x="Label", y="Records", horizontal=True, color=color)
    st.caption(f"Counts use {cohort} mapped reviews. Categories below five are omitted or grouped.")


def show_findings(items):
    for item in items:
        with st.container(border=True):
            st.markdown(f"**{item['headline']}**")
            st.write(item["implication"])
            if item["count"] >= 5:
                st.caption(f"{item['count']} cited reports in the {item['denominator']}-review cohort. "
                           "Cited support is a lower bound.")


if page == PAGES[0]:
    for col, (label, value) in zip(st.columns(3), (
        ("Collected records", snapshot["total"]),
        ("Mapped analytical records", cohort),
        ("Reviewed opportunities", len(opportunities)),
    )):
        col.metric(label, value)
    left, right = st.columns(2)
    with left:
        st.subheader("Customer satisfaction")
        distribution("Satisfaction", RUST)
    with right:
        st.subheader("Service category coverage")
        distribution("Service category")
    st.subheader("Research findings")
    show_findings(findings[:3])

elif page == PAGES[1]:
    st.subheader("UC strengths")
    st.info("The approved complaint snapshot has no positive-driver breakdown. "
            "Customer interviews would help test which service experiences customers value.")
    st.subheader("Reported failure areas")
    show_findings(findings[:2])
    st.subheader("Customer expectations")
    show_findings(findings[2:3])
    st.caption("Scope, warranty and proof of service are qualitative themes from the reviewed findings.")

elif page == PAGES[2]:
    st.subheader("Compare approved distributions")
    dimension = st.selectbox("Distribution", ("Service category", "Satisfaction", "Journey stage"))
    distribution(dimension)
    if dimension == "Journey stage":
        st.caption("A review can cover multiple stages. Counts may sum to more than the cohort size.")
    st.subheader("Collection by publication year")
    buckets = {}
    for year, count in snapshot["yearly_counts"].items():
        start = int(year) // 5 * 5
        label = f"{start}–{start + 4}"
        buckets[label] = buckets.get(label, 0) + count
    coverage = pd.DataFrame(
        [(year, count) for year, count in sorted(buckets.items()) if count >= 5],
        columns=["Publication period", "Records"],
    )
    st.bar_chart(coverage, x="Publication period", y="Records", color=NAVY)
    st.caption(f"Coverage uses the {snapshot['total']} collected records. "
               "Collection volume varies by period and cannot establish a change in customer outcomes.")

elif page == PAGES[3]:
    st.subheader("Where issues surface")
    distribution("Journey stage")
    st.caption("A review can cover multiple stages.")
    st.subheader("90-day repeat booking")
    show_findings(findings[3:])
    st.info("The snapshot cannot establish a verified 90-day repeat-booking rate. "
            "The study would need linked booking records to measure it.")

elif page == PAGES[4]:
    st.subheader("Opportunity ranking by cited support")
    ranking = pd.DataFrame(
        [(item["theme"], item["cited_support"]) for item in opportunities],
        columns=["Opportunity", "Cited reports"],
    ).sort_values("Cited reports", ascending=False, kind="stable")
    st.bar_chart(ranking, x="Opportunity", y="Cited reports", horizontal=True, color=TEAL)
    st.caption("All three hypotheses tie on cited support in the published shortlist. "
               "Citations do not measure frequency, business impact, or implementation priority.")
    choice = st.selectbox("Opportunity", ranking["Opportunity"].tolist())
    item = next(item for item in opportunities if item["theme"] == choice)
    st.write(item["hypothesis"])
    st.caption(f"Published shortlist basis · {item['cited_support']} cited reports "
               f"among {item['eligible_reviews']} eligible reviews. "
               "The shortlist and mapped charts use different published denominators.")

elif page == PAGES[5]:
    st.subheader("Explore aggregate findings")
    query = st.text_input("Search findings")
    matching = [item for item in findings
                if query.strip().casefold() in f"{item['headline']} {item['implication']}".casefold()]
    if matching:
        show_findings(matching)
    else:
        st.info("No aggregate findings match this search.")

elif page == PAGES[6]:
    st.subheader("Questions about the public evidence")
    question = st.selectbox("Research question", (
        "What problems do customers report?", "What do customers expect?",
        "What does the study say about repeat use?", "Which opportunities were shortlisted?",
        "What does the snapshot say about UC strengths?", "What was human-validated?",
    ))
    if question == "What problems do customers report?":
        show_findings(findings[:3])
    elif question == "What do customers expect?":
        show_findings(findings[2:3])
    elif question == "What does the study say about repeat use?":
        show_findings(findings[3:])
    elif question == "Which opportunities were shortlisted?":
        for item in opportunities:
            st.markdown(f"**{item['theme']}**")
            st.write(item["hypothesis"])
    elif question == "What does the snapshot say about UC strengths?":
        st.info("The published sample does not include a positive-driver breakdown.")
    else:
        st.write(f"As of {snapshot_date}, the approved snapshot shows "
                 f"{audit_labeled} of {audit_size} audit records with manual labels.")
    st.caption("Answers are drawn from the approved aggregate snapshot.")

else:
    st.subheader("Human–AI validation")
    for col, (label, value) in zip(st.columns(3), (
        ("Frozen audit records", audit_size), ("Manual labels in snapshot", audit_labeled),
        ("Agreement", "Unavailable"),
    )):
        col.metric(label, value)
    st.write(f"The audit status was {research['human_validation'].lower()} on {snapshot_date}. "
             "The public snapshot supports no estimate of label agreement or model accuracy.")
    st.subheader("Research scope")
    st.write(f"{research['state']['screened']} reviews were screened and {cohort} were mapped "
             "in this complaint-source study.")
    st.caption("Public complaints are a selected sample. Findings describe reported experiences "
               "and cannot estimate company-wide satisfaction or retention.")
