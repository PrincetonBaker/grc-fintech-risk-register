"""Example (fictional) data for the Meridian Street Valuation risk assessment.

Every company name, person, date, finding, and metric in this module is
invented for a portfolio exercise. None of it is drawn from a real employer,
client, or production environment.
"""

from __future__ import annotations

ASSESSMENT = {
    "company": "Meridian Street Valuation, Inc.",
    "company_short": "Meridian Street",
    "document_title": "Information Security Risk Assessment and Risk Register",
    "version": "1.0",
    "assessment_date": "2026-12-06",
    "assessment_date_long": "December 6, 2026",
    "period_start": "2026-09-01",
    "period_end": "2026-12-06",
    "next_program_review": "2027-03-06",
    "classification": "EXAMPLE DATA — FICTIONAL COMPANY — PORTFOLIO EXERCISE",
    "author": "Princeton Baker",
    "author_role": "Portfolio author (GRC Security Analyst work sample)",
    "approver_name": "Elena Voss",
    "approver_title": "Chief Information Security Officer (example role)",
    "scope": (
        "In-scope: StreetView AVM, AppraisalOps, ParcelVault, Lender Connect, "
        "the supporting cloud accounts, identity provider, CI/CD, feature store, "
        "and the primary property-data aggregator. Out of scope: corporate HR and "
        "finance systems, physical office facilities, and products still in private beta."
    ),
    "disclaimer": (
        "This workbook and the accompanying documents use a wholly fictional company, "
        "fictional people, and invented findings. They are a hiring and learning artifact "
        "for Get Hired Month. They are not a real risk assessment, not legal advice, and "
        "not evidence of work performed for any employer or client. Do not treat any "
        "number, date, or control test in this file as a real metric."
    ),
}

# Likelihood 1-5 and impact 1-5. Inherent and residual scores are L * I (1-25).
RATING_BANDS = [
    {"min": 17, "max": 25, "rating": "Critical", "action": "Immediate treatment or executive acceptance with Legal. Not eligible for standing acceptance without CEO and Legal."},
    {"min": 10, "max": 16, "rating": "High", "action": "Treatment plan required within 90 days unless formally accepted by the CISO and the business owner, with a review date."},
    {"min": 5, "max": 9, "rating": "Medium", "action": "Named owner and a treatment or time-boxed acceptance plan. Track to the target date."},
    {"min": 1, "max": 4, "rating": "Low", "action": "Within appetite. Monitor and re-score at the next program review or when the threat or control changes."},
]

LIKELIHOOD = [
    {"score": 1, "label": "Rare", "criteria": "Not expected in five years. Would require several independent control failures or a highly specialized adversary."},
    {"score": 2, "label": "Unlikely", "criteria": "Possible in two to five years. Industry precedent exists, but current conditions do not point to a near-term event."},
    {"score": 3, "label": "Possible", "criteria": "Could occur within 12 to 24 months. Known industry precedent and at least one relevant control gap or dependency."},
    {"score": 4, "label": "Likely", "criteria": "Expected within 12 months if the gap is left as-is. Control weaknesses have already been observed in testing or operations."},
    {"score": 5, "label": "Almost certain", "criteria": "Occurring, imminent, or trivially exploitable. Evidence of the condition already exists."},
]

IMPACT = [
    {"score": 1, "label": "Negligible", "criteria": "Isolated operational issue. No NPI or personal information, no exam or contractual issue, negligible cost."},
    {"score": 2, "label": "Limited", "criteria": "Contained incident affecting a small number of records or a single customer integration. Modest cost and no likely regulatory notification."},
    {"score": 3, "label": "Moderate", "criteria": "Department-level disruption, a reportable concern, or limited NPI exposure. Recovery in days. Material but not franchise-threatening cost."},
    {"score": 4, "label": "Major", "criteria": "Material customer or lending-workflow impact, likely regulatory or contractual notification, significant examination attention, or a prolonged service interruption."},
    {"score": 5, "label": "Severe", "criteria": "Large-scale NPI or personal-information exposure, valuation-integrity failure that could affect lending decisions at scale, enforcement risk, or a multi-day platform outage."},
]

CONTROL_EFFECTIVENESS = [
    {"score": 0, "label": "Not implemented", "criteria": "The expected control is absent."},
    {"score": 1, "label": "Ineffective", "criteria": "The control exists on paper or in a tool, but testing or operations show it routinely fails its objective."},
    {"score": 2, "label": "Partially effective", "criteria": "Implemented, but with a significant design or operating gap. It reduces risk in some conditions and fails in others."},
    {"score": 3, "label": "Largely effective", "criteria": "Operates as designed with only minor exceptions. Evidence is available. Residual risk is mostly the remaining threat, not a broken control."},
    {"score": 4, "label": "Fully effective", "criteria": "Designed and operating effectively, tested, and evidenced in the current period. Residual risk is inherent to the threat, not to control failure."},
]

RESIDUAL_RULES = [
    "Inherent score = inherent likelihood × inherent impact (range 1–25).",
    "Residual score = residual likelihood × residual impact (range 1–25).",
    "Residual likelihood is a judgment, not an automatic discount. A largely or fully effective preventive or detective control can lower likelihood. An ineffective control does not.",
    "Residual impact usually stays the same as inherent impact unless a control actually reduces blast radius (for example encryption at rest with managed keys, tokenization, tenant isolation, or immutable, tested backups).",
    "Ratings use the same bands for inherent and residual scores.",
    "Every risk has a named owner and a treatment decision: Mitigate, Accept, Transfer, or Avoid.",
    "One High residual risk in this exercise is formally accepted, with compensating controls, sign-off, and a review date.",
]

