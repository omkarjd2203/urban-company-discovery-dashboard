"""Part 1 research registry. Counts come exclusively from public aggregate fields."""
from pathlib import Path
from typing import NamedTuple
import json
import re
import streamlit as st

@st.cache_data
def load_snapshot(path, modified):
    return json.loads(Path(path).read_text(encoding="utf8"))

path = Path(__file__).parent / "outputs/reports/studio_aggregates.json"
bundle = load_snapshot(str(path), path.stat().st_mtime)
active = bundle["cohorts"]["Broad"]
n = active["n"]
totals = bundle["totals"]
mapped = totals["mapped"]
audit = bundle["audit"]
charts = {key: {r["label"]: r["count"] for r in rows} for key, rows in active["charts"].items()}
expect, pain, positive = "customer_expectations", "return_barriers_and_pain_points", "return_drivers"
source, category, satisfaction = "source", "service_category", "customer_satisfaction"
repeat, alt, trigger = "return_status", "alternative_provider_type", "need_trigger"
pattern, intent = "repeat_booking_pattern", "return_intention"
fields = {expect:"Expectations", pain:"Pain points", positive:"Positive experiences", source:"Data source",
          category:"Service category", satisfaction:"Satisfaction", repeat:"Reported repeat", alt:"Alternative providers",
          trigger:"Need triggers", pattern:"Repeat patterns", intent:"Return intention", "severity":"Severity",
          "behavior_segment":"Behaviour segments"}
scope = f"{n:,} Active Evidence Records"
info = audit["informative_matches"]
base = audit["informative_fields"]
# Reproduced from frozen manual and AI labels. See docs/PART1_EVIDENCE_LOG.md.
raw = 296
# Collection inventory from dashboard_summary.json, sources[0]. Verified in verify_part1.py.
complaints = 201
history = {r["opportunity"]:r for r in bundle["opportunities"]}
bands = ["0–<20%", "20–<40%", "40–<60%", "60–<80%", "80–100%"]
cells = {(r["category"],r["pain_point"]):r["band"] for r in bundle["heatmap"]}

def known(field):
    return n-charts[field]["Unknown"] if "Unknown" in charts[field] else None

def stat(value, denominator=n):
    return "Unavailable" if value is None else f"{value:,} / {denominator:,} · {value/denominator:.1%}"

def fact(field, label):
    return f"{label} · {stat(charts[field][label])}"

class Opportunity(NamedTuple):
    name:str
    field:str
    label:str
    problem:str
    pathway:str
    control:str
    boundary:str
    questions:tuple

    @property
    def opportunity_id(self):
        return "D" + str(ops.index(self)+1).zfill(2)

    @property
    def category_bands(self):
        return {cat:bands[v] for (cat,label),v in cells.items() if self.field==pain and self.label==label}

    @property
    def context(self):
        return {field:fact(field,label) for field,label in related_tags[self.opportunity_id]}

    @property
    def count(self):
        if self.field == "curated":
            return history[self.label]["support_count"]
        if self.label == "Specified":
            return known(self.field)
        return charts.get(self.field,{}).get(self.label)

    @property
    def kind(self):
        return {expect:"Expectation",pain:"Pain point",alt:"Provider signal","curated":"Curated support","":"Evidence gap"}[self.field]

    @property
    def measure(self):
        if self.field == "curated":
            return f"{self.count} selected · lower bound"
        return stat(self.count)

    @property
    def strength(self):
        if self.count is None:
            return "Insufficient"
        if self.field in [alt,"curated"]:
            return "Limited"
        return "Stronger directional" if self.count/n >= .25 else "Moderate directional"

    @property
    def reference(self):
        if not self.field:
            return "No published match"
        if self.field == "curated":
            return "opportunities → " + self.label
        return self.field + " → " + ("all except Unknown" if self.label=="Specified" else self.label)

    @property
    def counter(self):
        return history[self.boundary]["boundary"]

