# Urban Company · Part 1 AI Discovery Evidence Log

**92.5% informative Human–AI agreement** · 74 of 80 non-metadata comparisons with information on at least one side. This measures classification agreement, not retention prediction.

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

The recovered ChatGPT project history documents classification of three supplied research files across 16 fields. The ten original batch CSVs and the frozen golden set reconcile to the master recovered from the ChatGPT file library. Each batch’s record keys match the master’s batch assignment.

| Classification stage | Records | Classification stage | Records |
|---|---:|---|---:|
| Frozen golden set | 20 | Batch 006 | 150 |
| Batch 001 | 30 | Batch 007 | 150 |
| Batch 002 | 30 | Batch 008 | 300 |
| Batch 003 | 30 | Batch 009 | 300 |
| Batch 004 | 50 | Batch 010 | 143 |
| Batch 005 | 50 | **Total including golden set** | **1,253** |

The ten batches account for 1,233 records. The 20 frozen items are already in the master. Twelve are also in the active set. No audit item was added to the totals a second time.

### Final exclusions and holds

| Final disposition | Records | Final disposition | Records |
|---|---:|---|---:|
| Low information | 208 | InstaHelp or mixed | 45 |
| Geography hold | 197 | Unrelated or professional-side | 19 |
| Product or membership context | 62 | Duplicate | 18 |
| Possible housekeeping | 46 | International | 1 |

These mutually exclusive final dispositions total **596**. Intermediate screening flags can overlap. The single international disposition is a study-wide processing total. No source, service or person is linked to it.

The 657 Active Evidence Records are Indian-market candidates. Storefront and complaint-platform signals do not establish an individual’s location. The **96 records with a stated India location and core service** form a nested subset of the 657. They are neither additional records nor a count of verified individual customers.

Frozen classifications cover the source and review date, city, service, satisfaction, customer type, return status, intention, repeat pattern, positive drivers, barriers, expectations, need trigger, alternatives and reasons, unmet needs and inferred causes, and customer profile. Several fields allow multiple tags. A tag may reflect an inference. The 66 active paraphrased notes are distinct from supplied review and complaint text.

## 3. AI classification and implementation provenance

**ChatGPT · classification.** The recovered conversation identifies ChatGPT as the tool used to assign the 16 fields across the three inputs. The exact historical underlying model version and complete prompt configuration were not recovered. Batch files verify the outputs and volumes, but cannot establish those missing details.

**Codex · implementation.** Codex supported the dashboard implementation, file reconciliation, testing and release. Deterministic code applied the stored eligibility flags, counted approved tags, calculated percentages and compared frozen labels. These steps did not generate replacement classifications.

**Earlier complaint-only mapping.** The saved outputs for the 101 eligible complaints record Ollama model `qwen2.5:3b`. The screening audit also contains deterministic decisions. The following identifiers come directly from the historical mapping outputs.

- Model digest `357c53fb659c5076de1d65ccb0b397446227b71a42be9d1603d46168015c9e4b`
- Prompt digest `29f68960f22327b0f4ed906d7557f5ac6e2a36f60536dbd0109b1c999556254f`

These digests apply only to the earlier complaint workflow. They identify neither the ChatGPT model nor its prompt.

**Public Ask AI.** The assistant retrieves indexed findings and counts from approved aggregates. It calls no live generative model and cannot retrieve private records or infer missing customer histories.

## 4. Manual review workflow and validation

**Researcher-confirmed workflow**

A human-led blind validation exercise was conducted on 20 reviews. The project researcher independently completed the manual classification questionnaire without consulting the separately frozen AI predictions. The completed manual classifications were subsequently compared against the AI classifications.

The researcher confirms completing the questionnaire independently and uploading the completed manual export for comparison. The original questionnaire, completed manual export, separately frozen predictions and file chronology support this account.

### Recovered sequence · 8 December 2026, UTC

| Time | Event recorded in the historical file timeline |
|---|---|
| 15:55 | Blank manual audit and separate frozen AI prediction files created. |
| 18:35 | Interactive manual audit questionnaire generated. |
| 18:42 | Project researcher uploaded the completed manual audit. |
| 18:46 | Human–AI validation results generated. |

The manual template contained 320 blank label cells. The completed manual export and the frozen prediction file share the same 20 unique review keys and 16 classification fields. All 320 frozen AI labels match their corresponding master labels.

The supplied historical reinspection reports that the questionnaire states AI predictions are hidden and that none of the 13 longer frozen AI unmet-need descriptions appeared verbatim in the HTML.

### Agreement results

**Primary measure · 92.5% informative Human–AI agreement (74/80).** The earlier recalled 85% figure has no recovered calculation and is superseded by the reproducible results below.

The completed manual export used tab-separated Windows-1252 text. The historical comparison recorded a currency-symbol encoding difference in one narrative. Both sides were joined by internal key. The earlier pilot’s pending validation status does not describe this completed audit.