ASSETS = [
    {"id": "AST-01", "name": "StreetView AVM production service and model registry", "type": "Application / AI system", "owner": "Jonah Hale, AVM / ML Lead", "env": "AWS (example), us-east-1", "data": "DAT-06, DAT-01 (limited features)", "criticality": "Critical", "notes": "Automated valuation models used by lender clients. In scope for ISO 42001-style AI governance as well as information security."},
    {"id": "AST-02", "name": "AppraisalOps platform", "type": "Application", "owner": "Priya Shah, Head of Appraisal Operations", "env": "AWS (example), us-east-1 / us-west-2", "data": "DAT-01, DAT-02, DAT-03, DAT-04, DAT-05", "criticality": "Critical", "notes": "Appraisal ordering, review, and quality-control workflow. Primary workforce and contractor-appraiser interface."},
    {"id": "AST-03", "name": "ParcelVault object storage", "type": "Data store", "owner": "Taylor Quinn, Head of Cloud Platform", "env": "Cloud object storage, two regions", "data": "DAT-02, DAT-03, DAT-01", "criticality": "Critical", "notes": "Appraisal PDFs, interior and exterior photos, sketches, and workfile artifacts."},
    {"id": "AST-04", "name": "Lender Connect APIs and SFTP", "type": "Integration", "owner": "Marcus Chen, VP Engineering", "env": "Public API + managed SFTP", "data": "DAT-01, DAT-02, DAT-05, DAT-07", "criticality": "Critical", "notes": "Tenant-isolated interfaces used by mortgage lenders and appraisal management companies."},
    {"id": "AST-05", "name": "Workforce and partner identity provider", "type": "Identity", "owner": "Elena Voss, CISO", "env": "Corporate IdP (example)", "data": "DAT-04, DAT-09", "criticality": "Critical", "notes": "Employees, contract appraisers, and lender-support contractors. MFA required for workforce."},
    {"id": "AST-06", "name": "CI/CD pipeline and secrets store", "type": "Build / deploy", "owner": "Marcus Chen, VP Engineering", "env": "Source control + CI + secrets manager", "data": "DAT-05", "criticality": "High", "notes": "Build system that can mint or inject Lender Connect credentials and deploy production services."},
    {"id": "AST-07", "name": "AVM feature store and training sets", "type": "Data store / AI", "owner": "Jonah Hale, AVM / ML Lead", "env": "Cloud data platform (example)", "data": "DAT-06, DAT-01, DAT-07, DAT-08", "criticality": "High", "notes": "Features, comparable sales, and historical model inputs. May include location and property attributes linked to loan-context records."},
    {"id": "AST-08", "name": "Immutable backup and WORM archive", "type": "Backup", "owner": "Taylor Quinn, Head of Cloud Platform", "env": "Separate backup account", "data": "DAT-01, DAT-02, DAT-03, DAT-06", "criticality": "High", "notes": "Immutable backups of AppraisalOps and ParcelVault. Creates tension with deletion requests if the data map is incomplete."},
    {"id": "AST-09", "name": "Keystone Parcel Data feed (example vendor)", "type": "Third-party service", "owner": "Dominic Ruiz, Vendor Risk Manager", "env": "Vendor SaaS + API", "data": "DAT-06 (tax, geospatial, comps); MSV sends addresses and parcel IDs only", "criticality": "High", "notes": "Sole-source fictional aggregator. SOC 2 Type II available. No contractual audit rights in the example contract."},
    {"id": "AST-10", "name": "Corporate endpoint fleet", "type": "Endpoint", "owner": "Elena Voss, CISO", "env": "Managed laptops + EDR", "data": "DAT-02, DAT-03 (possible local cache)", "criticality": "Medium", "notes": "Workforce devices used to review appraisals and photos."},
    {"id": "AST-11", "name": "Central logging and SIEM", "type": "Security operations", "owner": "Elena Voss, CISO", "env": "Security logging account", "data": "DAT-09", "criticality": "High", "notes": "Intended system of record for investigation and exam evidence. Coverage is incomplete for object-level file access."},
    {"id": "AST-12", "name": "Customer tenant configuration", "type": "Configuration data", "owner": "Marcus Chen, VP Engineering", "env": "AppraisalOps / Lender Connect", "data": "DAT-05", "criticality": "High", "notes": "Tenant identifiers, integration scopes, and notification routing for lender clients."},
]

DATA_TYPES = [
    {"id": "DAT-01", "name": "Borrower and loan-context NPI", "classification": "Confidential — GLBA NPI", "regs": "GLBA Safeguards Rule; CCPA/CPRA when the consumer is a California resident", "examples": "Borrower name, property address tied to a loan file, loan number, occupancy, income or employment provided for valuation context.", "stores": "AST-02, AST-03, AST-04, AST-07, AST-08", "notes": "This is nonpublic personal information when Meridian Street handles it in connection with a mortgage valuation. Example data only."},
    {"id": "DAT-02", "name": "Appraisal reports and workfiles", "classification": "Confidential", "regs": "GLBA (when loan-linked); contractual client requirements; SOC 2 confidentiality", "examples": "Completed appraisal PDFs, reviewer notes, exhibits, and comparable-sales discussions.", "stores": "AST-02, AST-03, AST-04, AST-08", "notes": "Often combine property facts with borrower or loan identifiers."},
    {"id": "DAT-03", "name": "Property photographs and sketches", "classification": "Confidential", "regs": "GLBA (when loan-linked); CCPA/CPRA (photos may depict people or documents in a home)", "examples": "Interior and exterior photos, floor-plan sketches, subject-property images.", "stores": "AST-03, AST-08, AST-10 (possible cache)", "notes": "Interior photos can incidentally capture family members, screens, or documents."},
    {"id": "DAT-04", "name": "Appraiser identity and payment data", "classification": "Confidential — personal information", "regs": "CCPA/CPRA; limited GLBA overlap; contractual", "examples": "Name, license number, contact data, and payment instructions for contract appraisers.", "stores": "AST-02, AST-05", "notes": "Workforce-adjacent but includes a large contractor population."},
    {"id": "DAT-05", "name": "Lender credentials and confidential client data", "classification": "Confidential — restricted", "regs": "Contractual security exhibits; SOC 2; GLBA (service-provider duties)", "examples": "API keys, SFTP credentials, tenant configuration, lender contact lists.", "stores": "AST-04, AST-06, AST-12", "notes": "Compromise can expose another client's valuation files."},
    {"id": "DAT-06", "name": "AVM features, comps, and model artifacts", "classification": "Confidential — model / integrity-sensitive", "regs": "ISO 42001 (AI management, example mapping); contractual accuracy duties; SOC 2 processing integrity", "examples": "Feature vectors, comparable-sales inputs, model versions, champion-challenger outputs.", "stores": "AST-01, AST-07, AST-09", "notes": "Integrity matters as much as confidentiality. A poisoned or untracked model can misvalue property."},
    {"id": "DAT-07", "name": "California consumer personal information", "classification": "Confidential — CPRA", "regs": "CCPA/CPRA", "examples": "Personal information of California residents appearing in loan-linked files or photos.", "stores": "AST-02, AST-03, AST-07, AST-08", "notes": "Triggers access, deletion, and reasonable-security duties. Example scope only."},
    {"id": "DAT-08", "name": "EU/UK investor-client personal data (limited book)", "classification": "Confidential — GDPR / UK GDPR", "regs": "GDPR; UK GDPR", "examples": "Contact and contract data for a small example book of EU/UK institutional-investor clients, and any related property records they submit.", "stores": "AST-02, AST-07", "notes": "Fictional, limited cross-border book used to exercise GDPR in the assessment. Not a claim that a real firm has this footprint."},
    {"id": "DAT-09", "name": "Authentication and access logs", "classification": "Internal / evidence", "regs": "GLBA Safeguards (monitor and log); SOC 2 CC7; ISO 27001 logging", "examples": "IdP sign-in events, application audit trails, object-access logs when enabled.", "stores": "AST-05, AST-11", "notes": "Retention and completeness determine whether an incident or exam request can be answered."},
    {"id": "DAT-10", "name": "B2B billing records", "classification": "Confidential", "regs": "Contractual; limited CCPA", "examples": "Lender invoices and billing contacts. Card data, if any, is handled by an example payment processor and is out of scope for stored PAN.", "stores": "Out of scope finance system (noted for completeness)", "notes": "Listed so the scope boundary is explicit."},
]

