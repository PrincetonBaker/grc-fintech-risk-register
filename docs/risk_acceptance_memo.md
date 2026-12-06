# Residual risk acceptance memo — RISK-02

**EXAMPLE DATA. FICTIONAL COMPANY. FICTIONAL SIGN-OFF. PORTFOLIO EXERCISE.**

This memo shows the shape of a formal acceptance. The names, titles, vendor, and dates are invented. They are not a real approval and must not be presented as one.

---

**To:** Elena Voss, Chief Information Security Officer (example)  
**From:** Jonah Hale, AVM / ML Lead (business owner, example), and Dominic Ruiz, Vendor Risk Manager (example)  
**Date:** December 6, 2026  
**Review date:** June 6, 2027  
**Subject:** Request to accept residual risk RISK-02 (High, score 12) — sole-source property-data aggregator

## Decision requested

Accept residual risk **RISK-02** at **High (12)** until **June 6, 2027**, subject to the compensating controls and conditions below.

## Risk in brief

Meridian Street Valuation (fictional) depends on a single example aggregator, **Keystone Parcel Data, LLC**, for tax-assessor, geospatial, and comparable-sales feeds used by StreetView AVM and AppraisalOps. The vendor provides a SOC 2 Type II report and will not grant contractual audit rights or share penetration-test results.

A breach or an integrity failure at the vendor could contaminate valuation inputs or expose property-level data that, combined with Meridian Street's loan-linked addresses, increases re-identification risk. Inherent likelihood 3 × impact 4 = **12 (High)**. Existing assurance is document-based. Residual likelihood is unchanged, because Meridian Street cannot independently test the vendor. Data minimization limits some impact but does not remove linkage risk. Residual remains **3 × 4 = 12 (High)**.

Under the assessment rubric, residual High risk requires a treatment plan within 90 days unless the CISO and the business owner formally accept it, with a review date.

## Why accept, rather than mitigate, transfer, or avoid

- **Avoid** would mean dropping or delaying the feed. In this scenario that would degrade AVM coverage and appraisal-comparable quality in the near term.
- **Transfer** is only partial. The contract can allocate some commercial liability; it cannot transfer regulatory or customer accountability.
- **Mitigate to a lower rating within 90 days** is not realistic while the company remains sole-sourced and without audit rights. A second vendor is a longer project, not a quarterly control fix.
- **Accept, time-bounded**, tells the truth about the residual, funds an alternative-vendor evaluation in H1 2027, and sets an automatic reopen.

This is not a decision to ignore the risk.

## Compensating controls (example)

1. Annual SOC 2 Type II review with documented exceptions — Vendor Risk.
2. Annual, or event-driven, security questionnaire — Vendor Risk.
3. Data processing agreement and a 72-hour breach-notification clause — Privacy Counsel.
4. Data minimization: only addresses and parcel IDs are sent; no borrower names, loan numbers, or photos — AVM Lead.
5. TLS and IP allowlisting on the integration — Cloud Platform.
6. The vendor has no access to ParcelVault or AppraisalOps — Cloud Platform.
7. Alternative-vendor evaluation starts in H1 2027 — AVM Lead and Vendor Risk, with a progress report at the March 6, 2027 program review.

## Conditions and expiry

This acceptance expires on **June 6, 2027** unless it is re-approved in writing. It expires sooner if any of the following occur:

- The vendor reports a breach, or Meridian Street otherwise learns of one.
- The vendor fails to deliver a SOC 2 Type II covering a current period.
- The vendor makes a material subprocessor change affecting this feed.
- Meridian Street proposes sending any data element beyond addresses and parcel IDs. That proposal requires a new risk decision before any change is made.

No standing waiver is implied past the review date.

## Sign-off block (example only — not a real approval)

| Role (example) | Name (example) | Date | Decision |
| --- | --- | --- | --- |
| Business owner | Jonah Hale, AVM / ML Lead | 2026-12-06 | Requests acceptance; accountable for compensating controls in product scope. |
| Risk owner | Dominic Ruiz, Vendor Risk Manager | 2026-12-06 | Confirms vendor-risk compensating controls and the review cycle. |
| Approver | Elena Voss, CISO | 2026-12-06 | Accepts residual High (12) until 2027-06-06, subject to the conditions above. |

Recorded in the risk register (RISK-02 treatment = Accept) and on the workbook's Acceptance Record sheet.

---

All names, titles, vendor references, findings, and dates in this memo are fictional and are part of a hiring work sample.
