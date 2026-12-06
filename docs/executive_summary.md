# Executive summary — Meridian Street Valuation risk assessment

**EXAMPLE DATA. FICTIONAL COMPANY. PORTFOLIO EXERCISE.**  
v1.0 · As-of date: December 6, 2026 · Next program review: March 6, 2027  
Audience: CISO and executive leadership (example) · Author: Princeton Baker (portfolio work sample)

Meridian Street Valuation is a fictional property-valuation fintech. This assessment covers StreetView AVM, AppraisalOps, ParcelVault, Lender Connect, and their identity, pipeline, backup, logging, and primary data-aggregator dependencies. Scoring uses a defined 5×5 qualitative rubric (score = likelihood × impact, range 1–25) with inherent and residual scores, a control-effectiveness judgment, and a documented risk appetite. The method is in `docs/methodology.md` and in the workbook.

## Findings

Ten threat scenarios were scored. **No residual risk is Critical.** Six are residual **High** and four are residual **Medium**. Nine will be mitigated. **One residual High risk is formally accepted.**

The highest inherent risk is **RISK-01** (legacy ParcelVault storage, inherent 20 — Critical). Residual likelihood drops because most of the estate already has Block Public Access, but impact stays Severe: a successful exposure is still loan-linked NPI and interior photos. Residual score is 10 (High). Lock the legacy prefixes by January 9, 2027.

Two High residuals are control-effectiveness findings, not missing-policy findings. **RISK-06**: the quarterly access review exists, but an example Q3 2026 test found 11 contractor accounts still active after contract end. Residual 12 (High); fix contractor offboarding by January 31, 2027. **RISK-09**: login logs exist, but object-level access logs for appraisal files are too incomplete to answer an incident or an examination request. Residual 12 (High); complete logging and retention by February 13, 2027.

Other High residuals to treat: **RISK-03**, untracked or poisoned AVM changes (valuation integrity and ISO 42001; residual 10); and **RISK-10**, broken object-level authorization on Lender Connect, where a prior example IDOR was patched without a CI regression (residual 10). Medium residuals — insider photo export, ransomware restore-test freshness, historic CI/CD secrets, and incomplete privacy-request coverage — have owners and target dates in the first quarter of 2027.

## Formal acceptance

**RISK-02** (sole-source property-data aggregator, residual 12 — High) is accepted until **June 6, 2027**. In this scenario the vendor is the only feed that currently meets coverage and latency needs, and Meridian Street cannot independently test it. Compensating controls include a SOC 2 Type II review, a DPA with 72-hour notice, and data minimization (addresses and parcel IDs only). The acceptance expires earlier if the vendor has a breach, misses a SOC 2, or if additional data elements are sent. The example CISO and business-owner sign-off is in the Acceptance Record and in `docs/risk_acceptance_memo.md`. This is not a claim that the risk has been mitigated.

## Ask of leadership (example)

1. Endorse the rubric, the appetite, and the RISK-02 acceptance through June 6, 2027.
2. Hold owners to the High-risk target dates (January 9 through March 6, 2027).
3. Review open residual High risks that are not accepted, and key controls rated ineffective, at the March 6, 2027 program review.

All findings, people, and counts in this summary are invented for a hiring work sample. They are not real program metrics. The register, control evaluation, framework map, and dashboard are in `output/MSV_Risk_Assessment_and_Register.xlsx`.