# Framework codes used in the register and the crosswalk.
FRAMEWORKS = [
    "GLBA Safeguards Rule (16 CFR 314)",
    "CCPA/CPRA",
    "GDPR / UK GDPR",
    "NIST CSF 2.0",
    "NIST RMF (risk framing, assessing, authorizing, monitoring)",
    "ISO/IEC 27001:2022",
    "SOC 2 Trust Services Criteria",
    "ISO/IEC 42001 (AI management, for the AVM)",
]

RISKS = [
    {
        "id": "RISK-01",
        "title": "Over-permissive or legacy cloud storage exposes ParcelVault files",
        "scenario": (
            "A legacy ParcelVault prefix used for failed-upload retries was created before "
            "organization-wide Block Public Access was enforced. An example CSPM check on "
            "2026-11-18 flagged a bucket policy that still allowed a partner cloud principal "
            "from a decommissioned integration. If exploited, appraisal PDFs and interior photos "
            "— GLBA NPI when tied to a loan file, and personal information under CCPA/CPRA — "
            "could be listed or downloaded by an unauthorized party."
        ),
        "threat_source": "External (opportunistic or targeted); residual misconfiguration",
        "vulnerability": "Legacy prefixes and an unused partner principal were not fully retired; object-level access logging is inconsistent.",
        "assets": "AST-03, AST-08",
        "data_types": "DAT-01, DAT-02, DAT-03, DAT-07",
        "existing_controls": "Org-level Block Public Access on new accounts; SSE-KMS; CloudTrail data events on most buckets; weekly CSPM.",
        "inh_l": 4,
        "inh_i": 5,
        "ce": 2,
        "res_l": 2,
        "res_i": 5,
        "treatment": "Mitigate",
        "plan": (
            "Inventory and lock or delete the legacy prefixes within 30 days; remove unused partner principals; "
            "require object-level logging on every ParcelVault bucket; add policy-as-code in CI so public ACLs and "
            "cross-account policies fail the build."
        ),
        "owner": "Taylor Quinn, Head of Cloud Platform",
        "target": "2027-01-09",
        "status": "Open — treatment in progress",
        "frameworks": "GLBA 314.4(c); CCPA/CPRA reasonable security; NIST CSF PR.DS, PR.AA; ISO 27001 A.8; SOC 2 CC6.1, CC6.6",
        "notes": "Impact stays at 5 because a successful exposure is still NPI and photos. Likelihood drops because most of the estate already has Block Public Access.",
    },
    {
        "id": "RISK-02",
        "title": "Sole-source property-data aggregator — limited assurance and concentration",
        "scenario": (
            "Meridian Street depends on a single fictional aggregator, Keystone Parcel Data, LLC "
            "(example vendor), for tax-assessor, geospatial, and comparable-sales feeds used by "
            "StreetView AVM and AppraisalOps. The vendor provides a SOC 2 Type II report but declines "
            "contractual audit rights and will not share penetration-test results. A breach or an "
            "integrity failure at the vendor could contaminate valuation inputs or expose property-level "
            "data that, combined with Meridian Street's loan-linked addresses, increases re-identification risk."
        ),
        "threat_source": "Third party (vendor breach, integrity failure, or concentration outage)",
        "vulnerability": "No contractual audit or pentest-sharing rights; no equivalent alternate feed in production; assurance is document-based only.",
        "assets": "AST-09, AST-01, AST-07",
        "data_types": "DAT-06, DAT-01 (linkage risk), DAT-07",
        "existing_controls": (
            "Annual SOC 2 Type II review; security questionnaire; DPA; 72-hour breach notice; "
            "MSV sends only addresses and parcel IDs (no borrower names, loan numbers, or photos); "
            "TLS; allowlisted IPs; vendor has no access to ParcelVault."
        ),
        "inh_l": 3,
        "inh_i": 4,
        "ce": 2,
        "res_l": 3,
        "res_i": 4,
        "treatment": "Accept",
        "plan": (
            "Formally accepted with compensating controls listed in the acceptance record. Alternative-vendor "
            "evaluation to start in H1 2027. Review date 2027-06-06. This is not a decision to ignore the risk."
        ),
        "owner": "Dominic Ruiz, Vendor Risk Manager",
        "target": "2027-06-06",
        "status": "Formally accepted — review 2027-06-06",
        "frameworks": "GLBA service-provider oversight; CCPA/CPRA; NIST CSF GV.SC, ID.RA; ISO 27001 A.5.19–A.5.21; SOC 2 CC9.2",
        "notes": "Residual likelihood is unchanged because Meridian Street cannot independently test the vendor. Data minimization limits some impact but does not remove loan-linkage risk. See the Risk Acceptance Record and memo.",
    },
    {
        "id": "RISK-03",
        "title": "Unauthorized or untracked change to StreetView AVM (model integrity)",
        "scenario": (
            "An engineer or a compromised pipeline publishes a model or feature transform that was not "
            "reviewed, or an attacker poisons a subset of training comparables. Resulting valuations could "
            "be systematically wrong, creating client contractual exposure and potential fair-lending or "
            "examination questions. This is an AI-system risk as well as a classic change-management risk."
        ),
        "threat_source": "Insider, compromised pipeline, or poisoned upstream data",
        "vulnerability": "Model artifacts are not signed; training-data lineage is incomplete; no automated performance or drift gate on promote; feature-store access reviews are informal.",
        "assets": "AST-01, AST-07, AST-06",
        "data_types": "DAT-06, DAT-01",
        "existing_controls": "Model registry with version IDs; change tickets for production promotes; restricted production role; offline champion-challenger review.",
        "inh_l": 3,
        "inh_i": 5,
        "ce": 2,
        "res_l": 2,
        "res_i": 5,
        "treatment": "Mitigate",
        "plan": (
            "Require signed model artifacts; record lineage for training sets; add promote gates (performance, drift, and approval); "
            "run a formal quarterly access review of the feature store; draft an ISO 42001-aligned statement of applicability for the AVM."
        ),
        "owner": "Jonah Hale, AVM / ML Lead",
        "target": "2027-03-06",
        "status": "Open — treatment in progress",
        "frameworks": "ISO 42001; SOC 2 processing integrity / CC8; NIST CSF ID.RA, PR.PS; ISO 27001 A.8.9, A.8.32; contractual accuracy duties",
        "notes": "Impact stays at 5: a bad model can affect lending decisions at scale. Likelihood is reduced, not eliminated, by the registry and ticket path.",
    },
    {
        "id": "RISK-04",
        "title": "Insider or contract-appraiser misuse of photos and addresses",
        "scenario": (
            "A contract appraiser or internal reviewer exports interior photos and borrower-linked "
            "addresses from AppraisalOps or ParcelVault for personal use or resale. Interior photos can "
            "reveal people, documents left in view, or lifestyle data. When the file is tied to a loan, "
            "this is a GLBA NPI issue as well as a CCPA/CPRA issue."
        ),
        "threat_source": "Insider (employee or contract appraiser)",
        "vulnerability": "A shared reviewer role is broader than least privilege; bulk download remains enabled for QC; endpoint DLP is deployed but not tuned for appraisal PDFs; anomalous export volume is not reviewed on a schedule.",
        "assets": "AST-02, AST-03, AST-10",
        "data_types": "DAT-01, DAT-02, DAT-03, DAT-07",
        "existing_controls": "Acceptable-use and contractor agreements; MFA; role-based access; download logging on the primary user interface.",
        "inh_l": 3,
        "inh_i": 5,
        "ce": 2,
        "res_l": 2,
        "res_i": 4,
        "treatment": "Mitigate",
        "plan": (
            "Split the reviewer role to least privilege; disable bulk download except for a monitored QC group; "
            "tune DLP for appraisal PDFs and photo bundles; produce a monthly export-anomaly report for Appraisal Operations and Security."
        ),
        "owner": "Priya Shah, Head of Appraisal Operations",
        "target": "2027-02-06",
        "status": "Open — treatment in progress",
        "frameworks": "GLBA 314.4; CCPA/CPRA; NIST CSF PR.AA, PR.DS; ISO 27001 A.5.15, A.8.12; SOC 2 CC6.1, CC6.3",
        "notes": "Residual impact is lowered one step because UI logging supports investigation and download is attributable, but bulk export is still possible, so impact is not Low.",
    },
    {
        "id": "RISK-05",
        "title": "Ransomware or destructive attack on AppraisalOps production",
        "scenario": (
            "An adversary obtains a privileged foothold through phishing or a stolen IdP session and "
            "encrypts or wipes AppraisalOps production and attached file stores. Lender appraisal SLAs "
            "would be interrupted, and recovery would depend on whether immutable backups actually restore."
        ),
        "threat_source": "External (ransomware operator); possible stolen credentials",
        "vulnerability": "Last full restore test in this example was 2026-04-12, which is stale against a quarterly standard; some jump-host logs are not in the SIEM; a deployment role still has standing administrative credentials.",
        "assets": "AST-02, AST-03, AST-08, AST-05, AST-11",
        "data_types": "DAT-01, DAT-02, DAT-03, DAT-05",
        "existing_controls": "MFA on the IdP; EDR on corporate endpoints and most servers; immutable backups; incident-response plan; partial network segmentation between corporate and production.",
        "inh_l": 3,
        "inh_i": 5,
        "ce": 3,
        "res_l": 2,
        "res_i": 4,
        "treatment": "Mitigate",
        "plan": (
            "Run a quarterly restore test with retained evidence; replace standing deploy-admin with just-in-time access; "
            "onboard remaining jump-host logs to the SIEM; hold a ransomware tabletop in Q1 2027."
        ),
        "owner": "Taylor Quinn, Head of Cloud Platform (IR sponsor: Elena Voss, CISO)",
        "target": "2027-02-27",
        "status": "Open — treatment in progress",
        "frameworks": "GLBA 314.4(e) and incident response; NIST CSF PR.IR, RC; ISO 27001 A.5.29, A.8.13, A.8.14; SOC 2 CC7, A1",
        "notes": "Immutable backups can reduce impact, but only if restore tests stay current. The stale test is why residual impact is 4, not 3.",
    },
    {
        "id": "RISK-06",
        "title": "Excessive standing privilege and incomplete contractor access reviews",
        "scenario": (
            "Lender-support contractors and former contractors retain AppraisalOps or IdP access past the "
            "offboarding SLA. An example Q3 2026 access review found 11 contractor accounts still active "
            "7 to 22 days after contract end. The quarterly review process exists, but it does not operate "
            "reliably for non-employees. This is a control-effectiveness finding, not a missing-policy finding."
        ),
        "threat_source": "Insider or former contractor; also a failed process",
        "vulnerability": "Contractor joiners, movers, and leavers are not hooked to the IdP lifecycle. Quarterly recertification misses off-cycle departures.",
        "assets": "AST-05, AST-02, AST-04",
        "data_types": "DAT-01, DAT-02, DAT-03, DAT-05",
        "existing_controls": "Quarterly access reviews; MFA; documented offboarding SLA for employees (faster and better evidenced than the contractor path).",
        "inh_l": 4,
        "inh_i": 4,
        "ce": 1,
        "res_l": 3,
        "res_i": 4,
        "treatment": "Mitigate",
        "plan": (
            "Implement a 24-hour contractor offboarding control tied to the contractor system of record; "
            "move contractor recertification to monthly; retain ticket evidence for SOC 2 user-access testing."
        ),
        "owner": "Elena Voss, CISO",
        "target": "2027-01-31",
        "status": "Open — treatment in progress",
        "frameworks": "GLBA access control; NIST CSF PR.AA; ISO 27001 A.5.18; SOC 2 CC6.2, CC6.3",
        "notes": "The key control is rated ineffective for the contractor population. Employee JML in this example is stronger; do not average away the gap.",
    },
    {
        "id": "RISK-07",
        "title": "CI/CD or repository secret exposure for Lender Connect",
        "scenario": (
            "An API key or SFTP credential for Lender Connect is committed to a repository, written to a "
            "build log, or left in a developer workstation history. Depending on key scope, an attacker "
            "could pull another customer's valuation packages or inject files into a tenant integration."
        ),
        "threat_source": "External (repo or CI exposure) or accidental insider",
        "vulnerability": "Historic keys remain in git history and have not all been rotated; two example integration keys still have tenant-wide read; secret scanning is on but not yet blocking on pull requests.",
        "assets": "AST-06, AST-04, AST-12",
        "data_types": "DAT-05, DAT-01, DAT-02",
        "existing_controls": "Secrets manager for current production secrets; secret scanning enabled in October 2026 (example); MFA on source control.",
        "inh_l": 3,
        "inh_i": 5,
        "ce": 2,
        "res_l": 2,
        "res_i": 4,
        "treatment": "Mitigate",
        "plan": (
            "Finish rotation of historic keys; make secret scanning block on pull request; issue only tenant-scoped keys; "
            "prefer short-lived credentials where the API allows."
        ),
        "owner": "Marcus Chen, VP Engineering",
        "target": "2027-01-23",
        "status": "Open — treatment in progress",
        "frameworks": "NIST CSF PR.AA, PR.DS; ISO 27001 A.8.3, A.8.5; SOC 2 CC6.1, CC8.1; contractual client security exhibits",
        "notes": "Residual impact drops one step if remaining keys are scoped to a single tenant after rotation. Until rotation is finished, treat any newly found historic key as High.",
    },
    {
        "id": "RISK-08",
        "title": "Incomplete privacy-request fulfillment across all stores",
        "scenario": (
            "A California consumer, or a data subject in the small example EU/UK investor-client book, "
            "submits a deletion or access request. The privacy runbook covers the production application "
            "database and the primary ParcelVault prefix, but not the AVM feature store, log archives, or "
            "immutable WORM backups. A ticket can be closed while personal information remains in those stores."
        ),
        "threat_source": "Process failure (privacy operations); regulatory enforcement risk",
        "vulnerability": "No automated personal-data discovery; feature-store identifiers are not in the data map; WORM backup deletion is technically constrained and not described in the runbook.",
        "assets": "AST-02, AST-03, AST-07, AST-08, AST-11",
        "data_types": "DAT-01, DAT-07, DAT-08, DAT-03, DAT-06",
        "existing_controls": "Privacy Counsel intake; 45-day request tracker; legal-hold process; production-database deletion SOP.",
        "inh_l": 3,
        "inh_i": 4,
        "ce": 2,
        "res_l": 3,
        "res_i": 3,
        "treatment": "Mitigate",
        "plan": (
            "Extend the data map to the feature store, logs, and backups; update the runbook; for WORM, document an "
            "access-restricted, encrypted, retention-bound exception approved by Privacy Counsel rather than claiming deletion that cannot be performed."
        ),
        "owner": "Keisha Brooks, Privacy Counsel",
        "target": "2027-03-06",
        "status": "Open — treatment in progress",
        "frameworks": "CCPA/CPRA; GDPR / UK GDPR; GLBA (accuracy and safeguard of NPI); NIST CSF GV.PO, ID.AM; ISO 27001 A.5.34",
        "notes": "The WORM tension is real and should be documented, not quietly ignored. This risk is mitigated through a better runbook and a written backup exception, not through the formal acceptance used for RISK-02.",
    },
    {
        "id": "RISK-09",
        "title": "Insufficient object-level audit logging for loan-tied appraisal files",
        "scenario": (
            "After a suspected insider export or a client or examination request, Meridian Street cannot "
            "reliably show who accessed a specific appraisal PDF or photo over the prior 12 months. "
            "Application login logs exist, but ParcelVault object-level access events are incomplete and, "
            "in one example account, retained for only 30 days."
        ),
        "threat_source": "Detective-control failure (amplifies insider, external, and exam risk)",
        "vulnerability": "Object-level data events are not enabled on every ParcelVault bucket; retention is too short; SIEM coverage does not include these events.",
        "assets": "AST-03, AST-11, AST-02",
        "data_types": "DAT-09, DAT-01, DAT-02, DAT-03",
        "existing_controls": "IdP and application login logs; CloudTrail management events; SIEM for a subset of application logs.",
        "inh_l": 4,
        "inh_i": 4,
        "ce": 1,
        "res_l": 3,
        "res_i": 4,
        "treatment": "Mitigate",
        "plan": (
            "Enable and centralize object-level access logs; retain 12 months hot and at least 19 months total for exam and investigation use; "
            "add SIEM detections for anomalous file access; sample evidence quarterly."
        ),
        "owner": "Elena Voss, CISO",
        "target": "2027-02-13",
        "status": "Open — treatment in progress",
        "frameworks": "GLBA Safeguards (monitor and test); NIST CSF DE.CM, DE.AE; ISO 27001 A.8.15, A.5.28; SOC 2 CC7.2, CC7.3",
        "notes": "The detective control is ineffective today. Residual likelihood is only slightly lower because some login logs still exist.",
    },
    {
        "id": "RISK-10",
        "title": "Broken object-level authorization on Lender Connect",
        "scenario": (
            "A lender integration authenticates successfully but, by changing a resource identifier, could "
            "read another lender's valuation file or order metadata. An example April 2026 penetration test "
            "found an IDOR on a reporting endpoint. It was patched, but a regression test was not added to "
            "CI, and authorization tests do not cover all file-download routes."
        ),
        "threat_source": "External (a customer integration, a compromised client credential, or a tester-class attacker)",
        "vulnerability": "Incomplete object-level authorization tests; no CI regression for the previously remediated IDOR; not all download routes were in the last test scope.",
        "assets": "AST-04, AST-12, AST-03",
        "data_types": "DAT-01, DAT-02, DAT-05, DAT-07",
        "existing_controls": "Tenant ID in the access token; manual code review; annual application penetration test; prior IDOR patched (example).",
        "inh_l": 3,
        "inh_i": 5,
        "ce": 2,
        "res_l": 2,
        "res_i": 5,
        "treatment": "Mitigate",
        "plan": (
            "Add authorization tests for every object-access path in CI, including a regression for the 2026 finding; "
            "require a tenant-binding check in the code-review checklist; schedule the next application pentest in Q1 2027 with explicit API object-level authorization coverage."
        ),
        "owner": "Marcus Chen, VP Engineering",
        "target": "2027-02-27",
        "status": "Open — treatment in progress",
        "frameworks": "GLBA; contractual client security exhibits; NIST CSF PR.AA, PR.DS; ISO 27001 A.8.2, A.8.3; SOC 2 CC6.1, CC6.6",
        "notes": "Impact stays at 5: a file-download IDOR would be a cross-tenant NPI exposure. Patching one endpoint does not prove the class of issue is gone.",
    },
]

