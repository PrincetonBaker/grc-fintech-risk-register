# Meridian Street Valuation — company profile, assets, and data types

**EXAMPLE DATA. FICTIONAL COMPANY. PORTFOLIO EXERCISE.**

Every name, product, headcount, and system below is invented for Get Hired Month Project 5. This is not a real firm and not a description of any employer or client.

## The company

**Meridian Street Valuation, Inc.** ("Meridian Street") is a fictional U.S. property-valuation fintech headquartered in Fairhaven, Virginia. In this scenario it was founded in 2019 and employs about 180 people, with roughly 400 contract appraisers using its platform.

It sells valuation and appraisal-operations technology to mortgage lenders, credit unions, and appraisal management companies. A small, clearly bounded book of EU/UK institutional-investor clients is included so the assessment has to deal with GDPR, not so the company looks global for its own sake.

### Products (example)

| Product | What it does in this scenario |
| --- | --- |
| StreetView AVM | Automated valuation models used by lender clients for residential property. This is an AI system and is in scope for ISO 42001-style governance as well as information security. |
| AppraisalOps | Appraisal ordering, review, and quality-control workflow. Primary interface for employees and contract appraisers. |
| ParcelVault | Object storage for appraisal PDFs, interior and exterior photos, sketches, and workfile artifacts. |
| Lender Connect | APIs and managed SFTP used by lender and AMC integrations, intended to be tenant-isolated. |

### Why this shape

The Clear Capital GRC Security Analyst role sits in mortgage lending, appraisal, and real-estate valuation technology, including AI-driven analytics. A property-valuation fintech is the right scenario for that job: the data is loan-linked, the photos are sensitive, the model can affect lending decisions, and the third parties are data aggregators and lender integrations rather than generic SaaS only.

## Regulatory and framework overlay (example)

Meridian Street is treated as a service provider that handles **nonpublic personal information** in connection with mortgage valuations, so the **GLBA Safeguards Rule (16 CFR 314)** applies in this scenario. California property and borrower records bring **CCPA/CPRA**. The limited EU/UK book brings **GDPR / UK GDPR**.

The security program in this exercise is framed with **NIST CSF 2.0** (primarily Govern and Identify for this assessment, with Protect, Detect, Respond, and Recover showing up in treatments). The process borrows **NIST RMF** ideas: categorize assets, assess risk, select treatments, authorize residual risk, and monitor. Controls are also spoken in **ISO 27001:2022** and **SOC 2** Trust Services language because those are how clients and auditors will ask the questions. **ISO 42001** is in scope for StreetView AVM.

This profile does not claim a certified ISO 27001, a completed SOC 2 Type II, or any authorization. Those would be separate program facts, and inventing them as if they were real would be misleading even in a fictional exercise. The register maps *risks* to those frameworks; it does not invent an attestation.

## In-scope assets

The full inventory lives on the **Assets and Data** sheet of the workbook. In summary:

| ID | Asset | Why it is in scope |
| --- | --- | --- |
| AST-01 | StreetView AVM and model registry | Integrity of valuations; AI-system risk. |
| AST-02 | AppraisalOps platform | Primary workflow and NPI access path. |
| AST-03 | ParcelVault object storage | PDFs and interior photos. |
| AST-04 | Lender Connect APIs and SFTP | Cross-tenant exposure path. |
| AST-05 | Workforce and partner identity provider | Employees, contractors, lender-support users. |
| AST-06 | CI/CD and secrets store | Can mint lender credentials and publish models. |
| AST-07 | AVM feature store and training sets | Features may include loan-context or location data. |
| AST-08 | Immutable backup and WORM archive | Recovery asset, and a deletion-rights tension. |
| AST-09 | Keystone Parcel Data feed (example vendor) | Sole-source tax, geospatial, and comps feed. |
| AST-10 | Corporate endpoint fleet | Reviewers may cache files locally. |
| AST-11 | Central logging and SIEM | Exam and investigation evidence. |
| AST-12 | Customer tenant configuration | Integration scopes and routing. |

**Out of scope for this assessment:** corporate HR and finance systems, physical offices, and products still in private beta. B2B billing is listed as a data type only so the boundary is explicit; stored cardholder data is assumed to sit with an example payment processor and is not in the register.

## Data types

All of the following are example categories. No real personal information is used.

| ID | Data type | Classification in this exercise | Why it matters |
| --- | --- | --- | --- |
| DAT-01 | Borrower and loan-context NPI | Confidential — GLBA NPI | Names, loan-linked addresses, loan numbers, occupancy, and income or employment provided for valuation context. |
| DAT-02 | Appraisal reports and workfiles | Confidential | Often combine property facts with loan identifiers. |
| DAT-03 | Property photographs and sketches | Confidential | Interior photos can depict people or documents in a home. |
| DAT-04 | Appraiser identity and payment data | Confidential — personal information | Large contractor population. |
| DAT-05 | Lender credentials and confidential client data | Confidential — restricted | API keys and tenant configuration; compromise can expose another client's files. |
| DAT-06 | AVM features, comps, and model artifacts | Confidential — integrity-sensitive | A poisoned or untracked model can misvalue property. |
| DAT-07 | California consumer personal information | Confidential — CPRA | Access, deletion, and reasonable-security duties. |
| DAT-08 | EU/UK investor-client personal data | Confidential — GDPR / UK GDPR | Limited fictional book, included on purpose. |
| DAT-09 | Authentication and access logs | Internal / evidence | Determines whether an incident or exam request can be answered. |
| DAT-10 | B2B billing records | Confidential | Out of scope store; listed to close the boundary. |

The important modeling choice is this: an address in a marketing database is not the same as an address tied to a loan file and a set of interior photos. The second case is what this company actually holds, and the risks are written that way.

## Example leadership (fictional)

These names exist so the register can have owners and a sign-off block. They are not real people.

| Name | Example role |
| --- | --- |
| Elena Voss | Chief Information Security Officer |
| Marcus Chen | VP Engineering |
| Priya Shah | Head of Appraisal Operations |
| Jonah Hale | AVM / ML Lead |
| Keisha Brooks | Privacy Counsel |
| Dominic Ruiz | Vendor Risk Manager |
| Taylor Quinn | Head of Cloud Platform |

## Assessment window

- As-of date: December 6, 2026
- Period referenced for example tests and findings: September 1, 2026 to December 6, 2026
- Next program review: March 6, 2027