| Normalized outcome per item | Items | Field matches | Field disagreements |
|---|---:|---:|---:|
| All 16 fields matched | 12 | 192 | 0 |
| 15 of 16 fields matched | 8 | 120 | 8 |
| **Total** | **20** | **312** | **8** |

After normalization, 12/20 reviews matched completely and 8/20 differed on one field each. Each item contributes 16 equally weighted comparisons. Raw agreement requires identical values. Normalization standardizes dates to ISO and compares controlled multi-label selections as unordered sets. Descriptive labels require exact agreement. No partial semantic credit was awarded. Sixteen date-format differences became matches.

| Measure | Calculation | Agreement |
|---|---:|---:|
| Raw exact | 296 / 320 | 92.5% |
| Normalized exact | 312 / 320 | 97.5% |
| Normalized excluding jointly Unknown | (312 − 202) / (320 − 202) | 93.2% |
| Excluding source and date | 274 / 280 | 97.9% |
| **Informative non-metadata** | **(274 − 200) / (280 − 200) = 74 / 80** | **92.5%** |

Jointly Unknown means both sides recorded missing information. This includes a customer profile where both household and channel were unknown. Jointly Unknown fields accounted for 202/320 comparisons overall and 200/280 after removing source and date. The headline measure focuses on substantive information. The equal raw and informative percentages have different denominators.

### Normalized disagreement register

Eight normalized differences occurred across eight separate reviews. The other 11 fields had no normalized differences. The aliases below indicate golden-set positions and omit the original record keys, dates, customer wording and identifying details.

**Retrospective analyst recommendations.** These are interpretations of the original differences. They do not constitute a second independent human audit or approved changes to the master. Both original labels remain frozen in each case. The agreement calculations retain all eight disagreements.

| Item | Field | Recommendation and rationale |
|---|---|---|
| G03 | Barriers and pain points | Support the AI classification. The account reports both poor quality and cancellation. |
| G09 | Review date | Support the AI date based on source metadata. The manual entry was unknown. |
| G10 | Satisfaction | Both readings are defensible. Current dissatisfaction and a mixed experience across time reflect different reference periods. |
| G11 | Review date | Support the AI date based on source metadata. The manual entry was unknown. |
| G14 | Unmet needs and inferred causes | Support the AI interpretation of the reported need. Severity remains an analyst judgment. |
| G16 | Customer expectations | Prefer the conservative human classification. Reliability was inferred rather than explicitly expressed. |
| G18 | Unmet needs and inferred causes | The complaint supports the AI interpretation of the need. The reported allegations remain unverified. |
| G19 | Customer expectations | Prefer the narrower AI classification. Scheduling and attendance evidence does not establish an additional workmanship expectation. |

The register accounts for two date differences, two expectation differences, two unmet-need differences, one satisfaction difference and one barrier difference. Normalization resolved 16 date-format-only differences separately.

**Limits.** One human annotator assessed a small, nonrepresentative sample of 20 reviews. Both sides recorded Unknown in 202 of 320 field comparisons (63.1%). Return status, repeat pattern and positive return drivers were jointly Unknown in every audit item. Positive repeat detection was therefore untested. Classification agreement does not measure population accuracy or retention prediction accuracy.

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

### Recovered validation files

| Historical artifact | Role |
|---|---|
| `UC_Blind_Manual_Audit_20.csv` | Blank manual template |
| `UC_AI_Predictions_Holdout_20.csv` | Separate frozen predictions |
| `UC_Blind_Audit_Interactive.html` | Interactive questionnaire |
| `UC_Manual_Audit_Completed.csv` | Researcher’s completed labels |
| `field_comparison_320.csv` | Field-level comparisons |
| `disagreement_log.csv` | Eight normalized differences |
| `UC_Human_AI_Validation_Package.zip` | Archived validation materials |

The artifact inventory, UTC chronology and questionnaire inspection come from the recovered project history and the researcher’s supplied verification. Local checks compared the blank template, frozen predictions, completed manual export, disagreement register, master and ten batches. The questionnaire HTML, field-comparison export and package were not re-opened for this release.

### Additional evidence sources

- **Collection and earlier eligibility** — complaint screening audit, saved mapped reviews and the semantic mapping section of the historical AI evidence log.
- **Consolidation** — master AI-tagged export, eligible India-market export, Studio facts and the updated 8 December evidence appendix.
- **Interpretation corrections** — the three cases recorded in that appendix, summarized without record identifiers.
- **Validation** — completed manual audit, frozen audit predictions, validation report, disagreement register and field and review agreement summaries.
- **Public release** — studio_aggregates.json, historical opportunity sensitivity table and the aggregate publication rules. The 13 December audit reconciled the original keys locally, reproduced the agreement calculations and checked the 12 candidate mappings.

Only aggregate evidence is published. Individual source rows, internal identifiers, original text, URLs, dated audit responses and linked labels remain private. Small source and analytical cells and their complementary values are withheld. The audit reports field-level disagreement totals without exposing individual items. No research classification was regenerated or overwritten.