CONTROLS = [
    # RISK-01
    {"id": "CTL-01-A", "risk_id": "RISK-01", "name": "Organization-level Block Public Access on new cloud accounts", "type": "Preventive", "ce": 3, "design": "Effective for accounts created under the current org policy.", "operating": "Largely effective. Does not retroactively cover two legacy prefixes in this example.", "evidence": "Example CSPM export dated 2026-11-18; org policy screenshot (fictional).", "gap": "Legacy prefixes were created before the org policy and were never re-baselined."},
    {"id": "CTL-01-B", "risk_id": "RISK-01", "name": "SSE-KMS on ParcelVault buckets", "type": "Preventive (impact reduction if keys are controlled)", "ce": 3, "design": "Encryption at rest is standard on ParcelVault.", "operating": "Largely effective on in-scope buckets.", "evidence": "Example bucket encryption inventory, 2026-11-18.", "gap": "Encryption does not stop a principal who is allowed by a bucket policy from reading objects."},
    {"id": "CTL-01-C", "risk_id": "RISK-01", "name": "Weekly CSPM with ticket follow-up", "type": "Detective", "ce": 2, "design": "Weekly scan is designed to flag public or cross-account exposure.", "operating": "Partial. The 2026-11-18 finding was valid, but there is no documented SLA for closing public-access tickets.", "evidence": "Example CSPM finding and an open ticket (fictional).", "gap": "No policy-as-code gate in CI; no closure SLA."},
    # RISK-02
    {"id": "CTL-02-A", "risk_id": "RISK-02", "name": "Annual SOC 2 Type II review and security questionnaire", "type": "Detective / assurance", "ce": 2, "design": "Document-based vendor assurance is defined in the vendor-risk procedure.", "operating": "Partial. The report is reviewed, but MSV has no right to test or audit.", "evidence": "Example SOC 2 review memo and completed questionnaire (fictional).", "gap": "No audit rights, no pentest sharing, sole-source concentration."},
    {"id": "CTL-02-B", "risk_id": "RISK-02", "name": "Data minimization to addresses and parcel IDs", "type": "Preventive (impact reduction)", "ce": 3, "design": "The integration specification forbids sending borrower names, loan numbers, or photos.", "operating": "Largely effective. Example traffic review in October 2026 found no prohibited fields.", "evidence": "Example API contract and a redacted traffic sample (fictional).", "gap": "Property data plus MSV's loan-linked addresses can still support re-identification."},
    {"id": "CTL-02-C", "risk_id": "RISK-02", "name": "DPA, 72-hour breach notice, TLS, IP allowlisting", "type": "Preventive / detective", "ce": 3, "design": "Contractual and network controls are in place.", "operating": "Largely effective as designed.", "evidence": "Example contract clauses and allowlist configuration (fictional).", "gap": "Contractual notice is not the same as independent assurance."},
    # RISK-03
    {"id": "CTL-03-A", "risk_id": "RISK-03", "name": "Model registry and production change tickets", "type": "Preventive", "ce": 2, "design": "Production promotes are supposed to be ticketed and registered.", "operating": "Partial. Registry exists; artifacts are not signed and lineage is incomplete.", "evidence": "Example registry extract and a promote ticket (fictional).", "gap": "No signature, no promote gate, informal feature-store access review."},
    {"id": "CTL-03-B", "risk_id": "RISK-03", "name": "Restricted production role for model publish", "type": "Preventive", "ce": 3, "design": "Only the AVM production role can publish.", "operating": "Largely effective for human users. Pipeline credentials need the same standard.", "evidence": "Example IdP group membership (fictional).", "gap": "Pipeline identity could still publish if compromised."},
    {"id": "CTL-03-C", "risk_id": "RISK-03", "name": "Offline champion-challenger review", "type": "Detective", "ce": 2, "design": "New models are compared offline before promote.", "operating": "Partial. Manual, not enforced as a gate, and not run on every feature-transform change.", "evidence": "Example champion-challenger notebook reference (fictional).", "gap": "Not automated; not a release blocker."},
    # RISK-04
    {"id": "CTL-04-A", "risk_id": "RISK-04", "name": "MFA and role-based access to AppraisalOps", "type": "Preventive", "ce": 2, "design": "Workforce and contractors must use MFA; access is role-based.", "operating": "Partial. The shared reviewer role is broader than least privilege.", "evidence": "Example IdP MFA report and role catalog (fictional).", "gap": "Role design, not MFA, is the weak point."},
    {"id": "CTL-04-B", "risk_id": "RISK-04", "name": "Download logging on the primary UI", "type": "Detective", "ce": 3, "design": "Individual downloads in the main UI are logged.", "operating": "Largely effective for the primary UI path.", "evidence": "Example application log schema (fictional).", "gap": "Bulk QC export and some API paths are weaker; logs are only useful if someone reviews anomalies."},
    {"id": "CTL-04-C", "risk_id": "RISK-04", "name": "Endpoint DLP and contractor agreements", "type": "Preventive / administrative", "ce": 2, "design": "DLP is deployed; contractors sign acceptable-use terms.", "operating": "Partial. DLP is not tuned for appraisal PDF bundles; agreements do not detect misuse.", "evidence": "Example DLP deployment status and contract clause (fictional).", "gap": "Tuning and bulk-download restriction still required."},
    # RISK-05
    {"id": "CTL-05-A", "risk_id": "RISK-05", "name": "MFA and EDR on workforce and most servers", "type": "Preventive / detective", "ce": 3, "design": "MFA is required; EDR is standard on corp endpoints and most production hosts.", "operating": "Largely effective. Coverage gaps are limited in this example.", "evidence": "Example MFA and EDR coverage report (fictional).", "gap": "Stolen session risk remains; standing deploy-admin increases blast radius."},
    {"id": "CTL-05-B", "risk_id": "RISK-05", "name": "Immutable backups", "type": "Corrective / impact reduction", "ce": 3, "design": "Backups are immutable in a separate account.", "operating": "Design is strong; operating effectiveness depends on restore testing.", "evidence": "Example backup policy and vault configuration (fictional).", "gap": "Last full restore test 2026-04-12 (example) is stale."},
    {"id": "CTL-05-C", "risk_id": "RISK-05", "name": "Incident response plan", "type": "Corrective", "ce": 2, "design": "A written IR plan exists, including a ransomware path.", "operating": "Partial. Plan is current, but the last tabletop was not in the current period.", "evidence": "Example IR plan version record (fictional).", "gap": "Tabletop scheduled for Q1 2027; jump-host logs incomplete in SIEM."},
    # RISK-06
    {"id": "CTL-06-A", "risk_id": "RISK-06", "name": "Quarterly user access review", "type": "Detective", "ce": 1, "design": "Quarterly recertification is documented for all accounts.", "operating": "Ineffective for contractors. Example Q3 2026 review found 11 accounts active 7–22 days after contract end.", "evidence": "Example Q3 2026 access-review exception list (fictional).", "gap": "Off-cycle contractor departures are not caught; evidence would not stand up well in a SOC 2 test of CC6.2 for this population."},
    {"id": "CTL-06-B", "risk_id": "RISK-06", "name": "Employee joiner-mover-leaver via the HR system", "type": "Preventive", "ce": 3, "design": "Employee offboarding is hooked to the IdP.", "operating": "Largely effective for W-2 employees in this example.", "evidence": "Example employee offboarding tickets (fictional).", "gap": "Does not cover contractors, who are the population in this risk."},
    {"id": "CTL-06-C", "risk_id": "RISK-06", "name": "MFA on the IdP", "type": "Preventive", "ce": 3, "design": "MFA is required for workforce and contractors.", "operating": "Largely effective, but MFA does not help if the account should not exist.", "evidence": "Example MFA enrollment report (fictional).", "gap": "Does not remediate standing access after contract end."},
    # RISK-07
    {"id": "CTL-07-A", "risk_id": "RISK-07", "name": "Secrets manager for current production secrets", "type": "Preventive", "ce": 3, "design": "Current production Lender Connect secrets are supposed to live only in the secrets manager.", "operating": "Largely effective for secrets created after the manager was adopted.", "evidence": "Example secrets-manager inventory (fictional).", "gap": "Does not retire secrets already in git history."},
    {"id": "CTL-07-B", "risk_id": "RISK-07", "name": "Secret scanning on the default branch", "type": "Detective", "ce": 2, "design": "Scanning was enabled in October 2026 (example).", "operating": "Partial. Informational only; not yet a pull-request blocker.", "evidence": "Example scanner configuration (fictional).", "gap": "Non-blocking; historic keys not fully rotated; two keys still tenant-wide read."},
    {"id": "CTL-07-C", "risk_id": "RISK-07", "name": "MFA on source control", "type": "Preventive", "ce": 3, "design": "MFA is required to push.", "operating": "Largely effective against account takeover of a developer identity.", "evidence": "Example source-control MFA setting (fictional).", "gap": "Does not prevent an already-committed secret from being replayed."},
    # RISK-08
    {"id": "CTL-08-A", "risk_id": "RISK-08", "name": "Privacy request intake and 45-day tracker", "type": "Administrative", "ce": 3, "design": "Requests are logged and tracked to a 45-day clock.", "operating": "Largely effective as a ticketing control.", "evidence": "Example privacy tracker (fictional).", "gap": "A closed ticket can still miss stores that are not in the runbook."},
    {"id": "CTL-08-B", "risk_id": "RISK-08", "name": "Production database and primary ParcelVault deletion SOP", "type": "Corrective", "ce": 2, "design": "SOP covers the app database and the primary prefix.", "operating": "Partial. Those stores can be deleted; the feature store, logs, and WORM are not in the SOP.", "evidence": "Example SOP version (fictional).", "gap": "Incomplete data map."},
    {"id": "CTL-08-C", "risk_id": "RISK-08", "name": "Legal hold process", "type": "Preventive (over-deletion)", "ce": 3, "design": "Holds block deletion where litigation requires it.", "operating": "Largely effective for known holds.", "evidence": "Example hold procedure (fictional).", "gap": "Does not solve discovery of personal data in secondary stores."},
    # RISK-09
    {"id": "CTL-09-A", "risk_id": "RISK-09", "name": "IdP and application login logs", "type": "Detective", "ce": 3, "design": "Successful and failed logins are logged.", "operating": "Largely effective for authentication events.", "evidence": "Example log retention setting (fictional).", "gap": "Login logs do not show which object was read."},
    {"id": "CTL-09-B", "risk_id": "RISK-09", "name": "CloudTrail management events", "type": "Detective", "ce": 3, "design": "Control-plane events are logged.", "operating": "Largely effective for control-plane activity.", "evidence": "Example trail configuration (fictional).", "gap": "Management events are not object-level data events."},
    {"id": "CTL-09-C", "risk_id": "RISK-09", "name": "Object-level access logging and SIEM detections", "type": "Detective", "ce": 1, "design": "Intended to record who read which appraisal object.", "operating": "Ineffective. Incomplete enablement; 30-day retention in one example account; not onboarded to SIEM.", "evidence": "Example gap list from a 2026-11 logging review (fictional).", "gap": "This is the control that actually answers an exam or incident question, and it does not work today."},
    # RISK-10
    {"id": "CTL-10-A", "risk_id": "RISK-10", "name": "Tenant ID bound in the access token", "type": "Preventive", "ce": 2, "design": "Every Lender Connect call should be authorized in the caller's tenant.", "operating": "Partial. The design is right; not every download route is tested.", "evidence": "Example token claim description (fictional).", "gap": "A missing check on any object-access path becomes a cross-tenant exposure."},
    {"id": "CTL-10-B", "risk_id": "RISK-10", "name": "Annual application penetration test", "type": "Detective", "ce": 2, "design": "Annual test includes the API.", "operating": "Partial. The April 2026 example test found an IDOR and it was patched, but the test did not cover all download routes and CI has no regression.", "evidence": "Example pentest finding and remediation ticket (fictional).", "gap": "Point-in-time test without regression coverage."},
    {"id": "CTL-10-C", "risk_id": "RISK-10", "name": "Manual code review", "type": "Preventive", "ce": 2, "design": "Pull requests are reviewed.", "operating": "Partial. No mandatory tenant-binding checklist item.", "evidence": "Example review policy (fictional).", "gap": "Review quality is uneven without an explicit authorization checklist."},
]

