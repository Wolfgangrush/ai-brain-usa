# KNOWLEDGE_PROVENANCE.md — USA v0.1

Every domain claim in AI Brain USA carries a CITED tag back to its research source.
All research files at `_research/` — 35 markdown digests dated 2026-05-18.

## Federal Courts — CITED:01-court-hierarchy.md

- **SCOTUS:** Supreme Court of the United States, Washington DC. Apex court. Discretionary appellate jurisdiction via writ of certiorari.
- **13 Circuit Courts:** U.S. Courts of Appeals. Mandatory appellate jurisdiction over district courts. 12 regional + Federal Circuit.
- **94 District Courts:** U.S. District Courts. Original jurisdiction over federal questions and diversity of citizenship (>$75,000).
- **Specialized:** Bankruptcy Courts (11 U.S.C.), Tax Court, Court of Federal Claims, Court of International Trade.
- **Dual Court System:** Federal + 50 independent state court systems. Concurrent jurisdiction in some matters. Removal from state to federal possible.

## Federal Procedural Rules — CITED:02,03-court-rules-*.md

- **FRCP:** Federal Rules of Civil Procedure. Governs civil actions in US District Courts.
- **FRCrP:** Federal Rules of Criminal Procedure. Governs criminal proceedings.
- **FRE:** Federal Rules of Evidence. Governs admissibility.
- **FRAP:** Federal Rules of Appellate Procedure. Governs appeals to circuit courts.

## Federal Statutes — CITED:04-08 statute files

- **US Constitution:** Article III establishes judicial branch. Article I § 8 enumerates federal powers.
- **Bankruptcy Code (11 U.S.C.):** Chapters 7 (liquidation), 11 (reorganization), 13 (individual adjustment).
- **Patent Act (35 U.S.C.):** Federal patent protection. Federal Circuit exclusive appellate jurisdiction.
- **Copyright Act (17 U.S.C.):** Copyright protection. Includes DMCA.
- **Sherman Act (15 U.S.C. §§ 1-7) + Clayton Act:** Federal antitrust.
- **Securities Act 1933 + Securities Exchange Act 1934:** SEC enforcement. Federal court jurisdiction.
- **IRC (26 U.S.C.):** Internal Revenue Code. Tax Court jurisdiction.
- **ECPA + CFAA (18 U.S.C.):** Electronic communications privacy + computer fraud.
- **BSA + CTA:** Bank Secrecy Act + Corporate Transparency Act (FinCEN). BOI reporting. CURRENCY: CTA enforcement rolling out.
- **FAA (9 U.S.C.):** Federal Arbitration Act. Preempts state arbitration law.

## State Statutes (Sample) — CITED:04-statute-data-protection.md

- **CCPA 2018 + CPRA 2020 (California):** Strongest US data privacy law. Applies to CA residents.
- **NY SHIELD Act:** New York data breach notification.
- **DGCL:** Delaware General Corporation Law. Dominant for US incorporation.

## Bar Rules — CITED:10,11,12 bar-rule files

- **ABA Model Rule 7 (formerly 7.1-7.5):** Streamlined 2018. Governs lawyer advertising, solicitation, specialization claims, firm names. No false/misleading communications.
- **ABA Model Rule 5.5:** Unauthorized practice of law. Multijurisdictional practice restrictions. Pro hac vice admission.
- **ABA Model Rule 1.6:** Confidentiality of information. Attorney-client privilege.
- **ABA Formal Opinion 512:** AI ethics floor. CURRENCY: state-specific AI opinions emerging monthly.
- **ABA Formal Opinion 483:** Lawyers' obligations after data breach.
- **ABA Formal Opinion 477R:** Securing communication of protected client information.

## Citation Format — CITED:13,14-citation-format-*.md

