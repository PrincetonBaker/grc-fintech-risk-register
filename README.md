# Meridian Street Valuation — Risk Assessment and Risk Register

**EXAMPLE DATA. FICTIONAL COMPANY. PORTFOLIO EXERCISE.**

Nothing in this repository is a real company, a real assessment, or work performed for an employer or client. Every person, finding, date, and metric is invented for Get Hired Month.

## The job this proves

This project was built for the **Clear Capital GRC Security Analyst** posting ([job listing](https://jobs.lever.co/clearcapital/0383fd4f-aedf-4af4-8165-1976d594539e), listed 28 September).

The posting asks the analyst to run risk assessments of diverse scope, evaluate whether existing controls actually work, and apply frameworks and regulations used in financial services and real estate valuation — including **NIST CSF**, **NIST RMF**, **ISO 27001/27002**, **SOC 2**, **ISO 42001**, **GLBA**, **CCPA**, and **GDPR**. It also asks for accurate records, reporting to leadership, third-party review, and advanced use of spreadsheets.

Most applicants can say they have done that. This repository is a finished work sample that shows the method, the register, and one formally accepted residual risk.

It is a GRC Engineering Club **Get Hired Month Project 5** artifact (entry-level brief, spreadsheet-and-docs stack).

## What I built

I invented **Meridian Street Valuation, Inc.**, a fictional U.S. property-valuation fintech with an automated valuation model (StreetView AVM), an appraisal-operations platform (AppraisalOps), a document and photo vault (ParcelVault), and lender APIs (Lender Connect). That shape is close to the job's industry without copying any real firm's environment.

Then I:

1. Inventoried in-scope assets and data types, including GLBA nonpublic personal information, interior property photos, lender credentials, and AVM model artifacts.
2. Wrote **ten threat scenarios** that belong in this kind of business — not generic "phishing and ransomware only" rows. They include cloud-storage exposure, a sole-source data vendor, AVM integrity, insider photo misuse, ransomware, contractor access reviews that exist but do not work, CI/CD secrets, incomplete privacy-request fulfillment, weak object-level logging, and an API IDOR class of issue.
3. Defined a **5×5 qualitative rubric** (likelihood, impact, control effectiveness, residual-scoring rules, and risk appetite). Scores are likelihood × impact (1–25).
4. Evaluated existing controls for design and operating effectiveness, instead of assuming a documented control is an effective one.
5. Recorded each risk in a register with owners, treatment decisions, and target or review dates.
6. **Formally accepted one residual High risk (RISK-02, sole-source vendor assurance)** with compensating controls, an example CISO and business-owner sign-off, and a review date of **June 6, 2027**.
7. Wrote a one-page executive summary and mapped the ten risks to the posting's frameworks and regulations.

The workbook is generated from code so the scores, ratings, and dashboard counts stay consistent. The dashboard uses Excel formulas (`COUNTIF`, `COUNTIFS`, `AVERAGE`, `MAX`) against the register, so a reviewer can change a likelihood or impact and watch the view update.

## Repository layout

```
README.md
requirements.txt
docs/
  company_profile.md          # fictional company, assets, and data types
  methodology.md              # rubric, process, appetite, and limitations
  executive_summary.md        # one-page leadership summary
  risk_acceptance_memo.md     # formal acceptance of RISK-02
  portfolio_blurb.md          # short write-up for a portfolio or profile
src/
  register_data.py            # all example data (clearly fictional)
  build_register.py           # builds the workbook and validates scores
output/
  MSV_Risk_Assessment_and_Register.xlsx
  MSV_Executive_Summary.pdf     # one-page PDF of the executive summary
```

## How to run it

The documents in `docs/` can be read as they are. To rebuild the workbook:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python3 src/build_register.py
```

That writes `output/MSV_Risk_Assessment_and_Register.xlsx`. The build fails if the source data no longer has ten risks, the expected inherent and residual scores, or a single formal acceptance on RISK-02.

Open the workbook in Excel, Google Sheets (File > Import), or LibreOffice. Start with **Cover**, then **Rubric**, **Assets and Data**, **Risk Register**, **Control Evaluation**, **Acceptance Record**, **Dashboard**, and **Framework Map**.

Do not point this project at a live environment. It uses only fictional data and does not scan any machine.

## What a hiring manager should be able to see

- A method I defined, not an unnamed Red/Amber/Green column.
- Ten scored scenarios with inherent and residual ratings, owners, and treatments.
- Evidence that I asked whether controls work (see RISK-06, the contractor access review, and RISK-09, object-level logging).
- One residual risk formally accepted, with compensating controls, a sign-off block, and a review date — in both the workbook and `docs/risk_acceptance_memo.md`.
- Spreadsheet craft: formulas, rating bands, a residual heat map, data validation, and a dashboard.

## What I would do differently in production

- Tie residual scores to current control evidence (CSPM exports, IdP joiner-mover-leaver logs, backup restore-test records, CI authorization tests), not only to a workshop and a narrative.
- Keep the register in a GRC platform or a ticketed workflow with version history, not only in a workbook — and still keep a spreadsheet export for analysis, because this job asks for that skill and reviewers still live in sheets.
- Add a quantitative or semi-quantitative view (for example FAIR-style loss ranges) for the few risks that would actually change budget decisions, and keep the 5×5 for the rest of the register.
- Broaden the assessment: model bias and fair-lending exposure for the AVM, subprocessor mapping, a tabletop of the ransomware scenario with a measured recovery time, and a more complete personal-data inventory than a workshop list.
- Set KRIs on a cadence with automated inputs, and require expired acceptances to reopen automatically.
- Separate design effectiveness from operating effectiveness in the system of record the same way the Control Evaluation sheet does here, so a passed policy review cannot hide a failed sample test.

## What I learned

The brief's most useful constraint was formal acceptance. Writing RISK-02 as "mitigate later" would have been easier and less honest. Acceptance is a control: it needs an owner, compensating measures, an expiry, and a trigger that reopens it. It is not a way to make a High risk disappear.

I also had to be careful not to treat residual scoring as a formula that automatically discounts inherent likelihood. Control effectiveness is a judgment. Encryption and tenant isolation can reduce impact; a policy that fails its test cannot. That is why RISK-06 stays High: the quarterly access review exists, and for contractors it does not work.

Impact often stays high when the asset is loan-linked NPI or interior photos, even after likelihood drops. That is the right outcome for a valuation-fintech register. A "green" residual on a path that still exposes another lender's files would look tidy and be wrong.

The other lesson was scope. Property-valuation data is not just addresses. Interior photos, loan linkage, model features, and a third-party comps feed change the regulatory picture (GLBA, CCPA/CPRA, and a limited GDPR book in this example) and pull ISO 42001 into the same register as classic security risks. A hiring manager in this industry should see that those belong together.

## Disclaimer

Example data only. Not legal advice. Not an audit. Not a real authorization to operate. Not evidence of work at any employer.

Built for Get Hired Month.