ACCEPTANCE = {
    "risk_id": "RISK-02",
    "title": "Sole-source property-data aggregator — limited assurance and concentration",
    "residual_score": 12,
    "residual_rating": "High",
    "requestor": "Jonah Hale, AVM / ML Lead (business owner, example)",
    "risk_owner": "Dominic Ruiz, Vendor Risk Manager (example)",
    "approver": "Elena Voss, CISO (example)",
    "acceptance_date": "2026-12-06",
    "review_date": "2027-06-06",
    "expiry_rule": "Acceptance expires on the review date unless re-approved. It also expires sooner if the vendor has a breach, fails to deliver a SOC 2 Type II, changes subprocessors material to this feed, or if Meridian Street begins sending additional data elements.",
    "rationale": (
        "Keystone Parcel Data is, in this example, the only feed that currently meets the AVM's coverage and "
        "latency needs for tax, geospatial, and comparable-sales data. Avoiding the vendor would degrade the "
        "product. Transfer is not available in a meaningful way (the contract allocates some liability, but "
        "not the regulatory or customer impact). Residual risk remains High because Meridian Street cannot "
        "independently test the vendor. Leadership is accepting a known, time-bounded risk, not closing it as mitigated."
    ),
    "compensating": [
        "Annual SOC 2 Type II review with documented exceptions, owner: Vendor Risk.",
        "Annual (or event-driven) security questionnaire, owner: Vendor Risk.",
        "Data processing agreement and 72-hour breach-notification clause, owner: Privacy Counsel.",
        "Data minimization: only addresses and parcel IDs are sent; no borrower names, loan numbers, or photos, owner: AVM Lead.",
        "TLS and IP allowlisting on the integration, owner: Cloud Platform.",
        "Vendor has no access to ParcelVault or AppraisalOps, owner: Cloud Platform.",
        "Start an alternative-vendor evaluation in H1 2027, owner: AVM Lead and Vendor Risk.",
    ],
    "conditions": [
        "No additional data elements may be sent to the vendor without a new risk decision.",
        "Any vendor breach or missed SOC 2 delivery reopens this acceptance immediately.",
        "Progress on the alternative-vendor evaluation is reported at the March 2027 program review.",
        "This acceptance is recorded in the risk register and will be re-presented on or before 2027-06-06.",
    ],
    "signoff_statement": (
        "By the example sign-off below, the CISO and the business owner accept residual risk RISK-02 at "
        "High (score 12) until 2027-06-06, subject to the compensating controls and conditions in this record. "
        "All names, titles, and dates are fictional and are included to show the control, not a real approval."
    ),
}