ops = [
 Opportunity("Service reliability",expect,"Reliability","Customers need predictable outcomes.","Predictability may make UC a trusted choice at the next need.","Partial · expectations can be set, delivery depends on operations.","Booking lifecycle clarity",(1,8)),
 Opportunity("Customer support experience",pain,"Poor support","Unresolved problems can undermine confidence.","Clear resolution updates might restore willingness to book.","Partial · communication can change, resolution depends on support.","Post-service confidence",(1,4,8)),
 Opportunity("Service scope and cost transparency",expect,"Transparency","Inclusions and potential charges can be unclear.","Understanding scope may reduce hesitation at provider selection.","High · explain existing terms without changing prices.","Scope and cost transparency",(1,8)),
 Opportunity("Service quality consistency",pain,"Poor quality","Service outcomes may vary.","Confidence in consistent outcomes may support repeat choice.","Limited · service execution is outside the growth team.","Scope and cost transparency",(1,4,6,7,8)),
 Opportunity("Appointment certainty","","","Customers may be unsure whether a visit will happen as planned.","Clear scheduling expectations might reduce hesitation.","Partial · timing depends on capacity.","Booking lifecycle clarity",(1,8)),
 Opportunity("Service selection guidance","curated","Service requirement matching","Diagnosing the issue and choosing a service can be hard.","Greater decision confidence may help customers book again.","High · improve service descriptions and matching.","Service requirement matching",(2,3,8)),
 Opportunity("Price and value understanding",pain,"High price","The service may feel expensive.","Explaining value could reduce uncertainty before another booking.","Partial · clarify charges while keeping prices fixed.","Scope and cost transparency",(3,4,8)),
 Opportunity("Trust and confidence",pain,"Lack of trust","Customers may doubt service safeguards.","Clear protections could reduce perceived risk at the next need.","Partial · protection depends on follow-through.","On-platform decision confidence",(1,4,6)),
 Opportunity("Availability visibility",pain,"Unavailability","Finding a suitable slot may be difficult.","Knowing when service is available may keep UC in consideration.","Partial · visibility cannot create capacity.","Booking lifecycle clarity",(2,3,7,8)),
 Opportunity("Default-provider preference",alt,"Specified","UC may compete with familiar providers.","Making UC relevant at the next need may encourage consideration.","Partial · existing provider relationships may dominate.","Cross-category confidence",(3,4,5,6)),
 Opportunity("Cross-category awareness","","","Customers may overlook other eligible services.","Recognising service breadth could widen future consideration.","High · service discovery is in product scope.","Cross-category confidence",(2,3,7)),
 Opportunity("Lasting resolution",expect,"Lasting resolution","Customers want a durable fix.","Confidence after a repair may support choice for a different genuine need.","Limited · durability depends on execution.","Post-service confidence",(1,4,8)),
]
# Editorial connections to independently published labels, never record intersections.
related_tags = {
    "D01": ((pain,"Delays"),(expect,"Reliability"),(positive,"Quality")),
    "D02": ((pain,"Poor support"),(expect,"Post-service support")),
    "D03": ((pain,"High price"),(expect,"Transparency")),
    "D04": ((pain,"Poor quality"),(expect,"Quality"),(positive,"Quality")),
    "D05": ((pain,"Cancellation"),(expect,"Reliability")),
    "D06": ((trigger,"Breakdown"),(expect,"Transparency")),
    "D07": ((pain,"High price"),(expect,"Transparency"),(alt,"Local vendor")),
    "D08": ((pain,"Lack of trust"),(positive,"Trust")),
    "D09": ((pain,"Unavailability"),(expect,"Reliability")),
    "D10": ((alt,"Local vendor"),(positive,"Convenience"),(repeat,"Returner")),
    "D11": ((pattern,"Cross-category"),(positive,"Convenience")),
    "D12": ((pain,"Poor quality"),(expect,"Lasting resolution"))
}
rubric = ("Analyst rubric · Stronger directional = a direct pain or expectation tag on at least 25% of records. "
          "Moderate directional = a smaller published share. Limited = indirect or curated evidence. "
          "Insufficient = no published measure. These are descriptive judgments, with no statistical confidence implied.")
limits = ("The snapshot does not link tags to individual reviews, sources, satisfaction or repeat behaviour. "
          "Source diversity, individual accounts and record overlap cannot be calculated. Category bands are available for selected pain points.")
objective = ("The goal is another eligible completed booking within 90 days of the first completed core service in the selected month. "
             "Exclude InstaHelp, redos, warranty claims and refunded bookings. The evidence cannot measure this outcome.")
geo = "These are Indian-market candidates. India location is unverified for some records. The historical nested subset requires India location and core-service evidence."
class Question(NamedTuple):
    title:str
    strength:str
    answer:str
    evidence:tuple
    limit:str
    candidate:int

