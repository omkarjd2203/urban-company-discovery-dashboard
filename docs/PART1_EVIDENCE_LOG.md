# Urban Company · Part 1 AI Discovery Evidence Log

**UC Discovery Studio | Consumer Growth | Submission audit, 13 December 2026**

The study asks what might influence a customer's choice of Urban Company for another genuine service need. The business outcome is a subsequent eligible completed booking within 90 days of the first completed core-service booking in the selected month. InstaHelp, redos, warranty claims and refunded bookings are excluded. Reviews do not establish the eligible transaction population, elapsed time or qualifying repeat rate.

## 1. Research inventory

The 8 December 2026 master contains 1,253 distinct record keys. The final eligibility flags select exactly the same 657 keys as the active export and the Studio facts. The remaining 596 were excluded or held. Retention of evidence was 657 ÷ 1,253 = **52.4%**. These are records. A customer may appear more than once.

| Input material | Collected & Mapped Records | Active Evidence Records | Excluded or held |
|---|---:|---:|---:|
| Supplied workbook reviews | 958 | 424 | 534 |
| ConsumerComplaints.in complaint CSV | 201 | 167 | 34 |
| Staging notes identified as paraphrases | 94 | 66 | 28 |
| **Total** | **1,253** | **657** | **596** |

The same records can also be grouped by platform. The complaint platform contributed 201 mapped and 167 active records (25.4% of active evidence). All other sources together contributed 1,052 mapped and 490 active records (74.6%). Do not add these platform figures to the input table.

The private inventory reconciles across 12 mapped source labels, 10 of which contribute active evidence. These cover store reviews and archives, complaints, community discussions and third-party listings. Individual source counts are grouped publicly because some source cells and differences between nested groups fall below five. Reporting the remaining cells selectively could reveal withheld values by subtraction. The public release retains the original grouping.

### Why the complaint count changed from 101 to 167

The earlier complaint-only study required corroborating geographic evidence. It mapped 101 of the 201 complaints as eligible. The completed study used a broader India-market candidate definition and reassessed service scope. We matched all 201 source keys one-to-one across the two snapshots.

| Earlier screen | Active in completed study | Outside active set | Total |
|---|---:|---:|---:|
| Eligible | 92 | 9 | 101 |
| Other screening outcomes | 75 | 25 | 100 |
| **Total** | **167** | **34** | **201** |

The 75 additions all came from the earlier country-unconfirmed group. The nine earlier eligible records omitted from the completed set fell under product or membership context, or unrelated or partner content. The net change is 75 − 9 = 66. Both screens evaluated the same complaints. The 101 are neither additional records nor a subset wholly retained in the 167.

## 2. Cleaning, geography and classification

The completed master combines ten mapping batches and 20 frozen audit predictions. The audit items are already in the master. Twelve are also in the active set. Source keys were checked for uniqueness and the published selection was reconciled against the final eligibility flags. The audit used stored labels without rerunning inference or changing past decisions.

Final dispositions account for all 596 excluded or held records. They include 208 low-information records, 197 geography holds, 62 product or membership context records, 46 housekeeping holds, 45 InstaHelp or mixed records, 18 duplicates and 20 other out-of-scope records combining unrelated, partner and international material. These are final mutually exclusive dispositions. Intermediate screening flags can overlap.

The active set includes India-market candidates with unconfirmed individual location, including storefront and complaint-platform signals. A narrower historical subset requires stated India location and core-service evidence. It is nested inside the active set. The 657 cannot be described as verified India-only.

Frozen classifications cover the source and review date, city, service, satisfaction, customer type, return status, intention, repeat pattern, positive drivers, barriers, expectations, need trigger, alternatives and reasons, unmet needs and inferred causes, and customer profile. Several fields allow multiple tags. A tag may reflect an inference. The 66 active paraphrased notes are distinct from supplied review and complaint text.

## 3. Model and prompt provenance

**Earlier complaint-only mapping.** The saved outputs for the 101 eligible complaints record Ollama model `qwen2.5:3b`. The screening audit also contains deterministic decisions. The following identifiers come directly from the historical mapping outputs.

- Model digest `357c53fb659c5076de1d65ccb0b397446227b71a42be9d1603d46168015c9e4b`
- Prompt digest `29f68960f22327b0f4ed906d7557f5ac6e2a36f60536dbd0109b1c999556254f`

**Completed study.** The consolidated files retain the batch assignments, frozen predictions and analytical labels. The recovered evidence does not establish a single exact model version or verbatim prompt for the entire 1,253-record run. The earlier digests cannot establish that provenance. The completed study used deterministic aggregation over existing AI-assisted classifications.

**Public Ask AI.** The assistant retrieves indexed findings and counts from approved aggregates. It calls no live generative model. It cannot retrieve private records or infer missing customer histories.

## 4. Twenty manually labelled golden-set items

The completed manual export was joined to 20 frozen predictions by internal key. Both sides contained the same 20 unique items and all 320 field positions. The tab-separated manual file used Windows-1252 encoding. The historical comparison recorded one text encoding difference involving currency symbols without a change in narrative. The earlier pilot's pending validation status does not describe this completed audit.

| Normalized outcome per item | Items | Field matches | Field disagreements |
|---|---:|---:|---:|
| All 16 fields matched | 12 | 192 | 0 |
| 15 of 16 fields matched | 8 | 120 | 8 |
| **Total** | **20** | **312** | **8** |

Each item contributes 16 equally weighted comparisons. Raw agreement requires identical values. Normalization standardizes dates to ISO and compares controlled multi-label selections as unordered sets. Descriptive labels require exact agreement. No partial semantic credit was awarded. Sixteen date-format differences became matches.