# Example program metrics for the fictional entity (not metrics about Princeton's work).
PROGRAM_METRICS = [
    {"id": "KRI-01", "name": "Open residual Critical risks", "method": "Count of risks with residual rating Critical and status not closed.", "appetite": "0", "example_value": "0", "owner": "CISO (example)"},
    {"id": "KRI-02", "name": "Open residual High risks not accepted", "method": "Count of residual High risks with treatment Mitigate, Transfer, or Avoid, still open.", "appetite": "Treat or formally accept within 90 days.", "example_value": "5", "owner": "CISO (example)"},
    {"id": "KRI-03", "name": "Risks with a named owner", "method": "Percent of register rows with a non-blank owner.", "appetite": "100%", "example_value": "100%", "owner": "CISO (example)"},
    {"id": "KRI-04", "name": "Mitigate items past target date", "method": "Count of Mitigate rows where status is open and target date is before the as-of date.", "appetite": "0", "example_value": "0 (as of 2026-12-06)", "owner": "CISO (example)"},
    {"id": "KRI-05", "name": "Formal acceptances nearing review", "method": "Count of accepted risks with review date within 45 days.", "appetite": "Re-present before expiry.", "example_value": "0 (next review 2027-06-06)", "owner": "CISO (example)"},
    {"id": "KRI-06", "name": "Key controls rated ineffective or not implemented", "method": "Count of control-evaluation rows with CE score 0 or 1.", "appetite": "No ineffective key control without a treatment plan.", "example_value": "2 (contractor access review; object-level logging)", "owner": "CISO (example)"},
]

