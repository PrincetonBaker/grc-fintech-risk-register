# Risk assessment methodology

**EXAMPLE DATA. FICTIONAL COMPANY. PORTFOLIO EXERCISE.**

This document defines the method used for the Meridian Street Valuation assessment. The rubric is also embedded on the **Rubric** sheet of the workbook. If a score in the register and a rule in this document ever disagree, fix the data or the code — do not leave the two copies drifting.

## Purpose and intended audience

The assessment identifies material information-security and privacy risks to a fictional property-valuation fintech, evaluates whether existing controls work, scores inherent and residual risk, assigns owners and treatments, and records one formal residual-risk acceptance.

It is written for a CISO and business-leadership audience (executive summary), for a GRC or security team that has to run the register, and for a hiring manager who needs to see the method, not only the grid.

## Alignment

The process is practical rather than a verbatim copy of any one standard, and it is deliberately aligned to the frameworks in the target job posting:

- **NIST CSF 2.0.** This deliverable is primarily *Govern* (risk appetite, roles, acceptance) and *Identify* (assets, data, ID.RA threat scenarios). Treatments point into Protect, Detect, Respond, and Recover.
- **NIST RMF, as a shape not a package.** Categorize the system and data, assess risk, select treatments, authorize residual risk (the RISK-02 acceptance), and monitor (review dates, KRIs, program review).
- **ISO/IEC 27001:2022** clauses 6.1.2, 6.1.3, and 8.2–8.3 for assessment and treatment, with Annex A used as a control language in the register and framework map.
- **SOC 2 Trust Services Criteria** as the language clients and examiners are likely to test (especially CC6 access, CC7 monitoring, CC8 change, CC9 vendor, and availability).
- **ISO/IEC 42001** for StreetView AVM, because an automated valuation model is an AI system that can affect financial decisions.
- **GLBA Safeguards Rule**, **CCPA/CPRA**, and **GDPR / UK GDPR** for the data types this company holds in the scenario.

This is not a statement of applicability, not a System Security Plan, and not a legal opinion.

## Process

1. **Frame the business and the system.** Describe the fictional company, products, and regulatory overlay (`docs/company_profile.md`).
2. **Inventory assets and data types.** Classify data, name owners, and record where example data lives. Scope is explicit, including what is out of scope.
3. **Identify threat scenarios.** Write ten scenarios that are specific to this business, each with a threat source and a vulnerability or control gap.
4. **Score inherent risk.** Likelihood and impact are scored 1–5 *as if the identified gaps were unaddressed*, using the rubric below. Inherent score = likelihood × impact.
5. **Evaluate existing controls.** For each risk, list the controls that already exist and judge design and operating effectiveness on a 0–4 scale. A control that exists on paper and fails a sample test is not "largely effective."
6. **Score residual risk.** Residual likelihood and impact are a judgment informed by that control evaluation, not an automatic discount. Residual score = residual likelihood × residual impact.
7. **Treat.** Assign Mitigate, Accept, Transfer, or Avoid; name an owner; set a target or review date.
8. **Authorize where required.** High residual risk that will not be reduced within 90 days is either treated or formally accepted with compensating controls, sign-off, and a review date.
9. **Report and monitor.** Produce the executive summary, dashboard, and example KRIs. Re-score when the threat, the asset, or the control changes, and at the program review on March 6, 2027.

## Likelihood (1–5)

| Score | Label | Criteria |
| ---: | --- | --- |
| 1 | Rare | Not expected in five years. Would require several independent control failures or a highly specialized adversary. |
| 2 | Unlikely | Possible in two to five years. Industry precedent exists, but current conditions do not point to a near-term event. |
| 3 | Possible | Could occur within 12 to 24 months. Known industry precedent and at least one relevant control gap or dependency. |
| 4 | Likely | Expected within 12 months if the gap is left as-is. Control weaknesses have already been observed in testing or operations. |
| 5 | Almost certain | Occurring, imminent, or trivially exploitable. Evidence of the condition already exists. |

## Impact (1–5)

Score the highest applicable dimension: confidentiality, integrity, availability, regulatory, customer, or financial.