| Measure | Calculation | Agreement |
|---|---:|---:|
| Raw exact | 296 / 320 | 92.5% |
| Normalized exact | 312 / 320 | 97.5% |
| Normalized excluding jointly Unknown | (312 − 202) / (320 − 202) | 93.2% |
| Excluding source and date | 274 / 280 | 97.9% |
| **Informative non-metadata** | **(274 − 200) / (280 − 200) = 74 / 80** | **92.5%** |

Jointly Unknown means both sides recorded missing information. This includes a customer profile where both household and channel were unknown. There were 202 such comparisons overall and 200 after removing source and date. The headline measure focuses on substantive information. The equal raw and informative percentages have different denominators.

### Normalized disagreements

| Field | Differences out of 20 | Review finding |
|---|---:|---|
| Review date | 2 | The source metadata supported the frozen date where the manual entry was unknown. |
| Satisfaction | 1 | Prior positive experience and current friction allowed more than one sentiment convention. |
| Barriers and pain points | 1 | The review assessment found support for the frozen quality and cancellation tags. |
| Customer expectations | 2 | One difference concerned inferred reliability. The other concerned whether a scheduling failure established a workmanship expectation. |
| Unmet needs and inferred causes | 2 | The review assessment found support for the inferred needs. Severity remained a judgment. |

The other 11 fields had no normalized differences. The eight differences occurred on eight separate items. These assessments are proposed interpretations. Final adjudication remains pending. Original human and AI labels were preserved.

**Limits.** The audit is small and nonrepresentative, with one manual annotator. Independence cannot be established from the exports. Return status, repeat pattern and positive return drivers were jointly Unknown in every audit item. Positive repeat detection was therefore untested. Agreement does not measure population accuracy or retention prediction.

## 5. Three documented interpretation corrections

The 8 December consolidation appendix records the following analyst corrections to AI-assisted synthesis. The original readings below summarize the interpretations under review. They are neither model quotations nor adjudicated golden-set errors.

### 1 · A recommendation does not establish switching

- **Original interpretation** — A recommendation for a local trade provider could be counted as a customer switching away from Urban Company.
- **Human correction** — Classify the statement as a recommendation.
- **Reason** — Recommending another provider does not establish that the customer used one.
- **Final treatment** — Retain the alternative-provider signal. Exclude it from claims of confirmed switching.

### 2 · Conditional intention is different from completed behaviour

- **Original interpretation** — A conditional intention to book directly could be read as an actual direct booking.
- **Human correction** — Preserve the conditional future intention.
- **Reason** — The account describes what might happen under certain conditions and reports no completed switch.
- **Final treatment** — Use it as evidence of consideration. It cannot establish completed provider choice or actual non-return.

### 3 · A reported interval does not verify 90-day repeat

- **Original interpretation** — A self-reported service interval could be treated as a qualifying repeat within the business window.
- **Human correction** — Retain the reported timing as descriptive evidence.
- **Reason** — The account cannot verify the eligible anchor, subsequent completed transaction and exclusions.
- **Final treatment** — Preserve the timing signal outside any measured 90-day retention calculation.

## 6. Opportunity evidence and limitations

The 12 candidates are research hypotheses. Direct tag counts use all 657 active records, including Unknown. Counts overlap across tags. The figures below cannot be summed to estimate customers affected.

| Candidate | Published mapping | Supporting evidence |
|---|---|---:|
| Service reliability | Reliability expectation | 273 / 657 |
| Customer support experience | Poor support | 239 / 657 |
| Scope and cost transparency | Transparency expectation | 219 / 657 |
| Service quality consistency | Poor quality | 191 / 657 |
| Appointment certainty | No direct published match | Unavailable |
| Service selection guidance | Curated service requirement matching | 5 selected examples, no coverage rate |
| Price and value understanding | High price | 121 / 657 |
| Trust and confidence | Lack of trust | 121 / 657 |
| Availability visibility | Unavailability, an indirect proxy | 48 / 657 |
| Default-provider preference | Specified alternative-provider type | 55 / 657 |
| Cross-category awareness | No direct published match | Unavailable |
| Lasting resolution | Lasting resolution expectation | 123 / 657 |

The 55 provider signals equal 657 minus 602 Unknown. They include consideration and recommendations. They cannot establish the customer's default choice. The 38 reported returners have no verified qualifying window. The 619 remaining records lack specified repeat status and cannot serve as non-returners. Complaint and storefront selection can distort prevalence. Published service bands give category context only. No record-level overlap or source attribution is inferred from independent totals.

The product control and metric pathways in the explorer are analyst judgments. Investigating reliability, clearer service scope or better issue resolution may help explain future choice. The evidence cannot quantify causal impact.

## 7. Audit trail and publication controls

- **Collection and earlier eligibility** — complaint screening audit, saved mapped reviews and the semantic mapping section of the historical AI evidence log.
- **Consolidation** — master AI-tagged export, eligible India-market export, Studio facts and the updated 8 December evidence appendix.
- **Interpretation corrections** — the three cases recorded in that appendix, summarized without record identifiers.
- **Validation** — completed manual audit, frozen audit predictions, validation report, disagreement register and field and review agreement summaries.
- **Public release** — studio_aggregates.json, historical opportunity sensitivity table and the aggregate publication rules. The 13 December audit reconciled the original keys locally, reproduced the agreement calculations and checked the 12 candidate mappings.

Only aggregate evidence is published. Individual source rows, internal identifiers, original text, URLs, dated audit responses and linked labels remain private. Small research cells and complementary values are withheld. The audit reports field-level disagreement totals without exposing individual items. No research classification was regenerated or overwritten.