FRAMEWORK_MAP = [
    # risk_id, then mappings
    {"risk_id": "RISK-01", "glba": "314.4(c) encrypt and protect NPI; risk assessment of storage", "ccpa": "Reasonable security; breach-notification exposure for personal information and photos", "gdpr": "Security of processing (Art. 32) if EU/UK personal data is in ParcelVault", "nist_csf": "PR.DS, PR.AA, ID.RA, DE.CM", "nist_rmf": "Assess and monitor (storage control baseline)", "iso27001": "A.8.11, A.8.12, A.8.24, A.8.10", "soc2": "CC6.1, CC6.6, CC7.2", "iso42001": "Not primary (data store, not the model)"},
    {"risk_id": "RISK-02", "glba": "Service-provider oversight, 314.4(f)", "ccpa": "Service-provider / contractor terms; reasonable security of shared data", "gdpr": "Processor due diligence (Art. 28) if personal data is in scope", "nist_csf": "GV.SC, ID.RA, PR.IR", "nist_rmf": "Assess third-party inheritance; authorize residual risk", "iso27001": "A.5.19, A.5.20, A.5.21, A.5.22", "soc2": "CC9.2, CC3.2", "iso42001": "Supplier and data-source integrity for the AVM"},
    {"risk_id": "RISK-03", "glba": "Integrity of systems that handle NPI and support financial-related decisions", "ccpa": "Limited direct privacy impact unless features embed personal information", "gdpr": "Integrity and confidentiality of processing if personal data is in features", "nist_csf": "ID.RA, PR.PS, PR.DS, GV.RM", "nist_rmf": "Select and assess change-control and integrity controls", "iso27001": "A.8.9, A.8.32, A.8.25", "soc2": "CC8.1, processing integrity", "iso42001": "Primary — AI system change, data quality, and impact"},
    {"risk_id": "RISK-04", "glba": "Access control and customer-information safeguards, 314.4(c)", "ccpa": "Unauthorized use or disclosure of personal information and photos", "gdpr": "Confidentiality of processing; Art. 32", "nist_csf": "PR.AA, PR.DS, DE.CM", "nist_rmf": "Assess authorization and DLP-like controls", "iso27001": "A.5.15, A.5.18, A.8.12", "soc2": "CC6.1, CC6.3, CC7.2", "iso42001": "Not primary"},
    {"risk_id": "RISK-05", "glba": "Incident response and business continuity, 314.4(e)", "ccpa": "Availability and security of personal information; possible delay of privacy rights during an outage", "gdpr": "Availability and resilience (Art. 32)", "nist_csf": "PR.IR, RC.RP, DE.CM, RS", "nist_rmf": "Assess contingency; monitor restore tests", "iso27001": "A.5.29, A.5.30, A.8.13, A.8.14", "soc2": "CC7.3, CC7.5, A1.2, A1.3", "iso42001": "Availability of the AI system if AVM is also down"},
    {"risk_id": "RISK-06", "glba": "Access control; timely termination of access", "ccpa": "Need-to-know access to personal information", "gdpr": "Access on a need-to-know basis", "nist_csf": "PR.AA, GV.OC", "nist_rmf": "Assess identity and access authorization", "iso27001": "A.5.16, A.5.18, A.5.15", "soc2": "CC6.2, CC6.3", "iso42001": "Not primary"},
    {"risk_id": "RISK-07", "glba": "Protection of customer information and service-provider interfaces", "ccpa": "Unauthorized access to personal information via integration keys", "gdpr": "Security of processing; confidentiality of credentials", "nist_csf": "PR.AA, PR.DS, PR.PS", "nist_rmf": "Assess secrets and pipeline controls", "iso27001": "A.8.3, A.8.5, A.8.25", "soc2": "CC6.1, CC8.1", "iso42001": "Pipeline used to publish models is adjacent (see RISK-03)"},
    {"risk_id": "RISK-08", "glba": "Accurate handling and permitted use of NPI; service-provider coordination", "ccpa": "Primary — access and deletion across all stores, CPRA reasonable security", "gdpr": "Primary for the example EU/UK book — Arts. 15, 17, 30, 32", "nist_csf": "GV.PO, ID.AM, PR.DS", "nist_rmf": "Categorize personal-data stores; monitor the rights process", "iso27001": "A.5.34, A.5.33, A.8.10", "soc2": "CC3.2, P-criteria if privacy is in the report scope", "iso42001": "Training-data and feature-store subject rights"},
    {"risk_id": "RISK-09", "glba": "Regular testing and monitoring, 314.4(d); examination evidence", "ccpa": "Ability to investigate unauthorized access", "gdpr": "Ability to demonstrate security and investigate incidents", "nist_csf": "DE.CM, DE.AE, ID.RA", "nist_rmf": "Monitor; produce assessment evidence", "iso27001": "A.8.15, A.5.28, A.8.16", "soc2": "CC7.2, CC7.3, CC4.1", "iso42001": "Logging of access to model and feature stores is adjacent"},
    {"risk_id": "RISK-10", "glba": "Safeguarding NPI against unauthorized access, including via APIs", "ccpa": "Unauthorized disclosure of personal information to the wrong customer", "gdpr": "Confidentiality and purpose limitation; Art. 32", "nist_csf": "PR.AA, PR.DS, DE.CM", "nist_rmf": "Assess application authorization controls", "iso27001": "A.8.2, A.8.3, A.8.5", "soc2": "CC6.1, CC6.6, CC7.1", "iso42001": "Not primary (API authorization), unless AVM outputs are the object"},
]


def inherent_score(risk):
    return risk["inh_l"] * risk["inh_i"]


def residual_score(risk):
    return risk["res_l"] * risk["res_i"]


def rating(score):
    for band in RATING_BANDS:
        if band["min"] <= score <= band["max"]:
            return band["rating"]
    return ""


def ce_label(score):
    for row in CONTROL_EFFECTIVENESS:
        if row["score"] == score:
            return f"{score} — {row['label']}"
    return str(score)