questions = [
 Question("What do customers expect once a booking is complete?","Stronger directional",
 "Reliability, quality and support lead expectations. Customers also describe wanting a durable fix and clarity about inclusions.",
 ((expect,"Reliability"),(expect,"Quality"),(expect,"Post-service support"),(expect,"Transparency"),(expect,"Lasting resolution")),
 "Expectations can be inferred. Their frequency does not measure failures.",0),
 Question("How do they decide that a home service is needed, and when?","Limited",
 "Breakdowns point to reactive needs. Grooming is another reported trigger. Timing remains unclear.",
 ((trigger,"Breakdown"),(trigger,"Grooming"),(trigger,"Unknown")),
 "Triggers may refer to the original service. No intervals or maintenance schedules are published.",5),
 Question("Who or what do they turn to when they need the same kind of service again, or a different one?","Limited",
 "Local vendors appear among alternatives. Cross-category repeat is reported, but the next provider cannot be linked to the service type.",
 ((alt,"Local vendor"),(pattern,"Cross-category"),(repeat,"Returner")),
 "Mentions include recommendations and intent. Actual provider use and same-category choice cannot be isolated.",9),
 Question("How do customers describe why they did or did not book again, in their own words?","Limited",
 "Quality and convenience are positive signals. Support friction may deter future bookings. The release has no approved verbatim accounts.",
 ((positive,"Quality"),(positive,"Convenience"),(pain,"Poor support"),(repeat,"Returner"),(intent,"Unknown")),
 "Explicit non-return, positive, negative and conditional intentions cannot be separated here. Experience tags alone cannot establish motives.",1),
 Question("What do they do outside the app: local providers, neighbours, family, WhatsApp groups?","Limited",
 "Local vendors are mentioned. Direct contact, family, neighbours and messaging channels cannot be quantified.",
 ((alt,"Local vendor"),(alt,"Unknown")),
 "Action, consideration, recommendation and future intention are pooled.",9),
 Question("What separates customers who return from customers who do not, in their own accounts?","Insufficient",
 "Only reported returners are identifiable. No comparable non-returner group is published.",
 ((repeat,"Returner"),(repeat,"Unknown")),
 "Unknown includes unspecified behaviour. Neither dissatisfaction nor stated intention identifies a non-returner.",9),
 Question("How do these patterns differ by service category, city, household type and how the customer first found Urban Company?","Limited",
 "Service categories differ in published pain-point bands. City, household and acquisition breakdowns are unavailable.",
 ((category,"Appliance Repair"),(category,"Home Cleaning"),(category,"Unknown")),
 "Small groups and complaint-source concentration limit comparisons. Within-band differences are unavailable.",3),
 Question("What unmet needs emerge consistently across conversations?","Stronger directional",
 "Support and quality concerns recur alongside expectations of reliability and transparency. Guidance is a possible need with curated support.",
 ((pain,"Poor support"),(pain,"Poor quality"),(expect,"Reliability"),(expect,"Transparency")),
 "Separate tags can overlap. Narrative match totals and recurrence by source cannot be verified.",2)
]

def answer_for(prompt):
    query=prompt.lower().strip(" ?.!")
    for i,q in enumerate(questions):
        if query==q.title.lower().rstrip("?"):
            return [i], []
    if re.search(r"private|phone number|address|verbatim|identif|raw review|email|quote|revenue|roi|predict|uplift",query):
        return [],[]
    matches=[i for i,term in enumerate(["reliab|dependab","customer support|poor support|support experience","transparen|scope|clear charges","quality","appointment","guidance|matching","price|value","trust","availab","default|local provider|local vendor|local technician|alternative","awareness","lasting"]) if re.search(term,query)]
    if re.search("weak|limited evidence|least support|little evidence|thin evidence",query):
        return [],[i for i,o in enumerate(ops) if o.strength in ("Limited","Insufficient")]
    if re.search("strongest|best supported|most support|strongest evidence|most evidence",query):
        return [],[i for i,o in enumerate(ops) if o.strength=="Stronger directional"]
    if re.search("contradict|counterexample|counterpoint|could influence|might affect|could affect|challenge.*hypothes",query):
        return [],matches or [0,1,2,3,9]
    if re.search("cannot be answered|can.t (we )?answer|unanswered|evidence gaps|research gaps|can.t be answered",query):
        return [i for i,q in enumerate(questions) if q.strength!="Stronger directional"],[]
    if re.search("across.*categor|differences between services|vary by service",query):
        return [6],matches
    if "satisfied" in query and 9 in matches:
        return [5],[9]
    if query in ("support","support issues"):
        return [],[1]
    if matches:
        return [],matches
    for regex,ids in [
        ("across multiple|categor|segment|city|household|channel",[6]),
        ("expect",[0]),("when|trigger|timing",[1]),("off.app|whatsapp|neighbour",[4]),
        ("separat|non.return|returners|who comes back",[5]),("prevent|again|barrier|repeat|retention|motivat|rebook|come back",[3]),
        ("provider",[2]),("unmet|finding|pain|opportunit|unresolved need|friction",[7])]:
        if re.search(regex,query):
            return ids,[]
    return [],[]