| Score | Label | Criteria |
| ---: | --- | --- |
| 1 | Negligible | Isolated operational issue. No NPI or personal information, no exam or contractual issue, negligible cost. |
| 2 | Limited | Contained incident affecting a small number of records or a single customer integration. Modest cost and no likely regulatory notification. |
| 3 | Moderate | Department-level disruption, a reportable concern, or limited NPI exposure. Recovery in days. Material but not franchise-threatening cost. |
| 4 | Major | Material customer or lending-workflow impact, likely regulatory or contractual notification, significant examination attention, or a prolonged service interruption. |
| 5 | Severe | Large-scale NPI or personal-information exposure, valuation-integrity failure that could affect lending decisions at scale, enforcement risk, or a multi-day platform outage. |

## Rating bands

Score = likelihood × impact (range 1–25). The same bands apply to inherent and residual scores.

| Score | Rating | Required action |
| --- | --- | --- |
| 17–25 | Critical | Immediate treatment or executive acceptance with Legal. Not eligible for standing acceptance without CEO and Legal. |
| 10–16 | High | Treatment plan required within 90 days unless formally accepted by the CISO and the business owner, with a review date. |
| 5–9 | Medium | Named owner and a treatment or time-boxed acceptance plan. Track to the target date. |
| 1–4 | Low | Within appetite. Monitor and re-score at the next program review or when the threat or control changes. |

## Control effectiveness (0–4)

This score is a judgment input. It is not a formula, and it does not automatically compute residual likelihood.

| Score | Label | Criteria |
| ---: | --- | --- |
| 0 | Not implemented | The expected control is absent. |
| 1 | Ineffective | The control exists on paper or in a tool, but testing or operations show it routinely fails its objective. |
| 2 | Partially effective | Implemented, but with a significant design or operating gap. It reduces risk in some conditions and fails in others. |
| 3 | Largely effective | Operates as designed with only minor exceptions. Evidence is available. Residual risk is mostly the remaining threat, not a broken control. |
| 4 | Fully effective | Designed and operating effectively, tested, and evidenced in the current period. Residual risk is inherent to the threat, not to control failure. |

## Residual scoring rules

- Residual likelihood moves down only when a preventive or detective control credibly reduces the chance of the scenario. An ineffective control does not reduce likelihood.
- Residual impact usually stays the same as inherent impact. It moves down only when a control actually reduces blast radius — for example encryption with managed keys, tokenization, tenant isolation, or immutable backups that have been restore-tested.
- Do not average a strong employee control with a failed contractor control and call the result "largely effective." Score the population that the scenario is about.
- Document the judgment in the register's scoring notes.

## Treatment options

- **Mitigate** — Reduce likelihood or impact with additional or improved controls. Requires a plan, owner, and target date.
- **Accept** — Formally take residual risk with compensating controls, CISO and business-owner sign-off, and a review date. Used once in this register (RISK-02).
- **Transfer** — Share residual risk contractually or through insurance. Transfer does not remove regulatory accountability. Not used as the primary treatment in this exercise.
- **Avoid** — Stop the activity or dependency that creates the risk.

## Risk appetite (example, for this fictional company)

Meridian Street, in this exercise, will not carry residual Critical risk as a standing position. Residual High risk must be treated within 90 days or formally accepted. Residual Medium risk needs a named owner and a plan. Residual Low risk is monitored.

Formal acceptance is allowed only when avoiding or immediately mitigating the risk would itself cause material business harm, compensating controls are in place and owned, and a review date is set. Acceptance expires on that date unless re-approved, and it expires sooner if a stated trigger occurs (for RISK-02: a vendor breach, a missed SOC 2 Type II, a material subprocessor change, or an expansion of data elements sent to the vendor).

## Sources of example evidence

Findings in the register are invented illustrations of the *kind* of evidence a GRC Security Analyst would use: CSPM exports, access-review exception lists, backup restore-test dates, penetration-test findings, privacy runbooks, vendor SOC 2 reviews, and logging-coverage gaps. In a real assessment those would be dated artifacts from systems Meridian Street owns. Here they are labeled as example data and must not be read as real tests.

## Limitations

- Qualitative scoring is consistent only if the rubric is applied honestly. Two analysts can still disagree at the boundary between 3 and 4. The notes column is there to make the judgment reviewable.
- Ten scenarios are not a complete threat model. They are a complete *deliverable* for this brief.
- The asset inventory came from the scenario design, not from a CMDB or a live cloud inventory.
- No quantitative loss ranges were calculated.
- No machines were scanned. No live credentials were used. No real personal data was processed.

## Version

Methodology version 1.0, aligned to the workbook dated December 6, 2026.