- **Bluebook 21st Edition (2020):** Dominant US legal citation system.
- **SCOTUS case:** `Brown v. Board of Education, 347 U.S. 483 (1954)`
- **Circuit case:** `United States v. Caseres, 122 F.3d 1274 (9th Cir. 1997)`
- **District case:** `Abbott v. United States, 111 F. Supp. 2d 111 (D. Mass. 2000)`
- **US Code statute:** `42 U.S.C. § 1983 (2018)`
- **CFR regulation:** `29 C.F.R. § 825.100 (2024)`
- **Constitution:** `U.S. Const. art. III, § 1`
- **Short form:** `Brown, 347 U.S. at 485`; `Id. at 486`
- **State variants exist:** California Style Manual, NY Law Reports Style Guide (not supported in v0.1)

## Currency Warnings

| Warning | Detail |
|---|---|
| ABA Opinion 512 | AI ethics floor — state opinions emerging monthly. Monitor your state bar. |
| TCJA Sunset 2025 | Estate tax exemption reverts Jan 1 2026. 2026 = transition year. |
| NextGen Bar 2026 | New bar exam format. Impacts entry-level associate hiring. |
| UCC Article 12 | 2022 Amendments on Digital Assets. State-by-state adoption ongoing. |
| CTA Enforcement | Corporate Transparency Act BOI reporting deadlines in flux. FinCEN updates expected. |

## AI Regulatory Stance — CITED:23-ai-law-firm-regulatory-stance.md

ABA Formal Opinion 512 is the current floor for AI use in legal practice. Key principles:
- Competence (MR 1.1): Lawyers must understand AI tool capabilities and limitations.
- Confidentiality (MR 1.6): AI tools must not expose client confidences.
- Supervision (MR 5.1/5.3): Lawyers must supervise AI outputs; cannot delegate legal judgment.
- Communication (MR 1.4): Clients must be informed about AI use in their matters.

## Research Methodology

- **35 files** produced by external research workflow on 2026-05-18
- **Tier 1:** 10/10 (Full coverage — courts, procedure, key statutes, bar rules, citation)
- **Tier 2:** 15/15 (Full coverage — firm structure, IP, employment, family, estate, real estate)
- **Tier 3:** 10/10 (Selected high-impact — AI stance, data localization, cross-border, AML, CPE)
- **Primary sources:** uscourts.gov, uscode.house.gov, govinfo.gov, americanbar.org, legeinfo.legislature.ca.gov, delcode.delaware.gov, fincen.gov, ncbex.org

## Tier-2 Full-Text Statutory Layer — CITED:vaquill/open-us-law

- **Source dataset:** [Open US Law](https://huggingface.co/datasets/vaquill/open-us-law) by **Vaquill AI** — 2.04M statute sections + 7.7k constitution sections across 50 states + DC + Puerto Rico + the US Code, scraped from official government sites; scrapers open-source (Apache-2.0) at github.com/Vaquill-AI.
- **License:** Dataset **CC BY-NC 4.0** (non-commercial, per the dataset's Hugging Face page, read 22 December 2026; attribution: Vaquill AI); not covered by this repository's code licence; downloaded by the user, not distributed here. Underlying US primary law is public domain (government-edicts doctrine, *Georgia v. Public.Resource.Org*, 590 U.S. 255 (2020)).
- **Local build:** `scripts/fetch_open_us_law.py` converts the parquet shards into `_statute_corpus/_tier2_open_us_law/open_us_law.sqlite3` (SQLite FTS5). The database is fetched at install time, gitignored, and never redistributed with this repo.
- **Runtime:** `aibrain_usa/tier2_statutes.py` — stdlib-only lookup (exact citation + full-text search). Every result carries the row's recorded `source_url` (dataset provenance — may be absent or a non-government mirror; always verify at the official state/federal code site) and a per-row `currency_note`.
- **Currency caveat (load-bearing):** dataset currency is NOT uniform — rows with `act_status="snapshot"` are unrefreshed captures whose good-law status is unknown. Tier-2 text must ALWAYS be re-verified against the official source before filing. The Tier-1 digests' STATUS: VERIFIED discipline does NOT transfer to Tier-2.
