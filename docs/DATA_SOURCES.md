# Data sources (career map)

Update this file whenever a figure in `js/data.js` or `js/app.js` changes. The page footer lists the
same sources with links.

| What | Source | Where in code |
|---|---|---|
| Pay (annual state medians, 13 western states + US) | BLS Occupational Employment and Wage Statistics (OEWS) 2025, read through AmericaByNumbers pages for each occupation | `PAY` in data.js |
| Pay gaps | BLS publishes no figure for Colorado, Hawaii or Nevada for some occupations; Colorado uses a labeled third-party estimate. New Mexico and Utah figures that looked anomalous are left out (noted in `PAY.gap`). | `PAY` |
| Specialties without their own BLS figure | Shown with the RN figure and grouped as "paid like RNs" | `P`, `RNnote` |
| Federal income tax | IRS 2026 brackets and standard deduction | `FED`, `fedTax` |
| FICA | 2026 Social Security wage base and Medicare rates | `fica` |
| State income tax | Tax Foundation, 2026 state individual income tax rates and deductions | `STAX` |
| Cost of living | BEA Regional Price Parities 2024 (released Feb 2026), all items | `RPP` |
| Loan interest | Federal Direct loan rates for 2026–27 (undergraduate 6.52%, graduate 8.07%), 10-year standard repayment | `RATE`, `pmt` |
| School costs | Ranges built from published tuition (CU Anschutz, Pikes Peak State College ADN estimate, CCD nurse aide, NAU, Fresno State, UCCS WUE) and labeled "Estimate" where they are ranges rather than one school's price | `COST`, `STEP`, `NPCOST` |
| Job growth | BLS Employment Projections 2025–35 | `GROWTH` |
| Practice rules (NP full practice, CRNA opt-out, Nurse Licensure Compact) | State boards / AANP / NCSBN, as of late 2026 | `NPFPA`, `CRNAOPT` in app.js; `NLC` in data.js (shared with the schools page) |
| Aid programs (NURSE Corps, PSLF, state repayment, military, VA) | HRSA, Federal Student Aid, state programs | `AID` in app.js |

Fact-check history: four independent review passes corrected national medians, 2024 RPP values, several
state tax rules (Hawaii, Arizona, Utah, Oregon), CRNA program availability in Colorado, credential names,
NURSE Corps eligibility, PSLF wording and California NP rules. Re-check anything time-sensitive once a year.

# Data sources (schools page — Colorado)

Colorado is **complete**: 28 schools / 53 programs (verified 2026-11-05). Each record in
`data/schools/co.js` carries its own `source_url` and `last_verified` — that file is the authoritative
per-fact log; the tables below are an early school-level summary (not every school is tabulated). All
facts come from each institution's own website (ranking/aggregator sites were not used).

**The master roster** is the Colorado Board of Nursing's approved-program lists at
`dpo.colorado.gov/Nursing/Education` (RN Approved Programs — Associate; — Baccalaureate; Direct-Entry MSN).
Those lists define the complete universe of board-approved RN programs and also provide the **board-verified
first-time NCLEX-RN pass rates** stored on most program records (source_url = the DPO page). We included
every board-approved, accredited (or interim-approved public) pre-licensure program and all RN-to-BSN,
graduate/APRN and CRNA programs found. "**" on the board lists = interim approval (a new program); those
(Red Rocks, Community College of Aurora) are included and labeled as such.

**Starting schools (ADN → RN):**
| School | Key facts | Primary source |
|---|---|---|
| Trinidad State College | ADN 4 sem; prereqs ENG 1021/PSY 2440/BIO 2101; HESI; points; 3.0/2.5 GPA; ACEN + CO Board; NCLEX by campus 2022–25 (CO DORA) | trinidadstate.edu/nursing (+ /nursing/nursing-admission-information.html) |
| Pikes Peak State College | AAS 56.5 cr; TEAS; points (max 73); 2.5 GPA; tuition ~$19,733 (2025-26); NCLEX by term; ACEN | pikespeak.edu/programs/nursing/adn/* (cost & pass-rate PDFs) |
| Pueblo Community College | AAS 70 cr; TEAS v7; 100-pt scoring; 2.80 GPA; tuition w/COF ~$17,263 (2026-27); 2024 NCLEX 92.63% (all campuses); ACEN + HLC + Board | pueblocc.edu/programs/nur (+ /document/adn-application-process, cost sheet) |
| Front Range Community College | AAS 71.5 cr; HESI A-2 (80%); top-40 ranked; 3.0 GPA; 2024 NCLEX 99% (CO Board); ACEN; ADN cost not published | frontrange.edu/.../nursing-program/* |
| Arapahoe Community College | Nursing AAS; HESI A2 (70%); points (max 80); 3.0 GPA; per-credit $392–504 (2026-27); NCLEX 2023–25; ACEN + CO Board | arapahoe.edu/nursing/nursing-aas-rn |

**Entry-level (pre-licensure) BSN — the "direct BSN" way in (no prior RN needed):**
| School | Key facts | Primary source |
|---|---|---|
| MSU Denver (Traditional) | 4-term pre-licensure BSN; Casper exam; 2.75 prereq GPA; ~$42,206 est; NCLEX 97% (2025); CCNE + CO Board | msudenver.edu/nursing/traditional-and-accelerated-nursing-options/ |
| MSU Denver (Accelerated) | 2nd-degree BSN, 4 terms w/ summer; Casper; 2.75 GPA; NCLEX 90% (2025); CCNE + CO Board | (same) |
| Colorado Mesa University | Traditional BSN, Grand Junction; no TEAS/HESI; points + interview; 3.0 GPA; CCNE; NCLEX "~90%" undated | catalog.coloradomesa.edu/areas-study/nursing/nursing-bsn/ |
| Regis University (Traditional) | 4-yr BSN, Denver (private); $48,490/yr 2026-27; CCNE | regis.edu/.../nursing-bsn |
| Regis University (Accelerated) | 12-mo 2nd-degree BSN; 2.75 GPA; no std exam; $599/cr (2026); CCNE | regis.edu/.../nursing-bsn-accelerated (re-verified live) |

**RN-to-BSN completions (open to any accredited ADN + RN):** Trinidad (CCNE), Pikes Peak (CCNE), Pueblo CC
(CCNE, w/COF ~$16,102), Front Range (accreditation conflict — CCNE vs ACEN across its own pages, flagged on
the card), Arapahoe (ACEN, $535/cr, decision wording inconsistent on ACC pages), CSU Pueblo (ACEN, $440/cr
2026-27), UCCS (CCNE, $367/cr, 126 cr), MSU Denver (CCNE, ~$326/cr res 2026-27). Sources: each school's
RN-BSN page (see the records).

**Deliberately excluded (per SCHOOLS_SPEC scope — private for-profit / unaccredited chains):** Arizona
College of Nursing (Aurora), Grand Canyon University (Englewood ABSN), Galen College, Concorde Career
College, and Casa Loma College. These appear on the Board list but are private for-profit and/or only on
interim/candidate status without accreditation; left out pending a decision to include for-profit schools.
**Community College of Denver** is also excluded — it has no standalone ADN or RN-to-BSN (only LPN, an
LPN-to-BSN bridge, and a transfer pathway to CU), so listing an ADN would invent a program.

**Not yet added (a separate layer):** the LPN/CNA entry tier and LPN-to-ADN / Paramedic-to-ADN bridges
(several schools offer these). The current dataset covers the ADN / BSN / Accelerated BSN / Direct-Entry MSN
routes to RN, the RN-to-BSN completions, and the graduate/APRN + CRNA programs.

**Source conflicts surfaced, not resolved by guessing:** Front Range RN-BSN accreditor (CCNE vs ACEN across
its own pages); Lamar ADN minimum GPA (2.75 vs 2.5); several schools' internally inconsistent credit totals,
cohort sizes or application dates; AG-CNS possible pause; UNC second-degree delivery format. Each is shown on
the page as a conflict or "check with the school." Board-listed dead link (denverschoolofnursing.edu)
corrected to the live site (denvercollegeofnursing.edu). Re-verify school facts before each academic year.

**Graduate / advanced practice:** CU Anschutz BS-to-DNP specialties — FNP, Adult-Gero Acute & Primary Care,
PMHNP, Women's Health, Peds, AG-CNS, Nurse-Midwifery — all CCNE; shared admission BSN + unrestricted RN
license + 3.0 GPA; per-credit $820 res / $1,330 non-res (2026-27); credit counts confirmed for FNP(56)/
AG-ACNP(47)/PMHNP(52)/Midwifery(59), others not. CU does **not** offer Neonatal NP or CRNA. UNC DNP FNP
($802/cr). CRNA: Rocky Vista University DNAP (COA-accredited, Colorado campus) — the one verified CO
nurse-anesthesia program; most fields still need confirmation. Sources: nursing.cuanschutz.edu program/
admission/tuition pages + student handbook (CCNE); extended.unco.edu; rvu.edu.

Shown on the page as "Not published / Check with the school" where a primary source didn't confirm it:
Trinidad/Pikes Peak/FRCC single ADN tuition figures; Pikes Peak RN-BSN admission/cost/credits; UNC
accreditation/GPA/credits; several CU specialty credit counts; AG-CNS current availability; Rocky Vista
admission/cost/length. Source conflicts are shown as conflicts (FRCC accreditation), never resolved by
guessing. The statewide Colorado Nursing Articulation Model is referenced by AACN but its primary text
wasn't retrieved, so it isn't relied on. Re-verify school facts before each academic year.

# Data sources (schools page — Arizona)

Arizona is built in `data/schools/az.js`: 15 schools / 42 programs, verified 2026-11-05 from each
institution's own website. Unlike Colorado, the Arizona State Board of Nursing's approved-programs list and
NCLEX table sit behind a **Cloudflare challenge** that blocks automated access, so there is no central
board source — each program's facts, **including its own published NCLEX pass rate** where the school posts
one, and its board-approval statement, come from that school's site.

**Universities (pre-licensure BSN, Accelerated BSN, Direct-Entry MSN, APRN specialties — all CCNE):**
- **ASU (Edson):** Traditional + Accelerated BSN; MEPN direct-entry MSN; DNP FNP, Adult-Gero Acute Care,
  Adult-Gero (primary), Peds, PMHNP, Women's Health, **Nurse Anesthesia (CRNA)**. nursingandhealth.asu.edu
- **University of Arizona:** BSN (Conventional Tucson + Integrative-Health Accelerated Gilbert); MEPN
  direct-entry MSN; DNP FNP, Adult-Gero Acute Care, Peds, PMHNP, **Nurse-Midwifery (CNM)**, **Nurse
  Anesthesiology (CRNA, COA-accredited)**. nursing.arizona.edu (no RN-to-BSN — confirmed)
- **NAU (Sanghi):** Traditional/Compressed + Accelerated BSN; MS Advanced Practice FNP, PMHNP; RN-to-BSN.
- **GCU:** Traditional BSN + 16-month hybrid ABSN; MSN FNP, Adult-Gero Acute Care, PMHNP. Private,
  "nonprofit Christian" (status contested). gcu.edu
- **Creighton (Phoenix):** 12-month Accelerated BSN ($55,425, 2026-27), private Jesuit. creighton.edu

**Community-college ADN (all ACEN + AZ Board-approved):** MaricopaNursing (shared AAS at 8 metro-Phoenix
colleges — HESI, waitlist entry, ~$11,108), Pima (NLN, $17,364), Central Arizona (HESI), Eastern Arizona
(TEAS), Mohave (TEAS), Yavapai (TEAS + its own RN-to-BSN), Arizona Western (HESI, 445-point ranking),
Coconino (NLN, interim ACEN), Cochise (TEAS, $14,641), Northland Pioneer (HESI, multiple-exit). Entrance
exams vary widely by school.

**Signature Arizona route — Concurrent Enrollment Program (CEP):** a community-college ADN and a university
BSN earned *at the same time* (ASU, NAU, GCU, Ottawa); noted on the Maricopa ADN. The sequential
ADN → RN → RN-to-BSN → graduate route also works via the open-entry RN-to-BSN completions (ASU, NAU, Yavapai).

**Deliberately excluded (private for-profit, per SCHOOLS_SPEC scope):** Arizona College of Nursing,
Chamberlain University, West Coast University. GCU is included and labeled. **Not yet added:** the LPN/CNA
entry tier and the LPN-to-RN / paramedic-to-RN bridges (noted on several ADN records). Unconfirmed facts
(several schools publish only a pass-rate goal, not an achieved rate; GCU/NAU don't state board program
approval) are shown honestly. Re-verify before each academic year; retry the AZ Board list when it isn't
Cloudflare-gated.

# Data sources (schools page — California)

California is **complete for the BRN roster** — **128 schools / 278 programs / 94 agreements** in `data/schools/ca.js` (waves 1-2 verified 2026-11-06; wave 3 added 2026-11-16, see below).
Each record carries its own `source_url` + `last_verified` (the authoritative per-fact log). Facts come from
each institution's own website; **NCLEX pass rates are the California BRN's by-school first-time table.**

**Master roster:** the California Board of Registered Nursing (BRN) approved prelicensure-program list at
`rn.ca.gov/education/rnprograms.shtml` (ADN, BSN, Entry-Level Master's). **Board-verified NCLEX pass rates**
come from `rn.ca.gov/education/passrates.shtml` (annual July 1–June 30 periods; source_url on each program).
**ASSIST.org** governs community-college → CSU/UC course transfer.

**Wave 1:** CSU pre-licensure BSN (CSU Long Beach, San Diego State, Sacramento State, SF State, CSU Fullerton),
Fullerton Accelerated BSN, SF State Entry-Level Master's; community-college ADN (City College of SF —
board-approval-only; San Diego City — ACEN; Pasadena — ACEN candidate, candidacy as published expired
2026-03-18); and open-entry RN-to-BSN completions (CSULB online, SDSU, Sac State, CSU Dominguez Hills online,
CSU Fullerton). Where a school's own page doesn't state BRN approval (CSULB, Sac State, SF State, CSUDH), the
"approved by the California BRN" line is sourced to the BRN approved-program list.

**California is NOT a Nurse Licensure Compact state** — a nurse moving to/from CA applies for licensure by
endorsement (the Schools page hand-off states this). CA RN-to-BSN programs require a **California** RN license;
several online ones (CSULB, CSUDH) admit **California residents only** — noted on each card.

**Deliberately excluded (per SCHOOLS_SPEC scope):** private for-profit / unaccredited chains (West Coast
University, Chamberlain, Carrington, Unitek, Stanbridge, Gurnick, Arizona College of Nursing, American Career
College, etc.), University of Phoenix (not enrolling) and UMass Global (closing). SDSU's Accelerated
2nd-Bachelor's (ASBSN) is omitted while it is **pending BRN approval and CCNE accreditation** (its own page).
SF State's concurrent "ADN-BSN" collaborative (dual CC + SFSU, no RN license required) is not yet modeled.
**Wave 2 (added 2026-11-06):** UCLA, UC Irvine, UCSF, UC Davis, Samuel Merritt, Loma Linda, USF, USD and Azusa
Pacific, plus five more community-college ADNs (Santa Rosa, Sacramento City, Fresno City, Mt. SAC, Riverside).
This added the graduate APRN layer so California resolves FNP, PMHNP, Adult-Gero (primary + acute), Pediatric,
Neonatal NP, CNS, Nurse-Midwifery (UCSF, ACME-conditional) and CRNA (Samuel Merritt, Loma Linda, UC Davis)
in-state. Graduate NP/CRNA programs are open_entry (BSN + an active **California** RN license; CRNA adds
critical-care experience). Excluded as paused/pending: UCSF's MEPN (paused) and MS (closed), and SDSU's ASBSN.
WHNP has no open California program yet (routes fall back out of state, honestly flagged). Still open for future
waves: more private universities (Point Loma, Mount Saint Mary's, Dominican, CBU, Charles Drew) and more
community-college ADNs by region. Re-verify before each academic year.

**Wave 3 (added 2026-11-16): every remaining public or non-profit school on the BRN roster.** The BRN list
(rn.ca.gov/education/rnprograms.shtml, read 2026-11-16) has 97 ADN, 54 BSN and 17 entry-level master's rows; an
asterisk marks private schools, whose ownership was checked in College Scorecard (IPEDS control). 104 schools were
added by 14 parallel research agents (school sites only), assembled with tools/state-build/build_state.py and merged
into the existing file: **72 community colleges** (incl. Los Angeles County College of Nursing & Allied Health, a
county school), **13 public universities** (CSU Bakersfield, Channel Islands, Chico, East Bay, Los Angeles,
Northridge, San Bernardino, San Marcos, Stanislaus, Sonoma State, San José State, plus the RN-to-BSN-only CSU Monterey
Bay and Cal Poly Humboldt, which receive many community-college concurrent-enrollment students) and **19 private
non-profits** (Biola, Cal Baptist, Charles Drew, Concordia Irvine, Mount Saint Mary's, Pepperdine, Vanguard, WesternU,
Point Loma, National University, Dominican, Fresno Pacific, Saint Mary's, Simpson, Westmont, William Jessup, Pacific
Union, University of the Pacific, Weimar). 56 programs are LVN/paramedic bridges (`bridge_from`); the BRN's non-degree
"30-unit option" is mentioned in notes only.
- **NCLEX:** the BRN school pass-rate table (July-June years 2022-23 to 2024-25) mapped by name. New programs with no
  results yet: Pepperdine, Saint Mary's (first BSN class Fall 2025), Lassen (first ADN class 2024) and College of the
  Siskiyous (LVN-RN Step-Up reopened 2026; the BRN table still says "Closed"). Chabot's 2024-25 row shows 1 tester.
- **Excluded:** private for-profits (Scorecard control 3 or the school's own disclosures): American Career College,
  American University of Health Sciences, Angeles, Arizona College, California Career College, California Nurses
  Educational Institute, California Northstate, Career Care Institute, Carrington, Chamberlain, CNI College, Gurnick,
  High Desert Medical College, Marsha Fuerst/Glendale Career College, Pacific College, San Joaquin Valley College,
  Smith Chason, Sri Sai Krish, Stanbridge, Unitek, West Coast University, Westcliff, Xavier College, and United Nursing
  College (BPPE-approved private institution with no non-profit claim). Closed/not admitting: UMass Global, University
  of Phoenix, Mount Saint Mary's ADN (being discontinued), CSUCI's Goleta BSN (paused), Cal State LA's standalone
  RN-to-BSN (on hold), Point Loma's MSN-FNP and LVN-to-BSN, Merced's and Chabot's LVN bridges, Bakersfield College's
  LVN-to-RN AS, COS's year-round track, Cabrillo's LVN advanced placement. Stanislaus's PMHNP certificate (requires a
  master's) was left out.
- **Gaps:** the Los Angeles Community College District colleges (LACC, ELAC, Harbor, Pierce, Southwest, Trade-Tech,
  Valley), De Anza, Ohlone, Madera, Simpson and Pacific Union block automated reading; their records come from search
  excerpts of their own pages and say "check with the school". Many community colleges publish no program cost.
- **Agreements:** 94 documented community-college ADN -> university RN-to-BSN partnerships (concurrent enrollment,
  collaboratives, roadmaps named by a school's own page) plus same-school steps. Dropped where the partner has no
  RN-to-BSN in the data (Azusa Pacific, Loma Linda, SF State) or the source was only a generic transfer roadmap.
- **Tuition:** College Scorecard 2025-26 for 101 of 104 new schools (personal key); overrides El Camino 113980,
  Antelope Valley 109350, Butte 110246, San José State 122755, Mt. San Jacinto 119216, Copper Mountain 395362, MSMU
  119173. No Scorecard tuition: LA County College of Nursing, WesternU (graduate-only); Weimar has no Scorecard record.
- **Spot check (2026-11-16):** Grossmont ADN (TEAS 62%, Jan/Jul windows, 2.5 science GPA, multi-criteria, $6,132
  estimate), CSU San Marcos BSN (TEAS 71, 2.75 core GPA, 68-point scale, Oct 1-Nov 30 window) and National University
  DNAP (36 months, $887/credit, 3.0 GPA, 1 year ICU, COA next review May 2027) matched the schools' pages.

## School-wide tuition (all three states, added 2026-11-11)

Stored as `XX.tuition` at the end of each `data/schools/xx.js`, keyed by institution id, with the federal
IPEDS id (`unitid`), `year`, `in_state`, `out_of_state`, `in_label`, `source_url` and `last_verified`.

- **Source:** U.S. Department of Education **College Scorecard API** (`api.data.gov/ed/collegescorecard/v1/schools`,
  fields `<year>.cost.tuition.in_state` / `.out_of_state`), which republishes IPEDS tuition and required fees for
  one academic year, full-time first-time undergraduates. Each record links to the school's Scorecard page.
- **Year:** Scorecard's year key `2025` = academic year **2025-26**. Checked by matching key `2024` against College
  Navigator's 2024-25 column exactly (Trinidad State $4,608; Aims $2,258). Where 2025 is missing, 2024 (2024-25) is used.
- **In-district vs in-state:** Scorecard's resident figure is the **in-district** rate (verified on Aims: $2,258 =
  College Navigator in-district, not its $3,410 in-state). Labeled "in-district" only where a district rate exists
  (Aims, Colorado Mountain College, Arizona's county community colleges). Colorado state-system and California
  community colleges charge every state resident the same, so they're labeled "in-state".
- **Matching:** 57 institutions matched by exact name; overrides: CU Anschutz → 126562 (CU Denver | Anschutz,
  university-wide undergraduate rate), CMU Montrose → 127556 (Colorado Mesa University), ASU → 104151 (Campus
  Immersion), UArizona → 104179, MaricopaNursing → 105428 (Phoenix College; all 10 Maricopa colleges report the
  same $2,358 / $8,958), Cochise → 104425.
- **Left out:** branch campuses of out-of-state universities (AdventHealth Denver, Concordia St. Paul–Denver,
  Creighton Phoenix), where a home-campus rate would mislead; their nursing programs already carry published
  program prices. No undergraduate tuition reported: Rocky Vista, Denver College of Nursing, UCSF, Samuel Merritt.
- **How it's shown:** only for pre-licensure (entry) programs without their own published price, always labeled
  "school-wide" with a note that nursing fees make the total higher. Never used for graduate or RN-to-BSN programs.
- College Navigator (nces.ed.gov/collegenavigator) was used only to verify the year and in-district labels; it
  sometimes shows a high-traffic notice to automated requests, so the Scorecard API is the working source.
- **Refresh:** re-pull each summer after Scorecard's annual update (its change log lists the June release).

## Source fixes from the first monthly check (2026-11-11, issue #1)

- **Missouri loan repayment:** the old Nurse Loan Repayment Program (NLRP) fact sheet and flyer are gone (404) and DHSS's
  "Nurses can apply" post now redirects to a general page. DHSS's current program is the **Health Professional Loan
  Repayment Program** (health.mo.gov/living/families/primarycare/loanrepayment/): Registered Nurse is eligible when
  "Employed at a hospital or hospital-affiliated health care facility"; awards are $10,000 (associate's) or $35,000
  (bachelor's or master's) for licensed providers, with a 2-year minimum full-time service obligation in an area of
  defined need; nurse practitioners / APRNs are not listed. The map's "State loan repayment" text (shown on NP/MSN pages)
  and footer link were updated to match. Application dates were "to be determined" on the page.
- **AANA CRNA opt-out fact sheet:** returned 404 because **all of aana.com was showing a "technical outage" page** on
  2026-11-11, not because the document moved. Kept the link and the `CRNAOPT` values unchanged; re-check once AANA is
  back up. (Becker's ASC, the main secondary list, blocks automated readers, so it couldn't be used to cross-check.)

# Data sources (schools page — Missouri, added 2026-11-11)

Missouri: **47 schools / 168 programs / 58 transfer agreements** in `data/schools/mo.js` (verified 2026-11-11), built
the same way as Colorado, Arizona and California: every fact from the school's own site, unknowns left `null`.

- **Master roster:** Missouri State Board of Nursing "Schools of Nursing" list (pr.mo.gov/boards/nursing/schoolsofnursing.pdf,
  revised 10/22/2026): approved Associate Degree, RN Diploma and Baccalaureate programs. Every public and private
  nonprofit RN program on it is included (43 starting schools), plus RN-to-BSN and graduate APRN/CRNA programs at those
  schools and Webster University (RN-to-BSN, nurse anesthesia).
- **NCLEX-RN pass rates:** the board's NCSBN "Report 4" (per program, first-time candidates) for calendar 2023, 2024
  and 2025, linked from pr.mo.gov/nursing-education.asp. Each year's per-program totals were checked against the board's
  statewide "Report 1" total (2023: 3,768 tested / 3,388 passed; 2024: 3,751 / 3,496; 2025: 3,661 / 3,246 = 88.66%).
  Programs map to the board's program codes (US17xxxxxx); where a school reports one code for several BSN tracks the
  card says so, East Central's two codes are combined, and Crowder is shown by campus. New programs (Lindenwood,
  Culver-Stockton) have no results yet. pr.mo.gov's certificate chain is incomplete, so the PDFs were downloaded with
  Windows' own web client (which completes the chain) rather than with certificate checks turned off.
- **Excluded (same rules as other states):** private for-profit — Chamberlain, Concorde Career College, Arizona College
  of Nursing, Stepful College (formerly St. Louis College of Health Careers), Texas County Technical College (owned by
  "SPC Subsidiary 1, LLC"), Ponce Health Sciences University–St. Louis, **Research College of Nursing** (HCA Healthcare-owned;
  its MSN closed Dec 2024); Grand Canyon University's Missouri site (out-of-state, as in Colorado). **Cox College** is
  not admitting students and plans to close after Summer 2027 (students are referred to the Alliance for Healthcare
  Education). Paused: UMKC's RN-to-BSN (not accepting applications) and BSN-to-DNP NP tracks (reopening Aug 2027; its
  MSN NP routes are included). Truman's accelerated BSN (suspended; last cohort Aug 2026).
- **LPN/paramedic bridges:** 25 programs carry `bridge_from` ("lpn", "lpn_or_paramedic" or "paramedic"). The schools
  page offers them only to people who choose "LPN / LVN", and lists them first for those people. NCMC's ADN, State Tech's
  AAS and Franklin Tech's RN diploma are bridge-only (they require an LPN license).
- **Agreements:** 58 kept — same-school continuations plus community-college → university RN-to-BSN partnerships
  documented on either school's site (e.g., STLCC/UMSL/Webster dual admission, OTC→Missouri State 2+2, Mineral Area and
  Three Rivers→SEMO, Jefferson/State Fair/MCC→UCM, MCC/State Fair/NCMC/Crowder→Saint Luke's). Dropped: partners outside
  the data (SIUE in Illinois, Northwest Missouri State, Cox College). Some agreement documents date from 2012-2022 and are
  labeled in their notes.
- **Spot check (2026-11-11):** SEMO BSN admission, SLU accelerated BSN length/tuition and MCC ADN TEAS/points/GPA/cost
  matched the schools' pages; MCC's cost appears on its main program page, now cited in the cost note.
- **Known gaps:** Mercy (Cape Girardeau)'s site blocks automated reading, so its records are mostly "check with the school";
  St. Charles CC's catalog didn't load (prerequisites null); several catalogs (Mizzou, UMSL, Missouri Western, Rockhurst,
  Avila, Park, Columbia College) blocked automated reading, so some course codes are null. Bolivar Technical College's
  homepage showed unrelated casino ads on 2026-11-11 (possible compromise); only its program page and catalog are linked.
- **Tuition (`MO.tuition`, added 2026-11-11/12):** 43 of 47 schools, College Scorecard 2025-26, same method as the
  section above. The 12 district community colleges (STLCC, St. Charles, Jefferson, East Central, Mineral Area, Three
  Rivers, Moberly, MCC-KC, State Fair, North Central, Crowder, OTC) are labeled "in-district"; State Tech, MSU-West
  Plains and the universities "in-state". Overrides: MCC-KC → 177995, Mizzou → 178396, UMSL → 178420, Missouri State →
  179566, UCM → 176965, SLU → 179159, UMKC → 178402 (university-wide), Central Methodist → 176947 (College of Liberal
  Arts and Sciences), Missouri Valley → 178369, Mercy's Southeast Missouri Hospital College → 417734. Left out:
  Graceland and WGU (home campus out of state), Goldfarb and Franklin Technology Center (no tuition reported).
  Added by hand on 2026-11-12 (the script won't rewrite an existing block): Rockhurst–Saint Luke's → 179043 (Rockhurst
  University, university-wide rate) and Bolivar Technical College → 490203 (private nonprofit).
- **Refresh:** re-pull the roster and the board's Report 4 each spring (the year's Q4 report appears around March).


# Data sources (schools page — Washington, added 2026-11-11)

Washington: **44 schools / 91 programs / 17 transfer agreements** in `data/schools/wa.js` (verified 2026-11-11), built
with docs/ADD_A_STATE.md: every fact from the school's own site, unknowns left `null`.

- **Master roster:** Washington State Board of Nursing "Approved In-State Nursing Programs" (dated November 9, 2026),
  linked from nursing.wa.gov/node/251 (nursing.wa.gov/sites/default/files/2026-11/Approved-In-State-Nursing-Programs-2026-11-9.pdf).
  Every RN program on it is included: 28 community/technical colleges (ADN, LPN-to-RN and LPN-to-BSN bridges, and the
  colleges' own RN-to-BSN degrees), 6 public universities plus WGU Washington, and 9 private nonprofit universities.
  The roster lists no for-profit RN programs.
- **NCLEX-RN pass rates:** the board's "NCLEX School Reports" (WABON, February 2026; nursing.wa.gov/sites/default/files/2026-02/NCLEX-pass-rates.pdf),
  first-time takers by calendar year; 2023-2025 are stored. The report gives no statewide total, so its 2025 per-program
  counts were checked against NCSBN's 2025 NCLEX Examination Statistics for Washington (first-time US-educated RN:
  3,062 tested / 2,599 passed): the board's rows add up to 2,983 tested / 2,528 passed plus Bellevue's 70 passed, i.e.
  within one or two candidates. Every row's printed percentage was re-computed from its counts; the one mismatch is
  Bellevue 2025 ("70/80 = 89.74%"; 70/80 is 87.5%) — the page shows the printed 89.74% with no tested count and a
  note. The board reports one figure for all of a school's BSN tracks (WSU's campuses, PLU's BSN + ABSN, UW's BSN +
  ABSN); LPN-to-BSN programs have their own rows; PLU's Entry-Level MSN ("GE") and Seattle U's APNI have their own
  rows. Edmonds' LPN-to-RN program has no RN row yet; Whitworth's BSN is new (initial approval).
- **Excluded / left out:** UW's Pediatric Clinical Nurse Specialist DNP (no longer accepting students); Gonzaga's
  BSN-to-DNP NP route (discontinued — its MSN FNP/PMHNP are included) and RN-to-MSN (suspended); Seattle U's
  FNP-Adult-Gero DNP (closed) and its new AGCNS DNP (open only to Virginia Mason Franciscan Health employees); Tacoma
  CC's RN-to-BSN (on the roster with initial approval but not yet on TCC's own site); WWU's MSN (education/leadership
  only). Leadership/education/informatics master's and PhDs are out of scope as in other states.
- **LPN bridges:** 17 programs carry `bridge_from: "lpn"` (LPN-to-RN ADNs and the LPN-to-BSN degrees at Columbia
  Basin, Green River, Olympic, Saint Martin's and Wenatchee). Clover Park, Edmonds and Green River offer RN training
  only as LPN bridges.
- **Agreements:** 17 kept — same-school ADN → RN-to-BSN continuations, UW Bothell's Nurse Scholars (Everett, LWTech,
  Shoreline), WSU's Concurrent Enrollment (Big Bend, Clark, Lower Columbia, South Puget Sound), and Pierce → UW
  Tacoma / Saint Martin's. Walla Walla CC lists ten RN-to-BSN partners, but its site blocks automated reading (403) and
  the list could only be seen in search snippets, so those agreements were left out. Washington's statewide Associate
  in Nursing DTA/MRP degree is designed to transfer into university RN-to-BSN programs; RN-to-BSN programs are marked
  open to any RN, so routes still offer them.
- **Spot check (2026-11-11):** Clark College ADN (3.0 GPA, Kira assessment, NursingCAS, $65 fee, 7-year science
  limit, Apr 8 / Jul 8 / Nov 8 deadlines), WSU BSN tuition ($12,063 resident 2026-27 from WSU's Spokane tuition
  PDF; DNP $24,544) and UW DNP FNP ($1,097 per credit from Autumn 2026) all matched the cited pages.
- **Known gaps:** Bellevue, Everett, Whatcom, Walla Walla CC, Gonzaga and Seattle Pacific block automated reading, so
  their facts come from their own PDFs or catalogs, or are flagged "check with the school" where only search excerpts of
  their pages were available. Several colleges publish no program cost (null). WSU moved its Yakima nursing students to
  Tri-Cities/Spokane after spring 2026 (noted). Renton Technical College's ADN has conditional board approval and a
  42.9% 2025 pass rate (shown). Highline (roster: ACEN with conditions) and Shoreline (ACEN continuing with warning)
  are labeled. Walla Walla University's nursing years are on its Portland, Oregon campus, with a College Place, WA
  cohort phasing in (noted).
- **Tuition (`WA.tuition`, added 2026-11-12):** 43 of 44 schools, College Scorecard 2025-26. Washington's community
  colleges charge one statewide rate (no in-district rate), so all are labeled "in-state". Overrides: Shoreline →
  236610 (Shoreline College), Seattle Colleges → 236513 (Seattle Central College, which runs the nursing program),
  Pierce → 235237 (Pierce College District), UW → 236948 (Seattle campus), UW Bothell → 377555, UW Tacoma → 377564,
  WSU → 236939 (Pullman main-campus rate; Scorecard reports no tuition for WSU Spokane, home of the College of
  Nursing). Left out: WGU Washington (WGU's one national rate isn't a Washington figure).
- **Refresh:** re-pull the roster and the board's NCLEX school report each year (the report is updated around February).


# Data sources (schools page — Oregon, added 2026-11-12)

Oregon: **27 schools / 50 programs / 17 transfer agreements** in `data/schools/or.js` (verified 2026-11-12), built
with docs/ADD_A_STATE.md: every fact from the school's own site, unknowns left `null`.

- **Master roster:** Oregon State Board of Nursing "Approved Programs" list (osbnpublic.osbn.oregon.gov/approvedprograms,
  read 2026-11-12; 40 entries, no revision date shown), using the page's own program-type filter (Associate RN,
  Baccalaureate RN, BSN Accelerated, Masters RN, APRN/DNP types). Every public and private nonprofit RN program on it is
  included: 17 community colleges, OHSU (Portland, Ashland/SOU, Bend, Klamath Falls/Oregon Tech, La Grande/EOU,
  Monmouth/WOU; plus its DNP APRN programs), Linfield, University of Portland, Concordia University St. Paul's Portland
  ABSN (home campus Minnesota), Walla Walla University's Portland campus (home campus Washington; its id here is
  `walla-walla-u-pdx` because `walla-walla-u` is already in wa.js), Warner Pacific, George Fox (BSN + CRNA), Bushnell
  (ABSN), Corban (new BSN) and Western University of Health Sciences' Lebanon campus (new entry-level MSN). No other
  Oregon public university runs its own nursing program (OSU, UO and PSU say so; SOU, WOU, EOU and Oregon Tech host OHSU).
- **NCLEX-RN pass rates:** the board's "RN/LPN Education Program NCLEX Pass Rates 2021-2025" (updated Jan 2026;
  www.oregon.gov/osbn/Documents/Resource_NCLEXpassrates.pdf), first-time takers by calendar year, printed as whole
  percentages with candidate counts; 2023-2025 are stored. The PDF's third page starts with the end of the associate
  table (Rogue Grants Pass, SWOCC, Sumner, Tillamook Bay, Treasure Valley, Umpqua) above the practical-nurse table, so
  rows were read by page position, not text order. Cross-check against NCSBN's 2025 NCLEX Examination Statistics
  (Table 8, Oregon, first-time US-educated): associate degree 687 tested in both sources (exact match); baccalaureate
  1,201 (NCSBN) vs 1,196 BSN + 24 entry-level master's (board). The board reports OHSU by campus and separately for
  its accelerated tracks; Linfield's BSN, accelerated BSN and entry-level master's have their own rows. Corban and
  WesternU Lebanon are new (no results yet); OHSU's Bend ABSN cohort is new (the ABSN card shows Portland and Ashland).
- **Excluded:** private for-profit — Carrington College, Institute of Technology, Sumner College (Portland and Bend),
  Concorde Career College (PN only). University of Portland's DNP-FNP: UP's nursing home page says it "is not currently
  accepting new students" (its DNP page still shows an application window — owner may want to re-check). Linfield's
  RN-to-BSN (no longer admitting), Bushnell's RN-to-BSN (no longer on its site or catalog), Klamath CC's LPN-to-RN
  transition (on hold for 2027), George Fox's PMHNP DNP (not launched yet; fall 2027 vs 2028 on its pages). PN-only
  programs, education/leadership master's and PhDs are out of scope as in other states. OHSU's AGACNP DNP is included
  (open for Fall 2027 on OHSU's site) though the board roster's filter doesn't list that type.
- **LPN bridges:** 5 programs carry `bridge_from` (Chemeketa, Oregon Coast, COCC and TVCC LPN-to-RN; Lane LPN or
  paramedic). The board reports one ADN figure per college, which the bridge cards share.
- **Agreements:** 17 kept — OCNE co-admission from 10 community colleges' ADNs into OHSU's online RN-to-BSN (PCC, MHCC,
  Clackamas, Clatsop, Columbia Gorge, Oregon Coast, Umpqua, SWOCC, Blue Mountain, Rogue; as documented on OHSU's or the
  college's site — where both sides documented it, the college's page is cited), and same-school ADN → RN-to-BSN at the
  six colleges of the new BSN Community College Collaborative (Chemeketa, Oregon Coast, Linn-Benton, Klamath, COCC,
  TVCC — first cohorts Fall 2026) plus Lane's own online RN-to-BSN. Dropped 7 partnerships into Linfield's and Bushnell's RN-to-BSN programs, which no longer admit students.
- **Spot check (2026-11-12):** PCC ADN ($22,500 two-year estimate, HSRT-AD in Phase II, Feb 15, 2027 NursingCAS and
  Dec 14, 2026 PCC deadlines, up to 40 seats), George Fox BSN transfer admission (3.00 cumulative and science GPA, points
  plus group interview, fall/spring windows) and OHSU CRNA DNP (3 years, 129 credits, $906/$944 per credit, 3.0 GPA,
  one year critical care, COA through Oct 2028) matched. OHSU's program totals ($149,833 / $154,735) are on its nursing
  tuition page, now cited in the cost note.
- **Known gaps:** Mt. Hood CC and Rogue CC block automated reading (403), so their ADN records come from search excerpts
  of their own pages and are flagged "check with the school" (Rogue's cost/accreditation null). Blue Mountain's
  prerequisite and cost sheets need a login. Klamath's tuition table year was unclear (cost null). Clatsop's cost
  documents didn't load. Several colleges state only Oregon board approval (no ACEN/CNEA); MHCC is an ACEN candidate,
  Linn-Benton's pages disagree (initial accreditation vs candidate). WesternU's Oregon cost and accreditor aren't
  published. Corban's site doesn't state its board approval stage or accreditation candidacy.
- **Tuition (`OR.tuition`, added 2026-11-12):** 23 of 27 schools, College Scorecard 2025-26. Every Oregon community
  college is its own district; College Navigator shows Central Oregon CC charging less in-district than in-state
  (2024-25: $5,049 vs $6,885), so all 17 are labeled "in-district" (some charge every Oregon resident the same rate).
  Left out: OHSU (Scorecard reports no tuition; its per-credit rates are on each program), WesternU Lebanon, Concordia
  St. Paul and Walla Walla (home campuses out of state).
- **Refresh:** re-read the roster and the board's NCLEX PDF each year (the PDF was updated in January).


# Data sources (schools page — Nevada, added 2026-11-13)

Nevada: **9 schools / 31 programs / 6 transfer agreements** in `data/schools/nv.js` (verified 2026-11-13), built
with docs/ADD_A_STATE.md: every fact from the school's own site, unknowns left `null`.

- **Master roster:** Nevada State Board of Nursing "Approved Nursing Programs" list (Updated-program-list-09.23.26.pdf,
  linked from nevadanursingboard.org/education). Every public and private nonprofit RN program on it is included: College
  of Southern Nevada (AAS + LPN-to-RN bridge), Truckee Meadows CC (AS), Western Nevada College (AAS), Great Basin College
  (AAS + paramedic/LPN-to-RN bridge), Nevada State University (BSN), UNLV (BSN + Direct Entry MSN), UNR (BSN at Reno and
  the Lake Tahoe campus in Incline Village, plus a new Accelerated Second BSN) and Roseman University (BSN). Touro
  University Nevada (not on the pre-licensure roster) is included for its RN-to-BSN and MSN FNP.
- **NCLEX-RN pass rates:** the board's yearly NCSBN "Report 4 – Jurisdiction Program Summary of all First-Time Candidates"
  for calendar 2023, 2024 and 2025 (linked from nevadanursingboard.org/education). Each program's total row was checked
  against the sum of its graduation-date rows. Cross-check against NCSBN's 2025 NCLEX Examination Statistics (Table 8,
  Nevada, first-time US-educated RN): 2,052 tested / 1,811 passed vs 2,050 / 1,809 summed from the board's rows (all
  programs, including the excluded for-profits); associate degree 626 in both (exact). UNLV's Direct Entry MSN has its own
  board row (first results 2025); UNR's BSN and Accelerated Second BSN share one board figure, as do Roseman's sites.
- **Excluded:** private for-profit — Arizona College of Nursing, Carrington College (Las Vegas, Reno), Chamberlain
  (Las Vegas, Reno, online), Galen College, Nevada Career Institute, Unitek College (BSN, direct-entry MSN), Las Vegas
  College (ADN in teach-out: lost board approval, not admitting); Grand Canyon University's Henderson ABSN site
  (out-of-state, as in Colorado and Missouri). Clinical-only out-of-state programs (Joyce, Nightingale, WGU, Mohave CC)
  aren't Nevada programs. Together the excluded for-profits produced about 40% of Nevada's 2025 first-time NCLEX-RN
  takers. Also left out: UNLV's BSN-to-DNP PMHNP (listed "On Hold"; its MSN PMHNP is included), Nevada State's MSN
  (leadership only), education/leadership tracks, PhDs and post-graduate certificates.
- **LPN bridges:** CSN's LPN-to-RN (`lpn`) and GBC's Paramedic/LPN bridge (`lpn_or_paramedic`).
- **Agreements:** 6 kept — same-school ADN → RN-to-BSN at CSN (ADN and bridge), TMCC and GBC, and TMCC/WNC ADN → UNR
  RN-to-BSN (UNR catalog transfer pathways "R.N. to B.S.N. (TMCC)" / "(WNC)"; UNR's catalog pages returned no readable
  text, so these rest on search excerpts of UNR's own catalog). UNLV has no RN-to-BSN; its 2026-27 transfer agreement maps
  CSN's Associate of Science (not the nursing AAS) into UNLV's BSN, so it isn't a program-to-program agreement here.
  UNR's concurrent ADN/RN-to-BSN enrollment is open to any accredited ADN student (RN-to-BSN programs are open entry).
- **Spot check (2026-11-13):** WNC ADN (4 semesters, 71.5 credits, April 1 deadline, TEAS, 17-point system, CNA
  requirement, ACEN), Nevada State BSN (TEAS 60% overall and per section, 2.5 cumulative / 3.25 nursing GPA, priority
  windows Sept 1–Oct 1 2026 / Feb 1–Mar 1 / Jun 1–Jul 1 2027, five semesters full time, CCNE) and UNLV CRNA DNP (36-month
  hybrid; $800 per credit on UNLV Nursing's tuition page) matched. UNLV's current pages don't state the CRNA's COA status
  (a March 2025 announcement said approval was pending), so its accreditation now says "check with the school".
- **Known gaps:** tmcc.edu blocks automated reading (403) and its catalog refused connections, so TMCC's records come
  from search excerpts of its own pages and say so (length, cost and full prerequisites null). UNLV's catalog returned no
  readable text (Direct Entry MSN prerequisites/GPA and DNP admission criteria null; most UNLV costs are only per-credit
  fee add-ons, so null). Roseman's CRNA admits its next cohort July 2028 (applications open Jan 1, 2027). UNLV's
  PMHNP MSN starts only with enough enrollment. Several catalog/program-page conflicts (GBC deadlines, Nevada State
  prerequisite wording, Roseman's cohort term) are in the program notes.
- **Tuition (`NV.tuition`, added 2026-11-13):** 7 of 9 schools, College Scorecard 2025-26. Nevada's community colleges
  (NSHE) charge one statewide per-credit rate, so all are labeled "in-state". Override: UNLV → 182281 (name match below
  the automatic threshold). Left out: Roseman and Touro (Scorecard reports no tuition).
- **Refresh:** re-read the roster and the board's yearly Report 4 each January (the 2025 report was posted January 2026).

# Data sources (schools page — Idaho, added 2026-11-14)

Idaho: **9 schools / 25 programs / 10 transfer agreements** in `data/schools/id.js` (verified 2026-11-14), built
with docs/ADD_A_STATE.md: every fact from the school's own site, unknowns left `null`.

- **Master roster:** the Idaho Board of Nursing's "Nursing Education Programs" list on its page at the Division of
  Occupational and Professional Licenses (dopl.idaho.gov/bon/; no revision date shown; 12 institutions). Every public and
  private nonprofit RN program on it is included: Boise State (BSN, online RN-BS, BS-DNP FNP and AG-ACNP), BYU-Idaho (BSN),
  College of Eastern Idaho, College of Southern Idaho, College of Western Idaho and North Idaho College (ADNs), Idaho State
  University (BSN, Accelerated BSN at Meridian/Pocatello/Twin Falls/Coeur d'Alene, LPN-to-RN ADN from the College of
  Technology, RN-to-BSN, DNP FNP and PMHNP, and the Doctor of Nurse Anesthesia Practice — COA-accredited May 2025, first
  class Fall 2025), Lewis-Clark State College (BSN, LPN-to-BSN, RN-to-BSN and the new 2026 Direct-Entry MSN, which LC State
  says prepares graduates for the NCLEX-RN) and Northwest Nazarene (BSN, MSN FNP).
- **NCLEX-RN pass rates:** the board's "NCLEX First-Time Pass Rates" table (BON-NCLEX-Scores-2023-25.pdf, calendar 2023-2025,
  # taken and % pass per program). Cross-check against NCSBN's 2025 NCLEX Examination Statistics (Table 8, Idaho):
  baccalaureate 842 tested / 764 passed vs 842 / 764 summed from the board's BSN and Eagle Gate MEPN rows (exact);
  associate 434 / 393 vs 433 / 392 (one candidate apart); total 1,276 / 1,157 vs 1,275 / 1,156. The board reports one figure
  for all of ISU's BSN tracks (traditional + accelerated) and one for each school's ADN including its LPN bridge.
  LC State's Direct-Entry MSN is new and has no board figure yet.
- **Excluded:** private for-profit — Carrington College (Boise: LPN, ADN, LPN-to-RN), Eagle Gate College (Boise and Idaho
  Falls: BSN, master's entry, LPN; owned by Unitek Learning, already excluded in CA and NV); Grand Canyon University's
  Meridian BSN site (out-of-state, as in Colorado, Missouri and Nevada; the board shows N/A results). Together the excluded
  for-profits produced about 24% of Idaho's 2025 first-time NCLEX-RN takers (302 of 1,275). Also left out: LPN programs,
  ISU's MS in nursing education, PhDs, post-master's DNPs and certificates (including ISU's FNP-to-PMHNP), LC State's MSN
  leadership track, NNU's MSN leadership/education, and NNU's former RN-to-BSN (no longer in its 2026-27 catalog).
- **Bridges (LPN only):** ISU's College of Technology ADN, CSI's LPN-to-ADN track, CEI's LPN-to-RN track (a separate
  LPN-only admission within CEI's board-approved ADN), NIC's PN-to-RN Advanced Placement and LC State's LPN-to-BSN.
- **Agreements:** 10 kept — Boise State's FAQ says it has agreements with all Idaho community colleges so ADN students can
  dual enroll in its online RN-BS (recorded for CWI, CSI, CEI and NIC; the colleges aren't named individually); LC State's
  "CC to BSN" concurrent track for CSI, CWI, CEI and NIC (ADN and LPN-to-RN); and ISU's ADN → its own RN-to-BSN.
- **Spot check (2026-11-14):** CWI ADN (Kaplan exam, March 1-31 / October 1-31 windows, "3 years", $16,612 as listed on the
  program page with no breakdown, ACEN continuing accreditation with conditions), Boise State BSN (five semesters / about
  2.5 years, 100 admitted each fall and spring, cumulative GPA above 2.5 and above 3.0 in key sciences, no entrance exam)
  and ISU DNAP (in-state total approximately $128,703 on ISU's 2026-27 cost sheet) matched. An agent had summed Boise
  State's sample DNP plan into a credit total; that was removed (not stated by the school).
- **Known gaps:** CWI and CEI catalogs returned no readable text (total credits unconfirmed); LC State's catalog refused
  connections. BYU-Idaho's entrance-exam status is null (a search excerpt says the HESI A2 was dropped in Feb 2026; the page
  404s). BYU-Idaho admits only enrolled BYU-Idaho students (ecclesiastical endorsement and Honor Code required). Boise
  State's DNP cost is published only as a $820-$895 per-credit range (null). LC State's Direct-Entry MSN cost and
  grade minimums aren't published. Several page conflicts (LC State RN-to-BSN cost, NIC bridge credits, ISU ABSN cost sheet,
  NNU FNP credits, CSI LPN track credits) are in the program notes. A University of Idaho planning document mentions a UI
  direct-entry MSN, but UI isn't on the board roster, so it isn't included.
- **Tuition (`ID.tuition`, added 2026-11-14):** 8 of 9 schools, College Scorecard 2025-26. Idaho's community colleges are
  district colleges (e.g. NIC: Kootenai County $152/credit vs non-district $226), and Scorecard's figures match the district
  rate, so NIC, CSI, CWI and CEI are labeled "in-district". BYU-Idaho is left out: Scorecard gives one figure ($4,944), which
  the site would show as "for every student", but BYU-Idaho charges non-members double ($5,088 vs $2,544 per semester on
  its BSN record).
- **Refresh:** re-read the roster and the board's NCLEX table each January (the 2023-25 table was posted January 2026).


# Data sources (schools page — Utah, added 2026-11-16)

Utah: **12 schools / 43 programs / 8 transfer agreements** in `data/schools/ut.js` (verified 2026-11-16), built with
docs/ADD_A_STATE.md: every fact from the school's own site, unknowns left `null`.

- **Master roster:** Utah has no separate approved-program list. Since 2012 a nursing program counts as "approved" under
  Utah's Nurse Practice Act when it holds programmatic accreditation from a US Department of Education-recognized nursing
  accreditor (state Office of Professional Licensure Review report on nursing education oversight, Jan 2024,
  commerce.utah.gov/wp-content/uploads/2024/01/OPLR-Legislative-Inquiry-Report-Nursing-Education-Oversight-PDF-for-Publication-1-3-2024-2-1.pdf).
  So the roster is the Division of Professional Licensing's (DOPL, Board of Nursing) NCLEX-RN pass-rate table, which names
  every program it tracks (commerce.utah.gov/dopl/nursing/resources/nclex-rn-pass-rates/, read 2026-11-16; no revision
  date). Every public and private nonprofit program on it is included: University of Utah, Utah State (ADN at
  Price/Blanding/Moab, LPN-to-RN at Tooele/Uintah Basin, BSN at Logan), Weber State (ADN and PN-to-RN; its BSN is RN-to-BSN
  only), Southern Utah, Utah Tech, Snow College, Utah Valley, Salt Lake CC, BYU, Westminster University, Roseman's South
  Jordan campus (accelerated BSN) and WGU (Salt Lake City-based; pre-licensure BSN for Utah residents), plus those
  schools' RN-to-BSN and graduate APRN programs: U of U's BSN-to-DNP NP specialties (FNP, PMHNP, AG-ACNP, three pediatric
  tracks, NNP, WHNP) and nurse-midwifery (two tracks), Westminster's MSN FNP and DNP nurse anesthesia, Weber's DNP FNP and
  PMHNP, BYU's MS FNP and WGU's MSN FNP and PMHNP.
- **NCLEX-RN pass rates:** DOPL's annual per-program tables for calendar 2023, 2024 and 2025 (first-time candidates
  educated in Utah). Cross-check: each year's per-program rows add up exactly to DOPL's "Total Candidates Educated in Utah"
  (2023: 3,318 tested / 2,892 passed; 2024: 3,807 / 3,291; 2025: 4,364 / 3,455 = 79.17%). DOPL reports one figure per school
  per degree level, so multi-site programs (USU, Weber, Snow, SLCC) and LPN bridges share their school's ADN figure.
  Snow College had no takers in 2023 (that year is left out rather than shown as 0%).
- **Excluded:** private for-profit (College Navigator) — Nightingale College, Joyce University of Nursing and Health
  Sciences, Provo College, Eagle Gate College, Fortis College, Galen College of Nursing (HCA) and Arizona College of
  Nursing, plus two new for-profit pre-licensure programs not yet in the table (Chamberlain University's Sandy BSN,
  approved by DOPL's education committee Nov 2025; North-West College's Provo BSN, temporarily approved) and Rocky Mountain
  University of Health Professions (graduate NP programs; private for-profit). Grand Canyon University's Sandy accelerated
  BSN site (a site of the Arizona university, as in Colorado, Missouri, Nevada and Idaho). Stevens-Henager College
  (inactive; closed 2021). Southern Utah's MSN FNP (at capacity: no applications until March 15, 2027, for Spring 2028).
  Roseman's FNP and nurse anesthesia run in Henderson, NV and are already in the Nevada data. **The excluded schools
  produced about 56% of Utah's 2025 first-time NCLEX-RN takers (2,424 of 4,364; Nightingale alone 1,366).** Also left
  out: LPN programs, MSN education/leadership/informatics tracks, post-master's DNPs and certificates, PhDs.
- **Bridges:** USU's Tooele/Uintah Basin associate, Weber's PN-to-RN, Snow's LPN-to-RN and SLCC's LPN-to-RN Advanced
  Placement (LPN only). Utah Tech's AASN (admits only LPNs, paramedics and military medics) and SUU's Health Professional
  to BSN (LPNs, paramedics, respiratory therapists, athletic trainers, military medics) are tagged `lpn_or_paramedic`.
  UVU admits LPNs into the 3rd semester of its ASN (noted on the record, not a separate program).
- **Agreements:** 8 — SLCC → U of U RN-BS Express Pathway (dual enrollment), SLCC → WGU RN-to-BSN guaranteed admission,
  and same-school ADN → RN-to-BSN continuations at USU, Weber, Utah Tech and UVU.
- **Spot check (2026-11-16):** Westminster's DNP nurse anesthesia (3 years / 9 semesters, applications July 1-Sept 15,
  2026, May 17, 2027 start, COA approval Jan 2022; $1,640 x 90 credits = $147,600 in the 2026-27 graduate catalog), SUU's
  BSN (4 semesters, no entrance exam, 3.0 GPA, Feb 3, 2027 deadline, CCNE) and Snow's ADN (3.0 GPA with 2.80-2.99
  petition, Jan 1-Mar 1 / Jul 1-Sept 1 windows, Utah CNA, ACEN) matched. Snow's "four semesters" is on snow.edu/asn,
  not the application packet; now cited in the note. An agent note quoting a search snippet (Westminster deposit
  timing) was removed.
- **Known gaps:** Utah Tech's and UVU's online catalogs refused connections (credit totals unconfirmed; UVU ASN length
  from a catalog excerpt); SLCC's catalog returned 403 (LPN bridge length null). UVU's RN-to-BSN cost and several minimum
  GPAs aren't published. U of U's prerequisite course codes and DNP GPA minimums aren't published. Weber's DNP costs are
  published only as ranges (null). Page conflicts (U of U BSN deadline Jan 31 vs Feb 1, Westminster BSN per-credit rates,
  SLCC cohort size, BYU credit cap and FNP experience, WGU e-book fee, Snow bridge GPA) are in the program notes.
- **Tuition (`UT.tuition`, added 2026-11-16):** 10 of 12 schools, College Scorecard 2025-26. Utah's public colleges
  charge one statewide resident rate (SLCC's 2026-27 rate table has only resident and non-resident rows), so all are
  labeled "in-state". Overrides: U of U → 230764, Weber State → 230782. Left out: BYU (two-tier Latter-day Saint /
  non-member tuition, as with BYU-Idaho) and Roseman's South Jordan campus (no separate Scorecard record; name matching
  picked a different school). WGU is included here (its home campus is in Salt Lake City).
- **Refresh:** re-read DOPL's NCLEX table each January (it also shows the current year by quarter).

# Data sources (schools page — Montana, added 2026-11-16)

Montana: **14 schools / 26 programs / 2 transfer agreements** in `data/schools/mt.js` (verified 2026-11-16), built with
docs/ADD_A_STATE.md: every fact from the school's own site, unknowns left `null`.

- **Master roster:** Montana Board of Nursing "Montana Approved Professional Nursing Education Programs"
  (boards.bsd.dli.mt.gov/nursing/approved-nur-programs.pdf, dated 9/11/2026; an older 8/1/2026 copy sits at
  /_docs/nur/approved-nur-programs.pdf). 15 RN programs, all public, tribal or private nonprofit — Montana has no
  for-profit RN program. Included: the two-year colleges (City College at MSU Billings, Great Falls College MSU, Helena
  College, Missoula College, Flathead Valley, Miles), the tribal colleges (Aaniiih Nakoda ASN, Blackfeet BSN, Salish
  Kootenai BSN — typed "community college" on the site), MSU Bozeman (BSN at Bozeman, Billings, Great Falls, Kalispell and
  Missoula; accelerated BSN; DNP FNP, PMHNP and nurse-midwifery), MSU-Northern (ASN + RN-to-BSN), Montana Tech (BSN),
  Carroll College (BSN + 15-month accelerated track = the roster's "BAN") and Touro University Montana (new BSN, board
  "Phase II approved in 2026 (may enroll)", first cohort January 2027; new RN-to-BS from Fall 2027), plus MSU Billings'
  online RN-to-BSN (filed under City College).
- **NCLEX-RN pass rates:** the board's "Registered Nursing NCLEX Pass Rates per Calendar Year" table
  (boards.bsd.dli.mt.gov/_docs/nur/new_nclex_rn.pdf, 2021-2025, one row per school; 2023-2025 used). Cross-check: per-program
  takers add up exactly to the state's first-time takers in 2023 (603, 91.71%) and 2025 (572, 90.73%); in 2024 the rows
  add to 688 against the board's 689 (one taker isn't in any program row; the rates match to within rounding). MSU Bozeman
  reports one figure for all campuses and both BSN tracks; Carroll one for both tracks. Aaniiih Nakoda had no takers in
  2025 and Salish Kootenai none before 2024 (those years are left out). Blackfeet's figures are tiny (2-3 takers a year).
- **Excluded:** University of Providence (Great Falls) — its trustees voted on Oct 27, 2026 to close the university at the
  end of 2026-27 (last day of instruction Aug 20, 2027); the board roster still shows it approved through 2036. It produced
  30 of Montana's 572 first-time NCLEX-RN takers in 2025. Also left out: LPN-only certificates (Bitterroot College, City
  College, FVCC, Great Falls, Helena, Williston State's Montana site), MSU's Master of Nursing (not APRN), post-master's DNP
  and post-graduate PMHNP certificate. Montana has **no nurse anesthesia (CRNA) program** (Gonzaga's Spokane program uses a
  Montana clinical site; it is already in the Washington data).
- **Bridges:** Missoula College's distance LPN-to-RN Bridge (Montana LPN + 2,000 work hours), Miles CC's LPN to RN
  Completion and Aaniiih Nakoda's LPN advanced placement (`bridge_from: "lpn"`). The other ASNs admit new students directly
  and take LPNs through the same application (course credit noted on each card).
- **Agreements:** 2 — same-school ADN → RN-to-BSN at MSU-Northern and City College/MSU Billings (2+1 concurrent option).
  Dropped: FVCC → Montana Tech "Digger Connect" (a 2022 news release; Montana Tech's current site lists no RN-to-BSN), and
  Great Falls College's mentions of MSU-Northern and MSU Billings (the page says only that students are "recruited and
  welcomed" — not a documented partnership). Miles CC's "RN-BSN Pathways" page lists options but names no agreement.
- **Accreditation flags shown on the cards:** Blackfeet's BSN is on CONDITIONAL board approval through 2026 and not
  nationally accredited (board stipulation; decision due by Feb 2027). Great Falls College's ASN is an ACEN candidate
  (since Aug 2025). Touro's BSN is not yet accredited (the board roster lists CCNE; Touro says it is pursuing it). MSU's
  nurse-midwifery has ACME pre-accreditation.
- **Spot check (2026-11-16):** Montana Tech BSN (Nov 1-Dec 1, 2026 window, TEAS 68%, 60% GPA / 40% TEAS ranking, decisions
  by Dec 28), Helena College ASRN (four consecutive semesters, TEAS 70%, 2.75 GPA, 58 points, up to 20 a semester, Nov 2,
  2026 deadline, ACEN) and MSU's DNP FNP (82 credits, 3 or 4 years, 765 clinical hours, Sept 15-Dec 15 portal, 3.0 GPA
  preferred, applicants in MT/UT/WY/ID/CO/AK, CCNE) matched the cited pages.
- **Known gaps:** the catalogs of MSU, MSU-Northern, MSU Billings, Great Falls College and UM refused connections, so some
  credit totals and course codes are null. Aaniiih Nakoda's cost and entrance exam aren't published; Miles CC's LPN bridge
  length isn't published; Touro's RN-to-BS length/cost aren't published yet; Missoula's bridge cost isn't published.
  Page conflicts (Great Falls class size 25 vs 30, FVCC accreditation dates, MSU-Northern deadline June 10 vs 15, Montana
  Tech application window, Salish Kootenai prerequisite grades, Carroll's paused 2026 accelerated cohort) are in the notes.
- **Tuition (`MT.tuition`, added 2026-11-16):** 12 of 14 schools, College Scorecard 2025-26. Flathead Valley and Miles are
  locally governed district colleges ("in-district"); the Montana University System two-year colleges and the tribal
  colleges are "in-state". Overrides: MSU Bozeman → 180461, Montana Tech → 180416, MSU-Northern → 180522. Left out:
  Missoula College (no separate Scorecard record; the University of Montana's rate would overstate it) and Touro University
  Montana (no record yet).
- **Refresh:** re-read the board's NCLEX table each spring and the roster after board meetings (it is re-issued a few
  times a year).


# Data sources (schools page — Wyoming, added 2026-11-17)

Wyoming: **8 schools / 16 programs / 7 transfer agreements** in `data/schools/wy.js` (verified 2026-11-17), built with
docs/ADD_A_STATE.md: every fact from the school's own site, unknowns left `null`.

- **Master roster:** Wyoming State Board of Nursing "List of Wyoming Nursing Education Programs" (wsbn.wyo.gov/education,
  read 2026-11-17) and its 2025 Annual Nursing Education Report (same page): nine RN programs at eight schools, all public —
  Casper College, Central Wyoming College (Riverton; also runs a Jackson site), Eastern Wyoming College (Douglas/Torrington),
  Laramie County CC (Cheyenne), Northern Wyoming Community College District (Sheridan + Gillette), Northwest College
  (Powell), Western Wyoming CC (Rock Springs) and the University of Wyoming (Basic BSN + the accelerated "BRAN"/BRAND
  program). Wyoming has **no for-profit RN program, and no nurse anesthesia or nurse-midwifery program**.
- **NCLEX-RN pass rates:** the board's quarterly "NCLEX Statistics, First-time Test Takers" PDFs for 2023, 2024 and 2025
  (Google Drive files linked from wsbn.wyo.gov/education; the 2026 file, as of 10/12/2026, was read but not used — the year
  isn't finished). Calendar-year totals per program; UW's Basic and Accelerated programs are reported separately.
  Cross-check: 2024 per-program totals add up exactly to the state total (309 of 326). 2025 rows add to 277/305 against the
  state's 276/304 — Western Wyoming's yearly row (28/29) is one taker more than its own quarters (27/28); the board's row is
  used. 2023 has table errors: Northwest College's RN yearly row (11/12) equals its PN quarters, so the sum of its RN
  quarters (33/37) is used and the card says so; Central Wyoming (26/26 vs 29/29 by quarter) and UW Basic (46/46 vs 47/47)
  are 100% either way and the yearly rows are used. Also, the 2025 file's April-June state RN and PN totals are swapped.
- **Excluded:** nothing on the roster. Left out by scope: PN certificates (Casper, LCCC incl. PN-Hybrid, NWCCD, Northwest,
  Western), UW's MS nurse educator/leader tracks, PhD and post-graduate certificates.
- **Bridges:** Casper College's LPN advanced placement (third semester) and Central Wyoming's LPN to RN Completion
  (`bridge_from: "lpn"`). LCCC's LPN Advanced Placement and Northwest College's midpoint entry are also flagged "lpn": they
  admit LPNs plus nursing re-entry/transfer students, never brand-new students (noted on the cards). Eastern and Western
  Wyoming have no LPN entry.
- **Agreements:** 7 — each college ADN → UW's online BSN Completion through **ReNEW** (Revolutionizing Nursing Education in
  Wyoming, a shared statewide curriculum; students can take UW courses while still in the ADN). Each is cited from the
  college's own page or handbook; UW's 2026-27 ReNEW transfer guide lists all seven too (UW's ReNEW page returned an error).
- **Spot check (2026-11-17):** Western Wyoming ADN (Jan-Mar 31 window, TEAS Proficient, 2.5 GPA, 40 a year, hybrid, ACEN),
  UW Basic BSN non-freshman admission (HESI A2 75% English/Science/Math, 2.75 pre-clinical GPA, Jan 15 to last Thursday of
  March, holistic review) and UW DNP FNP (3.0 GPA, WY/multistate RN license by May 1, July 1 open / first Friday of October
  priority, $500 seat fee, virtual interview) matched the cited pages.
- **Known gaps / owner attention:** Gillette College is now its own district (HLC candidate) but its nursing still runs
  under Northern Wyoming's board approval and ACEN accreditation — split it out if Gillette gets its own approval. Eastern
  Wyoming's 2025 board pass rate (8 of 11, 72.7%) is below the board's 80% threshold. UW's BRAND and BSN Completion costs are
  null (UW lists a $187 campus and a $215 online per-credit rate but doesn't say which applies). Catalogs at Sheridan,
  Western and Eastern refused automated reading (some minimum grades null); LCCC's catalog had a certificate error. Page
  conflicts (LCCC format and math prerequisite, Casper GPA 2.5 vs 2.8 and prerequisites, Northwest portal date, BRAND
  10 vs 11 prerequisites, UW DNP out-of-state clinical sites) are in the notes.
- **Tuition (`WY.tuition`, added 2026-11-17):** all 8 schools, College Scorecard 2025-26. Wyoming's community colleges charge
  one statewide resident rate set by the Wyoming Community College Commission (Central, Eastern and Western Wyoming
  each list $112/credit tuition for 2026-27), so they are labeled "in-state", not in-district. Override: University of Wyoming → 240727.
- **Refresh:** the board updates its NCLEX PDF quarterly; re-read the 2026 file each spring for the full year.

# Data sources (schools page — New Mexico, added 2026-11-17)

New Mexico: **22 schools / 40 programs / 14 transfer agreements** in `data/schools/nm.js` (verified 2026-11-17), built with
docs/ADD_A_STATE.md: every fact from the school's own site, unknowns left `null`.

- **Master roster:** New Mexico Board of Nursing "NMBON approved nursing education programs" (files.bon.nm.gov/WebDocs, linked
  from bon.nm.gov/approval-accreditation; PDF printed 2026-07-20). It lists approval status, expiry, accreditation and the
  board's average program cost for every PN, ADN and BSN program. Included: every public or nonprofit RN program on it —
  CNM, Clovis, ENMU-Roswell, Luna, Mesalands (new), Navajo Technical University (new, tribal; typed community college as in
  Montana), New Mexico Junior College, NMSU (Las Cruces, with Alamogordo and Grants partner sites), NMSU-Alamogordo, NMSU Doña
  Ana, Northern New Mexico College (typed public university: a regional four-year college), San Juan, Santa Fe CC, Southeast
  New Mexico College, UNM College of Nursing, UNM-Taos, UNM-Gallup, UNM-Valencia, Western New Mexico University — plus
  Grand Canyon University's Albuquerque site (labeled, as in Arizona: its nonprofit status is contested). Added for their
  RN-to-BSN / graduate programs: Eastern New Mexico University (Portales; online RN-to-BSN only) and New Mexico Highlands
  University (RN-to-BSN, MSN FNP).
- **NCLEX-RN pass rates:** the board's "NCLEX Pass Rates" PDF ("End of Year 2025", dated 2.23.26; files.bon.nm.gov/WebDocs),
  first-time takers by calendar year 2021-2025; 2023-2025 are stored. UNM's BSN is reported per site (Albuquerque plus the
  NMNEC dual-degree sites at CNM, San Juan, Santa Fe, UNM-Gallup, UNM-Taos and UNM-Valencia) and stored by campus.
  **Cross-check:** the table has no statewide total, so the per-program sum could not be checked; instead every stored rate was
  recomputed from the board's passed/tested counts and matches its printed percentage. Southeast New Mexico College's 2025
  row gives a rate (92.86%) but no counts, so it is stored without a tested number. Rows marked "Pending 2026" (Mesalands,
  Navajo Tech, NMSU-Alamogordo, GCU, UNM-Taos ADN, NMJC's UNM BSN site, WNMU ADN) have no figure. The table also shows an
  ENMU BSN through 2024; ENMU's site has no pre-licensure BSN today (its BSN is for RNs only), so that row isn't used.
- **Excluded:** private for-profit Brookline College (Unitek), Carrington College and Pima Medical Institute; out-of-state
  programs approved only for clinical placements or still pending (Western Governors University, Edgewood University WI,
  Joyce University UT — Joyce is also for-profit). Western NM University's post-master's FNP certificate (requires an MSN
  first — not an entry route, as with Fresno State's certificates). Out of scope: PN certificates, MSN education/leadership,
  post-graduate certificates, PhD. UNM has no nurse anesthesia program (its School of Medicine anesthesia master's trains
  anesthesiologist assistants); NMSU's DNP Nurse Anesthesiology (COA initial accreditation, 2023) is the state's only CRNA
  program.
- **Bridges:** CNM's LPN to RN Mobility, NMSU Doña Ana's LPN-to-RN advanced placement, Clovis's LPN direct entry to Level III
  and NMJC's new LPN-to-RN Accelerated Pathway (`bridge_from: "lpn"`). The PN-ADN ladders at Clovis, Northern NM and SENMC
  admit brand-new students at level 1, so they are ordinary ADNs.
- **Agreements:** 14. New Mexico's signature route is **NMNEC** (New Mexico Nursing Education Consortium): a shared
  curriculum where students at CNM, San Juan, Santa Fe CC, UNM-Gallup, UNM-Taos and UNM-Valencia co-enroll in UNM's BSN and
  finish with an associate degree and a UNM BSN (agreements to `unm-bsn`; CNM's LPN entry too). Others: Clovis (ADN and LPN
  entry) and ENMU-Roswell → ENMU RN-to-BSN; SFCC and Luna → NMHU RN-to-BSN (NMHU's articulation pages); NNMC ADN → its own
  RN-to-BSN; NMHU RN-to-BSN → MSN FNP.
- **Spot check (2026-11-17):** NMJC ADN (TEAS 58.7% adjusted total plus section cut scores, 2.75 prerequisite GPA, May 20
  deadline, holistic selection; $40/credit in-district Fall 2026 from its cost sheet), NMSU BSN (HESI A2 75% per section and
  composite, 2.75 prerequisite GPA, April 1 fall / Sept 1 spring, 40/50/5/3/2 ranking, cohorts 64/64/24/8, CCNE) and UNM
  Post-Bachelor's DNP FNP (3 years, 825 clinical hours, Aug 15 / Dec 1 / Apr 1, one year RN experience; the $49,698.40
  resident total for 2026-27 is on UNM's tuition page, now cited in the note) matched the cited pages.
- **Known gaps / owner attention:** UNM-Valencia's ADN is on "Full Approval with warning" and its board pass rates are low
  (2025: 8 of 15; its UNM BSN site 1 of 5); UNM-Gallup's 2025 rate was 9 of 14 and its UNM BSN site 1 of 4. Luna's own page
  says "full approval with warning" although the roster says full approval. Navajo Tech's dates conflict (roster: first class
  graduates Fall 2026; NTU page: first cohort starts Spring 2027). NMSU-Alamogordo's handbook still says initial approval /
  ACEN candidate. Mesalands' site loads by JavaScript, so its prerequisites, GPA and exam are null. CNM, SFCC and NNMC catalogs
  returned 403 (some minimum grades null); NMSU's catalog had a certificate error. NMJC's UNM BSN site (board: pending 2026) and
  an ENMU "NMJC AAS to BSN" pathway (behind a login) couldn't be confirmed, so no agreement was added. NMSU Doña Ana and
  Alamogordo publish no path into NMSU's BSN. Western NM's ADN (board: pending 2026) isn't on WNMU's site yet.
- **Tuition (`NM.tuition`, added 2026-11-17):** 21 of 22 schools, College Scorecard 2025-26. New Mexico's two-year colleges
  charge an in-district rate (the NM Higher Education Department's FY26 tuition table labels their resident rate "In District";
  NMSU's community-college rate sheet, CNM, Luna and Clovis show separate out-of-district rates), so they are labeled
  "in-district" — except San Juan College (one New Mexico resident rate) and Navajo Tech (tribal, one rate), labeled
  "in-state" like the universities and Northern NM College. Overrides: UNM main 187985, NMSU main 188030, NMSU Doña Ana
  187620, ENMU main 187648, UNM-Taos 188225, UNM-Gallup 187958, UNM-Valencia 188049. GCU's Albuquerque site skipped (its
  federal record is the Arizona campus).
- **Refresh:** the board updates its NCLEX PDF early each year; re-read it each spring for 2026.

# Data sources (schools page — Alaska, added 2026-11-18)

Alaska: **2 schools / 8 programs / 1 transfer agreement** in `data/schools/ak.js` (verified 2026-11-18), built with
docs/ADD_A_STATE.md: every fact from the school's own site, unknowns left `null`.

- **Master roster:** the Alaska Board of Nursing's web pages (commerce.alaska.gov, Board of Nursing) sit behind bot
  protection ("enable JS" captcha wall), so they were not read. The board's own meeting PDFs on the same site download
  normally and serve as the roster: the NCSBN Education Program Summary and NCLEX report in the **January 2026 meeting
  book** (Portals/5/pub/Archive26/BoardMeetings/2026_Jan_BON_Meeting Book.pdf) and the annual school reports in the
  **November 2025 meeting book** (NURboardbook_2025_11.pdf) name every board-approved program: UAA AAS, UAA BSN, Charter
  College ADN, Alaska Pacific University ADN and the LPN programs (APU, UAF Community & Technical College). The board's
  August 2026 minutes list the same RN programs with FY2026 pass rates. Included: **University of Alaska Anchorage** (AAS at
  12 distance sites — Bethel, Dillingham, Homer, Juneau, Kenai, Ketchikan, Kodiak, Kotzebue, Nome, Petersburg, Sitka, Valdez;
  BSN at Anchorage, Fairbanks with UAF CTC, and Mat-Su; online RN to BS; MS Family NP and Psychiatric-Mental Health NP) and
  **Alaska Pacific University** (ADN in Anchorage and Utqiagvik, LPN-to-RN bridge, RN-to-BSN).
- **NCLEX-RN pass rates:** the board's "NCLEX pass rates 4 year trends" chart (calendar years 2022-2025) in the January
  2026 meeting book; 2023-2025 are stored. The chart prints rates only (no counts), so cards show no "tested" number. The
  page is a rotated chart; each label was matched to its program and year by its position on the page (four bars per
  program, 2022 to 2025). UAA AAS 83% / 94% / 73%, UAA BSN 87% / 89% / 78%, APU ADN 60% / 100% / 86% (2023 / 2024 / 2025).
  **Cross-check:** the chart has no statewide total; as a sanity check, the board's Q4 2025 NCSBN table in the same book and
  its FY2026 figures in the August 2026 minutes (APU ADN 81%, UAA ADN 76%, UAA BS 96%) are in line with the chart. UAA's own
  annual report (April-March years, with counts: AAS 56 of 62 and BSN 92 of 109 in Apr 2024-Mar 2025) is a different
  period and isn't stored.
- **Excluded:** Charter College (Anchorage; AAS in Nursing, ACEN) — private for-profit per College Navigator (unit 102845).
  Out of scope: LPN certificates (APU, UAF CTC, AVTEC, Charter's new LPN), UAF's AS Nursing Foundations and UAS's pre-nursing
  certificate (they feed UAA programs and lead to no license themselves), UAA's DNP (post-master's, APRNs only), its FNP and
  PMHNP graduate certificates (require a graduate nursing degree) and its leadership/education tracks. Alaska has no
  accelerated BSN, direct-entry master's, CRNA, midwifery or CNS program.
- **Bridges:** APU's LPN to RN (`bridge_from: "lpn"`; Alaska LPN license required, 9 credits granted). UAA's AAS takes no LPN
  credit (per its 2026-27 handbook).
- **Agreements:** 1 — UAA AAS → UAA RN to BS (its "direct articulation option" for associate-degree RNs, up to 42 credits for
  the license). No documented APU → UAA path. APU's RN-to-BSN and UAA's MS programs admit any qualified RN (open entry).
- **Spot check (2026-11-18):** UAA AAS (TEAS 58.7 + Kira, 2.0 prerequisite GPA, Fall 2027 window mid-Jan to March 22, 2027,
  scored selection), UAA BSN (TEAS 58.7 + Kira, 3.0 prerequisite GPA, March 22, 2027, sites Anchorage/Fairbanks/Mat-Su) and
  UAA MS FNP/PMHNP (BSN from ACEN/CCNE program, 3.0 GPA, one year RN experience, Alaska RN license, opens Nov 1, 2026,
  priority Jan 4 / final Feb 1, 2027, Kira, three references) matched the cited pages. APU's cost was restated as its yearly
  undergraduate tuition ($20,960 = two $10,480 flat-rate semesters, 2026-27 cost of attendance page, now cited) so the page
  doesn't read a per-semester figure as a whole-program price.
- **Known gaps / owner attention:** UAA's AAS board pass rate fell to 73% in 2025 and the BSN to 78% (below the board's 80%
  standard; the board said in January 2026 it sends letters of concern for yearly rates under 80%). UAA's catalog
  (catalog.uaa.alaska.edu) refused every connection, so the AAS 72-credit total and some minimum grades rest on UAA's program
  pages or are null. UAA's BSN page lists Spring 2027 sites but no spring deadline (noted "check with the school"). The board's
  2024-25 report lists AAS sites in Anchorage and Mat-Su, but UAA's current pages say the AAS isn't offered there; UAA's
  current list is used. APU's catalog and /programs/ pages returned 403, so most APU prerequisite codes and the bridge and
  RN-to-BSN lengths are null; APU's most recent ACEN decision is initial accreditation (continuing-accreditation visit Sept
  2026). APU's Utqiagvik ADN site is confirmed only by the board report and a search snippet.
- **Tuition (`AK.tuition`, added 2026-11-18):** both schools, College Scorecard 2025-26 (UAA 102553, APU 102669), labeled
  "in-state" (no community-college districts in Alaska).
- **Refresh:** each January meeting book carries the board's calendar-year NCLEX chart; re-read it each year.


# Data sources (schools page — Hawaii, added 2026-11-18)

Hawaii: **8 schools / 33 programs / 8 transfer agreements** in `data/schools/hi.js` (verified 2026-11-18), built with
docs/ADD_A_STATE.md: every fact from the school's own site, unknowns left `null`.

- **Master roster:** Hawaii Board of Nursing "Recognized Schools of Nursing" (cca.hawaii.gov/pvl/hawaii-nursing-programs →
  Hawaii-Schools-of-Nursing-as-of-022026.pdf, last updated February 2026): Chaminade, Hawaiʻi Pacific University, UH Hilo,
  UH Mānoa, Hawaiʻi CC, Kapiʻolani CC, Kauaʻi CC and UH Maui College. All eight are public or private nonprofit and all are
  included. The PDFs carry an owner-password (no open password); text was extracted with pdftotext.
- **NCLEX-RN pass rates:** the board's "NCLEX Pass Rates for 2025" (HI_Nursing_Report_Jan_Dec_25.pdf, NCSBN/Pearson VUE
  program report, Jan-Dec 2025, report date April 1, 2026). Stored: US-educated first-time candidates per program code.
  **Only 2025 is stored** — the board's page links only the latest year and no 2023/2024 report was found on its site.
  Chaminade BS 98/105 (93.3%), HPU BS 76/99 (76.8%), UH Hilo BS 27/34 (79.4%), UH Mānoa BS 42/42 (100%), UH Mānoa MEPN/GEPN
  41/41 (100%), Hawaiʻi CC ADN 41/49 (83.7%), Kapiʻolani CC ADN 46/48 (95.8%), Kauaʻi CC ADN 17/17 (100%), Maui CC ADN 33/39
  (84.6%). **Cross-check:** the report has no statewide total line (it is itself the full list of Hawaii program codes, plus
  "closed program", equivalency and re-entry rows, which aren't schools). **Which UH BS row is which:** the report labels
  both US37500200 and US37505600 "University of Hawaii - BS". UH Mānoa's own fast-facts page reports a 100% first-time rate
  for its BS in calendar 2025, which matches only US37505600 (42/42), so that row is Mānoa and US37500200 (27/34) is Hilo
  (Hilo admits about 40 a year — 30 Hilo + 10 Waiʻanae — consistent with 34 takers). UH Hilo publishes no rate of its own to
  confirm. Hawaiʻi CC's and UH Hilo's single board figures cover all of their sites (labeled "one board figure").
- **Excluded / left out:** no for-profit RN programs are on the board's roster. HPU's HM-to-BSN (military hospital corpsmen
  only — the site has no bridge type for corpsmen, and showing it to all starters would mislead); HPU's on-campus MSN and
  adult-gero NP certificate (closed on the 2026-27 tuition schedule); UH Maui College's general ASN (not admitting — its
  apply page offers only the new BSN and CNA-to-PN); UH Mānoa's MS Advanced Population Health (not APRN), nursing education
  MS/certificate (not admitting) and post-master's DNP; Chaminade's post-graduate NP certificates and DNP Executive Leader;
  UH Hilo's MSN-to-DNP; all LPN-only certificates. Hawaii has no CRNA or nurse-midwifery program (searches found none).
- **Bridges:** five LPN-only programs (`bridge_from: "lpn"`): Kapiʻolani CC LPN-RN Transition, Kauaʻi CC LPN-to-RN Transition,
  Hawaiʻi CC LPN to AS-NURS (Hilo only, offered when budget/staff allow), UH Maui College LPN-to-ASN (its menu says "coming
  soon" but a Nov 15, 2026 application is open — noted "check with the school"), HPU LPN/LVN-to-BSN.
- **Agreements:** 8 articulations, all community-college ADN → UH RN-to-BS through the UH nursing consortium (Hawaiʻi
  Statewide Nursing Consortium curriculum): Kapiʻolani ADN and LPN-RN → UH Mānoa and UH Hilo (the college's own transfer
  checklists), Kauaʻi → UH Mānoa, Hawaiʻi CC → UH Hilo and UH Mānoa, UH Maui → UH Mānoa. Duplicate copies found by two agents
  were merged. Chaminade and HPU document no community-college agreements.
- **Spot check (2026-11-18):** Hawaiʻi CC ADN (TEAS Proficient 58.7%, 2.0 GPA, Nov 1–Jan 15 window; 2026-27 admissions PDF),
  UH Hilo BSN (2.7 cumulative / 3.0 natural-science GPA, TEAS 70%, Nov 1 deadline, 30 Hilo + 10 Waiʻanae) and HPU online MSN
  FNP (45 credits, 624 clinical hours, $1,156/credit = $52,020, 3.0 GPA preferred, Dec 18, 2026 deadline for the Jan 11, 2027
  start, CCNE) matched the cited pages.
- **Known gaps / owner attention:** **HPU's graduate NP programs are under a CCNE show-cause directive** (July 8, 2026;
  clinical placements and course sequencing; site visit Nov 9-11, 2026; report due March 1, 2027) — stated on every HPU
  graduate card. HPU's 2025 board pass rate was 76.8% and UH Hilo's 79.4%. **UH Maui College's BSN** is new (first cohort Fall
  2026, no NCLEX results yet) and its ACEN candidacy notice says it "expires on 11/5/2026" — recheck its status. UH Hilo's
  BSN accreditation is stated as CCNE on the department page but ACEN in the 2026-27 catalog (both shown, "check with the
  school"). Kauaʻi CC's enroll page still shows a 2025 deadline. Chaminade's BSN cost is the 2027-28 rate (the only one its
  cost page now shows); its "Accelerated Track" page returned a server error, so no accelerated BSN record. UH Mānoa's
  graduate/RN-to-BS per-credit costs are Outreach College rates the program pages don't name explicitly (noted).
- **Tuition (`HI.tuition`, added 2026-11-18):** all 8 schools, College Scorecard 2025-26 (UH Mānoa mapped by hand to
  141574). UH community colleges are labeled "in-state" (one statewide UH rate, no local districts).
- **Refresh:** the board posts each calendar year's NCLEX report around April; keep earlier years when re-pulling so cards
  build up to three years.


# Data sources (schools page — North Dakota, added 2026-11-19)

North Dakota: **11 schools / 30 programs / 25 transfer agreements** in `data/schools/nd.js` (verified 2026-11-19), built with
docs/ADD_A_STATE.md: every fact from the school's own site, unknowns left `null`.

- **Master roster:** North Dakota Board of Nursing "Approved Nursing Programs" (ndbon.org/academic/nursing-programs, no
  revision date; © 2026 page, shows approvals into 2026), cross-checked with the board's FY2024-25 Nursing Education Annual
  Report (published May 2026). RN programs: Dakota Nursing Program consortium AAS at Bismarck State, Dakota College at
  Bottineau, Lake Region State and Williston State; NDSCS AAS; University of Jamestown ASN (Fargo, initial approval) and
  Direct-Entry MSN (Fargo, continued initial approval to July 2027); BSNs at Dickinson State, Minot State, NDSU (Fargo and NDSU
  Nursing at Sanford Health, Bismarck), Rasmussen, Jamestown, University of Mary and UND; APRN programs at NDSU and University of
  Mary (DNP FNP) and UND (MS/DNP FNP and PMHNP, DNP nurse anesthesia).
- **NCLEX-RN pass rates:** the board's Nursing Education Annual Reports for FY2022-23, FY2023-24 and FY2024-25 (fiscal years
  July-June; stored as "2022-23" etc. so cards show the fiscal year), first-time candidates per institution. **Cross-check:** the
  per-program rows (including the excluded Rasmussen) add up exactly to the board's totals: FY2022-23 684 tested / 631 passed,
  FY2023-24 621 / 602, FY2024-25 578 / 534 (92.38%). The board gives one figure per school, so NDSU's covers Fargo + Bismarck and
  all BSN tracks, and University of Mary's covers all its BSN tracks. **NDSCS FY2024-25:** the board's table prints 81.82% but its
  own counts are 27 of 31 (87.1%); the stored rate is calculated from the counts (noted on the card). Dickinson State's figures come
  from its earlier LPN-to-BSN completion (noted on the card). Jamestown's ASN and DEMSN are new (no graduates yet).
- **Excluded:** **Rasmussen University** (Fargo BSN/ABSN) — private for-profit (part of American Public University System /
  American Public Education, Inc., as the board's page itself says); it was 17 of 578 FY2024-25 first-time takers (about 3%).
  **UND adult-gerontology acute care NP** (MS and DNP, announced July 2026) — not on the board's APRN list yet and no admission date
  published; add it once it admits. UND's adult-gerontology primary care NP (no longer listed / not taking applications). NDSCS's
  Associate in Science in Nursing (phased out, stopped admitting Fall 2025). Dickinson State's old LPN-to-BSN completion (teach-out)
  and an RN-to-BSN DSU no longer lists. Sitting Bull College (PN only), all PN certificates, post-graduate certificates. Out-of-state
  articulation partners (Mayville State is in ND but has no RN program on the roster; Northland CTC and MSU Moorhead are in Minnesota).
- **Dakota Nursing Program:** the AAS RN is "Year Two" of a 1+1 ladder. New students start in the consortium's PN certificate year
  and move up; outside LPNs (and Lake Region's paramedic-to-nurse bridge completers) enter Year Two directly. The four records have
  no `bridge_from` because new students can enter through the PN year; the cards describe both routes. Williston's sites include
  Sidney, Montana. Bismarck State and Lake Region describe their ACEN status as "initial" accreditation — confirm the current term.
- **Bridges:** three LPN-only programs (`bridge_from: "lpn"`): NDSCS LPN-to-RN AAS, NDSU LPN-to-BSN, University of Mary LPN-to-BSN.
- **Agreements (25):** Minot State guaranteed-admission/articulation agreements with Dakota College at Bottineau, Lake Region,
  Bismarck State, Williston State and NDSCS (the NDSCS agreement PDF returned 404, so its terms aren't shown); NDSU RN-to-BSN
  agreements with Williston State and NDSCS (2.75 nursing GPA; the WSC one says it ended 04/18/2026 — check renewal); the Williston
  State → University of Mary agreement (2023-2028); NDSU's direct BSN → DNP FNP entry; NDSU's reserved FNP seats for Dickinson State
  BSN graduates (June 2026). **Weakest evidence:** the consortium colleges → NDSU / Jamestown / University of Mary / UND links come
  only from the Dakota Nursing Program's "Articulation Partner Colleges" page (no agreement documents). Dropped: Williston State →
  Dickinson State (DSU no longer lists an RN-to-BSN); UND's 2+2 plans (they lead into the pre-licensure BSN, not from the ADN).
- **Spot check (2026-11-19):** Minot State BSN (TEAS Proficient, 2.8 support-course GPA, 27-point ranking, Sept 15 / Feb 1
  deadlines), University of Mary BSN-to-DNP FNP (as little as 2.7 years, $685/credit, 2.75 GPA, next start 9/6/2027, CCNE) and the
  Dakota Nursing Program AAS entry rules (current PN/paramedic-bridge students or licensed LPNs, 92% ATI PN Predictor, 2.50
  cumulative / 2.75 nursing GPA) matched the cited pages.
- **Known gaps / owner attention:** **UND's costs are all null** (its tuition table is interactive and couldn't be read; the school-wide
  Scorecard figure fills in). NDSU's program overview, accelerated BSN, RN-to-BSN and DNP pages returned 403, so those facts come from
  NDSU's 2025-26 handbooks and admission pages; NDSU's DNP handbook says CCNE accreditation runs "until June 30, 2026" (renewal not
  confirmed). University of Mary's catalog and accelerated-BSN page returned 403 (GPA/exam/prerequisites null; ABSN length and
  deadline from the page's search-indexed text, confirmed by its 2024-25 handbook). NDSCS's nursing pages returned 403 (facts from its
  catalog; entrance exam not named; catalog deadlines conflict with a "no deadline" line on the web page). Jamestown's own pages
  disagree on the new ASN's accreditation (CNEA pre-accreditation vs initial) and on ASN/DEMSN GPA (3.0 vs 2.5/2.85); the DEMSN is
  not yet accredited (pursuing CCNE). Dickinson State's new traditional BSN (launching fall 2026 after the 2024 faculty resignations;
  ACEN removed its "good cause" status Sept 2025) publishes no prerequisites, GPA or exam yet.
- **Tuition (`ND.tuition`, added 2026-11-19):** all 11 schools, College Scorecard 2025-26 (NDSU mapped to 200332, main campus).
  North Dakota's two-year colleges are part of the North Dakota University System with one statewide resident rate (no local
  districts), so they're labeled "in-state".
- **Refresh:** the board posts each fiscal year's annual education report in spring (FY2024-25 appeared May 2026); add the new year
  and keep the last three.


# Data sources (schools page — South Dakota, added 2026-11-19)

South Dakota: **12 schools / 32 programs / 9 transfer agreements** in `data/schools/sd.js` (verified 2026-11-19), built with
docs/ADD_A_STATE.md: every fact from the school's own site, unknowns left `null`.

- **Master roster:** South Dakota Board of Nursing "Board Approved Nursing Programs" (sdbon.org/education/ApprovedNursingEducationPrograms.asp,
  page updated 10/9/2026), cross-checked with the approval tables in the board's 2025 Annual Nursing Education Report (status as of
  February 2026; sdbon.org/userfiles/files/AnnualEducationReport2026.pdf, linked from sdbon.org/NursingWorkforce/Reports.asp).
  Associate degree RN: Lake Area Tech, Mitchell Tech, Southeast Tech, Western Dakota Tech, Oglala Lakota College, Dakota Wesleyan
  (new, interim approval). Baccalaureate: Augustana, Dakota Wesleyan, Mount Marty, Northern State (new, interim), SDSU, University of
  Sioux Falls, USD. APRN: NP at Augustana (AG acute care), Mount Marty (FNP, PMHNP) and SDSU (DNP FNP, PMHNP); nurse anesthesia at
  Mount Marty and USD; CNS at Augustana. (doh.sd.gov's old board pages now return 404; the board's own site is sdbon.org.)
- **NCLEX-RN pass rates:** the 2025 Annual Nursing Education Report (Jan-Dec 2025, first-time test writers). The board posts only the
  latest report and no earlier ones could be found online, so cards show 2025 only (as for Hawaii). **Cross-check:** the per-program rows
  add up exactly to the board's totals: associate 175 tested / 157 passed, baccalaureate 565 / 521, all 740 / 678 (91.6%). The board
  gives one figure per school, so SDSU's (297 tested) covers every site and BSN track, USD's covers its BSN and LPN-BSN, and Augustana's and
  USF's cover their generic and accelerated BSNs. **Oglala Lakota College:** 7 tested, 4 passed; the board withholds a rate until a
  program reaches 21 first-time takers, so the card states the counts and shows no rate (set by hand after the build script; re-apply if
  sd.js is rebuilt). New with no results yet: Dakota Wesleyan's A.S. in Nursing, Northern State's BSN and LPN-to-BSN, SDSU's Online BSN
  (launched spring 2026) and USF's LPN-to-BSN (approved Nov 2024).
- **Excluded / not added:** no private for-profit RN programs are on the roster (National American University and Presentation College
  closed their programs in 2019 and 2023, per the board's history). Dakota Wesleyan's LPN-to-BSN (Sioux Falls closed Feb 2025 per the
  board; the page now returns 404). The Augustana DNP (AG acute care NP / CNS) has only "prerequisite" board status and isn't advertised.
  SDSU's adult-gerontology acute care NP (post-graduate certificate only) and the closed FNP certificate; Mount Marty's leadership DNP and
  MS-to-DNAP (needs a CRNA); USD's DNP (leadership, post-MSN) and informatics MSN; all PN programs (incl. Sinte Gleska and Sisseton
  Wahpeton, PN only). The SDSU/Northern State global health + accelerated BSN dual degree (only an NSU "intent to plan" document; SDSU's
  Aberdeen accelerated site is closing).
- **Technical-college RN programs are LPN bridges:** Lake Area, Mitchell, Southeast and Western Dakota Tech admit only LPNs (or, at
  Southeast and Mitchell, students finishing their own PN program), so all four carry `bridge_from: "lpn"`; the way in for a new student
  is the college's PN diploma (described on each card). Bridges in all (7): those four plus Northern State, USD and USF LPN-to-BSN.
- **Agreements (9):** the statewide Board of Regents / Board of Technical Education "Uniform RN to BSN Articulation Agreement" (approved
  5/25/2023 and 6/22/2023; students starting the AAS in Fall 2024 or later; 2.0 GPA, C or better, RN license; 78+ credits transfer,
  admission not guaranteed) from each of the four technical-college ADNs into SDSU's and USD's RN-to-BSN (8), plus Mount Marty's
  direct-entry BSN → DNAP. Two research agents recorded the statewide agreement; one copy (citing the signed PDF on wdt.edu) was kept.
  Not recorded: Southeast Tech / Mitchell Tech agreements with Dakota Wesleyan and USD that start from the PN program (they lead into a
  BSN, not from the ADN); Mount Marty, named as a partner only in a Lake Area FAQ.
- **Spot check (2026-11-19):** Southeast Tech RN admission (2.5 GPA or NACE, 85% NCLEX-PN predictor or LPN license, 750 paid LPN hours;
  ACEN continuing, next visit Spring 2028), SDSU standard BSN (Feb 15 / June 1 fall deadlines, $462/credit, $55,440 / $54,400 / $70,320
  estimates) and Mount Marty BS-to-DNAP (36 months, 3.00 GPA, 1 year critical care, April 1-July 1 NursingCAS window, $1,400/credit)
  matched the cited pages.
- **Known gaps / owner attention:** **University of Sioux Falls' site returned 403 to automated reading**, so its three records come from
  search-engine copies of USF's own pages (each card says so); BSN tuition, length and prerequisites are null, and the LPN-to-BSN GPA (3.0
  vs 2.75) and ABSN deadline disagree between USF pages. Both university catalogs (SDSU, USD) returned 403: USD BSN/LPN-BSN cost and length
  are null and its prerequisites are partial; USD's RN-BSN cost is USD's general online per-credit rate. **Mount Marty's BSN NCLEX rate
  was 67.9% in 2025** (19 of 28; the board's standard is 75%, measured over its own periods). **Oglala Lakota College's** CNEA
  accreditation is listed by the board only "through April 10, 2025" and the college's site names none (accreditation null). Mitchell Tech
  names no national accreditor and shows two different costs (brochure $16,628 vs a "$4,000" line). SDSU's page shows the SD Advantage
  estimate below the resident one at the same per-credit rate (possible typo). Mount Marty's RN-to-BSN appears only in its 2025-26
  catalog. Northern State's CCNE decision (visit Sept 2026) isn't posted. Augustana ABSN credits: 50 (tuition page) vs 47 (plan).
- **Tuition (`SD.tuition`, added 2026-11-19):** all 12 schools, College Scorecard 2025-26, no manual mappings. South Dakota's technical
  colleges are run by the state Board of Technical Education with one statewide rate (no local districts), so they're labeled "in-state".
- **Refresh:** the board posts each year's annual education report in spring; add the new year and keep the last three.


# Data sources (schools page — Nebraska, added 2026-11-20)

Nebraska: **18 schools / 68 programs / 17 transfer agreements** in `data/schools/ne.js` (verified 2026-11-20), built with
docs/ADD_A_STATE.md: every fact from the school's own site, unknowns left `null`.

- **Master roster:** Nebraska Board of Nursing "Nebraska Approved Nursing Education Programs" (dhhs.ne.gov/licensure/Documents/NebraskaApprovedNursingEdPrograms.pdf,
  updated 10/2026; the board approves pre-licensure programs only). Baccalaureate: Bryan College of Health Sciences, Clarkson College, College of
  Saint Mary, Creighton, Herzing (initial), Midland, Nebraska Methodist College, Nebraska Wesleyan, Union Adventist, UNMC, WGU (initial). Associate
  degree: Central, Herzing (initial), Metropolitan, Mid-Plains, Northeast, Southeast and Western Nebraska community colleges (the list's heading
  says 8 but names 7). Graduate and RN-to-BSN programs at those schools are included, plus Bellevue University (RN-to-BSN only).
- **NCLEX-RN pass rates:** the board's own site posts no per-program table (its meeting minutes only summarise quarterly results). The board's
  "NEBRASKA BOARD OF NURSING / NCLEX-RN PASS RATES 2021-2025" table is posted by Mid-Plains Community College
  (mpcc.edu/academics/programs/academics-files/associate_degree_pass_rates_2025.pdf; the 2020-2024 edition gives the same 2023-2024 figures), and
  that copy shows the **associate degree rows only**. Those rows are used for the six community-college ADNs (2023-2025, calendar year, first-time).
  **Cross-check** against NCSBN's yearly NCLEX statistics (Nebraska, associate degree, Jan-Dec): passed counts match exactly every year (2025: 235;
  2024: 212; 2023: 247 incl. Purdue Global-Lincoln, closed March 2023); NCSBN counts one more tester each year (280 / 227 / 262 vs 279 / 226 / 261).
  Southeast's 2025 row prints "48 48 87.50%"; 87.5% of 48 = 42, which matches the NCSBN total, so 87.5% is shown (noted on the card).
  **Bachelor's programs:** no board per-program figures could be found, so each card shows the school's own published rate where there is one
  (UNMC combined traditional + accelerated; Creighton and Nebraska Methodist, whose pages don't say "first-time"; College of Saint Mary; Union
  Adventist 2022-2024) and otherwise "check with the school". Nebraska Wesleyan's latest year-by-year figures are from 2018-2019 and aren't shown.
- **Excluded / not added:** no private for-profit RN programs are on the roster (Herzing has been a nonprofit since 2015, per its own
  announcement). Herzing's ADN and BSN: Herzing's own pages don't list Nebraska as eligible, so only its graduate NP programs open to Nebraska
  nurses (FNP, PMHNP, AGACNP) are included; its MSN Direct Entry (Herzing lists Lincoln/Omaha) isn't on the board's roster, so it's left out.
  Creighton's DNP nurse anesthesia (no students until its COA decision, expected May 2027). Midland's RN-to-BSN (paused, no next start).
  Nebraska Wesleyan's RN-BSN and RN-to-MSN (only in the 2022-23 catalog). Creighton's Phoenix ABSN (already in Arizona). All PN-only programs,
  post-graduate certificates, and MSN education/leadership/informatics tracks.
- **LPN bridges (9):** Mid-Plains, Northeast, WNCC and Southeast LPN-to-ADN; Clarkson, Nebraska Methodist, College of Saint Mary, Midland and Union
  Adventist LPN-to-BSN. Central's and Metro's ADNs are PN-then-RN ladders (Metro requires a finished PN program first; its own PN graduates don't
  need a license), so they carry no bridge flag; from Fall 2026 Southeast's ADN also starts with a PN year (new curriculum pending accreditation).
- **Agreements (17):** the UNMC Nebraska RN to BSN Collaborative (guaranteed early admission with a 3.25 GPA) from all six community-college ADNs
  (the page looks dated, © 2014, so cards say check with the school); Clarkson's signed RN-to-BSN articulations with all six (2026-27 transfer
  plans); Nebraska Methodist transfer guides from Central, Northeast, Southeast and Metro; Central → Bellevue (signed Oct 29, 2026). Dropped:
  Mid-Plains → Bryan / Midland / Bellevue (only search-result text of a catalog page that wouldn't load; Bryan has no RN-to-BSN and Midland's is
  paused); duplicates recorded by two agents.
- **Spot check (2026-11-20):** WNCC ADN admission (TEAS + critical thinking 60, prerequisite GPA 3.0, May 15 deadline, nursing assistant registry,
  4 semesters), UNMC traditional BSN (3.0 prerequisite GPA, Oct 1 / Jan 15 / Apr 1, $464 per credit resident on the 2026-27 cost sheet; CCNE) and
  Clarkson nurse anesthesia (36 months, 3.0 GPA, one year critical care, Dec 1 deadline, $1,212 per credit, COA through June 2036) matched the
  cited pages.
- **Known gaps / owner attention:** **WGU's** Nebraska pre-licensure BSN: its program page says the board approved it (Omaha clinical district), but
  its state-licensure page leaves Nebraska off (card says check with the school). **Metro CC's 2025 rate was 75.9%** (66 of 87), below the national
  86.7%. Bryan's and Midland's main sites returned 403, so their records come from their catalog sites; a few Midland facts (tuition, LPN-to-BSN
  GPA and length) come from search-engine copies of Midland's own pages (each card says so). CCC, WNCC and MPCC catalogs were unreadable, so some
  credit totals and prerequisites are null. WNCC states its latest ACEN decision as "initial Accreditation". Creighton's Grand Island site no longer
  appears on current pages (only Omaha is listed). UNMC's catalog returned 503 (graduate credits unconfirmed).
- **Tuition (`NE.tuition`, added 2026-11-20):** 15 of 18 schools, College Scorecard 2025-26. Overrides: Southeast Community College Area → 181640,
  Nebraska Methodist College → 181297. Left out: UNMC (no tuition reported), Herzing and WGU (home campus out of state). Nebraska's community
  colleges charge one Nebraska-resident rate (no in-district rate), so they're labeled "in-state".
- **Refresh:** look each spring for the board's new NCLEX-RN table (and ask the board whether it publishes the bachelor's rows).


# Data sources (schools page — Kansas, added 2026-11-20)

Kansas: **37 schools / 81 programs / 80 transfer agreements** in `data/schools/ks.js` (verified 2026-11-20), built with
docs/ADD_A_STATE.md: every fact from the school's own site, unknowns left `null`.

- **Master roster:** Kansas State Board of Nursing "Undergraduate Prelicensure Programs" (ksbn.kansas.gov/wp-content/uploads/Education/Prelicensure-Programs.pdf,
  revised 2025-12; linked from ksbn.kansas.gov/programs/) plus its "KSBN Approved Graduate Nursing Schools in Kansas" (last revised 6/2021, so
  graduate programs were confirmed on each school's current pages). Every public and private nonprofit RN program on the list is included:
  15 community colleges, 5 technical colleges (Fort Hays Tech North Central at Beloit and Hays, Manhattan Tech, Salina Tech, Washburn Tech,
  WSU Tech), 6 public universities and 11 private nonprofits. The roster calls many college programs "1 + 1" (a PN year, then a PN license,
  then the RN year) or "bi-level" (one application, optional PN exit). Like North Dakota's ladder, these ADN records carry no `bridge_from`
  because new students enter through the school's own PN year; the cards describe both routes.
- **NCLEX-RN pass rates:** the board's "Multi-Year Pass Rates RN" table (ksbn.kansas.gov/wp-content/uploads/2022/04/Multi-Year-Pass-Rates-RN.pdf,
  all first-time candidates educated in Kansas, calendar years through Dec 31, 2025, data dated 1/12/2026). Cards show 2023-2025. The table
  gives **rates only, no number tested**, so the per-program figures can't be added up against the statewide total (Kansas 2025: 89.19%;
  ADN 88.45%, BSN 89.86%) the way Missouri's could; rows were read from the PDF's column layout (new programs leave earlier columns blank:
  Ottawa's first figure is 2025, WSU Tech's 2024, Fort Hays Tech Beloit's 2023). The board reports one BSN figure per school (KU's covers
  Kansas City and Salina, Wichita State's covers Wichita and the K-State Manhattan site) and one ADN figure per college; bridge tracks show
  their college's figure. New, no results yet: Barclay College BSN, Southwestern College BSN, Washburn Tech ADN (first cohort Aug 2025).
- **Excluded:** private for-profit — Chamberlain University (Overland Park), Galen College of Nursing (Wichita), Rasmussen University
  (Overland Park, Topeka). **Donnelly College** (board conditional approval, no new admits). PN-only programs (Allied Health Career Training,
  Mid-America College of Health Sciences, Flint Hills Tech, Hutchinson's McPherson PN, JCCC's and KCKCC's PN). Not on the board's roster
  yet, so left out: **KU's Direct-Entry MSN** and **MidAmerica Nazarene's Direct Entry MSN** (both first cohorts in 2027). Not admitting /
  no longer listed: Wichita State's accelerated BSN ("not enrolling"), Barclay's online RN-BSN (no 2026-27 applications), Southwestern's,
  Hesston's, Kansas Wesleyan's, Saint Mary's and MNU's RN-to-BSN and MNU's AGPCNP (not on current pages). Post-master's certificates and
  education/leadership tracks as usual.
- **Bridges (13):** LPN-only tracks at Butler, Cloud County, JCCC, Neosho, Dodge City, Hutchinson (June start), WSU Tech, Washburn
  (LPN-to-BSN), Hesston and Newman (LPN-to-BSN); LPN-or-paramedic at KCKCC (also RRTs) and Hutchinson (online, January start); Colby's
  paramedic/RRT-to-ADN.
- **Agreements (80):** 24 same-school steps (BSN/RN-to-BSN → the school's DNP/CRNA programs, competitive). 56 college → university:
  Fort Hays State's guaranteed RN-to-BSN admission (16 colleges), Wichita State RN-to-BSN partners (13, incl. WSU Tech, Manhattan Tech and
  Fort Hays Tech), KU's Community College Nursing Partnership (concurrent ADN + KU BSN at Butler, Cloud County, Fort Scott, Hutchinson,
  JCCC, KCKCC, Labette, Neosho) and other KU RN-to-BSN partnerships, Washburn transfer guides (incl. Washburn Tech), Pittsburg State's
  ADN-to-BSN Jumpstart (5 colleges), Cloud County → Ottawa University concurrent program (2022 brochure; check with the school). Dropped:
  partners outside Kansas (Grand Canyon, Chamberlain, Missouri/Oklahoma/Arkansas colleges) and pre-nursing transfer plans into a traditional
  BSN (Newman, Southwestern–Cowley, Hesston–Sterling).
- **Spot check (2026-11-20):** Labette ADN (bi-level Level I PN / Level II RN, TEAS Proficient, 3.00 GPA to be considered, CNA, March 4, 2027
  in the packet, ACEN continuing, $132 per credit Kansas resident + $85 health-care course fee), Pittsburg State BSN (Dec 15 deadline, TEAS
  65.0%, 3.0 GPA / 2.50 science-math, CNA, 120 hours, CCNE, $326 per credit 2026-27) and Newman's nurse anesthesia DNAP (36 months, 88 credits,
  3.0 GPA or 3.2 last 60 hours, 1 year ICU, $1,321 per credit 2026-27 + $3,300 yearly program fee) matched the cited pages. Newman's program
  page still says the next COA review is May 2026; the COA renewal (June 3, 2026) is from Newman's own news page.
- **Known gaps / owner attention:** **Bethel College's** site (bethelks.edu) returned 403 everywhere, so its BSN facts come from search-engine
  copies of its own pages (card says check with the school; cost null). **JCCC's** site was blocked too (same treatment). Newman's,
  Benedictine's and MNU's catalogs, Wichita State's, Washburn's and Fort Hays State's catalogs were unreadable, so some prerequisites and
  deadlines are null. **Conditional board approval:** Fort Scott (ADN) and Seward County (ADN level) — noted on the cards. Neosho's ACEN status
  is "continuing with conditions"; KU's nurse-midwifery ACME status is "continued accreditation - on probation" (KU's own page). Low recent
  rates: Ottawa University BSN 69.23% (2025, first class), WSU Tech ADN 77.78% (2025), Seward 80.00% (2025). Coffeyville's ADN is board-approved
  only (no national accreditation). The roster PDF is dated 2025-12 — the newest the board posts.
- **Tuition (`KS.tuition`, added 2026-11-20):** 36 of 37 schools, College Scorecard 2025-26. Kansas community colleges are county-based
  districts with a lower in-district rate (JCCC's College Navigator page shows in-district $2,424 vs in-state $2,904 for 2024-25), so the 15
  community colleges are labeled "in-district"; the technical colleges and universities "in-state". Overrides: University of Kansas → 155317
  (Lawrence, university-wide undergraduate rate; the School of Nursing is at KU Medical Center), Bethel College-North Newton → 154749, Barton
  County Community College → 154697, Washburn Institute of Technology → 155423. Left out: Ottawa University-Kansas City (Scorecard reports no
  tuition; its cards show the school's own per-credit prices).
- **Refresh:** re-pull the roster and the board's Multi-Year Pass Rates RN table each January (the new year's figures appear mid-January).


# Data sources (schools page — Oklahoma, added 2026-11-21)

Oklahoma: **32 schools / 88 programs / 17 transfer agreements** in `data/schools/ok.js` (verified 2026-11-21), built with
docs/ADD_A_STATE.md: every fact from the school's own site, unknowns left `null`.

- **Master roster:** Oklahoma Board of Nursing "State Approved Nursing Education Programs" lists, linked from
  oklahoma.gov/nursing/education/education-program-types.html: Associate Degree (ed-schls2.pdf, revised 09/23/26; "17 programs on 34
  campuses"), Baccalaureate Degree (ed-schls3.pdf, revised 09/23/26; "16 programs across 33 campuses") and APRN (ed-schls4.pdf, revised
  10/6/25). Every public and private nonprofit RN program is included: 14 two-year colleges (all with an LPN or LPN/paramedic bridge
  track), Mid-America Christian (new ADN, provisional approval), 9 public universities and 7 private nonprofit universities. Southeastern
  Oklahoma State is included for its RN-to-BSN only (not a pre-licensure school). Cameron University has no nursing degree (OU teaches its
  BSN on Cameron's Lawton campus), so it is not listed.
- **NCLEX-RN pass rates:** the board's "First-Time NCLEX-RN Candidate Ten-Year Pass Rate Percentage by Calendar Year" table
  (oklahoma.gov/content/dam/ok/en/nursing/documents/nclexpass1.pdf, 2015-2025). Cards show 2023-2025; the table gives the number tested
  only for 2025. **Cross-check:** the 2025 per-program rows add up to 2,755 candidates against the board's statewide 2,746 (9 more,
  0.3%), and the implied passes (2,217) give exactly the board's statewide 80.47%; the small gap couldn't be traced (likely a late
  correction in one row), so figures are used as published. The board reports by campus; cards list each campus. Online bridge rows
  (Carl Albert, Eastern, Murray incl. its Duncan career-mobility site, Rose State, Western) are shown on the bridge records; Oklahoma
  Christian's online and Chickasaw Nation (Ada) tracks and Tulsa's online ABSN have their own rows. The board lists one row per school for
  OU's BSN (by site, incl. "Online"), OCU, UCO and others, so their accelerated and LPN tracks show the school figure. New, no results
  yet: Mid-America Christian ADN and Northeastern State BSN (provisional approval). Southern Nazarene had no 2025 first-time takers.
- **Excluded:** private for-profit — **ATA College** (Tulsa; its July 2026 catalog: LLC owned by A Technological Advantage, Inc.,
  licensed as a private vocational school) and **Central Oklahoma College** (Oklahoma City; its catalog: "Central State Beauty Academy,
  Inc. dba Central Oklahoma College", ACCSC-accredited). Closed sites on the board's table: Marian University (OKC) and Oklahoma Christian's
  Integris Baptist and Mercy Hospital sites. **OU's nurse anesthesia DNP**: OU's pages still show COA initial accreditation pending with
  no enrollment until it is granted (planned Spring 2027 start) — add it once accredited. OU's Neonatal CNS track (page 404, not on OU's
  current DNP menu). Not admitting: Tulsa's RN-to-BSN/RN-to-MSN ("not accepting applications at this time"); East Central has no current
  RN-to-BSN; Oklahoma Christian, OBU and SNU offer no RN-to-BSN. Post-master's certificates and education/leadership tracks as usual.
- **Bridges (24):** 12 LPN-only (Carl Albert, Seminole, Redlands, Western, East Central "LPN Pathways", Langston, NWOSU, SWOSU, OU, OCU,
  OBU, OKWU) and 12 LPN-or-paramedic (Connors, Eastern, NEO, OSUIT, TCC, Murray, NOC, OCCC, OSU-OKC, Rose State, MACU, Rogers State).
  OCCC's BADNAP (accelerated ADN for bachelor's holders) admits new students, so it sits inside OCCC's ADN record.
- **Agreements (17):** 8 same-school steps (BSN/RN-to-BSN → the school's DNP: OU, Tulsa incl. CRNA, OCU, NWOSU, ORU). 9 college → university
  RN-to-BSN: TCC, Rose State, Connors and OSU-OKC → UCO (UCO catalog transfer plans; pages blocked automated reading, so years are
  unconfirmed), NOC and Redlands → NWOSU, Western → SWOSU (signed 2023), OSU-OKC → OSU Stillwater (priority admission), Murray State →
  OU (signed 2026-27 map). Dropped: Murray at Southeastern → Southeastern RN-BSN (the 2021 MOU only says an RN-BSN "may" be developed),
  Eastern → East Central (ECU no longer lists an RN-to-BSN), pre-nursing transfer plans into a traditional BSN (TCC → OU/TU/OCU, Rose State
  → UCO, Seminole → ECU) and out-of-state partners (Carl Albert → Arkansas Tech).
- **Spot check (2026-11-21):** OCCC ADN (Accuplacer Next-Gen Reading 250, 2.5 retention GPA, ranked by up to 29 preference points then
  GPA, 70-71 credits, resident program estimate $10,656.51 / non-resident $17,557.71 AY26) matched OCCC's Prospective Nursing Student
  Information PDF; SWOSU BSN (2.50 retention GPA, fall window Sep 1 - Feb 1, spring Feb 2 - Jul 1) matched its BSN page, and its ACEN
  accreditation is now cited from swosu.edu/nursing/accreditation.php; NWOSU BSN-to-DNP FNP (73 credits, 1,020 practicum hours, 3- or
  4-year plans, Oct 1 - Feb 1 applications, CCNE, $440 in-state per credit + $300 online + $350 residency) matched its pages. OCU's FNP
  page was the first graduate pick but returned 403 to a plain request, so NWOSU's was checked instead.
- **Known gaps / owner attention:** sites that blocked automated reading — **Rogers State, UCO, OSU-OKC, NEO, OSUIT, Oklahoma State
  (Stillwater)** — so their facts come partly from search-engine copies of the schools' own pages (each card says so; check with the
  school), with many nulls (OSU's accreditation is null). **Board warnings/conditions** (from the roster, noted on cards): "Full Approval w/
  Warning" for Connors, Seminole State, NOC Stillwater, Redlands, Langston (Langston campus), Oklahoma Christian online BSN, ORU and SNU;
  Conditional for Langston Tulsa and SWOSU's online LPN-to-BSN; Provisional for Northeastern State's BSN and Mid-America Christian's ADN
  (ACEN candidate). **Low 2025 rates** (statewide 80.47%): Connors Muskogee 49.46% (93 takers), Oklahoma Christian online BSN 57.69% (52),
  Langston 64.29%, ORU 64.52%, Tulsa online ABSN 64.86% (first class), OU Lawton 66.67%, SWOSU online LPN-to-BSN 68.99% (129). Southern
  Nazarene's BSN had no 2025 takers but its site shows no pause (check). Seminole's online LPN track isn't confirmed as still admitting.
  Many deadlines differ between a school's own pages (recorded as both, "check with the school").
- **Tuition (`OK.tuition`, added 2026-11-21):** all 32 schools, College Scorecard 2025-26. Oklahoma's two-year colleges charge one
  resident rate statewide (no county in-district rate), so every school is labeled "in-state". Overrides: Oklahoma State → 207388 (Main
  Campus), University of Oklahoma → 207500 (Norman, university-wide undergraduate rate; the Health Sciences Center reports no tuition),
  University of Tulsa → 207971, Oklahoma City University → 207458.
- **Refresh:** re-pull the three roster PDFs and the ten-year NCLEX-RN table each spring (the board updates the table after the calendar year).

# Data sources (schools page — Texas wave 1, added 2026-11-21)

Texas wave 1: **107 schools / 228 programs / 93 transfer agreements** in `data/schools/tx.js` (verified 2026-11-21), built with
docs/ADD_A_STATE.md: every fact from the school's own site, unknowns left `null`. Texas is a "very large" state, so wave 1 covers
every public and private nonprofit **pre-licensure RN program** (ADN incl. LVN/paramedic bridges, BSN, accelerated BSN, LVN-to-BSN,
diploma, alternate/direct-entry MSN) and each school's **RN-to-BSN**. **Graduate NP/CRNA/CNM/CNS programs are wave 2** (routes to
those jobs fall back out of state until then).

- **Master roster:** Texas Board of Nursing "Texas Approved Pre-Licensure Professional Nursing Education Programs"
  (bon.texas.gov/pdfs/education_pdfs/education_programs/ApprovedRNSchools.pdf, dated 11/12/26: 74 ADN, 62 BSN, 1 diploma, 2
  alternate-entry MSN = 139 programs), linked from bon.texas.gov/education_programs.asp.html. Included: 55 two-year colleges, 29
  public universities, 23 private nonprofits (incl. Covenant School of Nursing's hospital diploma). Lone Star College's five campus
  programs, San Jacinto's Central/South programs, Howard College's Big Spring/San Angelo programs and TSTC's Harlingen/West Texas
  programs are each one school with campuses. Fairfield University (Connecticut nonprofit) is included and labeled as an out-of-state
  university's Austin site because the board counts it.
- **NCLEX-RN pass rates:** the board's "RN Pass Rates for Last 5 Years" table (RN 5YR-25.pdf, same folder; calendar years
  2021-2025, passed/tested by program). Cards show 2023-2025. **Cross-check:** the per-program rows add up exactly to the board's
  ADN, BSN, diploma and MSN totals for 2025 and 2024 (2025: 16,451 tested / 14,580 passed statewide, also matching the board's April
  2026 report, agenda item 3-2-13) and for 2023 BSN/MSN/diploma; older ADN years are short by about 200 takers (closed programs no
  longer listed; not used on cards). The board reports one row per school for most BSNs (all tracks); University of St. Thomas's
  accelerated BSN and the two alternate-entry MSNs have their own rows. New, no results yet: Houston City College (replaced Houston
  Community College's closed ADN), Lamar Institute of Technology, Palo Alto, Northeast Lakeview, Coastal Bend (re-opened LVN-to-ADN;
  the old closed program's results are not used), Hardin-Simmons, St. Mary's and UNT Health Science Center.
- **Excluded — private for-profit** (College Navigator showed a high-traffic notice, so catalogs, regulators or the Carnegie
  Classifications/IPEDS profile were used): American Career College, ECPI University, Galen College of Nursing (HCA), South College,
  Southern Careers Institute, Southwest University at El Paso, The College of Health Care Professions, Arizona College of Nursing,
  Chamberlain (4 campuses), Denver College of Nursing, West Coast University, Western Technical College, **Baptist Health System School
  of Health Professions** (Carnegie/IPEDS: private for-profit; parent VHS San Antonio Partners LLC), **Rio Grande Valley College**
  (Carnegie/IPEDS: private for-profit) and **South University** (Carnegie/IPEDS lists the Austin campus as for-profit; a Perdoceo
  purchase was signed Sept 2026). **Not researched (ownership unconfirmed):** Texas Health School and Texas School of Health Sciences —
  no ownership statement found on their own sites; left out of wave 1 pending a check. Closed programs on the board list (Aspen, College
  of Nursing and Advanced Health Professions, Houston Community College's old ADN, Coastal Bend's old ADN) are not used.
- **Left out, not admitting or not confirmed:** Alvin College's new RN-to-BSN ("pending final program approval" on its own page);
  UTHealth Houston's RN-to-BSN (new admissions on hold from Fall 2026); Schreiner's new ADN (on the roster as initial approval but not on
  Schreiner's site yet); RN-to-BSN tracks the roster or older pages mention but the school's current pages don't list (TAMUCC, Concordia,
  ACU, Howard Payne, McMurry, UMHB, Angelo State, UT Austin, UT San Antonio); Midwestern State's ACCEL BSN and Texas State's
  second-degree track (current pages don't show them). RN-to-BSN-only universities not on the pre-licensure roster (e.g. Lubbock
  Christian) are wave 2.
- **Orchestrator decisions:** UTA's Accelerated Online BSN, UTHealth Houston's Pacesetter and Texas Tech El Paso's Accelerated BSN are
  listed as regular BSNs (`bsn`), because none requires a prior bachelor's degree. TTUHSC's Veteran to BSN is a BSN with no
  `bridge_from` (it needs military medic training, not a license). Lamar State College Orange's generic ADN is included from the
  school's own BON-approval release (Jan 2025 start) although the roster names only its LVN track.
- **Bridges (64):** LVN-to-ADN tracks (`lpn`), LVN/paramedic tracks (`lpn_or_paramedic`), paramedic-only tracks (Blinn, Tyler JC,
  Howard College, Vernon) and LVN-to-BSN at Prairie View, Sam Houston, Tarleton, WTAMU, SWAU and Wayland.
- **Agreements (93):** 14 same-school ADN → RN-to-BSN steps and 79 college → university RN-to-BSN partnerships (UT Tyler concurrent
  enrollment, TTUHSC early decision/articulation, Sam Houston joint admission, SFA SONIC, Midwestern State partner colleges, TWU blended
  ADN/BSN, Texas A&M RN-BSN, Lamar University pathways, East Texas A&M). 33 pairs found by both schools' agents were merged. Dropped:
  partners not in wave 1 (Lubbock Christian, UH-Victoria, UH-Clear Lake, Texas A&M-Central Texas) and RN-to-BSNs not confirmed above.
- **Spot check (2026-11-21):** McLennan CC ADN (two years after prerequisites, HESI A2, Spring 2027 deadline Oct 19, 2026 / Fall 2027
  May 10, 2027, ACEN continuing accreditation, about $13,077 total for county residents with no year stated) matched its ADN and cost
  pages; Texas State BSN (Round Rock; TEAS 85% Priority / 70% General and External; NURS GPA 3.0, science GPA 3.5/3.0; deadlines Jan 1,
  Jan 15, Mar 15, 2027) matched its admission-requirements page; UT Austin Alternate Entry MSN (3 years full-time from each summer,
  Aug 1 - Oct 1 window, 3.0 GPA, seven prerequisites with C- or better, non-nursing bachelor's) matched its page, including the page's own
  24-vs-23 credit discrepancy noted on the card.
- **Known gaps / owner attention:** many school sites or catalogs blocked automated reading (Tyler JC, Central Texas College, Blinn,
  Prairie View, Sul Ross, the Laredo, Dallas College, Texas State, UTA and UT Austin catalogs and others), so some records rest on the
  schools' PDFs or search copies of their own pages, with many nulls (38 pre-licensure records have no stated accreditation). **Board
  approval:** Sul Ross State's BSN is on **Conditional** approval. **ACEN conditions:** College of the Mainland, Galveston and Dallas
  College ADNs. **Low 2025 rates** (statewide 88.63%): Sul Ross 57% (7 takers), Wayland 59% (17), TSTC West Texas 63%, St. Thomas
  accelerated BSN 71% (231) and Houston BSN 77%, Hill College 74%, WGU 75% (145), TSTC Harlingen 78%, Tarleton 78% (193), Amarillo 79%
  (236), East Texas A&M 79%, Hallmark 80%. Hallmark is included as a nonprofit on its own statement (nonprofit since 2013) and is only an
  ACEN candidate (expires March 2027). Several roster tracks weren't found on the schools' sites (Collin and Laredo paramedic/allied
  tracks, South Texas and Vernon apprenticeships, Amarillo's Dumas and Ranger's Brownwood sites).
- **Tuition (`TX.tuition`, added 2026-11-21):** 98 of 107 schools, College Scorecard 2025-26. Texas community colleges are taxing
  districts with an in-district rate, so 51 of them are labeled "in-district" (not Lamar State College Orange/Port Arthur, Lamar Institute
  of Technology or TSTC, which charge one state rate). Overrides: Alvin 222567, San Jacinto 227979, Collin 247834, Austin CC 222992, Blinn
  223427, WTAMU 229814, TWU 229179, Lamar University 226091, Texas State 228459, University of Houston 225511, Baylor 223232, TCU 228875,
  plus confirmed name matches (UT and A&M campuses; UT San Antonio = 229027 after the 2025 merger; TTUHSC El Paso 492689). Left out (no
  Scorecard tuition or no Texas record): Fairfield (Austin site), Patty Hanks Shelton, WGU Texas, Hallmark, Covenant, UTHealth Houston,
  UTMB, Texas Tech HSC (Lubbock), UNT Health Science Center.
- **Refresh:** re-pull the roster and the five-year NCLEX-RN table each spring. **Wave 2:** graduate APRN programs (NP, CRNA, CNM,
  CNS) at these schools plus graduate-only and RN-to-BSN-only universities.

## Texas wave 2 — graduate APRN programs (added 2026-11-22)

Texas now totals **112 schools / 325 programs / 98 agreements**. Wave 2 added **94 graduate APRN programs, 3 RN-to-BSNs, 5 schools
and 5 agreements** (verified 2026-11-22 from each school's own site by six parallel research agents, merged into the wave-1 file with
the same build rules: graduate and RN-to-BSN programs are open entry; pre-licensure records and pass rates are unchanged).

- **Roster:** the Texas Board of Nursing's 2025 Nursing Education Program Information Survey, graduate edition, as published by the
  Texas Center for Nursing Workforce Studies ("2025 Admission, Enrollment, and Graduation — Graduate Nursing Programs",
  dshs.texas.gov/sites/default/files/chs/cnws/NEPIS/2025/Graduate/2025-gnepis-enrollment-graduation-admissions-spreadsheet_final.pdf):
  40 graduate nursing programs with enrollment by track (NP, CNS, nurse anesthetist, nurse-midwife). The board does not approve
  APRN programs separately (22 TAC 221.3 requires an accredited program), so this survey is the official list. Each school's own
  site decided which tracks are currently admitting.
- **Specialties added:** FNP 35, PMHNP 19, pediatric NP 11 (primary and acute), AGACNP 10, nurse anesthesia 8 (UT Tyler, UTHealth
  Houston, UT San Antonio, UTMB, TCU, Baylor College of Medicine, Texas Wesleyan, UIW), neonatal NP 4, AGPCNP 3, nurse-midwifery 2
  (Baylor, TTUHSC), CNS 1 (UT Austin), WHNP 1 (TWU). MSN and BSN-to-DNP versions of one specialty are separate records.
- **New schools:** Baylor College of Medicine (graduate-only, BSN-DNP nurse anesthesia), Texas Wesleyan University (nurse anesthesia
  DNAP, MSN and DNP FNP; private nonprofit per College Scorecard), Lubbock Christian University (RN-to-BSN, MSN FNP), Texas A&M
  University-Victoria (formerly University of Houston-Victoria, moved to the A&M System Sept 1, 2025; RN-to-BSN; id `uhv`) and Texas
  A&M University-Central Texas (RN-to-BSN).
- **Agreements (5):** Covenant diploma → LCU (integrated BSN), Victoria College ADN → A&M-Victoria (concurrent ADN/BSN), Central Texas
  College, McLennan and Austin CC ADNs → A&M-Central Texas (transfer pathway sheets).
- **Left out:** post-master's certificates and post-master's DNPs everywhere; Baylor's U.S. Army Graduate Program in Anesthesia Nursing
  (applicants must join the Army and owe five years of service — not an open civilian route); TCU's CNS (on the survey, not on TCU's
  current program list); HCU's pediatric NP (no new students after Fall 2025); UMHB's AGACNP ("not currently accepting applications");
  McMurry/Patty Hanks MSN-FNP (still in the 2025-26 catalog but gone from the current nursing page and inquiry form — treated as not
  admitting); University of Houston-Clear Lake (RN-to-BSN phasing out in 2026, no APRN tracks). No APRN program found at Tarleton,
  Lamar (FPMHNP and nurse anesthesia "being developed"), ACU, Wayland, Texas Tech El Paso (survey shows NP enrollment; the site lists
  only a leadership MSN) or UTEP's CRNA (survey hint only).
- **Spot check (2026-11-22):** Baylor College of Medicine nurse anesthesia (June 1 deadline / June 15 documents, 3.0 GPA, GRE, 1 year ICU
  with 2 preferred, Texas or compact RN, CCRN encouraged) matched its admissions page; Texas State online MSN-FNP (43 credits, $502 per
  credit, 3.25 GPA, Texas RN, 1 year RN experience, deadlines 12/17/26, 5/3/27, 7/28/27, CCNE) matched its page, which states a $21,084
  total that does not equal $502 x 43 (noted on the card); Lubbock Christian RN-to-BSN (online, 2.5 GPA, current or pending RN, 120 hours
  incl. 42 validation hours, ACEN) matched its catalog; its $530 per hour rate is on LCU's tuition page (cited).
- **Known gaps / owner attention:** many catalogs blocked automated reading (UTA, UTEP, UTHealth, UT San Antonio, TTUHSC El Paso, the
  A&M campuses, TWU, SFASU, Midwestern State, Baylor, Texas Wesleyan, ACU). **Prairie View's** FNP and **A&M-Central Texas** (whole
  site 403) rest on search excerpts of their own pages. Accreditation to watch: TAMIU's MSN ("approved by ACEN until 2026"), TCU's
  nurse anesthesia (COA through 2026, review by December 2026), Texas Wesleyan's MSN-FNP (CCNE visit Nov 4-6, 2026), Prairie View
  (ACEN/CCNE visits fall 2025, outcome not found). New anesthesia programs: UT Tyler (first class 2025), UIW (first class Fall 2026),
  UTMB (no graduates yet). Many graduate costs are null (no figure on the program page) and several pages disagree on deadlines; each
  card says so. Residency limits: UT Tyler APRN students must live and do clinicals in Texas; TWU's campus NP tracks, Angelo State and
  several others require Texas residency or a Texas RN license.
- **Tuition:** College Scorecard 2025-26 added for Texas Wesleyan, LCU, A&M-Victoria and A&M-Central Texas (`TX.tuition` now 102
  schools); Baylor College of Medicine has no Scorecard tuition figure.

# Data sources (schools page — Minnesota, added 2026-11-22)

Minnesota: **46 schools / 104 programs / 60 transfer agreements** in `data/schools/mn.js` (verified 2026-11-22), built with
docs/ADD_A_STATE.md: every fact from the school's own site, unknowns left `null`.

- **Master roster:** Minnesota Board of Nursing "Approved Professional Nursing Programs" page
  (mn.gov/boards/nursing/education/approved-professional-nursing-programs, read 2026-11-22: baccalaureate, entry-level master's and
  associate degree lists) checked against Appendix A1 (licensure-preparing programs, as of Dec 31, 2025: 25 ADN, 22 baccalaureate, 4
  entry-level master's) and Appendix H (advanced practice programs) of the board's **2025 Annual Nursing Education Program Report**
  (mn.gov/boards/assets/2025_Annual_Educ_Rpt_revised_tcm21-378590.pdf). The board's other HTML pages (advanced practice list, corrective
  action list) returned a "verify you are human" page on the next request, so they were not read; the annual report PDF covers the same
  ground. Included: 22 Minnesota State and tribal two-year colleges, 8 public universities (seven Minnesota State universities incl.
  Southwest Minnesota State for its RN-to-BSN only, and the University of Minnesota), and 16 private nonprofits incl. Augsburg (RN-to-BSN +
  DNP FNP only) and Mayo Clinic School of Health Sciences (nurse anesthesia DNAP only).
- **NCLEX-RN pass rates:** the board's "Number and First-time Success Rate of NCLEX-RN Candidates Educated in Minnesota" table
  (mn.gov/boards/assets/2022-2025_RN_NCLEX_tcm21-280648.pdf, ADN and baccalaureate/higher pages, calendar years 2022-2025 with counts).
  Cards show 2023-2025. **Cross-check:** the ADN rows add up exactly to the board's ADN totals for 2022-2024 (2025: 1,713 tested vs the
  board's 1,714, 81.73% vs 81.74%); the baccalaureate/master's rows match exactly for 2022 and 2025 (2023 and 2024 totals are one candidate
  higher than the rows). The one-candidate gaps couldn't be traced; figures are used as published. The board reports one row per school
  (St. Scholastica, UMN and others cover all sites and BSN tracks) and separate "Master" rows for the entry-level master's programs at
  Metro State, St. Catherine, UMN and St. Thomas. New, no results yet: **University of St. Thomas BSN**. Saint Mary's BSN is new (first
  results in 2025).
- **Excluded:** private for-profit — **Rasmussen University** (ADN at Mankato, Moorhead [voluntary closure effective Dec 31, 2027] and
  St. Cloud; BSN; MSN NP), **Chamberlain University** (BSN, Shoreview), **Capella University** (BSN; MSN NP) and **Walden University**
  (MSN/DNP NP). **Minneapolis School of Anesthesia**: Metro State no longer accepts applications to their joint DNP, and the new DNAP with
  Northwestern Health Sciences University is still awaiting approvals and COA review (first cohort 2027 or 2028 per its own pages) — add
  it once it enrolls. Also left out: Winona State's proposed Direct-Entry MS (pending board approval), UMN's Pediatric CNS (not accepting
  applications) and post-DNP AGACNP certificate, Saint Mary's, Bethel's and Crown's RN-to-BSNs (only in older catalogs), Herzing's online
  NP programs (run by its online division, not the Minneapolis campus).
- **Bridges (18):** LPN-only main programs at Alexandria, Pine Tech, Minnesota West, Northland and St. Cloud Tech (the board marks these
  "admits LPNs only"); separate LPN tracks at Anoka-Ramsey, Inver Hills (thin data — confirm it still admits), Minneapolis College, Lake
  Superior, Fond du Lac, Central Lakes, Minnesota North, M State, Northwest Tech, Ridgewater and South Central; Century's track takes LPNs
  or paramedics; Herzing's LPN-to-BSN.
- **Agreements (60):** St. Cloud State's RN-to-BS memorandum with 22 Minnesota State colleges (meeting the terms doesn't guarantee
  admission; "Hibbing Community College" mapped to Minnesota North); Bemidji State's Operation LEAD (7 colleges, guaranteed admission);
  MSU Moorhead dual/automatic acceptance (8); MSU Mankato Maverick Advance Plan and partners (6; Riverland's plan dates from 2022 — check);
  Augsburg RN-BSN partners (8); Winona State dual admission (Minnesota State College Southeast, Riverland); Metro State (Anoka-Ramsey,
  South Central); St. Scholastica (Lake Superior, Fond du Lac); 3 same-school steps to an FNP (Metro State, St. Catherine, CSB/SJU). Eleven
  pathways found by both the college's and the university's research agent were kept once. Not recorded: the Minnesota Alliance for
  Nursing Education (MANE) dual admission with Metro State (being phased out; no current partner list), UMN's Saint Paul College pathway
  (Saint Paul College has no RN program), out-of-state partners (UW-Green Bay, UW-Superior, Mayville State, Minot State, UND).
- **Spot check (2026-11-22):** RCTC ADN (HSRT exam, 2.5 cumulative and science GPA, ranked by HSRT/10 + science-GPA points, deadlines
  March 1 / Sept 15, LPN Mobility needs a MN LPN license and C in BIOL 1217/CHEM 1117/ENGL 1117) matched its admission and FAQ pages;
  Winona State BSN (TEAS 58.7, 3.0 GPA holistic / 3.75 direct admission, Oct 1 and Feb 15 deadlines, 90-100 admitted per term, CCNE,
  Winona and Rochester) matched; Mayo DNAP (3.25 GPA, two years ICU, CCRN, July 1 - Sept 1 window, 39 months, $796/credit, $72,691 total)
  matched — the total has no year on the page, so the card now says so.
- **Known gaps / owner attention:** **Mayo's COA accreditation** is shown on its page as "October 2024 to 2026" — check it was renewed.
  **Accreditation with conditions:** ACEN conditions at Anoka-Ramsey (follow-up report due Feb 2027), Minneapolis College, Lake Superior and
  South Central; Saint Mary's BSN moved to "Approved with Conditions" by the board (June 2025 minutes; the school's pages don't say).
  **Low 2025 first-time rates** (board minimum 75%; statewide 83.44%): Fond du Lac 57.14% (14 takers), Northwest Tech 69.79% (96), Inver
  Hills 70.33% (91), Metro State BSN 70.97% (31), MSU Moorhead 73.47% (49). Ridgewater received a board reprimand (June 2026) over a
  faculty licensing issue; approval unchanged. Inver Hills is merging with Dakota County Technical College (summer 2027). St. Catherine's
  entry-level master's isn't taking applications until April 1, 2027 (Spring 2028 start). Pages that blocked automated reading: Riverland
  (main nursing page; cost null), Minneapolis College (application page), M State (nursing page redirects to a login), and the St.
  Scholastica, Bethany Lutheran, St. Catherine, Bethel, CSP and Crown catalogs. Many costs are per credit or college-wide; several are null
  (Pine Tech, Central Lakes, M State, Minnesota West, Northwest Tech, Bemidji State, some DNPs).
- **Not an NLC state:** the compact bill (HF 1925 / SF 2608) was introduced in 2025 and never left committee (revisor.mn.gov).
- **Tuition (`MN.tuition`, added 2026-11-22):** 45 of 46 schools, College Scorecard 2025-26. Minnesota State colleges charge one resident
  rate statewide (no local district rate), so every school is labeled "in-state". Overrides: Minneapolis College → 174136 (the name match
  picked Minnesota North), University of Minnesota → 174066 (Twin Cities), Central Lakes → 173203 (Brainerd), CSB/SJU → 174747 (College of
  Saint Benedict), Concordia → 173300 (Moorhead). Skipped: Mayo Clinic School of Health Sciences (graduate-only; Scorecard's figure isn't
  comparable).
- **Refresh:** re-pull the board's NCLEX-RN table and annual education report each spring.


# Data sources (schools page — Iowa, added 2026-11-23)

Iowa: **37 schools / 86 programs / 44 transfer agreements** in `data/schools/ia.js` (verified 2026-11-23), built with
docs/ADD_A_STATE.md: every fact from the school's own site, unknowns left `null`.

- **Master roster:** the board's own "List of nursing programs approved by the Iowa Board of Nursing" (a Google Sheet linked from
  dial.iowa.gov/i-need/licenses/medical/nursing-professional-midwifery/nursing-education/iowa-nursing-education-programs) returned
  "410 Gone" on 2026-11-23, so the roster is the board's **Nursing Education & Licensing Data Report** (dial.iowa.gov/media/8940,
  "Approved Nursing Education Program Sites": associate, bachelor's and graduate program locations; education data from 2022-23)
  checked against every program in the board's **"RN Program Data 2025"** NCLEX table. Included: 15 community colleges, the
  University of Iowa, Iowa State, UNI, Purdue University Global's Iowa ASN sites, and 18 private nonprofits.
- **NCLEX-RN pass rates:** "RN Program Data 2025" (linked from the board's Nursing Program Statistics page; NCSBN program summary,
  calendar years 2021-2025 with counts; cards show 2023-2025). The board reports one row per school (Mercy's ASN and BSN, St. Luke's
  ASN and accelerated BSN, and the University of Iowa's BSN and Master's entry are separate rows; Drake's row is its accelerated BSN).
  **Cross-check:** the 2024 rows add up to 2,091 first-time takers / 1,940 passed; NCSBN's 2024 Report 1 for the Iowa board
  (dial.iowa.gov/media/8864) says 2,091 / 1,941 — the one-pass gap is rounding in St. Ambrose's rate (printed "89.11" with no %).
  New, no results yet: **UNI** (BSN first graduates spring 2027; ABSN first cohort Aug 2026) and **Iowa State's accelerated BSN**
  (first cohort summer 2027). Graceland's small Iowa row (1-2 takers a year) predates its new residential Lamoni BSN (fall 2025);
  the card says so.
- **Excluded / not added:** Iowa Wesleyan University (closed 2023; still in the board's table). Upper Iowa University (stopped
  admitting to its RN-to-BSN June 2023; only a 3+1 pre-nursing pathway into Allen College). Clarke's DNP (teach-out through May 2028,
  no new students) and Clarke's RN-to-BSN (not in the 2026-27 catalog). St. Luke's RN-to-BSN ("no longer accepting applications").
  Northwestern College's RN-to-BSN (page gone; not among current programs). Graceland's accelerated BSN in Independence, Missouri
  (out of state). Grand View's RN-to-BSN couldn't be confirmed (missing from current pages), so it isn't listed. No private for-profit
  RN programs are on Iowa's roster. **Purdue University Global** is included: it calls itself "a public, nonprofit institution" and
  College Navigator lists it as public (IPEDS 489779); it is operated with Kaplan, which some readers will find surprising.
  **Waldorf University** is included: the U.S. Department of Education approved its conversion to nonprofit status (Feb 2025).
- **Bridges (9):** separate LPN-only entries at Kirkwood, NICC, NIACC, Southeastern, DMACC, Iowa Central, Iowa Lakes and Purdue
  Global, and St. Ambrose's online LPN-to-BSN. Most Iowa community colleges run a PN-then-ADN ladder (the first year earns a practical
  nursing diploma); at Hawkeye, Iowa Valley, Iowa Western, NCC, Southwestern and WITCC the ADN year itself requires the PN year or an
  LPN license. These are explained in the card notes, not marked as bridges, because new students reach them through the PN year.
- **Agreements (44):** University of Iowa RN-BSN 3+1 (14 colleges; NCC appears on UI's online RN-BSN page but not on its separate 3+1
  page — check), Briar Cliff (8 colleges; its list doesn't say RN-BSN vs BSN — check), Mount Mercy (4 colleges incl. EICC early
  admission), Iowa State (DMACC 3+1, Iowa Valley 2026, Kirkwood), Purdue Global, Waldorf (NIACC, Iowa Lakes), Morningside, St. Ambrose,
  and UI's U2G fast track from its RN-BSN into its DNP NP tracks. Dropped: partners outside Iowa, Loras (no RN program on the roster),
  agreements into programs that don't exist (Allen has no RN-to-BSN; Northwestern's and St. Luke's are closed), and 18 duplicates
  found by both schools' agents.
- **Spot check (2026-11-23):** Kirkwood ADN ($27,791.58 estimated total incl. $17,633 tuition at $229/credit, 77 credits, 2.75
  prerequisite GPA with B- in critical courses, "limited and competitive", CNEA through 2027), Coe BSN (2.70 cumulative GPA, standard
  vs direct entry with direct entry capped at one-third of enrollment) and University of Iowa nurse anesthesia DNP (June 1 deadline,
  one year ICU, BLS/ACLS/PALS, interview in Iowa City, CCNE + COA) matched the schools' pages.
- **Known gaps / owner attention:** **Eastern Iowa Community College** is on Iowa Board of Nursing **conditional approval and
  improvement status** (NCLEX below the 80% benchmark; 2025: 70.09% of 117); a board visit in December 2026 decides its status.
  **Low 2025 first-time rates:** William Penn 50.00% (18 takers; its BSN has only interim board approval), Hawkeye 59.15% (71), Dordt
  69.57% (23), EICC 70.09%, Drake ABSN 72.22% (18; ACEN candidacy until May 2027), Purdue Global 77.11% (83). **Mergers:** St. Luke's
  College is joining Morningside University (interim through 2026); St. Ambrose became Mount Mercy's parent in June 2025 (final federal
  step pending) — records stay under each school's own name for now. Coe's CCNE accreditation runs to June 30, 2027 with a fall 2026
  review; result not posted. Dordt's new MSN-FNP has conditional board approval and CCNE pending. Mercy College of Health Sciences is
  now Mercy Health Sciences University (mercyhealthu.edu). Pages that blocked automated reading: dordt.edu, uiu.edu, the uiowa and
  iastate catalogs, and the NIACC, EICC, NICC, Kirkwood, Iowa Valley, Indian Hills and Iowa Central catalogs. Many costs are null or per
  credit (EICC, NIACC, SCC, Iowa Valley, Iowa Central, UI/ISU/UNI program costs, William Penn BSN).
- **NLC state:** Iowa is a Nurse Licensure Compact member (Iowa Code ch. 152E; the board's Nurse Licensure Compact page).
- **Tuition (`IA.tuition`, added 2026-11-23):** 35 of 37 schools, College Scorecard 2025-26. Iowa's community colleges charge one
  Iowa-resident rate (no separate in-district rate), so all are labeled "in-state". Overrides: EICC → 153311 (Eastern Iowa Community
  College District), Iowa Valley → 153922 (Marshalltown Community College; Ellsworth reports the same rate), Mercy → 153977,
  Graceland → 153366 (Lamoni). Skipped: Allen College (no tuition reported to Scorecard) and Purdue Global (home campus in Indiana).
- **Refresh:** re-check the board's roster sheet link (it may be re-shared) and the yearly RN Program Data table each spring.

# Data sources (schools page — Arkansas, added 2026-11-23)

Arkansas: **36 schools / 94 programs / 33 transfer agreements** in `data/schools/ar.js` (verified 2026-11-23), built with
docs/ADD_A_STATE.md: every fact from the school's own site, unknowns left `null`.

- **Master roster:** the Arkansas State Board of Nursing's approved-program pages (healthy.arkansas.gov/boards-commissions/boards/
  nursing-arkansas-state-board/education/approved-nursing-programs/): "Approved Registered Nursing Associate Degree Programs",
  "Approved Registered Nursing Baccalaureate Degree Programs" and "Post-Baccalaureate Degree Programs" (no revised date shown; read
  2026-11-23). Included: 19 two-year colleges (incl. the ARNEC consortium), 11 public universities and 6 private nonprofits (Baptist Health
  College Little Rock, Jefferson Regional School of Nursing, Harding, John Brown, Ouachita Baptist, Philander Smith).
- **NCLEX-RN pass rates:** the board's "Arkansas Programs – 5 Year NCLEX Licensure Exam Results" (ADN and BSN/Master's-entry tables,
  posted 8/11/2026, linked from the board's NCLEX Exam page). Columns are labeled 2022-2026 but are **fiscal years (July-June)**: UAM's own
  table ("Annual results July 1 – June 30 as reported by the Arkansas State Board of Nursing") matches the board's columns exactly
  (board "2025" BSN 9 of 10 = UAM 2024-25 9 of 10). Cards show 2025-26, 2024-25 and 2023-24 with counts; all campuses of a college are
  combined (Harding's MEPN is its own row; UAMS's BSN and ABSN share one row). **Cross-check:** for all five years the per-program rows add
  up exactly to the board's Arkansas ADN and BSN totals (2025-26: ADN 1,496 / 1,263; BSN 951 / 840; together 2,447 = the all-RN total).
  New, no results yet: Philander Smith BSN, South Arkansas College's traditional RN (SATRN) and UA Rich Mountain's traditional RN.
- **Excluded / not added:** Southeast Arkansas College (closed to new admissions Dec 2023). UAPB's pre-licensure BSN (closed to new
  admissions May 2026; its online RN-BSN is kept). UA Hope-Texarkana (takes part only as an ARNEC site; no program of its own). SAU
  Magnolia's RN-to-BSN (only in the 2025-26 catalog, application page gone — not confirmed as admitting). UARK's DNP AGACNP (not accepting
  students), UCA's BSN-to-DNP (not accepting; MSN FNP kept), Ouachita's online RN-to-BSN (search excerpt says it no longer takes new
  students; page blocked). No private for-profit RN programs are on Arkansas's roster.
- **Bridges (25):** many Arkansas two-year RN programs admit only licensed LPNs (some also paramedics): ARNEC, ASU-Beebe, ASU Three Rivers,
  SAU Tech, UACC Morrilton, Ozarka, ATU-Ozark and UAM's AAS. Most other colleges run a generic track plus a bridge (separate records). Also
  UARK's online LPN-to-BSN and ATU's LPN-to-BSN.
- **Agreements (33):** UCA's RN-to-BSN transfer list (16 colleges, plus ARNEC via UAHT's checklist), UAMS memoranda with 7 colleges
  (they cover UAMS's online RN-to-MNSc, which awards the BSN on the way — mapped to `uams-rnbsn`), NPC's 3+1 with UAM on the NPC campus and
  NPC's agreements with ATU, HSU and UARK, Cossatot → ATU, and internal ADN → RN-BSN at Baptist Health, UALR and ATU. Dropped: 7 duplicates
  found by both schools' agents and UAHT's (no program). Not added: ATU "Nursing" MOUs of unstated type and UAMS "BSN" agreements that are
  scanned images.
- **Spot check (2026-11-23):** UCA BSN (2.75 cumulative / 2.5 science GPA, 125 seats, Feb 15 – Mar 15 for Summer II, ranked by GPA and
  deficits, CCNE), UAMS DNP nurse anesthesia (36 months, 95.5 credits, 2,295 clinical hours, $30,000 a year resident, April 1 – July 1, CCRN,
  COA through fall 2035) and PCCUA's AAS (63 hours, Nelson-Denny + ATI Critical Thinking 55, June 1, ranked by ATI score) matched. Fixed:
  UAMS's "20 per cohort" (not on its pages) removed; PCCUA's ACEN "continuing" wording softened to the seal shown on the page.
- **Known gaps / owner attention:** **Low 2025-26 first-time rates:** UA Cossatot 61.5% (13 takers, new program), UA-EACC 64.7% (17),
  UACC Batesville 67.5% (80), ASU-Mountain Home 72.1% (61), Arkansas State ADN 75.8% (124), ASU Three Rivers 75.8% (62), Ozarka 77.4% (31); the
  board's rule is above 75% two years running for continued full approval. **Baptist Health College Little Rock** is on ACEN "Continuing
  Accreditation with Conditions" and board conditional approval. **UAPB** nursing is only an ACEN candidate (to April 2027). UAMS's
  nurse-midwifery program is new (first class fall 2026; ACME pre-accreditation). UA Rich Mountain's traditional RN says "pending final
  approval". North Arkansas College was renamed UA Northark (April 2026). Jefferson Regional's catalog still points students to Southeast
  Arkansas College (closed) for general education. Many costs are per credit or null (BRTC, NWACC, Northark, Ozarka, UACCM, A-State ADN/BSN,
  UAFS ABSN, Philander). Pages that blocked automated reading: the A-State, ATU, SAU, Harding, JBU, Northark, UAFS, UARM, NPC and UAM catalogs
  and obu.edu pages.
- **NLC state:** Arkansas is a Nurse Licensure Compact member (board's Compact page: original compact 2000, current compact since
  Jan 19, 2018).
- **Tuition (`AR.tuition`, added 2026-11-23):** 33 of 36 schools, College Scorecard 2025-26. Labeled **in-district** for the 8 colleges
  whose own pages show a local/in-county rate (ANC, UACC Batesville, UA-EACC, PCCUA, NPC, SouthArk, UACC Morrilton, Cossatot); the other
  two-year colleges are labeled in-state because College Navigator showed a high-traffic notice (not retried), so a local rate there is
  unconfirmed. Overrides: SAU → 107983 (Main Campus, not SAU Tech), Cossatot → 106795, Northark → 107460, UA Rich Mountain → 107743, UAM →
  106485. Skipped: ARNEC (consortium, no Scorecard record), Jefferson Regional and UAMS (no tuition reported to Scorecard).
- **Refresh:** the board posts new 5-year tables each August; re-check UARM's and SouthArk's new programs and BHCLR's conditions.


# Data sources (schools page — Louisiana, added 2026-11-24)

Louisiana: **31 schools / 111 programs / 19 transfer agreements** in `data/schools/la.js` (verified 2026-11-24), built with
docs/ADD_A_STATE.md: every fact from the school's own site, unknowns left `null`.

- **Master roster:** the Louisiana State Board of Nursing's "LSBN Approved Nursing Education Programs" PDF
  (lsbn.state.la.us/wp-content/uploads/credentialing/schools.pdf, linked from lsbn.state.la.us/schools-nursing/; no revised date shown;
  read 2026-11-24): one diploma program, 13 associate degree programs, 19 baccalaureate programs and the graduate APRN programs.
  Windows' own web client got a 403 from lsbn.state.la.us, but the site's pages and PDFs loaded normally through WebFetch (no block was
  bypassed). Included: 10 two-year colleges (LCTCS colleges, LSU Eunice, Southern University at Shreveport), 12 public universities and 9
  private nonprofits (Baton Rouge General's diploma school, FranU, Dillard, Louisiana Christian, Loyola, Tulane, Holy Cross, Herzing's
  Metairie campus and William Carey University's Baton Rouge site — both out-of-state nonprofits that the roster counts as Louisiana programs).
- **NCLEX-RN pass rates:** the board's annual reports (lsbn.state.la.us/annual-reports/): Appendix B1 "Performance of First Time
  Candidates of Nursing Education Programs in Louisiana on NCLEX-RN" in the 2025 and 2024 reports and Appendix C1 in the 2023 report
  (calendar years, with counts). Cards show 2023-2025; all campuses combined (the board reports one row per program type per school).
  **Cross-check:** every year's per-program rows add up exactly to the board's totals (2025: 2,593 tested / 2,321 passed = 89.51%; 2024:
  2,514 / 2,351; 2023: 2,454 / 2,280). New, no results yet: Tulane's accelerated BSN (first cohort fall 2024; Tulane reports its first
  graduates passed in 2026). Northshore's ASN (first class 2025) and SUNO's BSN (initial approval) have 2025 only; Loyola's BSN 2024-2025.
- **Excluded / not added:** Chamberlain University (private for-profit; 131 of the 2025 first-time takers). Out-of-state schools the
  roster lists only for clinical placements (Emory, WGU, Southwest Mississippi CC, Bradley, Georgetown and others). FranU's RN-to-BSN
  (not in the 2026-27 catalog), Loyola's and Holy Cross's RN-to-BSN (no longer listed), UL Lafayette's BSN-DNP (not admitting),
  McNeese's DNP PMHNP (post-master's only). The roster's ICMSN Adult Health NP/CNS and Adult PMHNP tracks and SUBR's Gerontology NP/CNS
  appear on no school page (likely old roster entries). Agreements dropped: BRCC → Southern (leads to an online MSN), BRCC → Holy Cross and
  BRCC → FranU (those RN-to-BSNs no longer run), and six duplicates found by two agents.
- **Bridges (20):** every two-year college runs a generic ASN plus an LPN-to-RN track (separate records); LSUA also has a paramedic track
  and NSU's "Transition to RN" takes LPNs and paramedics. LPN-to-BSN at NSU, McNeese, Nicholls, Southeastern, ULM, Dillard and Herzing.
- **Agreements (19):** NSU's RN-to-BSN articulation list (BPCC, LDCC, Louisiana Tech, SUSLA, BRCC, Baton Rouge General, Delgado, Fletcher,
  LSUE, SOWELA), SOWELA → McNeese/ULL/ULM, LSUE → McNeese, BRCC → McNeese, Delgado → LSUHNO (EARN) and Nicholls, Fletcher → Nicholls,
  and Louisiana Tech's integrated ASN → RN-BSN. Several BRCC and Delgado agreement documents date from 2011-2018 (noted on each).
- **Spot check (2026-11-24):** Fletcher ASN (5 semesters / 69 credits, HESI A2 75% per section, 2.75 prerequisite GPA, ACEN continuing,
  $14,853.50 total in the 2026-27 handbook), Nicholls BSN (ATI TEAS Proficient, 2.75 GPA in the first 35 hours, CCNE, $9,554 2026-27
  in-state) and FranU DNP nurse anesthesia (36 months, 100 credits, 2,500 clinical hours, 3.0 GPA, June 1, CCRN before interview, COA to
  2028, $115,233.16 total) matched. Fixed: Nicholls's "ranked by GPA, TEAS and repeats" (no ranking method is published), and Fletcher's
  cost now notes that its separate 2026-27 cost sheet says $14,517.00.
- **Known gaps / owner attention:** **Low 2025 first-time rates:** Southern University Baton Rouge BSN 69.3% (114 takers), SUNO 66.7% (9),
  Loyola BSN 74.3% (35), Dillard 76.9% (26), Louisiana Delta 77.0% (74), BRCC 78.6% (131). **Dillard** is on board **probation**, while
  its own pages say "conditionally approved" / "Full Approval" (conflict noted). **Louisiana Christian** restructured its BSN in 2023
  (board initial approval; its 2023-2024 board figures, 56% and 69.6%, are from the old curriculum; no 2025 takers). Louisiana Tech's
  RN-to-BSN and Northshore's ASN are only ACEN candidates; LSUHNO's and Loyola's midwifery programs are ACME pre-accredited. Sites that
  blocked automated reading or failed certificate checks: subr.edu, suno.edu, susla.edu, northshorecollege.edu, solacc.edu, ladelta.edu,
  bpcc.edu, and the Delgado, LSUE, SLCC, McNeese, Southeastern and LSUHNO catalogs — those records rely on catalogs, handbooks or search
  excerpts of the schools' own pages and carry "check with the school". Many costs are null or per credit (Delgado, SOWELA, SLCC,
  Northshore, LDCC, BPCC, SUSLA, SUBR, SUNO, Herzing, NSU pre-licensure).
- **NLC state:** Louisiana has been a Nurse Licensure Compact member since July 1, 2019 (board's Nurse Licensure Compact page).
- **Tuition (`LA.tuition`, added 2026-11-24):** 28 of 31 schools, College Scorecard 2025-26. All labeled in-state: Louisiana's community and
  technical colleges are one statewide system with no local district rate (Scorecard's in- and out-of-state figures are equal for them).
  Override: Tulane → 160755. Skipped: Baton Rouge General and LSU Health New Orleans (no tuition reported to Scorecard) and William Carey
  (home campus in Mississippi).
- **Refresh:** the board posts each year's annual report (with Appendix B1) in the spring; re-check Tulane's first board results,
  Dillard's approval status and Louisiana Christian's new curriculum.


# Data sources (schools page — Wisconsin, added 2026-11-24)

Wisconsin: **39 schools / 132 programs / 140 transfer agreements** in `data/schools/wi.js` (verified 2026-11-24), built with
docs/ADD_A_STATE.md: every fact from the school's own site, unknowns left `null`.

- **Master roster:** the Wisconsin Board of Nursing's "Approved Nursing Schools — In-State Schools" list on the DSPS site
  (dsps.wi.gov/a-z-boards-and-councils-list/nursing/schools-programs/, revised August 26, 2026). It lists schools, not programs, so each
  school's own site supplied its programs. Included: the 16 Wisconsin Technical College System colleges and Lac Courte Oreilles Ojibwe
  University (tribal; typed community college), 7 UW System universities and 15 private nonprofits (Herzing University's Brookfield,
  Kenosha and Madison campuses are one record; Herzing is a 501(c)(3) nonprofit per its own About page).
- **NCLEX-RN pass rates:** the board's yearly NCLEX tables. 2025 is the table on the board's NCLEX Pass Rate page
  (dsps.wi.gov/a-z-boards-and-councils-list/nursing/nclex-pass-rate/). The 2023 and 2024 tables are the board's own PDFs
  (dsps.wi.gov/Documents/2023YearlyPassRate_WI.pdf and "2024YearlyPass Rate_WI.pdf"), which went offline when DSPS moved to its new site;
  they were read from the Internet Archive's copies (web.archive.org, captured 2024-05-18 and 2025-07-26). Rows use NCSBN program codes
  (US505xxxxx) and give "exams delivered", passed and rate per program for the calendar year. **Cross-check:** the board doesn't say whether
  these are first-time takers, and its totals don't match NCSBN's Wisconsin first-time, U.S.-educated figures (2025: board rows 4,065 delivered /
  3,866 passed = 95.1%; NCSBN Table 8 for Wisconsin 3,890 / 3,440 = 88.4%; 2024: 4,246 / 4,078 vs 4,068 / 3,761). NCSBN counts everyone
  testing for a Wisconsin license (including graduates of out-of-state and online programs), while the board's rows appear to follow Wisconsin
  programs' graduates; school-published figures match the board rows (Viterbo 2023 142/143; UW-Milwaukee 2024 270 at 95.93%). So every card
  says "exams delivered and passed per program; the board does not say whether repeat attempts are counted". UW-Milwaukee reports one code
  for its Milwaukee, Waukesha and Parkside BSN sites and its Direct Entry MN; Herzing's BSN is shown by campus. New, no results yet:
  Lakeland's BSN (run with Moraine Park); Concordia's Direct Entry MSN has no separate board row.
- **Excluded / not added:** private for-profit — Arizona College of Nursing (Milwaukee; "authorized to admit, not yet approved"), Bryant &
  Stratton College and Rasmussen University (Green Bay, Wausau). Board NCLEX rows for schools no longer on the roster: Cardinal Stritch
  (closed 2023), Holy Family College (closed), Columbia College of Nursing (merged into Alverno in 2020), George Williams College of Aurora
  University (not on the 2026 roster), College of Menominee Nation (one 2023 taker; not on the roster), Herzing College's old ADN (closed).
  UW-Eau Claire's CNS track (on hold), Concordia's ABSN (replaced by its Direct Entry MSN), Mount Mary's RN-to-BSN and its 1-2-1 with MATC
  (pages removed), Alverno's RN-to-BSN (may be suspended; not confirmed). The Mayo Clinic Health System–Franciscan anesthesia school in
  La Crosse isn't a separate record: Viterbo grants the DNP.
- **Roster notes:** **UW-Stevens Point** offers no standalone pre-licensure BSN on its own site; its route is the 1+2+1 with Mid-State,
  Northcentral and Nicolet (ADN, then UWSP's RN-to-BSN), so it is RN-to-BSN only here. **UW-Superior** ("authorized to admit, not yet board
  approved") shows only a new online RN-to-BSN (first offered 2025-26, seeking CCNE). **Carroll University's Milwaukee ADN** (board row
  US50408700) is Carroll's own six-semester evening ADN (NLN CNEA). **Lakeland University's** BSN is delivered jointly with Moraine Park
  Technical College.
- **Bridges (18):** 14 technical-college LPN-to-ADN entries, paramedic-to-RN at Madison College, FVTC and NWTC, and Herzing's LPN-to-BSN.
  Every WTCS ADN also has a practical-nursing exit after the first year. CVTC's "advanced placement" entry wasn't described clearly enough to
  add as a bridge.
- **Agreements (140):** most come from the 2021 statewide agreement between all 16 WTCS colleges and UW's BSN@Home online RN-to-BSN
  (Madison, Milwaukee, Eau Claire, Oshkosh, Green Bay, Stevens Point; UW-Superior honors it). That agreement was due for review on
  June 1, 2026 — check that it was renewed. Named partnerships: MATC → UW-Milwaukee, Mid-State/Northcentral/Nicolet → UW-Stevens Point
  (1+2+1), Northwood → UW-Superior, Northcentral → UW Oshkosh, Moraine Park → Lakeland, Western → Viterbo, and WTCS → Concordia, Herzing,
  Marian, Viterbo, Lakeland and Edgewood (ADN-to-MSN) routes listed on the colleges' transfer pages. Dropped: 26 duplicates found by two
  agents, and two pointing to RN-to-BSN programs that no longer run (Mount Mary, Alverno).
- **Spot check (2026-11-24):** Madison College ADN (65 credits / 2 years, $14,906.30 estimated program cost, $157.45 per credit 2026-27, ACEN
  continuing accreditation, Madison/Reedsburg/Watertown), UW-Green Bay BSN (3.00 GPA, 30 college credits, resume + video reflection, two
  attempts per prerequisite, January 15 / August 15 deadlines) and UW Oshkosh DNP nurse anesthesia (95 credits / 36 months, 3.0 GPA, CCRN,
  one year of critical-care experience, three references incl. a CRNA, December 1 deadline, $105,133.65 program tuition) matched the schools'
  pages. No fixes were needed.
- **Known gaps / owner attention:** **Low board rates:** Lac Courte Oreilles ADN 35% in 2025 (20 delivered; 35-38% in 2023-2024 too), Mount
  Mary BSN 70% (30), Herzing's Madison ADN 75% (4), Carroll's Milwaukee ADN 84.6% (13). **LCO's** pages contradict each other on ACEN status
  (a release says initial accreditation in 2024; the program page and catalog still say candidacy) — flagged "check with the school".
  Southwest Tech has ACEN continuing accreditation with conditions. Sites that blocked automated reading or refused connections:
  northwoodtech.edu (facts from its FY26 cost-sheet PDFs), Nicolet's transfer guides, the UW-Madison and UW-Eau Claire catalogs, Marquette's
  catalog, Wisconsin Lutheran's and Carroll's catalogs, WCTC's and Moraine Park's catalogs, Lakeshore's 2-2-1 page. Some UW-Madison and UWEC
  values come from search excerpts of the schools' own pages and say so. Lakeshore Technical College's site now redirects to lakeshore.edu.
- **NLC state:** Wisconsin joined the enhanced Nurse Licensure Compact on January 19, 2018 (NCSBN NLC map; the board's NCLEX page explains
  Wisconsin multistate licenses).
- **Tuition (`WI.tuition`, added 2026-11-24):** all 39 schools, College Scorecard 2025-26. All labeled in-state: WTCS tuition is set statewide
  (every college charges the same per-credit rate, $157.45 in 2026-27), so there is no local district rate. Overrides: Nicolet → 239442,
  UW-Milwaukee → 240453 (not the UW Flex record), UW-Madison → 240444, UW-Eau Claire → 240268, UW Oshkosh → 240365, Herzing → 240392
  (Herzing University-Madison; its Brookfield and Kenosha campuses report separately).
- **Refresh:** the board posts each year's table on its NCLEX page early in the year (save a copy — older years are taken down). Re-check
  UW-Superior's and UW-Stevens Point's pre-licensure plans, Lakeland's first results, LCO's accreditation and the BSN@Home agreement renewal.

# Data sources (schools page — Illinois wave 1, added 2026-12-07)

Illinois wave 1: **78 schools / 147 programs / 79 transfer agreements** in `data/schools/il.js` (verified 2026-12-07), built with
docs/ADD_A_STATE.md: every fact from the school's own site, unknowns left `null`. Wave 1 = every public/nonprofit pre-licensure program
(ADN, BSN, accelerated BSN, entry-level master's) and RN-to-BSN; **graduate APRN programs (NP, CRNA, CNM, CNS) are wave 2.**

- **Master roster:** IDFPR's "Illinois Approved Nursing Education Programs" (idfpr.illinois.gov/forms/dpr/nurseschools.pdf, revised
  November 24, 2026), which lists LPN, hospital (diploma), associate, baccalaureate (ACCL = also an accelerated BSN) and master's entry-level
  programs with their US49 school codes. Two RN-to-BSN-only public universities not on that list were added for their RN-to-BSN:
  Governors State (UIS turned out to offer only UIC's BSN on its campus, so it has no record).
- **NCLEX-RN pass rates:** IDFPR's five-year NCLEX summary (idfpr.illinois.gov/content/dam/soi/en/web/nursing/documents/pdf/
  ilapnursingedprogpassrates.pdf): first-time takers per program, calendar years 2021-2025 with candidates, passed and rate; cards show
  2023-2025. **Cross-check:** 2025 program rows add up to 6,345 tested / 5,380 passed (84.7%) against the board's state total of 6,351 / 85%
  (within 6 candidates; the table doesn't explain the gap). Judson/Ambria's 2023 ADN row reads "0 49 98" (a typo in the board's table); it
  isn't used. The board reports one BSN figure per school (traditional and accelerated together) and one row per master's entry program.
  New, no results yet: Graham College of Nursing BSN, Concordia Chicago BSN (approved 2023, no takers through 2025), North Central MENP,
  Loyola's new Master of Nursing; Elmhurst's online MENP has no separate row (the board's Elmhurst MENP row is shown on the on-campus
  program only). DePaul's new BSN has one taker (2023).
- **Excluded / not added:** private for-profit — Chamberlain University (Addison, Chicago, Tinley Park) and Rasmussen University (Aurora,
  Mokena, Rockford). **CAAN Academy of Nursing** (Matteson; LPN-to-RN ADN): its homepage says it is a 501(c)(3), but Illinois workNet lists
  its costs under proprietary schools, College Navigator didn't answer, and it names no ACEN/CNEA program accreditation (ABHES for the
  institution) — left out until its ownership is confirmed. **Ambria College of Nursing at Judson University** (ADN, LPN bridge, new BSN):
  Judson University (IPEDS 146339, private not-for-profit) announced it was acquiring Ambria in May 2024 and the HLC approved Ambria as an
  additional location of Judson by September 2025, but the College Scorecard still lists "Ambria College of Nursing" (IPEDS 457527, Hoffman
  Estates) as private for-profit and no Judson page says Judson awards the AAS — left out until confirmed. **Trinity Christian College**
  (BSN; in the NCLEX table, not on the roster): closed after 2025-26 (trnty.edu teach-out page). **Graham Hospital School of Nursing**
  diploma: phasing out (only BSN applications accepted; last diploma class graduates spring 2027). **NEIU** master's entry (roster 511900):
  not admitting yet (awaiting HLC and Board of Nursing; first cohort targeted fall 2027). **Not admitting / not found:** SIU Carbondale
  RN-to-BSN (paused for curriculum revision, relaunch fall 2027), WIU RN-to-BSN ("Temp Suspend: 2024"), Lewis RN-to-BSN ("not accepting
  applications"), Loyola accelerated BSN (replaced by the Master of Nursing, fall 2026) and RN-to-BSN, St. John's accelerated BSN (not in the
  2026-27 catalog), Saint Anthony accelerated BSN (old page 404; an admissions agent later saw an Accelerated BSN page — check), Parkland's
  paramedic-to-ADN (runs only with enough applicants; not on the fall 2027 list), RN-to-BSNs at Illinois College, North Park, Saint Xavier,
  Millikin and Chicago State (no current program page). Aurora University's George Williams campus is in Wisconsin.
- **Bridges (29):** LPN-to-RN entries at 24 community colleges (John A. Logan's two ADNs, Shawnee's and SIC's ADNs admit only LPNs),
  LPN-to-BSN tracks at Saint Xavier, St. John's and Rockford (new, first cohort Spring 2027), and ICC's Healthcare Professional to RN
  (LPN, paramedic or respiratory therapist).
- **Agreements (79):** named ADN → RN-to-BSN partnerships from either school's own pages: Olivet (13 colleges' transfer guides), NIU (10),
  UIC (10), SIUE (9), EIU (8), USF Joliet (7), Illinois State (6), Governors State (4: Prairie State pathway, COD 3+1, Waubonsee dual
  degree, Kaskaskia), Aurora, Methodist, OSF Saint Francis, OSF Saint Anthony (2 each), and Elmhurst, Trinity QC, Lakeview, Blessing-Rieman
  (John Wood 3+1) (1 each). Dropped: 15 duplicates found by both schools' agents, 9 pointing to RN-to-BSNs that aren't running or don't
  exist (SIU Carbondale paused, Lewis not admitting, Loyola and North Park none current, Bradley none, Graham's BSN is pre-licensure), and
  Lewis and Clark → UIC (seen only in a search excerpt).
  Rend Lake → Illinois State rests on a 2019 MOU with a maximum five-year term (may have expired); Heartland → Illinois State on a 2016 item.
- **Review fixes (orchestrator):** values taken only from search-result excerpts were removed (McHenry catalog prerequisites/GPA,
  Oakton length, Bradley ABSN prerequisites/GPA, Dominican RN-BSN GPA/deadline/format/length, SIUE deadlines, Parkland CNA preference,
  Lewis and Clark tuition); South Suburban's program records were reduced to the roster listing because ssc.edu refused connections
  during the program research (its admissions block was filled later from the school's own page). One source link with spaces was encoded.
- **Known gaps:** catalogs that blocked automated reading or failed: COD, Elgin, Oakton, McHenry (certificate), Highland, Parkland,
  Lewis and Clark, Bradley, Lewis, Millikin, Governors State, NIU, USF, DePaul, Loyola, Dominican, Roosevelt, Judson. No tuition published:
  National Louis, Concordia Chicago, CAAN. Lakeview's entrance-test page returned 403.
- **Board low-pass-rate notices (IDFPR roster, 2025):** below 75% — Heartland and Sauk Valley (ADN), Graham (diploma), Illinois College
  (BSN, 7th year), Chicago State (BSN), National Louis (BSN); Spoon River ADN two or more years. Recovered to 75%+: Morton, Roosevelt.
- **Spot check (2026-12-07):** Lake Land ADN (Fall 2027 checklist rev. 11/2026: Feb 1 deadline, HESI A2 minimum 75, two attempts per
  cycle, scores valid 5 years, points rubric, in-district first, $15,990-$16,308 estimated in-district cost at $159 per semester hour, ACEN
  continuing: match; prerequisite corrected to BIO 100 **or** BIO 225), NIU BSN (2.75 prerequisite and overall GPA, no entrance exam,
  Nov 1-Jan 15 / Apr 1-Jun 15 windows, one repeat with highest grade, CCNE: match; seat count corrected to "about 86 each fall and spring"
  instead of a doubled figure, and the FAQ's Jan 1 vs Jan 15 wording noted), OSF Saint Francis RN-to-BSN (online, 3 semesters / 30
  credits, 18 or 14 months, 33 credits for ADN/diploma, $544 per semester hour, 2.5 GPA, two repeats within five years, no science time
  limit for RNs in the 2026-27 catalog dated 8/24/2026, CCNE: match; tuition year removed because the page prints none beside the rate).
- **Tuition:** `IL.tuition` covers 70 of 78 schools (College Scorecard 2025-26). Illinois community colleges are district colleges, so their
  figure is labeled in-district (checked: SWIC's College Navigator 2024-25 in-district $3,960 equals Scorecard's resident figure). Not
  matched: Graham and Instituto (Scorecard matched other schools), St. John's, Trinity QC, Lakeview, Blessing-Rieman, Rush and Rosalind
  Franklin (no 2025-26 figure).
- **Compact:** Illinois is **not** an NLC state (NCSBN's NLC implementation chart lists Idaho then Indiana; HB 4369 was only assigned to
  committee in 2026).

## Structured admissions: Colorado pilot (added 2026-11-24)

- **What:** `CO.admissions` in data/schools/co.js — one record per program with standard prerequisite categories, GPA
  minimums, entrance exam, selection method, points sheet, retake rule, local priority and seats, each a value,
  `"not_published"` or `"see_text"`, with the school's own wording and source links. Field rules:
  docs/ADMISSIONS_FIELDS.md and tools/state-build/ADMISSIONS_BRIEF.md. Written by tools/state-build/apply_admissions.js.
  Program cards show it in place of the older prerequisite and admission text (owner approved 2026-11-24).
- **Method:** five research agents re-read every Colorado program on the schools' own sites (program pages, admissions
  packets, points/ranking PDFs, handbooks, catalogs). 50 of 53 programs filled; 287 prerequisite rows (the visible
  records list 167).
- **Couldn't be read (placeholders, "check with the school"):** Lamar CC (every lamarcc.edu page returned an empty
  redirect; catalog certificate expired), AdventHealth University (ahu.edu blocks automated reading; search excerpts
  were not used), CSU Pueblo 3+2 Direct-Entry MSN (catalog.csupueblo.edu refused connections). CSU Pueblo's BSN/ABSN
  GPA and retake fields are `not_published` for the same reason.
- **Spot check (orchestrator):** Pikes Peak ADN (GPA 2.5 posted, 7/15-year limits, 73 points, randomized ties, TEAS
  70/60 and 2 attempts, BIO attempts averaged: all match), Rocky Vista CRNA (3.00 GPAs, GRE 300 within 3 years, organic
  chem/biochem B within 5 years: match), UNC BSN (agent had used the Spring 2027 criteria; switched to the current
  Summer/Fall 2027 PDF: HESI minimum 80% or 70% depending on prerequisite GPA, HESI 25%/surveys 5%, second attempt
  counts). The brief now says to use the newest admission cycle.
- **Differences from the visible records:** listed per program in docs/admissions-review/CO.md; the cards now show the
  re-researched details, and 20 outdated or missing deadlines in co.js were updated from the same research (e.g. UCCS BSN's prerequisite list is outdated; Front Range uses a published 100-point table; CU Anschutz BS-to-DNP
  tracks require statistics and nursing research).

## Structured admissions: Arizona (added 2026-11-24)

- **What:** `AZ.admissions` in data/schools/az.js, same fields and tooling as the Colorado pilot
  (docs/REFRESH_ADMISSIONS.md). Four research agents re-read all 42 Arizona programs on the schools' own sites.
- **Filled:** 42 of 42 (no "couldn't re-check" placeholders).
- **Partly blocked (gaps recorded as `not_published`, nothing bypassed):** maricopa.edu district pages and several
  Maricopa college pages returned 403; Maricopa's record rests on Scottsdale CC's March 2026 prep-guide PDFs and Estrella
  Mountain's nursing FAQ (both Maricopa colleges). Mohave's catalog (catalog.mohave.edu) returned 403, so Mohave uses its
  program page only. catalog.pima.edu returned 403; Pima uses its program page and points rubric (revised 10/01/2026).
  Coconino's old tip-sheet and FAQ PDFs now return 404.
- **Orchestrator corrections:** ASU BSN/ABSN points `max` set to `not_published` (ASU publishes a 50% GPA / 50% TEAS
  weighting, not a point total; the agent's "2.000" was its own arithmetic). U of A nurse anesthesia deadline no longer
  guesses a year. NAU's "only once per application cycle" HESI rule is recorded as 1 attempt.
- **Spot check (orchestrator):** Arizona Western ADN (2.5 GPA, HESI 75% on Math/English/Cumulative within 24 months, 3
  retests per 12 months after 60 days, 445 points, ties by date then lottery, Mar 1 / Sep 1: all match the application
  PDF); GCU BSN (3.25 prerequisite GPA, HESI 80/80/75 in one attempt, 4 attempts in 2 years, 7-year limit, 40%/15%
  weights, Jan 15/May 15/Sep 15: match the students.gcu.edu page and the Fall 2026 handbook); U of A nurse anesthesia
  (B-or-better science and statistics prerequisites within 10 years, 1 year ICU in the last 3, CCRN/ACLS/BLS/PALS,
  Aug 1 deadline, Summer 2028 next start: match).
- **Flagged for the owner (not removed):** ASU's nurse anesthesia DNP says it is pending COA accreditation; NAU says
  Traditional at Pima West, Compressed at North Valley and Yuma, and the Flagstaff ABSN are not accepting applications,
  and its DNP is not admitting; GCU's main-campus BSN now admits only students without prior college credit (others are
  pointed to the ABSN), and GCU's NP handbook (cumulative 3.0, no conditional admits) conflicts with the older "GPA or
  GRE/GMAT" record; Coconino now uses the TEAS (66.1%) with one fall intake of about 30, not the NLN NEX twice a year;
  Maricopa's quoted wait is about 7-8 semesters, not 2-3; Pima no longer requires WRT 101 to apply.
- **Differences per program:** docs/admissions-review/az.md.

## Structured admissions: California (added 2026-11-24 to 2026-11-25, three waves)

- **What:** `CA.admissions` in data/schools/ca.js, same fields and tooling as the Colorado pilot
  (docs/REFRESH_ADMISSIONS.md). 278 programs re-read on the schools' own sites in three waves (93 / 94 / 91 programs;
  wave 3 = the CSUs not yet covered plus the private non-profit universities, 8 research agents).
- **Filled:** 250 of 278. **"Couldn't re-check" placeholders: 28**, all because the school's site could not be read
  (nothing bypassed): wave 1, 17 (12 Los Angeles Community College District programs, CCSF and Fresno City return 403;
  USD entry-level MSN pages unreadable; SFSU BSN and ELM bulletin refused connections); wave 2, 3 (De Anza, Ohlone,
  Madera return 403); wave 3, 8 (Simpson University 2 and Pacific Union College 4: every page and PDF returns 403;
  Fresno Pacific RN-BSN: program page and catalog return 403; Cal State LA ADN-BSN Collaborative: page returns 403 and
  the only readable source was a 2022 brochure).
- **Partly blocked in wave 3 (gaps recorded as `not_published`):** www.cui.edu returned 403, so Concordia Irvine rests
  on catalog.cui.edu (no deadlines); catalog.csumb.edu 403; catalog.biola.edu and catalog.vanguard.edu refused
  connections; Sonoma State's points sheet (a Google Drive PDF) had no readable text, so its point values are not recorded.
- **Orchestrator corrections (wave 3):** values are `see_text` (check with the school) where the school's own pages
  disagree: Biola BSN minimum GPA (3.2 vs 3.0 for transfers), CSUSB BSN prerequisite grades (C in all 8 vs 2 of 4
  science and 2 of 4 non-science), National University nurse anesthesia prerequisite recency (program page 10 years vs
  catalog no limit, different course lists), Weimar ASN science recency (5 vs 7 years on one page). Sonoma State BSN
  points and Mount St. Mary's ABSN seats (40 per cohort, cohorts per year not stated) moved to text.
- **Spot checks:** wave 1 Pasadena ADN, SDSU BSN, UCLA DNP-FNP; wave 2 CSUB BSN and DNP-FNP matched, Palomar ADN
  corrected; wave 3 Weimar ASN (3.0 prerequisite GPA, C (76%) per course, Kaplan 65%, two-course repeat rule, Weimar
  pre-nursing priority, no dates: match; science recency conflict found and set to `see_text`), SJSU BSN (3.3
  prerequisite GPA, sciences within 5 years of the deadline, TEAS 84 with two attempts, first passing attempt counts,
  impaction score without published points, Fall 2027 Jan 15 - Feb 15, 2027: match), CSUSB DNP-FNP (3.0 cumulative in
  the nursing degree, statistics, interview, 2,000 RN hours, Inland Empire preference, Feb 1, 2027 priority deadline: match).
- **Flagged for the owner (not removed):** wave 1-2 items are in docs/STATE_QUEUE.md history (College of the Sequoias
  year-round RN paused; Merced LVN-to-RN paused; Bakersfield LVN-RN not accepting; Mission LVN-RN closed with no next
  dates; Saddleback Fall 2027 final cohort under current criteria; Merritt Fall 2027 rules much stricter). Wave 3:
  Point Loma says it does not admit nursing transfer students and is not taking 3-year BSN or LVN-to-BSN applications
  for 2025-26 and 2026-27, and its MSN-FNP is not taking applications; Cal State LA's standalone RN-BSN is on hold;
  Sonoma State's traditional RN-to-BSN track is not admitting (the CNECM track is); SJSU's LVN 30-unit option is not
  accepting applications; CSUCI's post-master's nurse educator is not accepting applications; Westmont's MEPN is pending
  CCNE accreditation; Vanguard paused 2026 summer enrollment; Fresno Pacific restarted its RN-BSN for August 2026
  (record could not be verified); WesternU lists an MSN-PMHNP the site has no record for; Pepperdine's ELM page gives
  both 3.3 and 3.0 GPA; Vanguard's BSN deadlines differ between pages; Mount St. Mary's ABSN grows to 15 months from Fall 2027.
- **Differences per program:** docs/admissions-review/ca.md.

## Structured admissions: Missouri (added 2026-11-25, two waves)

- **What:** `MO.admissions` in data/schools/mo.js, same fields and tooling as the Colorado pilot
  (docs/REFRESH_ADMISSIONS.md). 168 programs re-read on the schools' own sites in two waves (84 / 84 programs;
  wave 2 = the private universities plus Truman, Missouri Southern and Missouri Western, 9 research agents).
- **Filled:** 148 of 168. **"Couldn't re-check" placeholders: 20**, all because the school's site could not be read
  (nothing bypassed): wave 1, 15 (Missouri State all 10: catalog.missouristate.edu 403; Mizzou traditional BSN: catalog
  refused connections; UMSL RN-BSN and 68C-BSN: bulletin refused connections; St. Charles ADN and LPN bridge: catalog
  403); wave 2, 5 (Maryville Freshman Direct Entry and Fast Track BSN: catalog.maryville.edu 403 and the program pages
  point to it; College of the Ozarks BSN: catalog.cofo.edu 403; Mercy College Cape Girardeau ADN and LPN bridge:
  sehcollege.edu 403, only 2021 fact sheets readable).
- **Partly blocked in wave 2 (gaps recorded as `not_published`):** catalog.slu.edu and catalog.missouriwestern.edu
  refused connections; catalog.sbuniv.edu, catalog.mobap.edu, catalog.rockhurst.edu and catalog.avila.edu returned 403.
- **Orchestrator corrections (wave 2):** Southwest Baptist ASN and LPN bridge: grade, recency, selection, repeat and
  deadline values that came only from SBU's 2022-23 catalog PDF were set to `not_published` (older cycle; the current
  catalog is blocked). Six "repeat a course only once" rules were recorded with `counts: see_text` (the schools state an
  attempt limit but not which grade counts). Goldfarb CRNA: PACU/ED experience "may be considered" with ventilator,
  invasive-monitoring and vasoactive-infusion care (the agent had it as not accepted); the cohort start year is not
  stated on the page, so it is no longer written as 2028.
- **Spot checks:** wave 1 OTC ADN, UMKC BSN, Mizzou FNP DNP; wave 2 Hannibal-LaGrange ASN (no admission GPA or exam
  for the generic ASN, C or better in science and behavioral science support courses, sciences within 5 years with an
  LPN waiver, first-come first-served with a waiting list and more HLGU credits given higher consideration: match the
  2026-27 catalog and handbook), Missouri Western BSN (2.7 cumulative GPA, TEAS 58.7% with 2 attempts per calendar year
  valid 3 years, C in every support course, starred courses within 10 years, about 60 admitted twice a year, Jan 15 /
  Aug 15 deadlines: match the admissions page and the 2026-27 sample plan), Goldfarb DNP nurse anesthesia (3.0
  cumulative and science GPA, B- prerequisites with no time limit, CCRN, 12 months ICU, no GRE, 15-20 seats, July 1,
  2026 - March 1, 2027 cycle: match; PACU wording corrected).
- **Flagged for the owner (not removed):** wave 1 items are in docs/STATE_QUEUE.md history (Franklin Tech RN diploma
  applications closed; UMKC BSN-to-DNP paused except CRNA until Aug 2027; several page-vs-handbook conflicts). Wave 2:
  no closures confirmed. Maryville's Evening/Weekend BSN has its own application page but is not on the main nursing
  page (status unclear). Goldfarb's CRNA page now requires CCRN and a 3.0 science GPA (older record said CCRN not
  mentioned), and its NP pages now require 1 year of RN experience. WGU's BSN no longer lists courses to finish before
  applying (they are WGU's own pre-nursing terms). SLU's NP programs moved to rolling admission. Culver-Stockton's BSN
  is still under initial board approval. Conflicts left as `see_text`: Goldfarb A&P/micro recency (7 vs 5 years);
  Missouri Southern handbook vs web page (chemistry and statistics options, HESI sections, notification date); Missouri
  Western application portal (own portal vs NursingCAS link); Truman deadline (rolling from Aug 1 vs Jan 15); Stephens
  FAQ (2.5 GPA, ACT 22) vs 2026-27 handbook (3.4 GPA, ACT 20); Park TEAS (60 vs 58.7%); Avila RN-BSN GPA (2.5 vs 2.8);
  Graceland BSN GPA (2.5 / 2.75); Central Methodist ABSN TEAS (requirements page omits it, application PDF lists it).
- **Differences per program:** docs/admissions-review/mo.md.

## Structured admissions: Washington (added 2026-11-26)

- **What:** `WA.admissions` in data/schools/wa.js, same fields and tooling as the Colorado pilot
  (docs/REFRESH_ADMISSIONS.md). 91 programs re-read on the schools' own sites in one wave (9 research agents).
- **Filled:** 78 of 91. **"Couldn't re-check" placeholders: 13**, all because the school's site could not be read
  (nothing bypassed): Washington State University BSN, RN-BSN, FNP and PMHNP (nursing.wsu.edu, healthprofessions.wsu.edu
  and vancouver.wsu.edu 403; catalog.wsu.edu empty); Gonzaga BSN, ABSN, FNP, PMHNP and CRNA (gonzaga.edu and
  catalog.gonzaga.edu 403); Seattle Pacific BSN (spu.edu 403, catalog refused connections); Whatcom ADN (whatcom.edu
  403); Bellevue RN-BSN (bellevuecollege.edu 403; the readable 2025-26 handbooks defer admission rules to the catalog);
  Walla Walla CC LPN-ADN bridge (wwcc.edu pages 403; the 2026 admission guide PDF gives no separate LPN prerequisite list).
- **Partly blocked (gaps recorded as `not_published`):** Bellevue ADN (only the Winter 2027 criteria PDF readable; no
  deadline); Everett ADN (application-process page empty; points PDF and catalog readable); Walla Walla CC ADN (only the
  2026 admission guide, Fall 2026 cohort, readable; no newer guide posted); Lower Columbia (a cycle PDF failed with a
  certificate error, Google Docs need sign-in); Whitworth (catalog.whitworth.edu refused HTTPS). Edmonds' packet and
  rubric are hosted on Adobe/Google Drive, not the college's site, so they were not used. Renton Tech's requirements
  come from the college's own Canvas page (rtc.instructure.com, linked from rtc.edu).
- **Orchestrator corrections:** Seattle U's December 1 deadlines no longer name a year (the pages give none). Whitworth's
  prerequisite courses are taken at Whitworth after first-year direct admission, so the record lists no admission
  prerequisites and explains this in notes. Seven "repeat as often as needed / up to N times" rules (Seattle Colleges,
  Clover Park, Highline, Renton Tech, Pierce ADN and LPN bridge, Whitworth) were recorded with `counts: see_text` (an
  attempt rule is stated but not which grade counts). Wenatchee Valley ADN points `max` set to `not_published` (the page
  lists category maximums but no total).
- **Spot checks:** Skagit Valley ADN (3.0 science and cumulative prerequisite GPA, C per course, sciences within 10
  years, no exam, 60-point sheet with GPA x 10 plus 14-20 NAC/LPN or 6-10 other certification points, science GPA breaks
  ties, Jan 8 and June 25, 2027 packet deadlines: match the FAQ, nursing page and May 2025 score sheet), EWU BSN (3.0
  cumulative and prerequisite GPA, C minimum, no prerequisite expiration, holistic review with interview, priority for
  40+ EWU credits, Dec 15, 2026 - Jan 31, 2027 window: match), UW DNP-FNP (3.0 in the last 60 semester / 90 quarter
  credits, statistics within 5 years, no GRE, Jan 15, 2027 priority and May 1, 2027 space-available deadlines: match).
- **Flagged for the owner (not removed):** PLU traditional BSN: the transfer apply page says it is NOT accepting
  transfer nursing applications for Spring or Fall 2027 (the nursing page still shows a passed Sept 18, 2026 deadline);
  first-year direct admission is still open. Walla Walla CC's guide says a curriculum revision "may affect" LPN-ADN
  admission in 2026-27 and beyond. Centralia's spring LPN entry runs every other year. Wenatchee RN-BSN Fall 2026 is
  full (late applicants waitlisted). Renton Tech: TEAS and NA certificate are now optional points, not requirements, and
  per-course minimums are 3.0 (2.7 for math and psychology), replacing the older unverified figures. Whitworth is a new
  program (initial board approval, CCNE expected by spring 2029). Conflicts left as `see_text` or noted: Shoreline
  closing dates (Jan 10 vs 11, Apr 3 vs 5, 2027); Bellingham Tech portal reopening (Jan 15 vs Apr 1, 2027); Edmonds cycle
  year; Grays Harbor TEAS (59 vs 59.5%); Olympic NURSE 152 cutoff (2.2 vs 2.22); Pierce part-time option and LPN windows;
  Lower Columbia LPN hours (3 vs 5 years) and statistics course; Columbia Basin LPN-BSN cohort size (16 vs 18) and
  prerequisite timing; Green River acceptance rate (45 vs 55%); Wenatchee LPN-BSN GPA (2.0 on current pages vs 2.5 in
  the catalog); Seattle U BSN GPA (2.0 vs 3.0 in an older guide); Walla Walla U priority deadline (March 1 vs 15);
  UW Tacoma and UW Bothell RN-BSN catalog vs program-page prerequisites; Yakima Valley deadline tables.
- **Differences per program:** docs/admissions-review/wa.md.

## Structured admissions: Oregon (added 2026-11-26)

- **What:** `OR.admissions` in data/schools/or.js, same fields and tooling as the Colorado pilot
  (docs/REFRESH_ADMISSIONS.md). 50 programs re-read on the schools' own sites in one wave (5 research agents).
- **Filled:** 46 of 50. **"Couldn't re-check" placeholders: 4**, all because the school's site could not be read
  (nothing bypassed): Mt. Hood CC ADN (mhcc.edu 403, catalog.mhcc.edu refused connections); Rogue CC ADN (roguecc.edu
  403 on every page; old application PDF 404); Klamath CC ADN (catalog.klamathcc.edu 403, so the prerequisite course
  list could not be read; the RN page says applications open January 2027 for Fall 2027); Blue Mountain CC ADN (the
  prerequisite list and points guide are SharePoint files that need a login, catalog.bluecc.edu 403).
- **Stale cycles:** the RN-to-BSN partner pages (Chemeketa, Linn-Benton, Klamath, COCC, TVCC, Lane) and Chemeketa's
  LPN-RN page, Umpqua's ADN page and Walla Walla U Portland still show 2026 dates that have passed; records say so.
  Tillamook Bay's application page already says Fall 2028 (its packet: apply by April 30, 2027 for a Sept 20, 2027 start).
- **Spot checks:** Clatsop ADN (3.0 GPA on 28 prerequisite credits, C or above, math and sciences after Sept 1, 2020
  (7 years), TEAS Proficient taken within 6 months, Phase 1 max 60 + Phase 2 max 40 points, Jan 4 - Feb 16, 2027
  window: match the 2027 application instructions PDF), Linfield BSN (3.0 prerequisite and science GPA, 2.65 A&P GPA,
  C minimum, A&P and micro within 7 years, no exam, A&P retake rule, April 1 fall / Oct 1 spring: match), OHSU DNP-FNP
  (3.0 GPA, no course prerequisites, no GRE, Nov 1, 2026 priority and Jan 5, 2027 final deadlines: match).
- **Flagged for the owner (not removed):** Oregon Coast CC LPN-to-RN: "will not be accepting LPN applications in 2027".
  Klamath CC's LPN-to-RN transition is on hold for 2027 (resumes 2028; it has no separate record). OHSU nurse
  anesthesia (Summer 2027 closed Oct 12, 2026; reopens Aug 2027) and nurse-midwifery (Fall 2027 closed) are closed for
  this cycle. OHSU RN-to-BSN now lists course prerequisites (A&P, micro, nutrition, human development, writing; C- or
  better) where the old record had none. SWOCC's Fall 2027 packet changed its prerequisites (CHEM 110 and PHL 102
  dropped; BI 149 Genetics added; 28 credits to apply) and cohort (40-45). Oregon Coast ADN now says there is no time
  limit on math/science (old record: 7 years). Conflicts left as `see_text` or noted: Clackamas (56 vs 50 Phase I points,
  30-36 vs 30 seats, 30 vs 28 credits); Tillamook Bay prerequisite timing; Bushnell ABSN GPA (3.25 catalog vs 3.0 web)
  and science grades; Lane packet point values; Lane bridge micro recency (7 vs 10 years); Umpqua C vs C-; TVCC LPN
  bridge window and science recency (5 vs 5-10 years); OHSU RN-BSN GPA (3.0 vs "will still consider below 3.0"); OHSU
  nurse-midwifery deadline (Oct 13 vs Oct 6); Walla Walla U Portland priority deadline (March 15 vs 1); George Fox BSN
  math (MATH 180 vs 120).
- **Differences per program:** docs/admissions-review/or.md.

## Structured admissions: Nevada (added 2026-11-26)

- **What:** `NV.admissions` in data/schools/nv.js, same fields and tooling as the Colorado pilot
  (docs/REFRESH_ADMISSIONS.md). 31 programs re-read on the schools' own sites in one wave (9 research agents, one per school).
- **Filled:** 23 of 31. **"Couldn't re-check" placeholders: 8**, all because the school's site could not be read
  (nothing bypassed): Truckee Meadows CC ADN and RN-to-BSN (www.tmcc.edu 403 on every nursing page, catalog.tmcc.edu
  refused connections; search excerpts mention a scoring-rubric change effective January 2027 that could not be read);
  UNLV direct-entry MSN, MSN-FNP, MSN-PMHNP, MSN-CNM, BSN-to-DNP FNP and nurse anesthesia (the program pages and
  handbooks send students to catalog.unlv.edu for admission requirements and prerequisites, and it returned 403).
- **Older documents still in use:** Nevada State BSN points (1,000-point rubric) come from the 2024-2025 Pre-Nursing
  Review, the only rubric posted; UNLV BSN points and the HESI A2 rule come from a calculation worksheet dated 8.20.19
  that the current worksheet and CSN transfer agreement don't mention (exam set to `see_text`); GBC ADN uses the Fall
  2026 criteria PDF (no Fall 2027 PDF posted); GBC RN-to-BSN points form is dated 2020.
- **Spot checks:** WNC ADN (C or better, sciences within 5 years, may apply with courses in progress, no minimum GPA or
  TEAS, 17-point maximum, ties by drawing lots, apply by April 1: match the catalog; points ranges corrected to 1-8 and
  1-4 for the GPA bands), UNR BSN (2.8 GPA on required coursework, 16 credits in progress with 4 science, TEAS 65%
  within a year, 50-point matrix, Jan 1 - Feb 8, 2027: match; added the prerequisite checklist's 10-year limit on CHEM and
  BIOL courses), Touro MSN-FNP (3.0 GPA, conditional 2.7-2.99, no prerequisites or GRE, Arizona/Nevada residents,
  Jan 11 and May 17 deadlines: match).
- **Flagged for the owner (not removed):** no closures or pauses in these 31 programs (UNLV's BSN-to-DNP PMHNP track,
  which has no record, is "On Hold"; Roseman CRNA opens applications Jan 1, 2027 for July 2028). Conflicts left as
  `see_text` or noted: WNC math prerequisite (handbook MATH 120/126 vs catalog MATH 120/124+ or STAT 152); GBC ADN
  deadline (first week of April vs May 31), GBC bridge (May 1 vs May 31) and RN-to-BSN (Aug 1 vs July 1); Nevada State
  FAQ says prerequisites are built into the curriculum while the catalog requires 49 credits; UNR TEAS matrix bands
  overlap at 71; UNR AGPCNP clinical hours (780 vs 500+); Roseman ABSN on-campus cohort called Fall 2027 on one page and
  Summer 2027 on another; CSN ADN accreditation wording (ACEN "with conditions" on one page only); CSN RN-to-BSN Extended
  Track sheet no longer linked.
- **Differences per program:** docs/admissions-review/nv.md.

## Structured admissions: Idaho (added 2026-12-01)

- **What:** `ID.admissions` in data/schools/id.js, same fields and tooling as the Colorado pilot
  (docs/REFRESH_ADMISSIONS.md). 25 programs re-read on the schools' own sites in one wave (9 research agents, one per school).
- **Filled:** 25 of 25, no placeholders. Some pages could not be read and were worked around on the same site (nothing
  bypassed): catalog.cwi.edu and catalog.lcsc.edu refused connections, coursecat.isu.edu returned 503, CSI's
  admission-steps page returned 500, NIC's GEM 3 math-list page returned 404. PDFs and DOCX packets were read from the
  saved files with pdftotext/unzip.
- **Corrected during review (not guessed):** point totals that only came from adding up the parts were set to
  not_published (ISU BSN and ABSN, ISU LPN-to-RN); CSI's sheet says "135 total" but its values add to 137 (max set to
  not_published, noted); cohort sizes where pages disagree or give only per-semester figures moved to notes (Boise State
  BSN 100 vs 80 per semester; BYU-Idaho about 80 per semester; CSI 36 traditional and 4 LPN each fall and spring);
  deadline years the pages don't give were removed (LCSC, Boise State RN-BS and BS-DNP, ISU FNP/PMHNP, ISU LPN-to-RN);
  NIC's math prerequisite is "a qualifying GEM 3 Math course" (category other, list unreadable; MATH 153 not assumed);
  CEI's Alternative Schedule-only courses moved to notes so the Full-Time option doesn't show them as required; CEI
  bridge exam validity "1.5 years" kept as see_text.
- **Spot checks:** CSI ADN (3.0 prerequisite GPA, C or better, math/science within 5 years, TEAS 58.7% with 3 attempts
  in 6 months, points sheet, most recent grade counts, June 1 / Oct 1: match; prerequisites changed to "done before
  applying" per the FAQ), LCSC BSN (2.5 cumulative and 2.75 science/statistics GPA, C or better, no expiry, no exam,
  100-point scale, Dec 15 / Feb 11 / Feb 25: match), ISU nurse anesthesia DNAP (prerequisites, no GRE, interviews, Jan 15
  deadline, March 15 / March 30: match; chemistry changed to one of basic chemistry or organic/biochemistry; class size
  24 confirmed in the FAQ PDF).
- **Flagged for the owner (not removed):** no closures or pauses. BYU-Idaho's March 2026 selections policy no longer
  lists the pre-admission HESI A2 (exam set to "none"), PUBH 240 replaces NURS 105 and PSYCH 111 is dropped from Spring
  2027. NNU BSN statistics and lifespan development are "may be taken concurrently", so they are no longer listed as
  prerequisites. LCSC RN-to-BSN now shows the 2.5 cumulative / 2.0 prerequisite GPA from its linked instructions PDF.
  ISU FNP/PMHNP cohort table still shows only 2026. Conflicts left as `see_text` or noted: NNU BSN 3.0 GPA (requirements
  page only); CSI math/speech options, scoring threshold (36 vs 56 applicants) and GPA basis (FAQ vs admission page);
  CEI outside-prerequisite timing (guides vs program page); CWI GEM 5 row and an outdated deadline in its PDF; ISU ABSN
  advisor-meeting deadline and prerequisite count, LPN-to-RN window and pathology course, RN-BSN selection wording;
  BYU-Idaho PSYCH 111 and transfer retakes; Boise State GPA wording and RN-BS dual-enrollment timing; LCSC RN-to-BSN
  statistics timing; NIC PN-to-RN admission terms and credit totals.
- **Differences per program:** docs/admissions-review/id.md.

## Structured admissions: Utah (added 2026-12-01)

- **What:** `UT.admissions` in data/schools/ut.js, same fields and tooling as the Colorado pilot
  (docs/REFRESH_ADMISSIONS.md). 43 programs re-read on the schools' own sites in one wave (4 research agents).
- **Filled:** 43 of 43, no placeholders. No site was blocked by bot protection. Three Weber pages (ADN admission,
  RN-BSN admission, PN-RN course requirements) return 404, so Weber was read from its current program pages and the
  February 2026 ADN applicant checklist; Weber publishes no point values, so its programs are `competitive`. SUU's
  HP-to-BSN point sheet is a Google Drive file that couldn't be read (point values not recorded). PDF/DOCX packets
  (BYU, Snow, Roseman, WGU catalogs) were read from saved copies with pdftotext.
- **Corrected during review (not guessed):** deadline years the pages don't print were removed (UVU ADN, Snow ADN and
  LPN-RN: recurring dates only) and a "presumably Fall 2027" removed (USU ADN); Roseman's "6 credits of composition" is
  one row (category other) rather than two assumed courses, and its "social science" row is category other, not
  sociology; U of U BSN and USU RN-BSN retake rules set to see_text (the schools limit repeats but don't say which
  grade counts).
- **Spot checks:** Snow College ADN (05-2026 packet: 3.0 GPA or 2.80-2.99 by petition, C or better, math before
  applying and the other four by the start, 3 attempts per course, no entrance exam, 111-point sheet with 2 points for
  the service area, Jan 1-Mar 1 / Jul 1-Sep 1 with no years: match), USU BSN (C or better, physiology within 5 years,
  HESI A2 75% with Physics excluded, two attempts per cycle, two-year validity, 30 per semester, competitive with
  essay and video interview: match; Spring window conflict between pages confirmed), U of U DNP-FNP (3.0 undergraduate
  GPA, statistics and upper-division physiology/pathophysiology listed on the application page only, no GRE, January
  interviews and February decisions, Aug 1-Dec 1 window: match).
- **Flagged for the owner (not removed):** no closures or pauses.
  - U of U BSN: the four-semester track ends after Spring 2028 (six-semester cohorts only after that); no summer
    cohort; applicants may apply only twice. U of U DNP Fall 2027 applications closed Dec 1, 2026 (the day of this
    check); the next cycle isn't posted.
  - BYU BSN: from Fall 2027 the prerequisites are MMBIO 221, CELL 220/210, CELL 305 and CHEM 285 (NDFS 100 and
    SFL 210/PSYCH 220 dropped); repeated courses are averaged. The advisement page still shows the old list and a
    75/100-credit cap vs 60 BYU graded credits in the packet. BYU FNP: handbook and packet say 2 years full-time RN
    experience, the advisement/apply pages say 1 year.
  - SLCC LPN-to-RN (Advanced Placement): now requires the Situational Judgement Test (one attempt).
  - UVU ADN: the newest handout (for Fall 2026) adds a 3.0 prerequisite GPA and a points screen followed by an
    interview whose scores alone decide acceptance (selection set to see_text). UVU RN-BSN: pathophysiology and
    statistics are degree requirements, not admission prerequisites.
  - Weber RN-BSN: the courses in the old prerequisite list are selection-point items, not stated requirements, so the
    prerequisite list is empty; the AS-vs-AAS conflict is still on the page. Weber PMHNP says both "every spring" and a
    move to summer start (pending approval).
  - Utah Tech RN-BSN: the program page lists no prerequisites (the old record's NURS 3900 couldn't be confirmed).
  - Conflicts: USU BSN Spring window (May 1-Jun 15 vs Jul 1-Aug 15); USU ADN Tooele/Uintah Basin options; Utah Tech BSN
    and AASN dates (mixed cohort labels, swapped fall/spring on the paramedic page); Snow LPN-RN lower GPA band (2.80 vs
    2.90); U of U RN-BS nursing GPA (3.0 vs 2.7) and NCLEX timing; Roseman cohort labels and science credit split; WGU
    FNP/PMHNP excluded-state lists and essay length; WGU BSN no longer accepts the HESI A2 (catalog still lists it).
- **Differences per program:** docs/admissions-review/ut.md.

## Structured admissions: Montana (added 2026-12-01)

- **What:** `MT.admissions` in data/schools/mt.js, same fields and tooling as the Colorado pilot
  (docs/REFRESH_ADMISSIONS.md). 26 programs re-read on the schools' own sites in one wave (6 research agents).
- **Filled:** 26 of 26, no placeholders. No program page was blocked; catalog.montana.edu and catalog.gfcmsu.edu
  returned 403 and catalog.msubillings.edu refused connections, so those schools were read from program pages,
  policies and application packets. PDF packets were read from saved copies with pdftotext. Aaniiih Nakoda's catalog
  PDF was too large to fetch (its application packet was read).
- **Newest cycle:** several schools haven't posted their next packet yet, so the newest posted one is used and the
  deadline says its dates have passed: MSU-Northern ASN (Fall 2026), MSU Billings ASN (Spring 2027), Great Falls ASN
  (Fall 2026), Helena ASRN (Spring 2027), Missoula ASN (Spring 2027), Blackfeet BSN (2025-26), Aaniiih Nakoda (Fall 2026
  cohort). Miles CC prints a June 1 deadline with no year.
- **Corrected during review (not guessed):** MSU-Northern RN-BSN selection set to not_published (the school describes a
  monthly review, not how applicants are chosen); Missoula ASN seats set to not_published ("18 students each semester"
  kept in notes rather than multiplied into a yearly figure); Miles CC M 140 College Math for Healthcare categorized as
  other (below college algebra); MSU Bozeman BSN/ABSN retakes set to see_text (two repeats allowed, the school doesn't
  say which grade counts); exam attempt limits worded "twice"/"repeated once" (MSUB, FVCC, Salish Kootenai) set to
  see_text; Missoula's five-year science limit quoted in the prerequisite wording.
- **Spot checks:** Helena College ASRN (Spring 2027 packet: 2.75 prerequisite GPA, C not C-, 5 years for science and 15
  for the rest, TEAS 70% with at most 4 attempts and a 5-year limit, 30-50 GPA points + 10-25 TEAS points + extras,
  58-point preference, ties BIOH 201 then CHMY then veteran, Nov 2, 2026 deadline: match; retake limit changed to
  see_text because the packet says both "one retake each" and "two retakes ... per prerequisite course"), Montana Tech
  BSN (Spring 2027 application: TEAS 68% once per semester, 60% select GPA / 40% TEAS, science/math within 5 years and
  gen ed within 10 unless a prior bachelor's, one repeat with the retake grade used, Nov 1-Dec 1, 2026 3 p.m.: match),
  MSU DNP-FNP (3.0 preferred not required, research and statistics courses, holistic review, Montana/rural residency and
  one year of clinical experience preferred, Sep 15-Dec 15 portal: match; no exam in the requirements list).
- **Flagged for the owner (not removed):** no closures.
  - Carroll ABSN: the cost page says "Cohort 6 - beginning Summer 2027 (Paused for '26-'27)" while the program page
    takes Summer 2027 applications through NursingCAS.
  - Missoula College LPN-to-RN is now the "Transition to RN Bridge Program" (also for paramedics, AEMTs, military medics
    and medical assistants); the old page returns 404; one window Dec 1, 2026 - Feb 5, 2027; the cohort size and
    Critical Access Hospital preference are no longer stated.
  - Blackfeet CC BSN: still on conditional Board of Nursing approval (reconsideration by Feb 28, 2027).
  - MSU Bozeman BSN/ABSN: the April 2026 policy allows at most 21 outstanding prerequisite credits at application.
    DNP: the 10/16/2026 policy prefers one year of clinical experience and Montana/rural residency and accepts a compact
    license (the FNP page still says a Montana license); the Nurse-Midwifery page limits applicants to Montana while
    the policy lists six clinical states.
  - MSU-Northern RN-BSN: PSYX 230, STAT 216 and WRIT 350 are curriculum courses, not admission prerequisites.
  - Conflicts: Missoula ASN (A&P grade B in the packet vs B- on the web; STAT 216 vs 116; corequisite C vs C-;
    250 vs 200 experience hours); FVCC accreditation end date (June 30, 2026 vs 2036) and form year header; Great Falls
    class size (30 vs 25) and AAS vs AS; MSU-Northern ASN requires A&P II/Micro to apply and also scores them; MSUB
    ASN top 24 vs "twentieth spot"; Salish Kootenai BSN NEX minimum (132 on the site, none in the catalog) and
    decision/acceptance dates, RN-BSN deadline (June 7 vs June 14, 2027); Blackfeet grade rule (B in math/science vs
    all prerequisites); Touro BSN prerequisite timing.
- **Differences per program:** docs/admissions-review/mt.md.

## Structured admissions: Wyoming (added 2026-12-02)

- **What:** `WY.admissions` in data/schools/wy.js, same fields and tooling as the Colorado pilot
  (docs/REFRESH_ADMISSIONS.md). 16 programs re-read on the schools' own sites in one wave (6 research agents).
- **Filled:** 16 of 16, no placeholders. Catalog sites were blocked or broken at four schools (catalog.westernwyoming.edu,
  catalog.ewc.wy.edu and the Casper College catalog returned 403; catalog.lccc.wy.edu had a certificate error; LCCC's
  current handbook is on SharePoint and returned 403), so those schools were read from program pages, application
  guides, handbooks and the EWC print catalog PDF. PDFs were read from saved copies with pdftotext.
- **Corrected during review (not guessed):** LCCC's January window is not tied to a start term (the page's headings
  contradict each other), so the record says so instead of calling it Fall 2027; Northwest College and Western Wyoming
  deadlines keep the schools' own rules ("first Friday in March", "January through March 31") without computed
  calendar dates; exam limits worded "twice" (CWC LPN bridge, Northwest ADN and midpoint entry, Casper LPN bridge) set
  to see_text; Northwest's "within three attempts" course rule (which grade counts isn't stated) set to see_text.
- **Spot checks:** Central Wyoming ADN (2.5 cumulative and pre-nursing GPA, C or higher, TEAS twice within 12 months
  with the highest passing score used and 24-month validity (handbook and TEAS sheet), GPA 40% / TEAS 60% with a
  60-point minimum, 5-point work-experience bonus, ties by GPA then TEAS, Nov 1, 2026 - Mar 1, 2027, 32 Riverton + 8
  Jackson seats: match; a second read confirmed the page's "choose one" MATH 1000 or MATH 1400 list), UW Basic BSN
  (2.75 pre-clinical GPA, C or better with B in CHEM 1000, HESI A2 75% in English/Math/Science, competitive with UW
  residency as a criterion, Jan 15 - last Thursday of March 5 pm MT, 48-student cap on the major: match; the course list
  comes from the 2026-27 WyoTAG, not the admission page), UW DNP-FNP (3.0 GPA (the page doesn't say which GPA), no
  prerequisite courses or exam listed, holistic review with online interview by invitation, July 1 opening, first
  Friday of October priority then rolling, Wyoming RN license by May 1, $500 seat fee: match). UW is the only
  university/graduate school in the state, so two of the three checks come from the same research agent.
- **Flagged for the owner (not removed):** no closures or paused programs.
  - UW BRAND accelerated BSN: applications now close the second Thursday of October (they used to close in December),
    so the May 2027 cycle is closed and the next window is Sept 15 - second Thursday of October 2027 for May 2028. The
    admissions page still mentions a "December application deadline" for TOEFL scores. CHEM 1000 (B or better) is now
    accepted alongside CHEM 1020.
  - UW BSN Completion (RN-BSN): the "related coursework" is degree coursework, not admission prerequisites (recorded as none).
  - Casper College: ADN guide and nursing page list different prerequisites (guide: ENGL 1010, MATH 1400, HLTK 1200,
    anatomy; page: HMDV 1300, HLTK 1300 or medical terminology, anatomy lab, ENGL 1010, MATH 1400) and GPAs (guide 2.8;
    page 2.5 before Spring 2026 and 2.8 after Fall 2026); LPN guide was replaced (Sept 2026 file: no TEAS row, 90%
    NCLEX-PN probability) and its math competency says both 80% and 90%; no next LPN application period is posted.
  - Eastern Wyoming ADN: no application deadline published; night cohort in odd years (Fall 2027), day cohort in even
    years; new limit of 3 TEAS retakes a year; CNA bonus wording differs between handbook and web page.
  - LCCC: application page headings muddle which term the January and August windows feed; LPN advanced placement
    eligibility worded differently on three pages (PN license only vs LPN or two semesters of nursing school);
    the LPN bridge now accepts ZOO 2020 or ZOO 2025.
  - Northwest College: hybrid portal opens Sept 1 (packet) vs Sept 15 (web page); midpoint GPA based on all courses
    through semester 2 (packet) vs prerequisites only (handbook).
  - Western Wyoming: nursing page shows "Application Closed" while listing the January - March 31 window (no year).
  - Northern Wyoming (Gillette): two HESI deadlines (March 1 and February 28).
  - Central Wyoming: the page's general and transfer prerequisite lists and the handbook show only MATH 1000, while its
    ADN prerequisite block also offers MATH 1400.
- **Differences per program:** docs/admissions-review/wy.md.

## Structured admissions: New Mexico (added 2026-12-02)

- **What:** `NM.admissions` in data/schools/nm.js, same fields and tooling as the Colorado pilot
  (docs/REFRESH_ADMISSIONS.md). 40 programs re-read on the schools' own sites in one wave (5 research agents).
- **Filled:** 40 of 40, no placeholders. Gaps read around rather than guessed: every English hsc.unm.edu page failed with
  a certificate error, so UNM programs were read from UNM's own Spanish-language copy (es.hsc.unm.edu); catalogs.nmsu.edu
  (TLS error), catalog.sfcc.edu and catalog.nnmc.edu (403) couldn't be read, so values that only those catalogs give
  (SFCC 5-year limit and 2.75 science GPA, NNMC RN-BSN 2.0 GPA, NMSU CRNA 3.0) are not confirmed. Mesalands' nursing page
  loads by script and its old PDFs return 404; only its current application form was readable, so its exam, grades,
  selection and deadline are `not_published`.
- **Corrected during review (not guessed):** deadlines keep the schools' own rules without computed calendar dates
  (Luna "first Friday in June", NNMC "May 30, preceding Friday on weekends", NMHU FNP "January through February", NMSU
  ABSN "February 1"); NMJC's May 1-20 window comes from requirements still labeled Fall 2026, so the record says the
  Fall 2027 dates aren't posted; exam limits worded "twice" (UNM-Valencia, SFCC, SENMC) set to see_text.
- **Spot checks:** San Juan ADN (2.0 overall / 2.75 on the 17 prerequisite credits, C minimum, done by the end of the
  term before the deadline, 40/50/3/2/3/2 points, Oct 15 - Feb 15 and Jun 15 - Sep 15 windows: match; course list from
  the school's curriculum PDF; TEAS 58.7% confirmed in the 2026-2028 handbook, which a web-fetch read missed),
  Western New Mexico BSN (2.75 on 8 selection courses, C or better, 7-year science rule, TEAS 64 / Reading 50 twice per
  cycle, 40/50/10 weights, Feb 15 - May 15, 2027: match; fixed: courses may still be in progress when applying (done by
  May 15) so timing is see_text, the page gives no percentage for an A on the first Pathophysiology attempt, and the
  2-attempt limit covers science courses only), UNM DNP-FNP (3.0 with lower GPAs reviewed individually, no GRE, no
  prerequisite courses, interview for selected candidates, one year of RN experience: match; fixed: the pages print no
  year on Aug 15 / Dec 1 / Apr 1, so the four DNP tracks no longer say "Fall 2027").
- **Flagged for the owner (not removed):** no closures.
  - UNM PNP-PC: the deadlines page says it admits every two years and "will not admit another cohort until fall 2026",
    so a Fall 2027 cohort is unclear; Nurse-Midwifery appears on the deadlines page only as a summer certificate.
  - UNM-Valencia: 2027 cycle "To Be Announced"; its policy PDF (TEAS accepted, 2.75 cumulative, different rubric)
    contradicts the admissions page (TEAS "no longer accepted"); board status "Full Approval with warning" (3/5/2026).
  - Luna: board status "full approval with warning"; admission sheet (8/26/2026) requires A&P II and Composition II
    before applying, while the program page allows two of four courses in Level 1.
  - Navajo Technical University: the only application cycle named ("August of 2026", for the first Spring 2027 cohort)
    has likely passed; its new checklist adds a 2.5 GPA and B grades in sciences but words grades inconsistently.
  - NMSU-Alamogordo: still shows initial board approval and ACEN candidacy; handbook vs apply page prerequisite and HESI
    attempt conflicts; only dated deadline is May 1, 2024.
  - GCU Albuquerque ABSN: still "initial approval"; GCU's main ABSN page no longer lists an Albuquerque site.
  - Other conflicts: SFCC windows (program page vs FAQ) and prerequisites (MATH 1130 no longer listed); Clovis spring
    deadline (Oct 1 vs Nov 1) and what the 3.0 covers; NMSU BSN fall deadline (April 1 plan vs Feb 1 FAQ) and repeat rule;
    DACC C- vs C+; UNM-Taos dual-degree opening date (Jan 1 / Apr 1 / Apr 15); UNM-Gallup 2022 guide still posted;
    NMJC LPN summer term length; ENMU-Roswell stale August 2026 dates.
  - New details: CNM picks approved ADN/LPN applicants by random lottery when seats are limited; SENMC moved its deadline
    to the last Monday of May and lets prerequisites be in progress; NNMC and UNM-Taos now publish point rubrics.
- **Differences per program:** docs/admissions-review/nm.md.

## Structured admissions: Alaska (added 2026-12-02)

- **What:** `AK.admissions` in data/schools/ak.js, same fields and tooling as the Colorado pilot
  (docs/REFRESH_ADMISSIONS.md). 8 programs at 2 schools re-read on the schools' own sites in one wave (4 research agents).
- **Filled:** 8 of 8, no placeholders. Gaps read around rather than guessed: catalog.uaa.alaska.edu (page and PDF) and
  APU's ADN handbook 2026-27, prerequisite worksheet, RN-to-BSN flyer and catalog all returned 403, so no repeat-course
  rule could be read for either school (`retakes` is `not_published` everywhere) and nothing was taken from the catalogs.
- **Notable details:** UAA AAS and BS use an extracted GPA on prerequisites only (2.0 AAS, 3.0 BS), TEAS minimum overall
  58.7 (highest score in the last 36 months, retake every 21 days) plus a Kira assessment; applications are reviewed and
  scored with no published rubric, so selection is `competitive`. Fall 2027 for both: applications open mid-January 2027,
  deadline March 22, 2027. UAA MS (FNP and PMHNP share one criteria list): 3.0 GPA or 3.00+ in three graduate core
  courses (`see_text`), research methods with a C plus a statistics course (the C isn't clearly stated for statistics,
  so that grade is `see_text`), no GRE, ranked on nursing GPA, Kira interview, CV and writing sample; priority deadline
  Jan 4, 2027, secondary Feb 1, 2027. APU ADN: 2.5 cumulative and 3.0 prerequisite GPA, C or higher within 10 years, no
  entrance exam, interview, May 1 (fall) and October 1 (spring); LPN bridge course titles are now published (the old
  record left them generic) and NUR 11500 is a program course, not a prerequisite.
- **Spot checks:** UAA AAS (2.0 extracted GPA, C by the deadline for the five deadline courses, no grade stated for the
  start-of-program courses, no course age limit, TEAS 58.7 / 36 months / 21 days, reviewed and scored, March 22, 2027:
  match; fixed: the page says "Communication GER", not "oral communication GER"), UAA BS (3.0 extracted GPA, course
  lists and timing, TEAS rules, competitive, March 22, 2027, no spring deadline: match), UAA MS-FNP (GPA alternative,
  research methods C and ambiguous statistics grade, no GRE, ranking factors, Nov 1 / Jan 4 / Feb 1 dates: match).
- **Flagged for the owner (not removed):** no closures.
  - UAA BS: page lists "Spring 2027 Site Availability: Anchorage, Fairbanks, Matsu" but no spring application deadline.
  - UAA AAS: "2027 Site Availability: To be announced."
  - UAA MS: one year of RN experience is due before clinical coursework (not before applying); out-of-state applicants
    need an Alaska license before clinicals.
  - APU RN-to-BSN: 2.5 GPA but APU will "work with" lower GPAs (`see_text`); the applying page mentions an interview
    that the nursing page doesn't.
  - APU: the nursing page no longer mentions the Utqiagvik site that the existing record lists; not confirmed either way.

## Structured admissions: Hawaii (added 2026-12-02)

- **What:** `HI.admissions` in data/schools/hi.js, same fields and tooling as the Colorado pilot
  (docs/REFRESH_ADMISSIONS.md). 33 programs at 8 schools re-read on the schools' own sites in one wave (4 research agents).
- **Filled:** 32 of 33. One placeholder: UH Manoa Graduate Entry Program in Nursing (GEPN): its application-information
  page now shows the Dental Hygiene page and the overview links to no requirements page, so its prerequisites, GPA and
  grade rules could not be re-checked. No site returned 403. Hawai'i CC pages moved to www.hawaii.hawaii.edu/nursing/*.php
  (the old RN-general URL returns 404). UH Maui LPN-to-ASN dates that appeared only in a search-index excerpt were not used.
- **Notable details:** UH Manoa BSN: 3.0 overall and prerequisite GPA, B (not B-) in PHYL lectures/labs, MICR 130 and the
  FQ course (the old record had C for PHYL 142), TEAS 78% overall plus two of four subject minimums, superscored, valid 3
  years, at most 6 repeated prerequisite credits (latest grade counts), Hawai'i residents first; Fall 2026: 286 applied,
  30 accepted; deadline Jan 5, 2027. Hawai'i CC ASN: 2.0 GPA, TEAS 58.7% (Proficient), points out of 194 (coursework 84,
  TEAS 100, degree/experience/veteran 10), 20 Hilo + 10 Palamanui seats, apply Nov 1, 2026 - Jan 15, 2027. Kaua'i CC
  LPN-to-RN is a points rubric (minimum 12 points), not space-available only as the old record said. UH Hilo RN-to-BSN
  and HPU RN-to-BSN now list prerequisite courses (old records had none). HPU BSN: 3.0 / 3.0 GPA, TEAS 70% (highest
  counts, 3 attempts), one repeat per course (12 credits max); Fall 2027 priority Feb 15, secondary Apr 1, 2027. HPU
  graduate 3.0 GPA is only "preferred" (`not_published`). Chaminade BSN is direct entry: the record lists only the
  admission course rules (C in math, chemistry, biology for transfers), not the pre-major courses taken after admission.
- **Spot checks:** Hawai'i CC ASN (2.0 GPA, course list and C grades, TEAS 58.7 / 3 per year / 30 days, 194 points,
  Jan 15, 2027 11:59 PM HST, seats: match from the worksheet, checklist and 2026-27 admissions information PDFs; fixed:
  prerequisite timing set to `see_text`, since the admissions information says done by the end of the Spring before entry
  while the program page says done before applying), UH Manoa BSN (GPAs, course list, grade rule, 16 credits including
  one PHYL lecture, one PHYL lab and MICR 130 done at application, TEAS rules, 6 repeat credits, residents first, 286/30,
  Jan 5, 2027: match), Chaminade MSN-FNP (2.75 GPA, no exam or prerequisites, BSN + RN by end of first semester, Feb 1 /
  Apr 1, 2027: match).
- **Flagged for the owner (not removed):**
  - **UH Manoa GEPN is closing:** "Not Accepting Applications, Permanently Closed, last cohort, Fall 2027". The non-nurse
    route into UH Manoa's DNP-FNP, AGPCNP and PMHNP goes with it (noted on those records).
  - UH Maui LPN-to-ASN is still "coming soon" with no dates posted.
  - Hawai'i CC LPN-to-RN: up to 10 seats in Hilo only if budget and staff allow; a Summer 2027 cohort isn't confirmed.
  - Kaua'i CC ADN: no Fall 2027 application posted yet (only Fall 2026, deadline passed; How to Enroll still says May 1, 2025).
  - UH Hilo BSN: the Nov 1, 2026 deadline for Fall 2027 has passed; next is Nov 1, 2027 for Fall 2028. UH Hilo RN-to-BSN
    is "currently open to students living on Hawai'i's neighbor islands".
  - HPU MSN/DNP/certificate: CCNE show-cause notice still posted (programs remain accredited; report due Mar 1, 2027).
  - Chaminade PMHNP: the $32,500 stipend is described as for selected DNP students, so it may not apply to MSN-only students.
  - Conflicts: Hawai'i CC prerequisite timing (above); UH Hilo RN-to-BSN fall deadline (May 1 priority vs Mar 31); UH
    Maui BSN tie-break (UHMC GPA vs prerequisite GPA) and LPN-bridge credential (BSN vs ASN wording); Kaua'i CC deadline
    years; UH Manoa BSN "FS/FQ" grade rule while only FQ is listed; Chaminade BSN C (admissions pages) vs B- (catalog
    transfer credit); HPU BSN page links an older 7/23/2026 PDF; HPU online DNP "2 years RN work experience" on one page
    only.

## Structured admissions: North Dakota (added 2026-12-03)

- **What:** `ND.admissions` in data/schools/nd.js, same fields and tooling as the Colorado pilot
  (docs/REFRESH_ADMISSIONS.md). 30 programs at 11 schools re-read on the schools' own sites in one wave (5 research agents).
  Differences per program: docs/admissions-review/nd.md.
- **Filled:** 25 of 30. Five placeholders: University of Mary accelerated BSN, LPN-to-BSN, RN-to-BSN and BSN-to-DNP FNP
  (catalog.umary.edu and the online.umary.edu accelerated and RN-to-BSN requirement pages return 403, and the program
  pages send students to the catalog for requirements); UND RN-to-BSN (the requirements page mentions prerequisites without
  listing them, the catalog refused connections and the curriculum PDF returns 404). Also blocked but worked around:
  ndscs.edu/nursing (403; NDSCS read from its 2026-27 catalog), NDSU accelerated and RN-to-BSN overview pages (403; read
  from the admission pages and the SON Policy Manual), catalog.minotstateu.edu (refused) and catalog.dickinsonstate.edu (403).
- **Notable details:** Dakota Nursing Program ADN year (Bismarck State, Dakota College at Bottineau, Lake Region, Williston
  State; 2027-28 checklists posted Nov 2026): only DNP PN students, LPNs and paramedics who finished the LRSC bridge enter;
  2.50 cumulative and 2.75 nursing GPA, C or better in Comp I, Intro and Developmental Psychology, A&P I/II and
  Pharmacology (within 7 years), ATI PN Comprehensive Predictor 92%, points rubric; apply Dec 1, 2026 - Mar 5, 2027.
  NDSU BSN: 2.75 GPA, Kaplan test (no published score), each prerequisite repeatable once (at most 3), second grade
  counts; Fargo deadline Apr 20, 2027. UND BSN: 2.75 cumulative and UND GPA, TEAS Proficient (2 attempts, within 2 years),
  Feb 1 / Jul 1. University of Mary BSN now lists 11 required courses (old record had none); its 3.0 is a preference, not a
  minimum. Minot State BSN: 2.8 support-course GPA, TEAS Proficient, 27-point rubric, guaranteed pathway for ND high school
  graduates. Dickinson State BSN now publishes criteria in its 2026 handbook (2.5 GPA, 7 courses with C, TEAS Proficient);
  the old record had none. NDSCS no longer prints deadline dates in its 2026-27 catalog.
- **Spot checks:** Bismarck State ADN (GPAs, course list, C grades, pharmacology 7-year limit, Predictor 92%, 1-year
  validity, Dec 1 / Mar 5 / Mar 1 dates: match; fixed: the rubric prints a 62-point total but its rows add to 67, so the
  maximum is `not_published`, and Predictor attempts set to `see_text` because the advanced-standing checklist says 2 per
  cycle and the internal one says retest once; applied to all four DNP colleges), Minot State BSN (2.8 support GPA, C
  grades, 10-year science limit, eight courses with two sciences, TEAS Proficient twice per period, 27-point rubric and
  tie-break, Feb 1 / Sep 15: match; fixed: Comp I and Comp II are one either/or slot), UND nurse anesthesia DNP (3.0
  cumulative and science GPA, statistics and organic chemistry/biochemistry, no GRE or CCRN, interview, one year critical
  care, Jul 15: match; health assessment is not an admission prerequisite, as the research said).
- **Flagged for the owner (not removed):**
  - **University of Mary accelerated BSN may have closed or paused:** the 2026-27 undergraduate nursing handbook has no
    accelerated second-degree section (2024-25 had one) and the program pages return 403. Confirm with the school.
  - Dickinson State BSN: the page's Aug 1 - Oct 15 window gives no year; Oct 15, 2026 has passed.
  - NDSU LPN-to-BSN: the Spring 2027 deadlines (Oct 15 / Dec 1, 2026) have passed; next cycle is Spring 2028. NDSU accelerated
    BSN's application sub-page still says Fall 2026.
  - NDSCS ADN and LPN-to-RN: the 2026-27 catalog dropped the deadline dates ("confirm with the program").
  - Conflicts: Dakota Nursing rubric total (62 vs 67) and its course row (lists NURS 120, Comp 2, Public Speaking); Williston
    State says microbiology is required for the ADN while the DNP outline puts it in Year 2; the DNP FAQ seat counts per site are
    identical for PN and ADN; NDSU Policy 2.40 "September 20th" vs the Oct 20 Bismarck spring deadline; UND BSN spring course
    completion Aug 15 vs the Jul 1 deadline; Jamestown ADN (catalog 3.0 / TEAS at 2.35 vs accelerated page 2.5 / TEAS at
    2.25) and direct-entry MSN (catalog 3.0 / TEAS above 2.9 vs page 2.85 / TEAS at 2.5) GPA rules.

## Structured admissions: South Dakota (added 2026-12-03)

- **What:** `SD.admissions` in data/schools/sd.js, same fields and tooling as the Colorado pilot
  (docs/REFRESH_ADMISSIONS.md). 32 programs at 12 schools re-read on the schools' own sites in one wave (6 research agents).
  Differences per program: docs/admissions-review/sd.md.
- **Filled:** 27 of 32. Five placeholders: University of Sioux Falls BSN, accelerated BSN and LPN-to-BSN (every
  usiouxfalls.edu page and PDF returned 403; bsn.usiouxfalls.edu failed with a TLS error; the agent's search-result extracts
  are kept only in the review file, unverified); University of South Dakota LPN-to-BSN and RN-to-BSN (admission criteria and
  prerequisite lists sit in catalog.usd.edu / usd.catalog.acalog.com, both 403, and a help-desk spreadsheet with no reachable
  download). USD's BSN record is filled, but its prerequisite list holds only the four science courses named on the nursing
  page (the full list is in the blocked catalog). Also blocked but worked around: northern.edu/degrees/nursing-bsn (403; read
  from the nursing admission page, FAQ and 2026-27 plans).
- **Notable details:** Lake Area Tech's 2026-27 catalog names only MATH 103 or 114 as required before the RN year (the old
  record listed the RN-year courses too); its 2.75 GPA is "preferred", ATI PN Predictor within 3 years, Fall 2027 priority
  window Sep 1, 2026 - Mar 1, 2027. Western Dakota Tech: HESI LPN-ADN twice per application period, 750 paid LPN hours within
  3 years. Oglala Lakota: 3.0 overall and prerequisite GPA, Kaplan, tribal enrollment priority, A&P within 4 years. Dakota
  Wesleyan BSN now lists 10 courses from the 2026-27 catalog (old record had none); its new A.S. has no prerequisites, ranks a
  holding list by GPA on May 1, and has been an ACEN candidate since Nov 26, 2025. Northern State BSN: 2.7 GPA, C within 2
  attempts, holistic review with interview, about 32 students twice a year; LPN-to-BSN 3.0 GPA and 1,000 patient-care hours.
  SDSU: 2.7 GPA now confirmed for the accelerated and online BSNs and 2.5 for the RN-to-BSN (old records had none); Kira
  Talent interviews. USD BSN: HESI A2 80% cumulative, two attempts per cycle, Apr 1 / Sep 1 with late windows; USD's DNAP
  handbook gives a 3.0 GPA for full admission (old record said none). Augustana ABSN: at most two prerequisites repeated, once
  each; NURS 2210 is a major course, not a prerequisite. Mount Marty: 2.80 nursing GPA ranked; DNAP Summer 2028 window
  April 1 - July 1.
- **Spot checks:** Western Dakota Tech ADN (five general-education courses with C, completed or in progress at application,
  HESI LPN-ADN twice per application period, 750 paid LPN hours, Dec 1 / Jul 1 deadlines: match; read from the Spring
  2026/2027 checklist PDF; fixed: the July 1 deadline carried a guessed year), Northern State BSN (2.7 cumulative GPA, C within
  2 attempts, no recency limit, no exam for standard admission, holistic review and interview, in-progress courses allowed,
  about 32 twice a year: match; fixed: an inferred year on the application windows), Mount Marty DNAP (3.0 GPA, chemistry plus
  statistics or epidemiology, one year critical care, committee review with interviews by invitation, Summer 2027 closed:
  match; fixed: the window dates carry no year on the page, only "closed until April 1, 2027"). Also removed inferred years from
  Oglala Lakota's and SDSU's RN-to-BSN and online BSN deadlines.
- **Flagged for the owner (not removed):**
  - No closures or pauses found.
  - Mount Marty RN-to-BSN appears only in the catalog (no web page, GPA, format or deadline); confirm it still admits.
  - Northern State LPN-to-BSN page still says "Next Start Date: Fall 2026" with no deadline.
  - Oglala Lakota has posted only 2025-26 documents (Fall 2025 application); the March 1 date has no current-year source.
  - Conflicts: Oglala Lakota Kaplan cut score 55% (handbook, application) vs 60% (Kaplan info PDF, Nov 2024); Dakota Wesleyan
    A.S.N. handbook (Feb 1, GPA "greater than 3.0") vs catalog and campus pages (May 1, "3.0 or greater"); SDSU DNP deadlines
    (program pages: final March 1; Application Deadlines page: Dec 1 / March 1 / April 15); SDSU DNP 1,500 RN hours (before the
    first clinical course vs for unconditional admission); Mount Marty BSN math (web MTH 150 vs catalog MTH 151); Mount Marty
    MSN recommendations (two vs three); Mount Marty DNAP certification timing; Southeast Tech program page vs admission-criteria
    page on who needs 750 hours; USD direct admission "ACT score of 27 higher" vs "27 or higher"; University of Sioux Falls (from
    unverified extracts) accelerated deadlines and LPN-to-BSN GPA 3.0 vs 2.75.

## Structured admissions: Nebraska (added 2026-12-03)

- **What:** `NE.admissions` in data/schools/ne.js, same fields and tooling as the Colorado pilot
  (docs/REFRESH_ADMISSIONS.md). 68 programs at 18 schools re-read on the schools' own sites in one wave (7 research agents).
  Differences per program: docs/admissions-review/ne.md.
- **Filled:** 67 of 68. One placeholder: Midland University LPN-to-BSN (midlandu.edu returned 403; the catalog page lists no
  admission requirements for it, so the old 2.75 GPA could not be re-checked). Also blocked but worked around: catalog.unmc.edu
  (503) and wiki.unmc.edu (403), so UNMC repeat-course rules are not_published; catalog.mpcc.edu (503, then refused);
  catalog.herzing.edu (403, so the RN-to-MSN AGACNP GPA is not_published); Bryan's accelerated BSN web page (403; read from
  catalog.bryanhealthcollege.edu); Creighton's freshman-admission catalog page (403).
- **Notable details:** Nebraska Methodist ABSN now lists the full 43-credit prerequisite list (C- or above, older coursework
  accepted) and Fall 2027 deadlines 2/1 and 6/1/2027. WNCC LPN-ADN now has a 7-course list (plus 4 if not done in the PN
  program), HESI LPN-RN 850 plus ATI Critical Thinking 60, received by May 15. Metro CC: up to 64 fall and 40 summer seats; the
  most recent grade is used. Northeast CC ranks by science GPA 50%, TEAS 40%, other GPA 10% (recorded as points). Central CC:
  lottery, TEAS 58.7% within 3 years, Jan 25-29, 2027 window. Clarkson CRNA now lists eight prerequisite courses; its
  Dec 1, 2026 deadline has passed. College of Saint Mary states no letter-grade minimum (only "no more than 1 C-/D/F/W" in 5
  years). Creighton ABSN: up to 48 Omaha seats, no TEAS/HESI. UNMC graduate GPA 3.0 is a preference (2.5-2.9 provisional);
  seats first-come, first-qualified.
- **Review fixes (orchestrator):** removed years the agents had guessed for deadlines printed without a year (UNMC ABSN and
  RN-to-BSN, Mid-Plains, Metro CC, Nebraska Wesleyan); Midland LPN-to-BSN turned into a placeholder (empty list meant
  "couldn't verify").
- **Spot checks:** Central Community College ADN (B in BIOS 2250, C in ENGL 1010 before applying, TEAS 58.7% valid 3 years,
  most recent score, lottery, Jan 25-29, 2027: match); Nebraska Methodist ABSN (2.75 GPA, C- or above, course list and
  electives from the 2026-27 packet, older coursework accepted, Fall 2027 deadlines: match); UNMC MSN-FNP (3.0 preferred with
  2.5-2.9 provisional, no course prerequisites or exam listed, first-come first-qualified, Oct 1 / Jan 15 / Apr 1: match).
- **Flagged for the owner:** no closures found. Midland LPN-to-BSN may not be actively enrolling (unconfirmed, site blocked).
  Southeast CC: the ADN checklist still describes direct-entry ADN applications, but its Program Updates sheet says from
  Fall 2026 every ADN student starts in the PN year (new curriculum pending accreditation). Creighton ABSN pages name only
  Omaha and Phoenix (no Grand Island). WGU prelicensure BSN: program page lists Nebraska (Omaha), the state licensure page
  doesn't. Herzing RN-to-MSN FNP page now lists Nebraska as eligible (old note said it wasn't). Nebraska Methodist BSN page
  says both "No prerequisites" and that required prerequisites must be done before the program starts (the list is from the
  curriculum sheet, timing see_text). College of Saint Mary ABSN publishes no admission criteria. Other conflicts: Northeast CC
  deadline Jan 10 vs Feb 1; Nebraska Wesleyan catalog entrance exam vs application page video response; Clarkson CRNA
  writing/statistics timing (catalog vs CRNA page) and BSN length; UNMC RN-to-BSN waiver wording and graduate experience timing;
  Bellevue social-sciences prerequisite (FAQ vs program page).

## Structured admissions: Kansas (added 2026-12-03)

- **What:** `KS.admissions` in data/schools/ks.js, same fields and tooling as the Colorado pilot
  (docs/REFRESH_ADMISSIONS.md). 81 programs at 37 schools re-read on the schools' own sites in one wave (8 research agents).
  Differences per program: docs/admissions-review/ks.md.
- **Filled:** 74 of 81. Seven placeholders: Johnson County CC ADN and LPN-RN bridge (jccc.edu 403 on every page,
  catalog.jccc.edu 503); Bethel College BSN (every bethelks.edu page 403; the old 2.75 GPA, 46 seats and deadlines could not be
  re-checked); Wichita State RN-BSN (page defers to catalog.wichita.edu, which returned 503); Pittsburg State RN-BSN (pages list
  no GPA, prerequisites or deadline; handbook not checked); Fort Hays State on-campus and hybrid BSN (prerequisite list only in
  catalog.fhsu.edu, 403). Also blocked but worked around: catalog.ku.edu (403), catalog.butlercc.edu (403, handbook behind a
  SharePoint login), catalog.washburn.edu (503), catalog.mnu.edu (403, MNU read from its Feb 2025 direct-admit policy and
  program pages), catalog.newmanu.edu (403). Colby's ADN points-sheet PDF now returns 404, so Colby selection is see_text.
- **Notable details:** KU BSN: 2.75 GPA, no exam, rubric about two-thirds academic and one-third holistic, Fall 2027 final
  deadline Dec 15, 2026. KU CRNA: applications close June 15 (settles the old Jun 15 vs Jul 15 conflict), up to 36 seats, GRE not
  required. Wichita State BSN: points rubric (GPA x10, sciences up to 40, experience, essay), Fall 2027 window Dec 1 - Jan 15.
  Emporia State BSN: new policy approved 9/25/26 (open Dec 2, priority Feb 1, through May 1; up to 50 per cycle; GPA plus
  written interview; new cultural-awareness and arts/humanities courses; Priority Admission Option at 3.5 GPA). Neosho ADN now
  names the HESI A2 (70%, once per application year). Cloud County publishes a points rubric (policy rev. 10/25). Fort Scott
  now requires TEAS 60%. Hesston ranks applicants (max 56 each fall; current Hesston students first); its 2.50 is a
  prerequisite GPA. Barclay TEAS 58.7%, 5-year science limit, 18 seats. Newman DNAP window June 1 - Aug 31 for the following May
  cohort.
- **Review fixes (orchestrator):** removed years the agents had added to deadlines printed without a year (Butler, Fort Scott,
  KCKCC, Washburn Tech, Hesston, Southwestern, WSU Tech bridge, KWU, Emporia State BSN and RN-BSN, Newman DNAP); exam/retake
  rules written in words ("once", "within the year prior", "one retake") set to see_text instead of numbers (Cloud County,
  Neosho, Seward, Pittsburg State, Fort Scott); seven programs turned into placeholders (above).
- **Spot checks:** KCKCC ADN (2.5 GPA in program-required courses, TEAS 60.0 with at most three attempts, C or better, rubric
  items, ties by TEAS then GPA, Jan 31 / Jul 31 at 4pm with no years: match); Emporia State BSN (2.5 GPA on the 60 prerequisite
  hours, C minimum, in progress allowed until the semester starts, course list, no exam, up to 50 per cycle: match; deadline years
  removed); Newman DNAP (3.0 overall or 3.2 last 60 hours, statistics, no GRE, 20-25 seats from about 200 applications, no
  prerequisite time limit: match; deadline years removed and prerequisites set to "before the program starts").
- **Flagged for the owner:** no closures or paused programs found. KU nurse-midwifery program page lists its midwifery
  accreditation as "Continued Accreditation-On Probation". Southwestern College BSN says "fully approved" while the KSBN roster
  shows initial approval; first CCNE accreditation still pending (visit Sept 21-23, 2026). Seward ADN still under conditional
  KSBN approval. Washburn Tech ADN is a candidate for initial accreditation. Fort Scott calls its KSBN approval both "Full" and
  "conditionally approved". Saint Mary traditional BSN page still advertises the Fall 2026 cycle; Dodge City portal still shows
  only Fall 2026; Coffeyville 2027 dates not posted. Washburn LPN-BSN prerequisites "under review". Newman LPN-to-BSN has no
  dedicated page (the prerequisite list comes from the shared BSN apply page and fact sheet). Conflicts: KU BSN seats (180 vs
  210 a year in Kansas City); KU DNP program pages still show June 1, 2026 vs May 1, 2027 on the admissions page; Wichita State
  DNP GPA 3.5 vs 3.0 and K-State pathway deadlines Jan 15/Aug 15 vs Feb 1/Sep 1; Washburn LPN-BSN dates and credit hours;
  Highland deadline, seats and course options (packet vs page); Labette Mar 3 vs Mar 4, 2027; Butler TEAS benchmark vs 65.6%;
  Barton math competency scores and ADN prerequisite GPA; Colby corequisite; Dodge City deadline; Hutchinson online bridge TEAS
  attempt window; Seward closing time and math rule; Manhattan Tech math course, timing and stale bridge page; Salina Tech
  timing and length; WSU Tech science time limit and bridge start terms; Ottawa points table 22 vs 27; MNU NursingCAS and
  deadlines (catalog excerpt vs program pages); Saint Mary residency-state list; Baker ABSN 10-year rule scope; Pittsburg State
  BSN TEAS 65% vs "national benchmark"; Newman DNAP interview timing.

## Structured admissions: Oklahoma (added 2026-12-04)

- **What:** `OK.admissions` in data/schools/ok.js, same fields and tooling as the Colorado pilot
  (docs/REFRESH_ADMISSIONS.md). 88 programs at 32 schools re-read on the schools' own sites in one wave (9 research agents).
  Differences per program: docs/admissions-review/ok.md.
- **Filled:** 72 of 88. Sixteen placeholders: University of Central Oklahoma BSN, ABSN and RN-BSN (uco.edu 403 on every page,
  catalog.uco.edu certificate error); Oklahoma State BSN and RN-BSN (okstate.edu 403, catalog.okstate.edu refused connections);
  OSU-Oklahoma City ADN and LPN bridge (osuokc.edu 403); Rogers State BSN, bridge and RN-BSN (rsu.edu 403); NEO ADN and LPN bridge
  (neo.edu 403); OSU Institute of Technology ADN and LPN bridge (osuit.edu 403, go.osuit.edu certificate error); Tulsa CC
  traditional ADN (information sheet over 10 MB, catalog 403; the course list was visible only in a search excerpt); University of
  Tulsa ABSN (the program page no longer lists prerequisites and bulletin.utulsa.edu had a certificate error; course list visible
  only in a search excerpt). Also blocked but worked around: catalog.nsuok.edu (403; NSU read from its program pages).
- **Notable details:** OU BSN, ABSN and LPN-BSN: 60 prerequisite hours, C or better (C- does not count), 2.5 overall and science GPA,
  no exam, and the college "accepts all applicants who satisfy the undergraduate admission criteria"; the LPN-BSN HESI was dropped
  from Fall 2026. Rose State: 2.5 prerequisite GPA, Accuplacer 250 on each section within 3 years, 125-point rubric (Beginning
  Track) and 89 points (Career Ladder). NWOSU BSN: TEAS composite 68% and Science 58%, science courses repeatable only once.
  Langston: science/math GPA 2.5, TEAS 65 (two attempts), at least 12 admission points (scale not published). Western Oklahoma:
  HESI A2 Reading 82 and Math 74, 2.25 GPA. Northern Oklahoma: HESI A2 75% composite and 2.5 retention GPA (old record said no
  minimum GPA). Seminole State ADN points now include HESI A2 subscores. ECU now requires the eight core courses finished at
  application and has no entrance exam. Connors' support courses are strongly recommended (they earn points), not required.
  NWOSU BSN-to-DNP: 2.75 overall and 3.0 last-60-hours GPA. ORU DNP-FNP criteria found on the graduate application checklist.
- **Review fixes (orchestrator):** sixteen programs turned into placeholders (above), including two where only a search excerpt
  showed the prerequisite list; exam/retake values written in words set to see_text (Seminole State LPN bridge "twice in a
  6-month period", OKWU BSN and LPN-BSN retake counting); OCCC Career Ladder points wording trimmed so the 26-point total is
  readable; Rose State deadline years removed (the page prints none).
- **Spot checks:** Rose State Beginning Track ADN (course list with C by program start, Accuplacer 250 on Writing/Reading/Math 1
  within 3 years, 125 total points with the 18-hour residence point, 2.5 minimum prerequisite GPA, highest grade counts, Feb 1 -
  Apr 1 / Jul 1 - Sep 1 with no year: match after removing deadline years; points sheet and advisement PDF read from their text);
  NWOSU traditional BSN (14 prerequisites with C before the junior nursing courses, RGPA 2.50 and science GPA 2.5, TEAS 68%/58%,
  science repeat once with withdrawals counting, Oct 1 - Feb 1 cycle: match); OU BSN-to-DNP FNP (3.0 GPA, no exam listed,
  interviews for the most qualified, Fall 2027 NursingCAS Nov 1, 2026 - Feb 1, 2027, verified by Feb 22: match).
- **Flagged for the owner:** no closures of listed programs. The University of Tulsa paused new RN-BSN admissions (May 2026) and
  its RN-to-BSN/RN-to-MSN pathways are "Not accepting applications" (neither is listed on the site). TU ABSN now accepts only
  residents within 90 miles of Tulsa. NSU pre-licensure BSN has provisional Oklahoma Board of Nursing approval; SWOSU LPN-BSN shows
  conditional approval on the Board roster while SWOSU says "approved"; Langston lists "Full Approval with Warning" (Langston) and
  "Conditional Approval" (Tulsa). OU NNP has no deadline posted (status unclear). ORU RN-BSN is not linked from the nursing page and
  shows no start dates. OKWU BSN says Fall 2026 is closed with 2027 dates not yet posted. Conflicts: OCU BSN and LPN-BSN deadline
  (Aug 1 vs July 1); OBU LPN-BSN three sets of dates; OBU BSN window moved to Mar 1-31 / Jul 1-15; Carl Albert LPN page "closed" vs
  packet Sep 1 - Jan 15, and math/psychology/nutrition timing; Northern Oklahoma deadlines, exam scope and bridge course code;
  Seminole LPN bridge course timing (catalog vs page); Redlands handbook prerequisites vs page and summer vs fall start; Rose State
  HSNS 1214 recency (one vs two years); Western Oklahoma LPN course timing; MACU chemistry course code; ECU spring deadline (Aug 1
  vs Sep 1) and LPN partner-school rule; Langston fall deadline (Mar 1 vs Mar 25); NWOSU statistics course code and TEAS retake
  wording; OKWU LPN-BSN GPA (2.75 vs 3.0), accrediting body and challenge credits; OU RN-BSN 60 hours before admission vs before
  graduation; Southeastern RN-BSN licensure timing; Oklahoma Christian online track's 62 prerequisite hours.

## Structured admissions: Texas (added 2026-12-04)

- **What:** `TX.admissions` in data/schools/tx.js, same fields and tooling as the Colorado pilot
  (docs/REFRESH_ADMISSIONS.md). 325 programs at 112 schools re-read on the schools' own sites in three waves on 2026-12-04
  (10 research agents per wave). Differences per program: docs/admissions-review/tx.md.
- **Filled:** 308 of 325. Seventeen placeholders: Tyler JC ADN, LVN and paramedic bridges (tjc.edu and catalog 403); St. Edward's BSN,
  ABSN and RN-BSN (prerequisite lists only in unreadable Box degree plans); Wayland BSN and LVN-BSN (catalog 403, no course list
  elsewhere); ACU BSN (catalog 403); Tarrant Fast Track ADN (page "being updated"); Central Texas College ADN and LVN bridge
  (ctcd.edu nursing pages and catalog 403); UT Arlington PMHNP and NNP (catalog.uta.edu refused connections); Sul Ross BSN
  (catalog.sulross.edu 403, admission requirements PDF 404); Texas Wesleyan nurse anesthesia (every txwes.edu page 403);
  Texas A&M-Central Texas RN-BSN (tamuct.edu and catalog 403).
- **Wave 3 (Angelo State through WTAMU, 104 programs):** 101 filled, 3 placeholders (Sul Ross BSN, Texas Wesleyan CRNA,
  A&M-Central Texas RN-BSN). Also blocked but worked around: catalog.tamucc.edu, catalog.tamut.edu, catalog.pvamu.edu and
  catalog.tarleton.edu (refused connections; read from program pages, handbooks and advising PDFs), catalog.unthsc.edu and
  catalog.shsu.edu (403/refused; program pages used). Prairie View's pages were read through the college's public WordPress page
  data because the normal fetch returned only titles.
- **Notable details (wave 3):** Baylor's undergraduate policies apply to every applicant (3.0 prerequisite, 2.75 science and
  overall GPA, HESI A2 80 Math and English, three attempts); TTUHSC traditional BSN GPA is only "preferred" (no exam); TAMU-CC
  moves to TEAS (total 60, Reading 77) with HESI accepted for Fall 2027 only if dated before Sept 1, 2026; Sam Houston BSN and
  LVN-BSN TEAS 70 overall and 55 per section, prerequisites finished and graded by the deadline, lab sciences within 7 years
  (LVN-BSN exempt); Texas State BSN counts only the first two TEAS attempts and moves to HESI for Fall 2028; UH says no specific
  TEAS score is required (80+ encouraged); Prairie View TEAS Science minimum now 55%; Texas A&M undergraduate applicants with two
  prerequisite failures in five years are ineligible and invited applicants take Kira Talent; TCU CRNA adds Kira Talent and
  shadowing/work-history forms (deadline May 15, 2027); Texas A&M-Victoria RN-BSN now publishes 2.5 overall and science GPA.
- **Review fixes (orchestrator):** three programs turned into placeholders (above; Sul Ross because its prerequisite list could not
  be read); deadline years removed from 28 records where the school's page prints dates without a year (TTUHSC RN-BSN, TTUHSC El
  Paso, Texas A&M, Prairie View, WTAMU, Midwestern State, Angelo State, UH, SFA RN-BSN, LCU, BCM, East Texas A&M FNP); the TAMIU
  BSN deadline is the school's wording ("the Monday after Fall Commencement"), not a computed date; repeat-course counting set to
  see_text where the school gives an attempt limit but not how repeats count (TAMUT, Sam Houston BSN and LVN-BSN, Lamar, Texas
  State).
- **Spot checks (wave 3):** Sam Houston LVN-to-BSN (no two-year ADN in this wave; checked against the application page, FAQ and the
  information-session PDF: 3.0 overall and prerequisite GPA, nine prerequisites with C completed and graded by application, TEAS
  70/55 with no attempt limit and one score report, 2-year validity, Jan 1 - Apr 1 / Jun 1 - Sep 1: match); TAMU-CC BSN (2.65
  last-60-hours and science GPA, 5-year science limit, NURS 2322/3300 valid 2 years and taken at TAMU-CC, TEAS 60/Reading 77, Dec 1
  and Feb 15 deadlines, course list from the June 2025 sequencing PDF: match); Texas A&M-Victoria RN-BSN (2.5/2.5 GPA, 2.0 ADN GPA,
  prerequisite hours, no D/F unless retaken, two repeats at most: match after removing English Composition rows and course codes
  that came from the Concurrent Enrollment page). Prairie View LVN-BSN was tried first but its server timed out.
- **Flagged for the owner (wave 3):** UNT Health Science Center RN-to-BSN says "This degree program is no longer accepting
  applications" (kept on the site; the record says so); Sul Ross BSN shows no 2027 cycle (newest was Spring 2026); TAMIU FNP and
  all six Baylor DNP tracks show only passed deadlines; Tarleton Fall 2027 BSN dates not posted; Tarleton LVN-BSN advising guide
  still lists Waco; LCU RN-BSN page still says accreditation "through 2024". Conflicts: TCU BSN (checklist 2.5 GPA and TEAS 58.7
  vs admission page "recommended" levels) and ABSN start (June vs August); TTUHSC (FNP experience under an ACPNP heading,
  BSN-DNP PMHNP GPA "minimum" and "preferred", AGACNP experience wording); TAMIU BSN (handbook HESI 75 vs admissions page no
  minimum); WTAMU BSN prerequisites (program page vs 2026-27 checklist) and FNP/PMHNP GPA and license wording; TWU BSN GPA and
  RN-BSN deadlines; Sul Ross TEAS minimums; Midwestern State MSN deadline (Apr 1 vs Apr 15); Angelo State FNP fall window opens
  after its deadline; UH RN-BSN ADN completion date; Lamar RN-BSN conditional GPA band; Texas State FNP/PMHNP statistics level
  and fall deadline; Prairie View FAQ still names HESI A2.
- Waves 1 and 2 details are in the docs/STATE_QUEUE.md Texas row (and the per-program review file).

## Structured admissions: Minnesota (added 2026-12-05)

- **What:** `MN.admissions` in data/schools/mn.js, same fields and tooling as the Colorado pilot
  (docs/REFRESH_ADMISSIONS.md). 104 programs at 46 schools re-read on the schools' own sites in one wave (10 research agents).
  Differences per program: docs/admissions-review/mn.md.
- **Filled:** 96 of 104. Eight placeholders: Central Lakes College ADN and LPN bridge (www.clcmn.edu showed a default hosting page
  and every nursing page returned 404; the only reachable catalog plan looked out of date); St. Catherine University BSN, adult BSN
  and RN-BSN (catalog.stkate.edu refused connections and the Box admission PDFs came back empty); St. Scholastica traditional BSN
  (catalog.css.edu 403; the course list was visible only in a search excerpt); Inver Hills LPN/Paramedic mobility track (information
  link missing, catalog.inverhills.edu 403); St. Cloud State RN-to-BS (prerequisites only in the University Catalog, handbook PDF
  unreadable). Also blocked but worked around: blc.edu HTML pages (403; Bethany read from its catalog and checklist PDFs),
  catalog.bethel.edu and catalog.csp.edu (refused connections; Bethel read from its catalog PDF, CSP's minimum prerequisite grade is
  not_published), catalog.stolaf.edu (refused; St. Olaf read from its planning sheet).
- **Notable details:** Normandale now publishes a 2.75 prerequisite GPA and C (not C-) minimum, 48 seats from over 250 applications.
  Minnesota State Mankato's Fall 2027 rules: 3.0 cumulative GPA, TEAS 60% (valid one year), two-stage ranking (GPA/TEAS for the top
  50, then GPA/TEAS/video for 22 more), core courses repeatable once. UMN BSN 3.0 cumulative and prerequisite GPA; UMN Master of
  Nursing now states a 3.0 degree GPA and no GRE or interview; every UMN DNP specialty now states a 3.0 GPA and its RN-experience
  rule (nurse anesthesia: 24 months critical care). Bethel BSN lists 13 prerequisites, 2.75 GPA and TEAS "proficient" (old record
  had none); Gustavus lists eight prerequisites and a 2.85 holistic-pathway GPA. CSP ABSN TEAS minimums 65 overall, Reading 70, Math
  64, English 60, Science 46. Lake Superior ranks by TEAS/10 plus pre-program GPA. Anoka-Ramsey, Century, Ridgewater and North
  Hennepin publish holistic weightings. Herzing's listed courses are program courses, not admission prerequisites (admission is by
  GPA/TEAS tiers). Inver Hills drops work/volunteer credit from Fall 2027 and accepts only the HSRT from Fall 2028.
- **Review fixes (orchestrator):** eight programs turned into placeholders (above); deadline years removed where the school prints
  none (Minnesota West, Northland, RCTC, SCTCC, South Central ADN and LPN bridge, Century and Minneapolis spring starts, Herzing
  start date); seats for MSUM and St. Cloud State BSN moved to notes (published per semester or without a period); repeat-course
  counting set to see_text where only an attempt limit is published (CSP BSN and ABSN, Crown); CSP ABSN TEAS validity set to
  see_text ("within a year prior").
- **Spot checks:** Normandale ADN (Quick Guide PDF text and apply page: four prerequisites with alternates, C or higher with C- not
  accepted, 2.75 prerequisite GPA, TEAS required with no minimum, holistic 40/30/30, Fall 2027 window Mar 1 - Apr 15, 2027, 48
  seats / 250+ applications: match); Minnesota State Mankato BSN (3.0 GPA, six core courses with C before applying and six support
  courses before starting, TEAS 60% valid one year, two-stage ranking, two attempts on BIOL 201/202 and CHEM 111, Nov 15, 2026 -
  Jan 29, 2027: match; a note added because older sections of the same page say no TEAS minimum and average repeated grades); Mayo
  Clinic DNAP (3.25 cumulative and science GPA on the most recent 60/30 credits, 30 science credits with anatomy, physiology and
  chemistry, two years ICU at 0.6 FTE, CCRN, no exam, up to 30 a year, July 1 - Sept 1, 2027: match).
- **Flagged for the owner:** no closures of listed programs. UMN nurse anesthesia applications are closed for this cycle (dates page
  July 15, program page Aug 1; next cycle not posted). St. Kate entry-level MSN is not accepting applications until the Spring 2028
  cycle opens Apr 1, 2027. MSUM RN-BSN Summer 2027 is full (waitlist only). Metro State BSN is closed until its Spring 2028 cycle
  opens in April 2027. Pine Tech still shows only Fall 2026 dates (it moves to fall and spring cohorts from January 2028). Inver
  Hills and Dakota County Technical College are merging. Bethany's course directory now lists A&P I/II instead of the catalog's
  separate anatomy and physiology courses. Central Lakes' website appeared down. Conflicts: Mankato (older page sections), Winona
  BSN (statistics prerequisite and deadlines between the admission page and FAQ), Bemidji BSN (2.80 vs 2.75 GPA, C vs C-, holistic vs
  rolling; catalog adds microbiology and a 2.25 GPA), Bemidji RN-BSN (2.3 vs 2.5 GPA), UMN BSN (C vs C- and Feb 1 vs Feb 15 transfer
  priority), St. Olaf (3.0 vs 2.85 GPA), CSB/SJU FNP deadlines, CSP BSN deadlines (page vs FAQ), Lake Superior (review dates and LPN
  track start), Ridgewater (Jan 7 vs the Feb 1 window), Northland (Mar 1/Oct 1 vs Feb 28/Sep 30), Anoka-Ramsey (Experiences 35% vs
  33%), Century (HSRT validity, LPN track term), Minnesota North (course codes), Augsburg FNP (experience "required" vs "highly
  recommended"), Metro State RN-BSN (Minnesota vs US license), St. Cloud State BSN (deadline typo "2207"), RCTC (a search excerpt
  mentioned TEAS and a coming change the live page doesn't show).

## Structured admissions: Iowa (added 2026-12-05)

- **What:** `IA.admissions` in data/schools/ia.js, same fields and tooling as the Colorado pilot
  (docs/REFRESH_ADMISSIONS.md). 86 programs at 37 schools re-read on the schools' own sites in one wave (8 research agents).
  Differences per program: docs/admissions-review/ia.md.
- **Filled:** 78 of 86. Eight placeholders: NIACC ADN and LPN bridge (the program page loads its content by script; catalog.niacc.edu
  and the ADN handbook PDF returned 403); Indian Hills ADN (catalog.indianhills.edu 403 and the nursing page 404, so the prerequisite
  list could not be read; the 2026-27 criteria PDF still shows GPA 3.00 and TEAS 60); Purdue Global ASN and LPN-to-ASN (catalog
  refused connections; admission rules only in search excerpts); Dordt BSN and MSN-FNP (every dordt.edu page 403, catalog host
  certificate error); Graceland BSN (Lamoni) (no Lamoni-specific admission criteria published; the catalog's general section appears
  to describe the Independence, MO program). Also blocked but worked around: catalog.witcc.edu, Kirkwood and EICC catalogs,
  catalog.uni.edu (refused), catalog.drake.edu, catalog.sau.edu (403; St. Ambrose read from its 2025-26 PDF catalog),
  catalog.mtmercy.edu (refused), catalog.morningside.edu (403).
- **Notable details:** Kirkwood ADN now uses a holistic review with a 2.75 prerequisite GPA and at most two attempts per prerequisite
  in 5 years (W counts); Kirkwood's LPN transfer now needs LPN work within a year, a resume and two references. DMACC ADN: TEAS
  adjusted total 55% in person, B in A&P I/II and Developmental Psychology, standby list. Indian Hills dropped ACT/SAT/Accuplacer
  from Fall 2025 (TEAS 3 attempts in 12 months). University of Iowa NP tracks: no GRE; the three-year FNP needs a year of RN
  experience; MSN Entry into Practice takes 40 students and is taking Spring 2028 applications. Allen College publishes core-course
  and cumulative GPA pairs (BSN 2.9/2.7, hybrid and ABSN 3.0/2.8) and allows one repeat of each natural science. Dubuque publishes a
  21-point rubric used when applicants exceed 32 seats. Grand View added a "Holistic Admission+" route for TEAS Basic scores.
  Briar Cliff caps the BSN at 32 students (waiting list for the rest).
- **Review fixes (orchestrator):** eight programs turned into placeholders (above); University of Iowa BSN residency-based ACT/SAT
  minimums moved from local_priority to notes (they are different minimums, not a priority); repeat-course counting set to see_text
  where only an attempt limit is published (William Penn, Dubuque, Mount Mercy, Coe, Luther, Briar Cliff BSN); deadline years the
  schools don't print removed (Iowa Lakes, UI Entry into Practice, UI RN-BSN, UI CRNA, UNI ABSN, Mercy ABSN, Dubuque, St. Ambrose,
  Briar Cliff).
- **Spot checks:** DMACC ADN (checklist PDF updated 9/25/2026, read as text: no GPA minimum, B in BIO 168/173 and PSY 121, C in
  ENG 105, math competency by ALEKS 30, MAT 064 C- or MAT 156 C, science recency only recommended, TEAS adjusted total 55%, standby
  list with fall/spring acceptance windows: match); UNI BSN (3.0 extracted GPA on six courses with holistic review below 3.0, the
  listed prerequisites with C in microbiology/nutrition/pathophysiology, may apply in the final prerequisite semester, no exam,
  competitive, Fall 2027 Dec 1 / Jan 5 / Feb 15: match); Mount Mercy FNP-DNP (3.5 cumulative GPA, statistics with C in the last 5
  years or in the curriculum, no GRE, interview, June 1 with March 1 priority: match).
- **Flagged for the owner:** no closures. University of Iowa is phasing out standard (post-coursework) BSN admission: last
  application February 2028, after which entry is by direct admission only. EICC ADN remains on Conditional Approval and Improvement
  Status and may admit fewer students; Spring 2027 applications are closed. St. Luke's College is now a division of Morningside
  (acquisition approved Nov 11, 2025) while its program pages still say "plans to join". Drake ABSN's Dec 1 priority date just passed
  (rolling after). UI CRNA requirements page still says "Summer 2027". Conflicts: UI PMHNP deadline (July 15 vs Jan 10/Feb 1), UI CRNA
  interview format, Iowa Central spring/fall wording, Iowa Lakes PSY 121 vs PSY 111, William Penn TEAS attempts (3 vs 5) and
  prerequisite list, Clarke 30-hour course wording, Mercy ABSN credits (65 vs 68) and anatomy recency wording, St. Luke's ASN start
  term and ABSN ACT rule, Graceland MSN selection (first-come vs evaluated), Grand View prerequisite list, St. Ambrose online vs
  in-person prerequisite lists, Briar Cliff RN-BSN composition course, Northwestern CNA timing, Purdue Global ASN locations, Kirkwood
  prerequisite list (map vs handbook), EICC site-visit date, Hawkeye course-sequence page still for Fall 2026.

## Structured admissions: Arkansas (added 2026-12-05)

- **What:** `AR.admissions` in data/schools/ar.js, same fields and tooling as the Colorado pilot
  (docs/REFRESH_ADMISSIONS.md). 94 programs at 36 schools re-read on the schools' own sites in one wave (9 research agents).
  Differences per program: docs/admissions-review/ar.md.
- **Filled:** 75 of 94. Nineteen placeholders: Ozarka ADN (no GPA, exam, selection or prerequisite list on the program page; the
  2026-27 catalog PDF was too large to read); ASU Three Rivers ADN (pages return only their title, no catalog or packet found);
  National Park College ADN and LPN-to-RN (catalog.np.edu 403; course lists only there); UA North Arkansas ADN and LPN bridge
  (catalog.northark.edu 403; the packet doesn't name the prerequisite courses); UA Fort Smith BSN and ABSN (catalog.uafs.edu 403;
  course lists only in the degree plans); Arkansas Tech BSN, LPN-to-BSN and RN-to-BSN (catalog.atu.edu 403); Southern Arkansas BSN
  (catalog.saumag.edu 403; Nursing Science Core Course list only there); Henderson State RN-to-BSN and FNP (prerequisites mentioned
  but not named); UA Pine Bluff RN-to-BSN (only a 2023-24 handbook posted, catalog 403, transparency PDF 404); John Brown BSN (every
  catalog.jbu.edu page 403); Harding licensed-nurse track (individualized plan, no published criteria, catalog 403); UA Little Rock
  RN-to-BSN (12 hours of general education required but not named); UA Monticello RN-to-BSN (nine hours may be outstanding but the
  courses aren't named; catalog 403). Also blocked but worked around: obu.edu HTML pages (Ouachita read from its 2026-27 catalog
  PDF), catalog.harding.edu (Harding read from its 2026-27 nursing handbook), catalog.uamont.edu, South Arkansas College pages
  (script-built; read from its 2026-27 catalog PDF).
- **Notable details:** A-State BSN publishes its last cycles (Spring 2027: 188 applications, 70 admitted; admitted GPAs about 3.8)
  and counts every attempt in the prerequisite GPA. UAMS BSN: TEAS 60% within 2 years, waived with a bachelor's degree, a 3.4 GPA or
  an RN license; only the last grade of a repeated course counts. UAMS nurse anesthesia now starts in summer (May 2028). UAFS ABSN
  (2.50 GPA, 65 prerequisite hours, no course attempted more than twice) is now described on the health-sciences admission page.
  Arkansas Northeastern's 2026-27 guidelines make TEAS the only accepted exam (ranking 75% TEAS, 25% GPA). ASU-Mountain Home uses a
  published points rubric plus a required interview (HESI A2 75% recommended, not required). University of Arkansas BSN requires
  TEAS (4 attempts in 12 months) and Casper; its LPN-BSN and RN-BSN take residents of AR, AL, KS, MO and TX only.
- **Review fixes (orchestrator):** nineteen programs turned into placeholders (above); Baptist Health College Little Rock GPA "no minimum" (3 programs) set to
  see_text (the GPA fields take a number, not_published or see_text); Harding BSN repeat rule set to see_text (twice vs three times);
  deadline years the schools don't print removed (A-State BSN, UAMS MNSc NP tracks, ASU-Mountain Home).
- **Spot checks:** ASU-Mountain Home ADN (2026-27 Nursing Handbook, read as text: 2.5 cumulative GPA, C or better, HESI A2 at most
  twice a year and within one year, 75% only recommended, required interview, March 1 for an August start: match, except the
  handbook also lists English Composition II, now added with a note that the catalog list omits it); A-State BSN (3.0 cumulative
  and prerequisite GPA, Comp I/II, College Algebra, A&P I, one of psychology/sociology, one of A&P II/microbiology/chemistry, one of
  history/government, all attempts count, ranked on GPAs, 60-80 seats a term: match; deadline years removed); UAMS MNSc FNP (2.85
  regular / 2.5-2.84 conditional, health assessment and statistics, no GRE/MAT, ranked on last-60-hour GPA, only the last grade of a
  repeat counts, Arkansas preference, Oct 1-Mar 1 and Jun 1-Sep 1: match; years removed).
- **Flagged for the owner:** no programs removed. UA Pine Bluff's pre-licensure BSN closed to new admissions May 1, 2026 (already
  excluded from the site) and its RN-to-BSN posts nothing current. UA Rich Mountain's traditional RN program is still "pending final
  approval" and its Class of 2028 deadline (Oct 1, 2026) has passed. University of Arkansas DNP Adult-Gerontology Acute Care
  concentration is not accepting new students. Only passed or old cycles posted: East Arkansas CC (2025-26 packets only), ARNEC
  (Class of 2027 dates only), Henderson State BSN (2026 cycle only), A-State nurse anesthesia (Jan 1-Sep 15, 2026 window), UAMS
  nurse-midwifery (Sep 1, 2026), UA Cossatot (page still says summer 2024), Philander Smith FAQ (still Fall 2026). UACCB's
  prerequisite list is "pending final approval from ACEN". Harding BSN no longer shows a HESI minimum (the old "70" came from a
  catalog search excerpt). Conflicts: UAFS ADN GPA and TEAS (2.0/58.6% vs 2.5/60%) and fall deadline (Apr 29 vs May 29), A-State
  paramedic bridge GPA (2.0 vs 2.5), NWACC NLN exam minimums, Jefferson Regional ACT use and TEAS reading score, SAU repeat limit
  (two vs three attempts), UA Little Rock bridge repeat rule (latest vs highest), Arkansas Tech LPN-BSN admission term, UAMS DNP
  January cohort and CRNA application windows, University of Arkansas BSN windows and LPN-BSN course list, Harding repeat rule and
  MEPN recency, ASU-Mountain Home handbook vs catalog (Comp II, age 17 vs 18), UA Northark bridge start term.

## Structured admissions: Louisiana (added 2026-12-05)

- **What:** `LA.admissions` in data/schools/la.js, same fields and tooling as the Colorado pilot
  (docs/REFRESH_ADMISSIONS.md). 111 programs at 31 schools re-read on the schools' own sites in one wave (10 research agents).
  Differences per program: docs/admissions-review/la.md.
- **Filled:** 97 of 111. Fourteen placeholders: Bossier Parish ADN and LPN-to-RN (bpcc.edu certificate error, catalog 403);
  Louisiana Delta ADN and LPN-to-RN (ladelta.edu certificate error, catalog 403; only a January 2022 FAQ readable); South Louisiana
  CC ADN and LPN-to-RN (solacc.edu certificate error, catalog 403; values only in search excerpts); Northshore LPN-to-RN bridge
  (northshorecollege.edu certificate error; criteria only in search excerpts); SUNO BSN and RN-to-BSN (every suno.edu page 403);
  Louisiana Christian ABSN (prerequisite list only in the catalog, 403); Southeastern LPN-to-BSN (no criteria published, catalog
  403); McNeese MSN FNP and PMHNP (catalog.mcneese.edu 403, program pages defer to it); Southern University Baton Rouge RN-to-BSN
  (subr.edu 403, not in the 2026-2028 catalog). Also blocked but worked around: Northshore ADN (read from the school's 2024 ASN-RN
  FAQ PDF; the current deadline could not be re-verified), Southern Shreveport (susla.edu 403; read from its 2024-25 catalog, still
  listed as current), Southern Baton Rouge BSN and FNP (read from the 2026-2028 smartcatalog), catalogs of LSUA, Louisiana Tech,
  LSUE, UL Lafayette, Southeastern, Dillard and LCU (403; program pages and handbooks used), catalog.tulane.edu (refused
  connections; SoPA pages used).
- **Notable details:** LSUE now publishes an NLN NEX minimum composite of 150 (once per application period). LSU Health New Orleans
  traditional BSN lists its full 37-hour prerequisite set (3.0 prerequisite GPA, HESI A2 80%); its NP tracks now state experience
  rules (AGACNP 1 year acute care, PNP-AC 2 years pediatric acute care, NNP 2 years Level III NICU) and require one reference from a
  nurse practitioner. Grambling MSN now publishes requirements (3.0 GPA, GRE Verbal and Quantitative 140, 2 years RN experience).
  UL Lafayette BSN now states a 2.6 overall GPA to apply to NURS 208. ULM BSN applications include a HESI fee (no minimum
  published). Southeastern BSN prerequisites use the new 4-digit course codes; all attempts count. FranU CRNA publishes its last
  cycle (318 applications, 115 interviews, 40 accepted). SOWELA ASN ranking weights total 100 points (the 7.5% row is the transfer
  alternative to the 15% SOWELA-completion row).
- **Review fixes (orchestrator):** fourteen programs turned into placeholders (above); deadline years the schools don't print
  removed (LSU Health New Orleans, Northwestern State, Southeastern, UL Lafayette, ULM, Southern Baton Rouge, SOWELA, William Carey,
  Loyola CRNA, Herzing); Fletcher science recency, LSUE NEX attempts/validity, Grambling TEAS attempts and Tulane repeat counting set
  to see_text (the numbers weren't in the quoted wording).
- **Spot checks:** SOWELA ASN (first-semester prerequisites, C in biology/math, TEAS 67%, 40/10/10/25/15 ranking plus degree bonus:
  match; prerequisite GPA corrected from see_text to the plainly stated 2.8 in required non-nursing courses; March 31 / August 31
  deadlines have no year, years removed); UL Lafayette BSN (2.6 overall GPA, 42 hours with C including sciences except BIOL 261,
  ACT/SAT minimums before NURS 104, selection by overall GPA, no entrance exam, Nov 1 / Apr 1 without years: match); LSU Health New
  Orleans DNP primary care FNP (3.0 GPA on all course work, no GRE, no prerequisite courses, holistic review with interview, NP
  reference, summer only with a January 31 deadline: match).
- **Flagged for the owner:** no programs removed and no closures found. Louisiana Tech ASN's ACEN candidacy expires January 23,
  2027 (no newer status posted). UL Lafayette's graduate deadlines page says its BSN-to-DNP is "not currently admitting" (not a
  program on the site). Nicholls says the TEAS is no longer required from the Spring 2027 cycle while its 2026-27 catalog still lists
  it. Only passed or old cycles posted: Grambling BSN (April 13, 2026) and RN-BSN (April 4, 2025), Baton Rouge General (January
  2027 cohort window closed), BRCC LPN-to-RN (Nov 2-30, 2026), Fletcher (Fall 2027 dates not posted; LPN guide from 2023), Holy
  Cross (Fall 2026 still shown), FranU FNP (Oct 2 deadline passed), Nicholls FNP/PMHNP (Nov 13, 2026 passed). Grambling's BSN page
  still carries an old 2014 board-restriction notice. Conflicts: LSU Health New Orleans BSN science grade (B vs B-) and NNP/CNS
  deadlines; NSU spring deadline (Aug 15 vs 17), ABSN final deadline (Feb 15 vs Jan 15) and microbiology code; LSUE spring deadline
  (Oct 1 vs Sep 1), reapplication wait (2 vs 5 years) and packet vs handbook course options; Baton Rouge General TEAS retakes; BRCC
  TEAS validity and testing location; SOWELA LPN-to-RN TEAS (67% vs 64%) and prerequisite timing; Grambling BSN GPA (2.8 vs 2.75)
  and TEAS attempts; McNeese BSN hours and repeat rule (catalog excerpt vs current page); Southeastern MSN GRE wording and DNP
  intake; Loyola BSN GPA (2.5 vs 3.0), ABSN deadline, CNM experience timing, CRNA interview season; SUNO RN-BSN GPA; FranU FNP
  experience (2 years vs more than 1); Dillard LPN-BSN NUR 214; Tulane prerequisite age (10 vs 7 years); William Carey BIO 260 vs
  BIO 160.

## Structured admissions: Wisconsin (added 2026-12-06)

- **What:** `WI.admissions` in data/schools/wi.js, same fields and tooling as the Colorado pilot
  (docs/REFRESH_ADMISSIONS.md). 132 programs at 39 schools re-read on the schools' own sites in two waves (7 + 6 research agents).
  Differences per program: docs/admissions-review/wi.md (one section per wave).
- **Filled:** 122 of 132. Ten placeholders, all from wave 1: UW-Madison's 5 DNP tracks (DNP pages return empty, guide.wisc.edu
  refused connections); Northwood Tech ADN and LPN bridge (pages 403, only 2025-26 sheets readable); UW-Superior RN-BSN (catalog 403);
  Moraine Park LPN bridge (catalog refused connections); Madison College paramedic bridge (403). Wave 2 (Bellin, Carroll, Carthage,
  Concordia, Edgewood, Herzing, Lakeland, Maranatha, Marian, Marquette, MSOE, Mount Mary, Viterbo, Wisconsin Lutheran) has no
  placeholders. Blocked but worked around in wave 2: bulletin.marquette.edu (refused connections; program and graduate pages used),
  catalog.msoe.edu (403; FAQ and transfer pages used), catalog.wlc.edu (403; program page used, catalog criteria not recorded),
  Carroll's catalog (403; Carroll BSN records only the first-year direct-admission high school courses, not the college-course
  criteria for transfer/pre-nursing students), catalog.cuw.edu (refused connections; program pages used), one Bellin catalog page (403).
- **Notable details (wave 2):** Marian BSN now allows at most two repeats in total across its science and math support courses
  (2026-27 catalog). Marian FNP catalog sets a July 15, fall-only deadline. Carroll entry-level MSN now publishes five prerequisites
  (C or better, within 7 years), 3.0 GPAs and one fall cohort of 24. Bellin ABSN has two paths (bachelor's holders need only five
  science/psychology courses). Edgewood BSN: math/science within 8 years, 42 seats each fall and spring. Viterbo DEMSN and RN-BSN
  requirements now published (DEMSN: 7-year science limit; RN-BSN: 2.25 transfer GPA). Lakeland GPA exception ranges corrected.
  Maranatha BSN criteria found in its 2023-24 Academic Policies document (newest linked). Herzing graduate tracks now list a 3.0 GPA and
  Wisconsin eligibility. Marquette CRNA: statistics within 5 years, Casper, 16 admitted from 223 applications (2026).
- **Review fixes (orchestrator, wave 2):** deadline years the schools don't print removed (Marquette 8 programs, Edgewood BSN and
  ABSN, Viterbo 5, Herzing 11); Concordia BSN and Marian BSN repeat counting set to see_text (only a limit is published).
- **Spot checks:** wave 1 Mid-State ADN, UW-Milwaukee BSN, UW-Oshkosh CRNA (passed; UWM math row reworded). Wave 2: Carroll ADN
  (2.5 GPA, high school courses, holistic review, no exam, no deadline: match), Edgewood BSN (2.75 GPAs, prerequisite list, C in
  math/science, 8-year limit, no exam, Nov 15/Feb 1 and Aug 15/Oct 1 with no years, 42+42 seats: match), Marquette CRNA (statistics
  within 5 years, Casper with no minimum, interviews, Sept 1/Dec 15, 16 of 223: match; the 3.0 is a nursing-degree GPA, so overall GPA
  corrected to see_text).
- **Flagged for the owner:** no closures found. Wave 1: UW-Oshkosh BSN interviews "temporarily suspended"; UW-Oshkosh CRNA Dec 1, 2026
  deadline passed; UW-Madison ABSN shows only the passed 2026 window. Conflicts between a school's own pages: UW-Madison RN-BSN,
  UW-Eau Claire BSN, Lakeshore, Moraine Park, LCO, Waukesha, MATC, Alverno (wave 1); Bellin transfer GPA (2.5 on option pages vs 3.0
  in the catalog for 12+ credits) and ABSN start terms; CUW direct-entry MSN (2.75 on the program page vs 3.0 on a recruitment page);
  Carthage C- wording; Marian FNP deadline (catalog July 15 vs rolling on the page) and RN-BSN license rule; Marquette NP deadlines
  (rolling vs Nov 15/Feb 15), AGACNP experience (1 vs 2 years) and pediatric experience; MSOE ABSN GPA (3.0 vs no minimum);
  Herzing ABSN locations and ASN TEAS window; Edgewood AGPCNP deadlines and ABSN start dates; Viterbo CRNA application page 404.

## Structured admissions: Illinois wave 1 (added 2026-12-07)

- **What:** `IL.admissions` in data/schools/il.js, same fields and tooling as the other states (docs/ADD_A_STATE.md step 5b). All 147 wave-1
  programs researched on the schools' own sites by 10 agents; 147 filled, 0 placeholders.
- **Review fixes (orchestrator):** North Park BSN and NIU BSN seat counts the agents had doubled from "per term" figures were removed (the
  per-term wording is in notes); Elmhurst BSN deadline date the agent derived from "4th Sunday of January" removed; COD A&P recency set to
  see_text (a date window, not a number of years); McHenry and Prairie State exam-attempt limits set to see_text; repeat-rule records with a
  limit but no counting rule set to see_text; DACC seats moved to notes.
- **Flagged for the owner:** passed or undated cycles at Morton, Waubonsee, Harper LPN bridge, Black Hawk, Rend Lake, Kishwaukee,
  Instituto, Rock Valley (none posted), Chicago State (Apr 1 each year), North Park BSN and MENP, Illinois State ABSN (priority date passed),
  Rockford LPN-BSN (Dec 1, 2026 just passed). Older documents only: Parkland (2024-25 Kaplan guide), Spoon River (2025-26 handbook), Highland
  (2023-25 catalog), IVCC (Fall 2024 procedure, LPN bridge 5/2022), DACC (Spring 2023 criteria), Bradley (2021 nursing policy). Conflicts
  between a school's own pages: SIU Carbondale ABSN chemistry and HCM courses, Malcolm X LPN bridge science prerequisites, Prairie State
  evening "lottery" line, Moraine Valley bridge dates, South Suburban HESI attempts, Heartland LPN prerequisite timing, John Wood course
  timing, Elmhurst BSN current vs Fall 2026 criteria, Dominican BSN prerequisite timing, Lakeview deadlines, UIC MSN deadline, OSF ABSN
  credit hours (59 vs 40), Shawnee deadline (April 15 packet vs end of March page), SIC deadline, Graham fee waiver year.

## Illinois wave 2 — graduate APRN programs (added 2026-12-07)

Illinois now totals **80 schools / 237 programs / 79 agreements**. Wave 2 added **88 graduate APRN programs at 21 schools, 2 RN-to-BSNs
and 2 schools** (verified 2026-12-07 from each school's own site by six parallel research agents; merged into the wave-1 file with the same
rules as build_state.py: graduate and RN-to-BSN programs are open entry and carry no NCLEX figure; wave-1 records, pass rates, admissions
and tuition are unchanged).

- **Roster:** IDFPR does not publish a separate list of approved APRN programs, so the starting list was the Illinois Nursing Workforce
  Center's (IDFPR) "Graduate Nursing Education Advanced Practice Specialization" grid (nursing.illinois.gov/content/dam/soi/en/web/nursing/
  documents/pdf/2022-06-08a-inwc-gradnsged-advpr-spec-ltrhd-final.pdf, June 2022) and its graduate-education page (nurse anesthesia list:
  Millikin/Decatur Memorial, Rosalind Franklin, Rush, NorthShore/DePaul, SIUE). Because the grid is from 2022, every school's own site decided
  which tracks are admitting now; schools on the wave-1 list but not on the grid were checked too.
- **Specialties added:** FNP 27, PMHNP 18, AGPCNP 13, AGACNP 12, nurse anesthesia 6 (UIC, Rush, Rosalind Franklin, DePaul with Endeavor
  Health/NorthShore, SIUE, Millikin with Decatur Memorial), pediatric NP 4 (UIC and Rush, primary and acute), neonatal NP 3 (Rush, OSF Saint
  Francis MSN and DNP), nurse-midwifery 2 (UIC, incl. the dual midwifery/WHNP track), WHNP 2 (UIC, Loyola), CNS 1 (Governors State
  adult-gerontology). MSN and BSN-to-DNP versions of one specialty are separate records (`-dnp`). By school: UIC 10, Rush 8, Bradley 8,
  Lewis 8, OSF Saint Francis 8, OSF Saint Anthony 8, DePaul 7, Loyola 6 (incl. an emergency-focus FNP), North Park 4, Rosalind Franklin 3,
  SIUE 3, Governors State 2, NIU 2, Millikin 2, USF 2, North Central 2, and one each at Illinois State, Saint Xavier, Dominican (new
  BSN-to-DNP PMHNP), Aurora (BSN-to-DNP FNP) and Olivet.
- **New schools:** McKendree University (Lebanon; RN-to-BSN only, its MSN/DNP tracks aren't APRN) and Benedictine University (Lisle; online
  RN-to-BSN only), both private nonprofit (College Scorecard ownership; McKendree's own fact book).
- **Both OSF colleges:** Saint Anthony College of Nursing (Rockford) and Saint Francis Medical Center College of Nursing (Peoria) each list
  their graduate tracks as "available at Saint Anthony and Saint Francis". They are separate colleges with their own catalogs and tuition
  ($1,014 vs $794 per credit, 2026-27), so each keeps its own records and the notes say the other lists similar tracks.
- **Left out:** post-master's certificates and post-master's DNPs everywhere; leadership, education, informatics and CNL tracks.
  Not admitting / not current: St. John's College BSN-to-DNP (catalog: no longer admitting, teach-out); Illinois State PMHNP (post-master's
  only and not accepting applications); UIC neonatal NP and CNS, Rush CNS, OSF Saint Francis pediatric NP and CNS, Loyola CNS tracks and
  midwifery (on the 2022 grid, not on the current program pages; Loyola's catalog returned 403, so its CNS status is unconfirmed).
  No APRN program: Chicago State, Methodist, SIU Carbondale, EIU, WIU, Roosevelt, Elmhurst, National Louis, Concordia Chicago,
  Blessing-Rieman, Trinity QC, Lakeview, Illinois Wesleyan, Rockford, Graham, Illinois College (its NP route is a 4+2 with Rush).
  Quincy University (BSN only jointly with Blessing-Rieman) and Greenville University (BSN through Goldfarb in St. Louis) have no RN-to-BSN
  of their own. **Oak Point University** (formerly Resurrection) closed April 19, 2024 (IBHE notice; Lewis is the records custodian).
- **Spot check (2026-12-07):** Benedictine RN-to-BSN (34 credits / 10 courses, as few as 14 months, 8-week online courses, 2.5 GPA,
  Dec 9, 2026 deadline for the Jan 11, 2027 start, $415 per credit and $14,110 estimate, no application fee or testing, CCNE: match; its
  course "prerequisites" are program courses, so the prerequisite list stays empty), Rush nurse anesthesia DNP (3.0 GPA, no GRE, one year
  ICU with two preferred, CCRN recommended, no prerequisite courses, Fall 2028 cohort deadlines Dec 28, 2026 / Apr 1, 2027, $1,508 per credit
  plus $644 fee, COA to May 2035, up to 9 semesters hybrid: all match), NIU BS-to-DNP FNP (56-73 credits, online with in-person experiences,
  3.00 GPA in the last 60 hours, Aug 1 / Jan 1, Illinois RN license, $792.18 per credit, CCNE: match; the page doesn't mention a GRE).
- **Known gaps / owner attention:** catalogs that blocked automated reading: UIC, NIU, Loyola, Bradley, Millikin, Lewis (BSN-to-DNP GPA and
  credits not published elsewhere), DePaul (refused connections: credit totals and whether its adult-gerontology NP is primary or acute care
  unconfirmed; recorded as primary care per the 2022 grid), Governors State (expired certificate), Benedictine, Quincy. Accreditation to
  watch: UIC nurse anesthesia is new (first graduates expected 2028); UIC's midwifery ACME date differs between pages (July vs January 2032);
  Governors State's 2021 FNP fact sheet says ACEN "accredited with good cause" (current pages just say accredited) and its deadlines come
  from that 2021 sheet; Millikin's CRNA COA survey was "scheduled for 2026" with no result posted; Dominican's new DNP and Aurora's DNP-FNP
  name no CCNE/ACEN accreditation for the doctorate. Saint Anthony's 2026-27 catalog table for new students leaves out its AGPCNP tracks
  while its web pages still list them (kept, with a check-with-the-school note). Millikin's FNP shows only a passed Nov 15, 2026 deadline.
  Rosalind Franklin's nurse anesthesia also runs at a Colorado Springs, CO site. Page conflicts (credits, clinical hours or deadlines) at
  DePaul, North Park, North Central, USF, Illinois State, OSF Saint Francis, Loyola and SIUE are in each card's notes.
- **Tuition:** College Scorecard 2025-26 added for McKendree ($35,430) and Benedictine ($37,650); `IL.tuition` now covers 72 of 80 schools.
- **Admissions:** every wave-2 program has a structured admissions record (90 filled, 0 placeholders), researched together with the program
  facts.

## Mississippi (added 2026-12-07)

**25 schools / 70 programs / 20 agreements** (verified 2026-12-07 from each school's own site by eight parallel research agents), with
structured admissions for every program. Mississippi was done in one wave (pre-licensure, RN-to-BSN and graduate APRN together).

- **Roster:** in Mississippi the Board of Trustees of State Institutions of Higher Learning (IHL) approves nursing degree programs, not
  the Board of Nursing. The roster is the IHL **2026 Annual Report for Nursing Degree Programs** (May 21, 2026;
  mississippi.edu/sites/default/files/ihl/files/05.21.2026AnnualReportNSG_FINAL.pdf), which lists 25 schools by degree level (17 associate programs:
  15 community colleges plus Alcorn and MUW; 9 baccalaureate; MSU Meridian's entry-level master's; and each school's graduate roles).
- **NCLEX-RN:** the same report's table "NCLEX-RN Pass Rates, Calendar Years 2023-2025" (source: MS Board of Nursing / NCSBN). It gives
  **rates only, no counts**, and they are for **all test takers (first and repeat attempts)**, not first-time only; cards say so.
  Cross-check: the 2023 and 2024 columns match the IHL 2025 report (mississippi.edu/sites/default/files/ihl/nursing/downloads/
  2025%20Nursing%20Annual%20Report.pdf) for every program. One oddity: Belhaven's three-year figure is printed as 100% although its 2025
  rate is 90.91%; cards show the yearly rates only. MSU Meridian's entry-level master's has a 2025 figure only (first class 2024).
- **Scope and exclusions:** every school on the IHL list is public or private nonprofit (no for-profit RN programs are on it). Left out:
  Delta State's LPN-to-BSN and East Mississippi's LPN-to-RN tracks (their existence could only be seen in search results while both sites
  were blocked), UMMC's neonatal NP (not on the current track lists) and RN-to-MSN (admissions suspended), William Carey's MSN/DNP
  (education and PhD only, no APRN track) and its Baton Rouge, Louisiana site, Alcorn's post-master's DNP, USM's leadership/clinical DNPs,
  Mississippi College's CNL and education tracks, and post-graduate certificates everywhere.
- **Programs:** 17 associate-degree programs and 17 LPN/paramedic bridges in all (Coahoma's ADN admits only LPNs; Pearl River has day and
  evening/weekend LPN tracks; William Carey has an LPN-to-BSN); BSNs at UMMC (Jackson and Oxford), USM, William Carey (Hattiesburg and Tradition,
  incl. LPN advanced placement, a second-degree hybrid and a hybrid BSN for licensed healthcare workers), MUW, Mississippi College, Belhaven,
  Alcorn, Delta State and Blue Mountain Christian; accelerated BSNs at UMMC, USM Gulf Park, Mississippi College, William Carey and Blue
  Mountain; MSU Meridian's 12-month entry-level MSN; 9 RN-to-BSNs; graduate APRN: FNP (UMMC, USM, MUW, Alcorn, Delta State), PMHNP (UMMC,
  USM), AGACNP and primary/acute pediatric NP (UMMC), nurse anesthesia (USM, COA through 2033; UMMC's new DNP track, first class August
  2026). No midwifery program in Mississippi.
- **Agreements:** UMMC's RN-to-BSN **Early Entry** names 13 community colleges (students apply after their first ADN semester; guaranteed
  spot if they finish the ADN and pass the NCLEX by the end of the first RN-BSN semester); a 2022 USM agreement with Jones, Pearl River and
  Alcorn; internal ADN-to-RN-BSN routes at MUW and Alcorn.
- **Nurse Licensure Compact:** Mississippi is a member (implemented Jan 19, 2018, per nursecompact.com's NLC_Map.pdf).
- **Name change:** Mississippi College's site now calls it **Mississippi Christian University** (shown as "Mississippi Christian University
  (formerly Mississippi College)"; id `mississippi-college`).
- **Known gaps (owner attention):** Delta State (deltastate.edu returned 403 everywhere), East Mississippi CC (403 and 404 packets) and East
  Central CC (site replaced by a "coming soon" page) could not be read: their records carry only the IHL listing and accreditation, and their
  admissions records are "couldn't be checked" placeholders. Northwest Mississippi CC blocked its current pages; its ADN uses the 2023-24
  catalog (admissions placeholder). USM's catalog fails with a certificate error, so USM's BSN, ABSN and RN-BSN GPA, exam and deadline are
  not published on its live pages. Alcorn's newest admission criteria are March 2023 sheets (deadlines shown are from 2023-24).
  UMMC's catalog loads by script (MSN lengths unknown). Belhaven's and Jones's catalogs returned 403.
- **Flagged for the owner:** Pearl River's Poplarville LPN-to-ADN evening/weekend option is on hold (Forrest County still admits). UMMC's
  nurse anesthesia: the accreditation page says COA-accredited while the deadlines page still says pending; its Fall 2027 deadline (Oct 1)
  has passed. UMMC adds an ACT 21 (with science) rule for 2028 BSN/ABSN applicants. Jones and Co-Lin show "Continuing Accreditation with
  Conditions" (Jones: IHL; Co-Lin: ACEN); Alcorn's MSN too (2024-26 catalog). Passed or old cycles: MUW RN-to-BSN (2026 dates only) and
  MSN-FNP (March 1, 2024), Alcorn (2023-24), Jones (Fall/Summer 2026 packets), Coahoma (Fall 2026 closed, no 2027 dates). Page conflicts are
  in each card's notes (MGCCC spring deadline Nov 1 vs Dec 14, 2026; NEMCC April 1 vs May 1; SMCC SPANS vs TEAS; Mississippi College ABSN old
  vs new criteria; Meridian accelerated track spring-only vs a fall date; Alcorn FNP 44 vs 49 credits and GRE waived vs required; USM ABSN
  start terms; UMMC Freshman Early Entry May 15 vs Nov 1).
- **Spot check (2026-12-07):** Hinds ADN (Rankin campus, four semesters, A&P I/II and Sociology with a C by the deadline, 2.5 prerequisite
  GPA, ACT 18 composite and Math/Reading/Science subscores, rating scale, Jan 1-May 20 / Jul 1-Nov 15 windows, ACEN: match), Mississippi
  Christian University BSN (nine prerequisites with C or better, at most two repeats, 2.5 GPA, HESI A2 80% or ACT 21, March 1 / October 1,
  CCNE: match), USM nurse anesthesia DNP (36 months, May 15 deadline, 3.0 GPA, GRE within five years with 3.0 writing, CCRN, one year ICU,
  graduate statistics with B within five years if already taken, about 35 a year, COA through 2033: match).
- **Tuition:** College Scorecard 2025-26 for 23 of 25 schools (community colleges labeled in-state; no in-district rate was checked). Skipped: UMMC (a health-science center with no Scorecard tuition figure) and MSU Meridian (Scorecard reports only the
  Starkville main campus; its program cost is on the card). Jones matched by hand (UNITID 175883).
- **Admissions:** 70 records: 64 filled, 6 "couldn't be checked" placeholders (Delta State 3, East Mississippi, East Central, Northwest ADN).

## Michigan wave 1 (added 2026-12-08)

**57 schools / 106 programs / 101 agreements** (verified 2026-12-08 from each school's own site by seven parallel research agents), with
structured admissions for every program. Michigan is a big state, so **wave 1** is every public and private nonprofit pre-licensure program
plus RN-to-BSNs; **graduate APRN programs (NP, CRNA, CNM, CNS) are wave 2.**

- **Roster:** Michigan Board of Nursing (LARA) **Approved Education Programs**, dated September 3, 2026
  (michigan.gov/lara/-/media/Project/Websites/lara/bpl/Nursing/Licensing-Info-and-Forms/Board-of-Nursing-Approved-Programs-September-3-2026.pdf).
  LARA's nursing-education web page returns 403 to automated reading, so the roster and NCLEX PDFs were downloaded directly.
- **NCLEX-RN:** the board's NCLEX program summaries (Pearson VUE "Candidates Educated in my Jurisdiction" reports, calendar years):
  2025 (.../NCLEX-Score-Summaries/2025-NCLEX-Program-Summaries.pdf) and 2024 (.../NCLEX-Score-Summaries/NCLEX-Score-Summary-2024.pdf).
  Cards show **first-time** rates with counts for **2024-2025**; the 2023 file's link couldn't be found (the index page is blocked and the
  guessed file names return 404). **Cross-check:** the per-program first-time rows add up exactly to the board's statewide RN totals in both
  years (2025: 4,844 tested / 4,162 passed; 2024: 4,915 / 4,521). The board reports multi-site programs by site (Alpena/Oscoda, Mid
  Michigan Harrison/Mt. Pleasant, Baker's five BSN campuses, Davenport's four, MSU East Lansing/Detroit, Madonna Livonia/Southfield, Detroit
  Mercy Detroit/Grand Rapids and its Novi master's entry), and WCCCD's Belleville PN-to-RN row is shown on its LPN bridge. New with no
  graduates yet: Central Michigan's BSN (first students January 2025), University of Olivet's BSN (first classes January 2025) and Keweenaw Bay
  Ojibwa Community College's ADN.
- **Scope and exclusions:** excluded as private for-profit: Arizona College, Chamberlain and Dorsey College (all ADN/BSN on the roster);
  Hondros, Eagle Gate and the technical schools are PN-only. **Siena Heights University** closed at the end of 2025-26 (BSN not on the 2026
  roster; Cleary University says Siena's nursing programs may move to it from Spring 2027 pending approvals; Cleary's RN-to-BSN is "pending
  required approvals" and was left out). Baker College's Allen Park ADN appears closed (no first-time takers in 2025; not on Baker's pages).
  Not admitting: Wayne State's RN-to-BSN (moratorium effective Fall 2027), Detroit Mercy's second-degree BSN (on hold from Fall 2026),
  Henry Ford's LPN-to-RN AAS (last admit Fall 2023). UM-Flint's and EMU's accelerated BSNs were left out because both sites blocked
  automated reading and the programs couldn't be confirmed on them. Concordia's direct-entry MSN is taught through its Wisconsin campus and
  isn't on Michigan's roster, so it was left out.
- **Programs:** 29 community colleges (50 ADN records, 22 LPN/paramedic bridges, Lansing CC's 16-month 2nd Degree ADN track; KBOCC is a
  tribal college), 14 public universities (BSN at all of them, accelerated BSNs at MSU, Wayne State, Oakland and GVSU, NMU's LPN-to-BSN,
  RN-to-BSNs; Michigan Tech's BSN replaced Finlandia University's) and 14 private nonprofits (Detroit Mercy incl. the Novi master's entry
  "MEAGN" for non-nurses, Madonna, Baker, Davenport, Andrews, Calvin, Hope, Alma, Cornerstone, Spring Arbor incl. an accelerated BSN,
  Lawrence Tech, Rochester Christian, Concordia Ann Arbor and University of Olivet). Concordia University Ann Arbor is the Michigan campus of
  Concordia University Wisconsin & Ann Arbor.
- **Agreements:** 101, mostly community college ADN → university RN-to-BSN: Ferris's 2026-27 RN-to-BSN transfer guides (27 colleges; Ferris says
  guides aren't contracts), Davenport's partner list (16 colleges), MSU's six RN-to-BSN partners, Oakland's four formal agreements, WMU's
  2026-27 program agreements (KVCC, Lake Michigan, Glen Oaks), GVSU's concurrent-enrollment partners, SVSU's concurrent and 3+1 programs, CMU's
  joint program with Mid Michigan, Olivet's four, and the community colleges' own agreement pages. Left out: Kellogg→WMU (grant pathway
  paused), agreements known only from 2015-2017 news items (WMU-Southwestern, LSSU-Bay), logo-only partners on Andrews' page, Oakland's
  "recommended program guides", and Madonna's expired Henry Ford guide.
- **Nurse Licensure Compact:** Michigan is **not** a member (not on nursecompact.com's NLC_Map.pdf; HB 4246 passed the House in 2025 and was
  pending in the Senate). `NLC` in js/data.js is unchanged.
- **Name change:** Rochester University now calls itself **Rochester Christian University** (the board roster still says Rochester University).
- **Known gaps (owner attention):** sites that blocked automated reading: University of Michigan (admissions pages; only the 2026-27
  handbook was readable), UM-Flint and Eastern Michigan (403 everywhere: their BSN and RN-to-BSN records carry only the board listing and
  partner-college descriptions), Schoolcraft (catalog and application checklists), Northwestern Michigan College (catalog), Spring Arbor
  and Olivet catalogs, Cornerstone (main site and catalog), GRCC (ADN detail and Advanced Standing pages), Kellogg (admissions page),
  Delta, Bay College, Calvin and Concordia catalogs. Costs not published for several colleges (Bay, Gogebic, KBOCC, Mid Michigan, North
  Central, Kellogg, West Shore, Glen Oaks, Muskegon).
- **Flagged for the owner:** Bay College's ADN is under ACEN "Continuing Accreditation with Warning". Davenport has a CCNE review open for
  public comment; Rochester Christian's CCNE visit (fall 2026) had no published result; WMU's CCNE runs through 2027. Detroit Mercy's RN-to-BSN
  page takes applications while an older page says admission is suspended. Conflicts on schools' own pages (in each card's notes or
  admissions wording): Henry Ford's admission-test minimums (60%/45% on the apply page vs 80% in the catalog), Oakland CC deadline (Nov 20 vs
  extended Dec 15, 2026), SC4 fall deadline (Apr 1 vs Aug 1), Baker GPA (2.0 vs 2.7) and prerequisite lists, WMU RN-to-BSN GPA (2.5 vs 3.0),
  Alma GPA (catalog 2.75 vs page 2.5), Mid Michigan TEAS vs HESI (the 2026-27 packet says TEAS), West Shore Kaplan 58% vs 60%, Gogebic
  criteria PDF vs program page, Delta's ranking. Jackson College's 2027-28 packets raise the minimum grade in BIO 253/254, CEM 131 and
  MAT 133 to 3.0. KBOCC: ACEN Initial Accreditation effective Dec 11, 2024 (its October 2026 notice); its earlier candidacy notice said
  candidacy ended Dec 11, 2026.
- **Spot check (2026-12-08):** KVCC ADN (program info packet revised August 2026: eight prerequisites with 2.0 grades, 2.5 prerequisite
  GPA, 7-year limit on BIO/CHM/HCR/MATH, 100-point holistic score 50/40/5/5, top 40 admitted plus 10 alternates, no waiting list, April 1-15 and
  October 15-31 windows, no entrance exam, 68.5 credits, ACEN: match), GVSU BSN (seven prerequisites with C, 2.7 overall and prerequisite GPA,
  prerequisite GPA/interview/650-word statement/profile, January 1-8 and August 1-8, three repeats with at most two in BIO/BMS/CHM, 120
  per semester, no exam or age limit: match), Oakland RN-to-BSN (online, one year, 32-credit rate, 2.5 ADN GPA, 70 seats, fall only with a
  May 15, 2027 priority deadline, no prerequisites or exam: match; the $9,995 flat rate is on OU's 2026-27 tuition-rates page, which the card
  cites in its notes).
- **Tuition:** College Scorecard 2025-26 for all 57 schools; the 28 district community colleges are labeled in-district (KBOCC, a tribal
  college, in-state). University of Michigan matched by hand (UNITID 170976; the name search found UM-Flint).
- **Admissions:** 106 records: 95 filled, 11 "couldn't be checked" placeholders (Schoolcraft 2, Northwestern Michigan 2, University of
  Michigan BSN, UM-Flint 2, EMU 2, Spring Arbor BSN, Olivet BSN).

## Michigan wave 2 — graduate APRN programs (added 2026-12-08)

Michigan now totals **57 schools / 169 programs / 101 agreements**. Wave 2 added **63 graduate APRN programs at 12 schools** (no new
schools; verified 2026-12-08 from each school's own site by six parallel research agents; merged into the wave-1 file with the same rules
as build_state.py: graduate programs are open entry and carry no NCLEX figure; wave-1 records, pass rates, admissions and tuition are unchanged).

- **Roster:** the Michigan board publishes no list of graduate APRN programs, so each built school's own site was checked, cross-checked
  with the COA list of accredited nurse anesthesia programs (Dec 1, 2026: five Michigan programs, at Detroit Mercy, Wayne State, MSU,
  UM-Flint and Oakland University-Beaumont) and ACME's directory (University of Michigan is Michigan's only midwifery program). No
  hospital-based or graduate-only nonprofit program and no RN-to-BSN-only nonprofit college qualified as a new school (Cleary's RN-to-BSN
  is still "pending required approvals"; Aquinas College's nursing is Detroit Mercy's Grand Rapids BSN).
- **Programs:** University of Michigan 11 (FNP, AGPCNP, AGACNP MSN and BSN-to-DNP; online primary care PNP; nurse-midwifery and
  combined midwifery/FNP, MSN and DNP), MSU 9 (FNP, AGPCNP, PMHNP MSN and DNP; CNS; nurse anesthesiology DNP), Wayne State 12 (FNP,
  AGACNP, AGPCNP DNP; NNP, acute and primary care PNP, PMHNP MSN and DNP; nurse anesthesia DNAP in the pharmacy and health sciences
  college), Oakland 4 (FNP, AGPCNP, AGACNP; Oakland University-Beaumont nurse anesthesia DNP), Detroit Mercy 3 (FNP and adult-gero CNS
  BSN-to-DNP; nurse anesthesia DNP in Detroit and Grand Rapids), GVSU 7 (FNP, AGPCNP, PMHNP, primary and acute care PNP DNPs; CNS MSN and
  DNP), SVSU 1 (FNP MSN), NMU 2 (FNP MSN and DNP), Madonna 7 (FNP, AGPCNP, AGACNP, PMHNP MSN; FNP, AGPCNP, AGACNP BSN-to-DNP), Davenport 2
  (online FNP and PMHNP MSN), Spring Arbor 4 (online FNP, AGPCNP, PMHNP, PNP MSN) and Andrews 1 (online FNP BSN-to-DNP). By credential:
  FNP 16, AGPCNP 10, AGACNP 6, PNP 8, PMHNP 8, NNP 2, CNS 5, CNM 4, CRNA 4.
- **No APRN program:** Ferris (education/informatics/administration MSN, post-master's DNP), WMU, CMU, LSSU, Michigan Tech, Baker (MSN
  administration/education), Calvin (CNL/educator MSN), Olivet, Rochester Christian, Hope, Alma, Cornerstone, Lawrence Tech. Concordia's
  BSN-to-DNP is run from its Wisconsin (Mequon) campus and never mentions Ann Arbor, so it was left out.
- **Left out (not confirmed admitting):** UM-Flint (every umflint.edu page, incl. the catalog, returned 403; search excerpts mention online
  FNP/AGPCNP/PMHNP DNPs and a nurse anesthesia DNAP), Eastern Michigan (403 everywhere; excerpts mention adult-gero/family primary care NP
  DNPs and a CNS), SVSU's BSN-to-DNP PMHNP and FNP/PMHNP (a search excerpt says DNP applications were suspended) and MSN PMHNP (only on a
  curriculum page), Wayne State nurse-midwifery (not among current MSN specialties; an old handbook shows an admission moratorium).
  Post-master's certificates and DNPs, CNL/education/leadership MSNs and PhDs are out of scope.
- **Known gaps:** University of Michigan's admissions, program and tuition pages returned 403; its 11 records come from the School of
  Nursing's 2025 graduate brochure (formats and lengths only; no cost or accreditation shown) and its admissions records are "couldn't be
  checked" placeholders. A search excerpt says UMSN now offers only online programs at the MSN level, so its on-campus MSN entries
  (AGACNP, midwifery, combined midwifery/FNP) are flagged "check with the school". MSU's NP credit totals and nurse anesthesia cost,
  Wayne State's nurse anesthesia credits/cost, Andrews' tuition and Davenport's credit totals (catalog 403) are not published on readable
  pages.
- **Flagged for the owner:** Andrews' DNP page says ACEN-accredited while its college accreditation page lists the DNP as a candidate.
  Detroit Mercy's graduate page says all programs are accredited "to Spring 2027" (CCNE review due). Madonna's BSN-to-DNP tracks appear
  only in its 2026-27 catalog (the DNP web page describes the post-MSN DNP), and its PMHNP is new. GVSU's DNP page still advertises the
  Fall 2026 cohort and its CNS MSN curriculum is "under review". Conflicts on schools' own pages (in each card's notes): Detroit Mercy CRNA
  (header "August 2027 enrollment" vs "fall 2028 admission"; May 15 vs June 15, 2027 deadline), Detroit Mercy FNP (2,000 RN hours
  "preferred" vs required), Oakland CRNA tuition ($11,362 vs $11,589 per semester), Wayne State experience rules (1 vs 1.5 years) and NNP/PNP
  deadlines, Wayne State's 2028 switch to fall-only MSN admission vs the PMHNP page, SVSU FNP (MSN vs BSN-to-DNP, 50 vs 53 credits, online
  vs hybrid), NMU (program pages say first-come admission; handbooks describe an interview and scoring grid).
- **Spot check (2026-12-08):** Detroit Mercy CRNA (36 months/9 terms from August, Detroit and Grand Rapids with separate applications,
  A&P and chemistry with B within 10 years, 3.0 GPA, no GRE, interviews August-October, NursingCAS January 15-May 15, 2027 plus the page's
  June 15 conflict, about $113,721 for 2026-27, COA next review October 2033: match), Wayne State MSN PMHNP (52 credits, 2/2.5/3-year plans,
  Detroit or synchronous online, 3.0 BSN GPA, July 15/December 1, CCNE, one year of psych RN experience before clinicals: match; no GRE
  or prerequisite courses listed), NMU BSN-to-DNP FNP (78 credits with 1,000 clinical hours, low-residency online, August 2027 cohort with
  an April 15, 2027 deadline, $986 per credit plus $80 differential: match on the program and tuition pages; 3.0 GPA, interview/scoring
  grid, "desirable" courses, four years and CCNE through 2031 confirmed in the 2024-25 DNP handbook; first-come wording on the program page
  added as a conflict).
- **Admissions:** 63 records: 52 filled, 11 "couldn't be checked" placeholders (all University of Michigan). Michigan now has 169
  admissions records (147 filled, 22 placeholders).
- **Tuition:** no new schools, so `MI.tuition` is unchanged (all 57 schools).

## Indiana wave 1 (added 2026-12-08)

**34 schools / 77 programs / 6 agreements** (verified 2026-12-08 from each school's own site by eight parallel research agents), with
structured admissions for every program. Indiana is about Michigan's size, so **wave 1** is every public and private nonprofit
pre-licensure program plus RN-to-BSNs; **graduate APRN programs (NP, CRNA, CNM, CNS) are wave 2.**

- **Roster:** Indiana State Board of Nursing (Professional Licensing Agency) "Schools of Nursing Approved by the Indiana State Board of
  Nursing", printed 7/16/2026 (in.gov/pla/files/Nursing_Education_Programs_20260716.pdf; linked from
  in.gov/pla/professions/nursing-home/nursing-education). It lists each school's programs (Traditional ASN/ADN, PN to ASN, Paramedic to
  ASN, Traditional/Accelerated/Second Degree BSN, PN to BSN, Paramedic to BSN, diploma, MSN entry-to-practice) with Initial / Full /
  Conditional board accreditation, plus closed programs.
- **NCLEX-RN:** the board's ASN and BSN annual pass-rate tables (in.gov/pla/files/ASN-2015-2025.pdf and BSN-2015-2025.pdf; cards show
  **2023-2025 with counts**). The tables don't say "first-time", but the **cross-check** against NCSBN's Indiana first-time, US-educated
  totals (ncsbn.org 2023-2025 NCLEX Examination Statistics) fits: Saint Elizabeth's combined BSN/diploma row equals NCSBN's Indiana diploma
  line exactly in all three years (2025: 26/29), the ASN rows add up to within 1-12 takers of NCSBN's associate-degree totals in 2023 and
  2025 (2025: 1,797 vs 1,798), and the BSN rows to within 5-20 of NCSBN's baccalaureate totals. **2024 Ivy Tech problem:** for nine Ivy Tech
  campuses (Indianapolis, Kokomo, Lafayette, Lake County, Lawrenceburg, Madison, Muncie, Richmond, Sellersburg) the board's 2024 cell
  repeats its 2023 cell exactly, and with those cells the 2024 ASN total falls 88 short of NCSBN's, so those 2024 figures were left out
  (the card says why). IU's Indianapolis, Bloomington and Fort Wayne BSNs share one board row ("Indiana University School of Nursing"), as do
  Saint Elizabeth's BSN and diploma. No board figures yet: Grace, Taylor, Butler (new BSNs), Trine's ASN ("no testers"), Butler's and Saint
  Mary's entry-level master's, and Vincennes' PN-to-BSN.
- **Scope and exclusions:** excluded as private for-profit (College Navigator): Caris College, Fortis College, Jersey College, South College
  (ASN/BSN) and Chamberlain (BSN); Hondros, Hardon, Keystone and the other practical-nursing schools are PN-only. **Leffler Academy** (a former
  for-profit PN school) was acquired by the nonprofit University of Saint Francis in December 2025; the roster's "Leffler Academy at USF"
  rows are USF's own ADN/LPN-to-ADN/BSN, researched under USF. Left out for the owner to confirm: **Purdue's accelerated second-degree BSN**
  (in Purdue's 2026-27 tuition schedule and catalog, but not on the School of Nursing site and not on the board roster), **Ball State's
  RN-to-BSN** (in the 2025-26 catalog, missing from the 2026-27 catalog's nursing page), **Oakland City University's online RN-to-BSN**
  (oak.edu unreachable; only a search excerpt), **Hanover College's** "RN-to-BSN" (only the post-licensure year of its 1+2+1 pathway with Ivy
  Tech Madison), Anderson's RN-to-BSN (closed June 2024 per its 2026-27 handbook), and Vincennes' "Traditional BSN" (on the roster but nowhere on
  VU's site). Not found as programs: RN-to-BSNs at Indiana State, Purdue West Lafayette, Manchester, Huntington, Evansville, UIndy and Saint
  Mary-of-the-Woods (case-by-case only).
- **Programs:** Ivy Tech Community College (one statewide ASN at 23 locations — the 21 roster campuses plus Franklin and New Castle — and one
  "Transition to ASN" track for LPNs, paramedics, certified medical assistants and military medics at 18 campuses, stored as one bridge
  record); Vincennes University (ASN at Vincennes and Jasper, LPN-to-ASN, hybrid LPN-to-BSN, RN-to-BSN); the IU campuses (core-campus BSN and
  ABSN, IU East, Kokomo, Northwest incl. its BA/BS-to-BSN, South Bend, Southeast, Columbus incl. an accelerated BSN, and the online IU
  RN-to-BSN consortium); Ball State, Indiana State (incl. online LPN-to-BSN and accelerated BSN), Purdue, Purdue Northwest, USI, Purdue Global
  (online RN-to-BSN), WGU's Indiana pre-licensure BSN (Indiana residents only) and 17 private nonprofits (Anderson, Bethel ASN/BSN, Butler incl.
  its new MSN Entry to Practice, Goshen, Grace, Huntington incl. an ABSN hosted at Indiana Tech, Indiana Wesleyan, Manchester, Marian incl. the
  Ancilla campus in Plymouth and an ABSN with a Nashville, TN learning site, Saint Elizabeth (diploma, and a diploma-BSN with the University of
  Saint Francis), Saint Mary's (BSN for women, co-ed entry-level MSN), Saint Mary-of-the-Woods incl. a paramedic-to-BSN, Saint Francis, Taylor,
  Trine ASN, Evansville, UIndy, Valparaiso).
- **Agreements:** 6 — Ivy Tech ASN → Purdue Northwest (guaranteed admission; GPA 2.30 on one page vs 2.2 on the transfer guide), IU Kokomo
  (TSAP in its 2026-27 bulletin), IU Columbus and Indiana Wesleyan RN-to-BSNs; Bethel and Trine ASN → their own RN-to-BSN. Left out: USI's ASN-to-BSN
  (A2B) dual enrollment (USI's page body doesn't load for automated reading), UIndy's concurrent ASN/BSN (only a 2014 news release), and partner
  lists without terms.
- **Nurse Licensure Compact:** Indiana **is** a member (nursecompact.com NLC_Map.pdf: implemented July 1, 2020). Added `IN` to `NLC`.
- **Known gaps (owner attention):** sites that blocked automated reading: goshen.edu (every page: Goshen's two records are "couldn't be
  checked" placeholders), bsu.edu (Ball State used its catalog site; costs null; its entrance exam isn't named in the catalog), the catalogs of
  Indiana State, Purdue, USI, Vincennes (its LPN-to-BSN and RN-to-BSN criteria are placeholders), Ivy Tech, Saint Francis (RN-to-BSN criteria
  unpublished: placeholder) and Valparaiso. IU fee pages load dynamically (most IU costs null). Purdue Northwest's tuition page returned 404
  (cost removed in the spot check).
- **Flagged for the owner:** Trine's ASN accreditation wording conflicts (CNEA initial vs pre-accreditation) and a June 2026 Trine post reports a
  100% NCLEX rate the board's table doesn't show yet; Grace names no national accreditor; Butler's BSN is "pursuing initial" CCNE; IU's core
  campuses switch to holistic review with no minimum GPA for Fall 2027; IU Columbus applications reopen Feb 1, 2027; IU Kokomo's bulletin lists a
  four-semester second-degree track not on its web page; conflicts on schools' own pages (in each card's notes or admissions wording): IU Kokomo
  TEAS (bulletin only), IU Southeast HESI vs Kaplan, RN-to-BSN GPAs at IU Southeast/East/Northwest, Manchester BSN GPA (3.0 vs 2.75), Marian BSN
  Kaplan and C+ (admissions page) vs catalog, Marian ABSN 2.80 vs 2.0, IWU deadlines and RN-to-BSN GPA (2.0 vs 2.75), UIndy ABSN GPA (2.8 vs 3.0),
  Vincennes LPN-ASN GPA (2.6 vs 2.7), Taylor prerequisite list, Saint Elizabeth TEAS validity (2 vs 3 years; its online application was down),
  Huntington ABSN price ($810 vs Indiana Tech's $786/credit). Marian's RN-to-BSN appears only in the 2026-27 catalog and the application form.
- **Spot check (2026-12-08):** Ivy Tech ASN (69-73 credits, 4 semesters, $13,022 cost row, APHY 101/102, ENGL 111, PSYC 101 with C, no credit
  expiration, TEAS Proficient up to 4 times in 12 months 14 days apart with the highest score counting, points selection with no waitlist,
  three ranked programs/campuses, the three application windows, 23 locations: match; the information session is required only in the
  Indianapolis, Columbus and Franklin sections — corrected). Purdue Northwest BSN (3.0 high-school and 5-subject GPA plus a second metric, 3.0
  core GPA, seven core courses with C, 5-year lab-science limit, repeats replace grades, LPN credit by HESI 900 once, Feb 1 / Oct 1, ACEN next
  visit Fall 2027: match; "no entrance exam" corrected to the second-metric rule, rolling admission to June 1 for high-school applicants added,
  unverifiable tuition removed). Valparaiso RN-to-BSN (online, 16 months, $250/credit, 2.5 GPA, ASN + RN license, 48 transfer credits, 47
  credits after NUR-275, the eleven prerequisite courses: match; "all qualified admitted" removed as unsupported).
- **Tuition:** College Scorecard 2025-26 for 32 schools (Ivy Tech is one statewide college: in-state, no district rates). Matched by hand:
  Purdue (243780; the name search found Purdue Global), Grace (150677), Saint Francis (152336), Indiana Wesleyan-Marion (151801). Left out: IU's
  combined core campuses (Indianapolis, Bloomington and Fort Wayne charge different tuition) and WGU (its Scorecard record is the Utah entity).
- **Admissions:** 77 records: 72 filled, 5 "couldn't be checked" placeholders (Goshen BSN and RN-to-BSN, Vincennes LPN-to-BSN and RN-to-BSN,
  Saint Francis RN-to-BSN).

## Indiana wave 2 — graduate APRN programs (added 2026-12-08)

Indiana now totals **34 schools / 130 programs / 6 agreements**. Wave 2 added **53 graduate APRN programs at 21 schools** (no new
schools; verified 2026-12-08 from each school's own site by six parallel research agents; merged into the wave-1 file with the same rules
as build_state.py: graduate programs are open entry and carry no NCLEX figure; wave-1 records, pass rates, admissions and tuition are unchanged).

- **Roster:** the Indiana board publishes no list of graduate APRN programs, so each built school's own site was checked, cross-checked
  with the COA list of accredited nurse anesthesia programs (Dec 1, 2026: two Indiana programs, Marian University's DNP and the University
  of Evansville's Doctor of Nurse Anesthesia Practice) and ACME's directory (no Indiana midwifery program). A discovery agent found no
  graduate-only or new nonprofit school with an APRN program (IU Fort Wayne, Indiana Tech, Franklin, Hanover and Notre Dame have none;
  American College of Education is for-profit with no APRN track; Oakland City's site was unreachable).
- **Programs:** IU (Indianapolis) 5 (FNP, AGACNP, primary care PNP and PMHNP BSN-to-DNP; adult-gero CNS MSN with Indiana-only clinicals), IU
  East, Kokomo, Northwest and South Bend 1 each (MSN FNP), Ball State 2 (online FNP MS and BSN-to-DNP), Indiana State 2 (online FNP MSN and
  BSN-to-DNP), Purdue 6 (FNP, primary care PNP, PMHNP MS and BSN-to-DNP), Purdue Northwest 2 (FNP and adult-gero CNS MSN), USI 6 (FNP, AGACNP,
  PMHNP MSN and BSN-to-DNP, online), WGU 2 (online FNP and PMHNP MSN; not open to CA, DC, LA, NY, ND or WA residents), Purdue Global 5 (online
  FNP, AGPCNP, AGACNP, PMHNP, WHNP MSN), Marian 2 (FNP and nurse anesthesia BSN-to-DNP), UIndy 7 (FNP, AGPCNP, AGACNP, NNP MSN; FNP, AGPCNP,
  NNP BSN-to-DNP; NP admission limited to students in IN, IL, OH, MI, KY), Indiana Wesleyan 4 (online FNP and PMHNP MSN and BSN-to-DNP),
  Valparaiso, Saint Francis, Saint Mary's, Saint Mary-of-the-Woods and Trine 1 each (FNP) and Evansville 1 (nurse anesthesia DNAP). By
  credential: FNP 26, PMHNP 9, AGACNP 5, AGPCNP 3, PNP 3, NNP 2, CNS 2, CRNA 2, WHNP 1.
- **No APRN program:** IU Southeast (MSN education/administration only), IU Columbus (a 2020-21 FNP no longer listed), Vincennes, Butler,
  Anderson (MSN closed May 2019), Bethel (educator/administrator MSN), Huntington, Manchester, Grace, Taylor and Saint Elizabeth.
- **Left out:** Goshen's MSN FNP (goshen.edu returned 403 on every page, incl. the graduate catalog; not confirmable), Saint Francis' DNP-FNP
  ("not currently accepting new students"), IU's pediatric CNS (admissions suspended May 2025), USI's adult-gero CNS MSN and DNP (pages now
  404 and not on the graduate listing; possibly discontinued), Purdue's adult-gero primary care NP DNP (only a plan-of-study page with a 2015
  footer), Saint Mary's AG-ACNP (not on current pages), Indiana Wesleyan's ASN-to-MSN options (mentioned in its MSN notes). Post-master's
  certificates and DNPs, education/leadership MSNs and PhDs are out of scope.
- **Known gaps:** bsu.edu returned 403, so Ball State's two records come from its 2026-27 graduate catalog (bsu.smartcatalogiq.com) with no
  cost, deadline or graduate accreditation; catalogs at Indiana State, Purdue Northwest, USI (bulletin), Purdue Global and Saint Mary's were
  unreadable (credit totals, clinical hours or Purdue Global's exam/selection rules not published on readable pages). Purdue's costs are null.
  Purdue Northwest's pages don't say whether its programs are online or on campus.
- **Flagged for the owner:** Trine's new online MSN FNP (announced June 2026) has only NLN CNEA pre-accreditation and no stated first start.
  IU Kokomo's MSN accreditation term was 2019-2026 (ACEN review fall 2026; also IU East). Purdue's School of Nursing pages carry a 2015 footer.
  Conflicts on schools' own pages (in each card's notes): Purdue (Graduate School cycle deadlines and statistics prerequisite vs School of
  Nursing rolling review, April 1 priority and DNP-only statistics; Indiana vs practice-state RN license), Marian CRNA (Sept 8, 2026 deadline
  on the admissions page vs Sept 1, 2027 on the track page; ACEN/CCNE vs ACEN/CNEA/CCNE BSN), UIndy BSN-to-DNP (two vs one year of RN
  experience; 10 vs 11 semesters; NNP 66 vs 68 credits), IU Kokomo FNP (48 credits in person with 750 hours vs IU Online's 44 credits mostly
  online with 600), IU East credits (42/44/46), IU South Bend and Northwest clinical hours, regional IU deadlines only on IU Online's page,
  Saint Mary's campus-visit frequency, USF's accreditation dates, WGU start dates and PMHNP fees, USI DNP credits (72 vs 78-80 in the handbook).
- **Spot check (2026-12-08):** USI MSN FNP (100% online, 44 credits, 2.5-3 years, 3.00 BSN GPA, statistics with C at application, the four
  2027-28 start dates and deadlines, $40 fee, RN experience recommended only, CCNE, limited states, $446.94/credit resident plus $100 MSN fee
  for 2026-27: match; no GRE mentioned), Marian nurse anesthesia DNP (87 credits, 36 months, one cohort of 34, one year of ICU with ER/NICU
  excluded, CCRN, graduate statistics B within five years, May 8, 2028 cohort dates, COA next review May 2032, $13,800 per semester 2026-27:
  match; GPA review wording corrected to the admissions page's overall/science/last-60-credit GPAs with no "highest counts" rule, and the
  interview described as required rather than by invitation), IU South Bend MSN FNP (2.8 BSN GPA, statistics with C or before R500,
  once-a-year January start with an April 1-September 15 window, two years' RN practice preferred, 750 clinical hours in seven semesters,
  over 80% online, CCNE through 2035, application "under construction": match).
- **Admissions:** 53 records, all filled. Indiana now has 130 admissions records (125 filled, 5 placeholders from wave 1).
- **Tuition:** no new schools, so `IN.tuition` is unchanged (32 schools).

## Kentucky (added 2026-12-09)

**37 schools / 119 programs / 70 agreements** in `data/schools/ky.js` (verified 2026-12-09 from each school's own site by ten parallel
research agents), with structured admissions for every program. One wave: pre-licensure programs, RN-to-BSNs and graduate APRN programs.

- **Roster:** Kentucky Board of Nursing "Approved Nursing Programs" list (kbn.ky.gov/education/Pages/Approved-Nursing-Programs.aspx, read
  2026-12-09; no revised date shown). It lists every program with type (ADN/ASN, BSN, MEPN, MSN, DNP, PN), campus city, NCLEX code and status
  (Approved / Initial Status / Voluntarily Suspended Enrollment), so it also served as the graduate-program roster.
- **NCLEX-RN:** the board's "Pass Rates - Number of Testers" table (kbn.ky.gov/education/Documents/Pass%20Rates%20-%20Number%20of%20Testers.pdf,
  dated March 2026, linked from the board's Benchmarks page): first-time takers by **calendar year 2021-2025 with counts**, counting only
  candidates who tested within one year of finishing the program (the cards say so). Cards show 2023-2025 by campus. **Cross-check:** the
  parsed rows (excluded for-profit schools included) reproduce the board's own yearly ADN, BSN and MEPN averages exactly for all five years
  (2025: ADN 1,854 of 2,263 = 81.9%; BSN 1,188 of 1,299 = 91.5%; MEPN 21 of 24 = 87.5%). Left off the cards: Campbellsville's closed Harrodsburg
  ADN site, LMU Corbin (closing) and UofL's MEPN row (see below). New, no results yet: Asbury's BSN (initial status).
- **Scope and exclusions:** excluded as private for-profit (College Scorecard ownership = private for-profit): ATA College, American National
  University, Beckfield College, Galen College of Nursing (Louisville, Hazard, Pikeville) and Sullivan University. **Lincoln Memorial
  University's Corbin ADN** (a Tennessee nonprofit's Kentucky site) is left out: LMU's ASN page says it will not accept new ASN students
  beginning Spring 2027 (closing). **UofL's Master's Entry (MEPN)** is not on the current roster, the graduate program list or the deadlines
  page (its page returns 404), though 2025 news items still describe it; not added (owner to confirm whether it was renamed or closed).
  Campbellsville's Harrodsburg ADN site is closed. Not added as programs: EKU's DNP (post-master's leadership only), Spalding's and
  Frontier's post-master's DNPs, Frontier's ADN bridge entry (only on older pages), Hopkinsville's and Ashland's military-medic-to-ADN tracks
  (described in the ADN notes), MSN education/leadership tracks. Discovery found no other Kentucky nonprofit RN-to-BSN or APRN school
  (Brescia, Georgetown, Kentucky Wesleyan and Alice Lloyd offer only pre-nursing/dual-degree pathways).
- **Programs:** the 16 KCTCS colleges (ADN at every roster campus; 12 LPN or LPN/paramedic bridges: Ashland, Maysville, Bluegrass, Gateway,
  Jefferson, Somerset, Southcentral, West Kentucky, Owensboro, Henderson, Hopkinsville, Madisonville), UK (BSN, ABSN, RN-BSN, DNP FNP,
  AGACNP, PMHNP, primary and acute care PNP), UofL (BSN at Louisville and Owensboro, ABSN, RN-BSN, FNP, AGACNP, AGPCNP, NNP, PNP-acute,
  PMHNP, DNP nurse anesthesia), EKU (AASN, BSN, second-degree BSN, RN-BSN, FNP, PMHNP), WKU (LPN-to-ASN only, BSN, MEPN, RN-BSN, FNP,
  PMHNP), NKU (BSN, ABSN, RN-BSN, FNP, PMHNP, AGACNP, nurse anesthesia), Morehead State (ASN at Morehead and Mt. Sterling, LPN track, BSN,
  RN-BSN, FNP), Murray State (BSN, RN-BSN, DNP FNP, nurse anesthesia), Kentucky State (AAS, LPN track, BSN, second-degree BSN, RN-BSN, DNP
  AGPCNP), and private nonprofits: Bellarmine (BSN, ABSN, FNP, AGACNP, PMHNP, nurse anesthesia), Spalding, Thomas More, Midway, Frontier
  Nursing University (distance MSN: nurse-midwifery, FNP, PMHNP, WHNP), Campbellsville, Lindsey Wilson, University of the Cumberlands, Union
  Commonwealth, University of Pikeville, Berea, Kentucky Christian and Asbury (new BSN).
- **Agreements (70):** four KCTCS-wide guides, each recorded for all 16 KCTCS ADNs: NKU's KCTCS2NKU nursing pathway (2025-26), Kentucky
  State's KCTCS nursing AAS to online RN-BSN guide (effective Aug 1, 2023), UofL's Concurrent Enrollment Program with KCTCS, and Thomas More's
  2026-27 AAS Nursing to RN-BSN pathway. Plus Somerset → Lindsey Wilson concurrent enrollment, Madisonville → Murray State (KCTCS Integrated
  Nursing pathway guide), Morehead's RN-BSN → MSN, Midway ADN/LPN-ADN → RN-BSN and Campbellsville ADN → RN-BSN. Left out: Asbury → UK
  preferred admission (not from a nursing program), EKU/WKU "internal" ADN → RN-BSN (no named pathway), Murray State's KCTCS AAS → BSN
  guide (leads to its pre-licensure BSN), a 2020 UK hybrid RN-BSN at Somerset (nothing current), and pathways known only from news stories.
- **Nurse Licensure Compact:** Kentucky **is** a member (nursecompact.com NLC_Map.pdf: implemented Jan 19, 2018). Added `KY` to `NLC`.
- **Admissions:** 119 of 119 programs filled; no "couldn't be checked" placeholders (five RN-to-BSN records are short because those schools
  require only an RN license). catalog.kctcs.edu refused connections, so KCTCS records rest on each college's program pages and packets;
  onlinecatalog.nku.edu, KSU's catalog, catalog.asbury.edu and thomasmore.edu pages returned 403 (Thomas More from its catalog PDF and
  pathway PDF); the EKU and WKU catalogs refused connections. Review fixes: EKU BSN points total (the rubric prints none) and UofL BSN seats
  per year (agent arithmetic) removed; three "twice" exam-retake wordings given the digit the checker needs.
- **Spot check (2026-12-09):** Owensboro CTC ADN (225-point scale, 2.75 GPA, ACT 20 / TEAS 58.7%, deadlines, direct admission, NLN CNEA,
  $198 per credit) matched; fixed: the C-or-better rule is stated only for math and science (psychology grade set to not published) and the
  pages disagree on whether prerequisites are due at application or before the first day. Murray State BSN (3.0 GPA, 47 hours, May 1 /
  Dec 1, rubric with averaged repeats, CCNE) matched; direct-admit sub-scores added. Bellarmine DNP nurse anesthesia (36 months, 100 credits,
  3.0 / 3.5 GPAs, Aug 15 - Oct 15, CCRN, cohort of 21, COA; tuition sheet $115,405 for 101 credits) matched.
- **Tuition:** `KY.tuition` covers 35 schools (College Scorecard 2025-26; UK and UofL matched by hand to 157085 / 157289). KCTCS charges one
  statewide rate, so no in-district labels. Left out: Berea (covers full tuition for every student; Scorecard's sticker price would mislead)
  and Frontier (graduate-only, no undergraduate tuition reported).
- **Known gaps / owner attention:** **Low 2025 first-time rates** (board benchmark: an 80% average over 3 years): Henderson CC 60.0% (50
  takers), Morehead State ADN at Morehead 64.9% (37), University of Pikeville 66.7% (54), University of the Cumberlands 68.6% (51), Midway ADN
  69.6% (46), Southeast KCTC Middlesboro 73.0% (37), Kentucky State ADN 2 of 4. **Big Sandy CTC's** ADN holds only ACEN candidacy (expires Fall
  2027). Spalding's MSN and University of the Cumberlands' ADN are on board "Initial Status" (Cumberlands' site says ACEN continuing
  accreditation). **UK's BSN** is moving to first-year direct admission (Fall 2027 first cohort; the page conflicts on the last secondary
  application). Gateway prints deadline dates whose weekdays don't match ("Monday, October 18, 2026"). Many colleges print deadlines with no
  year; none were added.

## Alabama (added 2026-12-09)

**40 schools / 123 programs / 24 agreements** in `data/schools/al.js` (verified 2026-12-09 from each school's own site by eight parallel
research agents), with structured admissions for every program. One wave: pre-licensure programs, RN-to-BSNs and graduate APRN programs.

- **Roster:** Alabama Board of Nursing "Approved Nursing Programs" page (abn.alabama.gov/nursing-education/approved-nursing-programs/, read
  2026-12-09): the CY2025 pre-licensure report (wp-content/uploads/2026/07/00_CY2025_Website_Approved-Programs_Rev_MSN_Prelicensure-Progr_by-Degrees.pdf:
  practical nursing, associate degree, baccalaureate and pre-licensure master's programs) and the CY2025 graduate grid
  (wp-content/uploads/2026/03/CY2025_Website_Approved-Grad-Programs.pdf: DNP, MSN and NP/CRNA/CNS/CNM tracks by school). Graduate tracks were
  confirmed on each school's site and against the COA list (Dec 1, 2026: Samford, UAB, University of Mobile, South Alabama [in development])
  and the ACME directory (UAB only).
- **NCLEX-RN:** the board's yearly reports print **rates only** (no counts) per program and calendar year: CY2025 (the roster PDF above),
  CY2024 (wp-content/uploads/2025/02/00_CY2024_Website_Approved-Annual-Programs_Revised.pdf) and CY2023 (wp-content/uploads/2024/02/by-institutions-1.pdf;
  both older files are still on the board's server and were found through archived copies of the roster page). The board does not say whether
  repeat takers are included, so the cards say "as published by the board". No count-based cross-check is possible. Cards show 2023-2025
  ("All sites"; Troy's ADN is the Montgomery campus row, Troy's BSN the main "Troy University" row). New, no results yet: Faulkner BSN,
  Montevallo BSN, UWA BSN, Troy's accelerated MSN (AMSN), UA's MEPN and Troy's new LPN-to-RN bridge. UAB's Accelerated Master's (entry-level)
  has no separate board row ("not reported separately").
- **Scope and exclusions:** excluded as private for-profit (College Scorecard ownership = private for-profit, or on the procedure's list):
  Arizona College of Nursing (Huntsville), Jersey College (Dothan) and **South University (Montgomery)** (Scorecard ownership 3, although the
  chain describes itself as nonprofit; owner may want to review). Reid State is practical-nursing only. Herzing University Birmingham is
  included (nonprofit); its online RN-to-BSN and MSN FNP are listed on the Birmingham page but delivered from Herzing's Wisconsin campus (noted
  on the cards). Discovery found one more nonprofit: **Athens State University** (online RN-to-BSN only). Alabama A&M, Alabama State,
  Stillman, Huntingdon and Amridge offer no nursing degree; Birmingham-Southern is closed. Not added as programs: South Alabama's pediatric
  acute care NP (not admitting) and nurse anesthesia DNP (in development, expected 2027), Spring Hill's RN-to-BSN (no program page or bulletin
  entry), University of Mobile's PMHNP (post-master's certificate only), AUM's and UNA's DNPs (post-master's only), Lawson State's mobility
  track (suspended except for Lawson PN graduates), MSN education/leadership tracks. **South Alabama's dual FNP/Emergency NP track** is
  described on the South Alabama FNP card, not as a separate record: it would be the site's first Emergency NP program, and two smoke tests
  rely on ENP having none (owner to decide).
- **Programs:** 21 Alabama Community College System colleges (ADN at each; 18 LPN or LPN/paramedic mobility tracks recorded as bridges;
  Wallace State, Shelton State and Southern Union mobility tracks also take some other health credentials, noted on the cards), Herzing
  Birmingham (ASN, LPN bridge, online RN-BSN and FNP), Troy (ASN at Montgomery with a new LPN bridge, BSN, AMSN, RN-BSN, FNP), University of
  Mobile (ASN, BSN, post-traditional BSN, RN-BSN, FNP, nurse anesthesia DNAP), UWA (ASN, new BSN, RN-BSN), UAB (BSN, RN-BSN, Accelerated
  Master's, FNP, AGACNP, AGPCNP, NNP, primary and acute care PNP, PMHNP, WHNP, nurse-midwifery, nurse anesthesia), South Alabama (BSN, ABSN,
  LPN-to-BSN, RN-BSN, FNP, AGACNP, AGPCNP, CNS, NNP, PNP, PMHNP, WHNP), UAH (BSN, student-nurse-apprentice ABSN, RN-BSN, FNP, AGACNP, PMHNP),
  UA (BSN with direct freshman admission from the 2027 cycle, MEPN, RN-BSN, FNP, PMHNP), Auburn (BSN, RN-BSN, FNP), AUM (BSN, RN-BSN, FNP),
  JSU (BSN, RN-BSN, FNP, AGACNP), UNA (BSN, ABSN, RN-BSN, FNP, PMHNP), Montevallo (new BSN, RN-BSN), Samford (BSN, second-degree BSN, RN-BSN,
  FNP, PMHNP, nurse anesthesia), Tuskegee, Oakwood (BSN, RN-BSN), Spring Hill, Faulkner (new BSN) and Athens State (RN-BSN).
- **Agreements (24):** articulation pathways named on a school's own page: Auburn's Concurrent RN-BSN (Southern Union, Calhoun, Central
  Alabama, Coastal Alabama, Jefferson State, Northeast Alabama), Athens State Fast-Track/Joint Enrollment (Wallace State, Calhoun, Drake State,
  Northeast Alabama; student handbook 2026-27), UAB Joint Enrollment (Bevill State, Wallace State), UAH ADN/BSN Dual (Calhoun, Northeast
  Alabama, Snead), Montevallo concurrent pathway (Jefferson State), UA (Jefferson State, Wallace-Dothan), AUM (Southern Union, Wallace-Dothan),
  Troy (Enterprise State, signed July 2026), South Alabama concurrent ADN-BSN (Coastal Alabama), plus Troy and Mobile internal steps. Left out:
  Jefferson State → Samford (the page links only to a Samford BSN page), Faulkner's "Flight to Faulkner" pre-nursing transfers, UA's open
  concurrent enrollment (no named partners), out-of-state partners (Motlow State TN, Mississippi colleges).
- **Nurse Licensure Compact:** Alabama **is** a member (nursecompact.com NLC_Map.pdf: implemented Jan 1, 2020). Added `AL` to `NLC`.
- **Admissions:** 123 of 123 programs filled; no "couldn't be checked" placeholders. Partly unreadable: Troy BSN and Faulkner BSN course lists
  (catalogs 403; Faulkner's degree plan is images), JSU BSN and UWA ASN course lists, Snead State's current admission PDFs (older Fall 2025 and
  2019 sheets used), AUM HTML pages (403; handbook PDFs used), University of Mobile catalog (expired certificate), Montevallo bulletin (403),
  Herzing RN-BSN requirements page (403). Deadlines keep only years the schools print; many Alabama colleges print yearly windows with no year.
- **Spot check (2026-12-09):** Wallace State ADN (5 semesters/67 credits, $29,923.50 in-state total from the 2025 cost sheet, ACEN
  continuing, 2.0 cumulative / 2.5 nursing-academics GPA, ACT 18 composite or superscore, MTH 100 and BIO 201 eligibility, point scheme,
  Mar 15 - May 15 and Jul 1 - Oct 1 windows) matched. South Alabama BSN (5 semesters after 62 prerequisite credits, $435 / $870 per credit
  2026-27, 3.0 prerequisite GPA, C in every prerequisite, competitive selection, Jun 15 / Jan 15 / Mar 15 deadlines, CCNE on the college's
  accreditation page) matched. Samford nurse anesthesia DNP (9 semesters, COA next review Spring 2035, 3.0 GPA, GRE preferred scores, 1 year
  critical care, Dec 1 - May 1) matched; fixed: the page doesn't say when chemistry/research must be done (set to not published) and gives two
  cohort sizes (35 and about 32, now in the notes).
- **Tuition:** `AL.tuition` covers 39 schools (College Scorecard 2025-26; Calhoun, Wallace State Hanceville, Wallace Dothan and Wallace Selma
  matched by hand to 101514 / 101295 / 101286 / 101301). ACCS colleges charge one statewide rate, so no in-district labels. Left out: Athens
  State (upper-division only; Scorecard reports no tuition).
- **Known gaps / owner attention:** **Low board pass rates** (board standard: 80%): Trenholm State ADN 60% (2025), 50% (2024), 75% (2023);
  Wallace Community College Selma 74.4% (2025); Northwest-Shoals 76.3% (2025); Drake State 77.6% (2025) and 70.5% (2024); Bishop State 70.4%
  (2024); Oakwood BSN 50% (2024) and 68.8% (2023); Tuskegee 71.9% (2024), 65.5% (2023) and ACEN "continuing accreditation with conditions".
  **Trenholm State's** web page says there is no Spring 2027 ADN cohort while its September 2026 sheet says a final Spring 2027 cohort will be
  admitted (moving to fall-only). **Enterprise State's** ADN is new (first graduates 2025; ACEN initial accreditation per its page, candidacy per
  its manual). **Oakwood's** ACEN status conflicts (program page: initial accreditation to 2030; 2021-23 catalog: candidacy expiring 2025).
  **Montevallo's** BSN names no national accreditor yet; **UA's** nursing accreditation wasn't stated on a reachable UA page (left blank).
  University of Mobile's ASN accreditation is unclear (CCNE covers only its bachelor's and graduate programs). Drake State's page calls its ADN
  both continuing-accredited and a candidate. Wallace Selma's catalog and 2026 packet disagree on prerequisites and deadlines (only past 2026
  dates are posted).

## Ohio wave 1 (added 2026-12-09)

**79 schools / 175 programs / 64 agreements** in `data/schools/oh.js` (verified 2026-12-09 from each school's own site by ten parallel
research agents), with structured admissions for every program. Wave 1 = every public/nonprofit pre-licensure RN program plus RN-to-BSNs;
graduate APRN programs (NP, CRNA, CNM, CNS) are wave 2.

- **Roster:** Ohio Board of Nursing "Approved RN Programs List" (Registered Nursing Education Programs as of September 17, 2026;
  dam.assets.ohio.gov/image/upload/nursing.ohio.gov/uploads/Nursing%20Education%20Programs/Program%20Lists_RN_LPN/Approved_RN_Program_List.pdf,
  linked from nursing.ohio.gov RN Education Programs). 125 programs (associate degree, baccalaureate, diploma, pre-licensure master's), each with
  its NCLEX program code and approval status (Full / Provisional / Conditional). nursing.ohio.gov answers 404 to a bare curl user agent but
  loads with a normal browser user agent; the PDFs on dam.assets.ohio.gov download with curl.
- **NCLEX-RN:** the board's yearly spreadsheets of **first-time candidates who tested within 6 months of completing the program** (the figure
  the board uses for its 95%-of-national benchmark, Rule 4723-5-23 OAC), "RN" sheet, matched by NCLEX program code: 2025
  (uploads/EDU_Annual_NCLEX%20Reports/NCSBN%20NCLEX%20Reports/2025_Pass_Rate_6_months.xlsx), 2024 (.../NCLEX%20Reports/NCSBN%20NCLEX%20Reports/2024_Pass_Rate_6months.xlsx)
  and 2023 (.../2023_Pass_Rate_6_months.xlsx), all linked from nursing.ohio.gov "Education NCLEX and Annual Reports". Cards show counts and
  rates for 2023-2025 ("All sites"). Cross-check: the 2023 and 2024 rows add up exactly to each sheet's Grand Total (7,429/8,436 and
  7,560/8,323). The 2025 sheet's Grand Total cell (4,570/5,337) does not match its own rows (6,947/8,179), so the rows were checked against the
  board's March 11, 2026 pass-rate memo (2025_Pass_Rate_Report.pdf) instead: every program the memo names (Aultman ADN 27/20, Aultman BSN 17/14,
  East Ohio College 25/19, Collins paramedic 7/4, Firelands 28 at 100%, Ohio State Grad Entry 52 at 100%, Northwest State 36 at 100%...) matches.
  The memo's state figures (84.04% of 8,529) count all first-time takers, so they are larger than the 6-month totals. ADN codes are stored per
  school (`<id>|adn`), so a school's LPN-bridge track shows the same board figure as its ADN; BSN likewise; ABSN, direct-entry master's and
  diploma programs use their own codes. New, no results yet: Wayne County Schools Career Center diploma, Butler Tech diploma, Wittenberg ABSN,
  Ohio State ABSN, John Carroll BSN (first class 2026), University of Akron ADN (Wayne College).
- **Scope and exclusions:** excluded as private for-profit (College Scorecard ownership 3): American Institute of Alternative Medicine, Fortis
  (Centerville, Cincinnati, Westerville, Cuyahoga Falls), ATA College, Davis College, ETI Technical College, Felbry College (ADN and BSN), Galen
  (ADN and BSN), Hondros, Ohio Medical Career College, Professional Skills Institute, Ross College, Arizona College of Nursing (Cincinnati,
  Cleveland, Columbus), Chamberlain, Academia Medical Institute, Athena Career Academy, Ohio Business College, East Ohio College.
  **Bryant & Stratton (Solon ADN, Akron ADN, Parma BSN) left out pending an ownership check:** Scorecard now lists its Ohio campuses as private
  nonprofit, but the site excluded Bryant & Stratton as for-profit in Wisconsin (owner to decide). Included: OIAH (Ohio Institute of Allied
  Health; nonprofit 501(c)(3) per its catalog and Scorecard; LPN-only ADN, on provisional approval for low NCLEX) and Herzing Akron (nonprofit).
  **Lourdes University is closing** (home page: closing at the end of 2025-26; Chapter 11 filed Aug 10, 2026) and was left out although its BSN
  is still on the board list. Franklin University (nonprofit) was left out: franklin.edu returned 403, so its RN-to-BSN could not be confirmed
  on its own site. Discovery found one RN-to-BSN-only nonprofit, **Heidelberg University** (online RN-BSN; "1-2-1" pathway with Terra State).
  No RN-to-BSN on the school's own site: Ohio Christian, Ohio Dominican, UNOH, Tiffin, Central State, Wilmington (pre-nursing routes only),
  Bluffton (only a dual degree with Rhodes State); Defiance College nursing appears discontinued; Notre Dame College, Urbana and Union
  Institute are closed. Not added as programs: Ashland's RN-to-BSN (catalog: no new students since 2024-25) and accelerated BSN (pages
  redirect; closure only in a search excerpt), Mount St. Joseph RN-to-BSN (broken link, only 2014-era pages), Miami RN-BSN (cost page only,
  no program page), Wright State RN-BSN (old page now shows only the BSN), Malone RN-BSN (2019-20 catalog only).
- **Programs:** 21 community/technical colleges (ADN at each; most also run LPN, LPN/paramedic or paramedic bridge tracks, recorded as
  bridges; Tri-C, Owens, Rhodes State, North Central State, Columbus State, COTC, Marion Tech, Sinclair, Clark State, Edison State,
  Cincinnati State and Stark State also run their own RN-to-BSN, several still ACEN candidates), 15 career-technical centers with RN diplomas
  (almost all LPN-to-RN only; Collins also has a paramedic-to-RN diploma) plus two hospital diploma schools (Firelands, Trinity Health System),
  eight private nursing colleges (Aultman, Christ College, Good Samaritan, Mercy College of Ohio, Kettering College, Mount Carmel, OIAH, Herzing
  Akron), and 33 universities. Direct-entry master's: Case Western (MN), Ohio State (Graduate Entry), UC (accelerated direct-entry MSN),
  UToledo (graduate-entry MSN), Xavier (MIDAS) and Mount St. Joseph (MAGELIN). Accelerated BSNs: Christ College, Xavier, Ohio State,
  Wittenberg (new), Muskingum, Mercy, Mount Carmel, Capital, Kettering, Cleveland State, Ursuline, Baldwin Wallace, Kent State, Akron, Walsh
  (Fast Track), Malone, Mount Union. Kent State: ADN at Ashtabula, East Liverpool, Tuscarawas and Twinsburg (with LPN and paramedic bridges);
  BSN at Kent, Geauga, Salem, Stark and Trumbull plus an "LPN and Allied Health" concentration (recorded as a bridge; it also admits other
  allied-health credentials, noted on the card).
- **Agreements (64):** 16 internal (a school's ADN or diploma into its own RN-to-BSN) and 48 articulation pathways named on a school's own page:
  Muskingum's RN-to-BSN partnerships page (ADN colleges and career centers), Southern State's transfer partners (Ohio State, Ohio University,
  Shawnee State, Akron, UC, Wittenberg, Muskingum), Ohio University RN-to-BSN partners (Sinclair, Clark State, Washington State and North Central State from Ohio University's
  "<college> – Ohio University Plan" guides; Terra State and Owens from their own pages), Owens (UToledo dual admission, BGSU, Mercy), Terra State (UC, Mount Carmel),
  COTC (Ohio State, Akron), EHOVE and Firelands (BGSU), Lakeland and A-Tech (Ursuline dual enrollment; A-Tech's from a 2022-23 brochure),
  Heidelberg (Terra State). Two dropped because the partner program isn't in the data (Ashland RN-BSN closed; Wright State RN-BSN not found).
  Statewide TAG/Ohio Transfer 36 guides were not turned into nursing agreements.
- **Admissions:** 175 records, 162 filled from the schools' own pages and **13 "couldn't be checked" placeholders**: Lorain County CC ADN
  (site 403, catalog refused), Belmont ADN (site 403), Northwest State ADN and LPN bridge (catalog 403, old pages gone), Firelands diploma
  (site 403), Tri-Rivers diploma (site 403), Mid-East CTC diploma (site 403), Washington State ADN (site down all run), Upper Valley diploma (page
  built by script), Collins diploma and paramedic diploma (site 403), Xavier ABSN (pages now redirect; may have closed), Ohio State Graduate
  Entry (nursing.osu.edu 403). Thin but not placeholders: Buckeye Hills (page publishes no requirements), Malone (catalog 403), Hiram
  (catalog 403). One conflict surfaced by apply_admissions: Cincinnati State recency (program page 7 years; worksheet, FAQ and info sheet 5).
- **Flags for the owner:** Xavier ABSN may have closed (still board-approved, provisional); Lourdes closing (left out); Bryant & Stratton
  ownership; Ashland RN-BSN closed; Wayne County CC and Wittenberg ABSN on conditional approval; programs on provisional approval for low
  NCLEX (Shawnee State ADN, UC Blue Ash ADN, OIAH, Xavier ABSN; noted from the board list); Vantage's next LPN-RN class starts September 2028
  and Sandusky Career Center's 2027 cohort is closed; Mercy's Youngstown site closed in 2024 (board list still names it); Edison State
  RN-BSN's ACEN candidacy was due to expire Oct 16, 2026; Trinity Health System moving from CommonSpirit to UPMC; conflicting pages at
  Shawnee State (deadlines), Mount Carmel, Kettering, Capital, Marion Tech, Terra State (TEAS level), Owens, Lakeland, Cleveland State,
  Kent State, Baldwin Wallace and others (each card says "check with the school").
- **Spot check (2026-12-09, against the cited pages):** Sinclair ADN (5 semesters, 65-66 credits, ACEN, HESI A2 75% + Critical Thinking 750
  valid 5 years, GPA 2.5, five courses before the eligibility list with C or higher and BIO/CHE/MAT within 5 years, first-come by eligibility
  date, 3 attempts, $156.03 per credit Fall 2026; the Spring 2027 rate of $161.03 was added as a note), Cleveland State BSN (3.00 prerequisite
  / 2.50 cumulative GPA, packet's B-/C grades with the web page's "B" noted as a conflict, 10-year science limit, 1 repeat, 2 of 5 sciences
  graded by the deadline, Jan 1 / Mar 1 / Sep 1 deadlines, 80 + 64 seats, $6,828 per semester guarantee rate; CCNE confirmed on the School of
  Nursing page and cited), Columbus State RN-to-BSN (online 8-week terms, ADN/diploma + 2.0 GPA, $202.93 per credit and $9,878 estimate, ACEN
  candidacy to Apr 10, 2027, letter of intent for recent graduates). All matched.
- **Tuition:** College Scorecard 2025-26 for 62 of 79 schools. In-district (county) rates for Tri-C, Lakeland, Lorain County CC and Sinclair;
  other Ohio community colleges labeled in-state. Fixed matches by unit id (Ohio State, Kent State, Akron, Ohio University, BGSU, UC, Miami,
  Wright State, Rhodes State, Tri-C, Herzing Akron). Career-technical centers have no Scorecard tuition (their cards carry the program cost
  from their own sites); Rio Grande skipped (Scorecard gives the private university's rate, while its nursing courses use the community
  college rate). NLC member, implemented Jan 1, 2023 (nursecompact.com NLC map PDF).

## Ohio wave 2 — graduate APRN programs (added 2026-12-10)

Ohio now totals **80 schools / 294 programs / 64 agreements**. Wave 2 added **119 graduate APRN programs at 22 schools** (21 already on
the site plus one new school, Antioch University; verified 2026-12-10 from each school's own site by eight parallel research agents; merged
into the wave-1 file with the same rules as build_state.py: graduate programs are open entry and carry no NCLEX figure; wave-1 records,
pass rates, admissions and tuition are unchanged).

- **Roster:** the Ohio board's approved-programs list covers pre-licensure only, so each built school's own site was checked, cross-checked
  with COA's list of accredited nurse anesthesia programs (Dec 1, 2026: nine Ohio programs, all included — Akron, Ohio University-OhioHealth
  Grant Medical Center, UC, Case Western's two programs (FPB and Cleveland Clinic/FPB), Ohio State, Ursuline with Somnia, UToledo, and
  Youngstown State with the St. Elizabeth Health Center School for Nurse Anesthetists, whose DNP YSU grants) and ACME (Case Western, Ohio
  State, UC). A discovery agent found one new nonprofit: **Antioch University** (Yellow Springs; Otterbein's graduate NP programs moved to
  Antioch's Graduate School of Nursing and Health Professions from January 2026).
- **Programs:** Case Western 11 (FNP, AGPCNP, AGACNP, PNP primary and acute, PMHNP, NNP, WHNP, nurse-midwifery MSN; two nurse anesthesia
  DNPs), Ohio State 15 (online FNP, AGPCNP, acute care PNP, NNP, PMHNP as MSN and BSN-to-DNP; on-campus AGACNP, primary care PNP, WHNP and
  nurse-midwifery MSN; nurse anesthesia DNP), UC 10 (online FNP, AGPCNP, WHNP, nurse-midwifery MSN; AGACNP MSN; FNP, AGPCNP, PMHNP, AGACNP
  BSN-to-DNP; nurse anesthesia DNP), Kent State 12 (FNP, AGPCNP, AGACNP, PMHNP, WHNP, adult-gero CNS as MSN and BSN-to-DNP), Herzing Akron 12
  (FNP, AGPCNP, AGACNP, PMHNP, primary care PNP, WHNP as MSN and BSN-to-DNP, online through Herzing University Online, which lists Ohio as
  eligible), Akron 6 (AGPCNP, PNP primary/acute/combined, PMHNP, nurse anesthesia), Wright State 6, Cedarville 6, UToledo 5, Ursuline 5,
  Ohio University 4, Ashland 4, Antioch 4 (online FNP and PMHNP, MSN and BSN-to-DNP), Mount Carmel 3, Xavier 3, Youngstown State 3, Cleveland
  State 2, Walsh 2, Miami 2, MVNU 2 (BSN-to-DNP only), Mount Union 1, Franciscan 1. By credential: FNP 29, PMHNP 24, AGACNP 15, PNP 14,
  AGPCNP 12, CRNA 9, WHNP 7, NNP 4, CNM 3, CNS 2.
- **No APRN program:** Baldwin Wallace, John Carroll (DNP only "proposed"), Hiram, Aultman, Capital (MSN not accepting applications),
  Otterbein (NP programs moved to Antioch; its OhioHealth nurse anesthesia program is closed to new applicants, Class of 2026 is the last),
  Ohio Northern, Muskingum, Shawnee State, Mount St. Joseph, Christ College, Good Samaritan, Wittenberg, Kettering, BGSU, Mercy College,
  Findlay, Heidelberg, the hospital diploma schools, OIAH, and all community colleges/career centers. Discovery: Lake Erie, Ohio Dominican,
  Ohio Christian, Tiffin, Wilmington, Defiance, Bluffton and Central State have none; Lourdes, Notre Dame College and Union Institute closed.
- **Left out:** Ohio State's on-campus AGACNP, primary care PNP, WHNP and nurse-midwifery BSN-to-DNPs (only sample plans of study in the
  2026-27 DNP handbook; nursing.osu.edu 403, admitting status unconfirmed); Kent State's pediatric primary care NP ("not being accepted");
  Malone's MSN (FNP/AGACNP; no longer on the redesigned site, old pages 404, catalog 403 — may be discontinued); Walsh's BSN-to-DNP FNP (not
  on current pages); YSU's old nurse anesthesia MSN (closed to applications); Franklin University's MSN FNP (franklin.edu 403 on every page);
  UC PMHNP MSN (only a post-master's certificate). Post-master's certificates and DNPs, education/leadership MSNs and PhDs are out of scope.
- **Known gaps:** nursing.osu.edu returned 403, so Ohio State records come from online.osu.edu pages, the 2026-27 MS and DNP handbooks and
  the registrar's fee table; its four on-campus MSN tracks are "couldn't be checked" admissions placeholders. bulletin.case.edu,
  catalog.kent.edu, bulletin.uakron.edu, catalog.ysu.edu, catalog.wright.edu, catalog.utoledo.edu, catalog.walsh.edu, catalog.malone.edu and
  catalog.hiram.edu refused or returned 403 (Case MSN minimum GPA, Akron NP credits/length/deadlines and UToledo MSN credits not published on
  readable pages).
- **Flagged for the owner:** Antioch's graduate nursing program is **not yet CCNE-accredited** (seeking initial accreditation, decision
  expected late spring 2028), and its programs are online nationwide (the Ohio link is its Yellow Springs address and the Otterbein origin);
  MVNU's new DNP shows no CCNE accreditation; Ashland's MSN is "pursuing initial accreditation" (its DNP is accredited); UToledo's nurse
  anesthesia program recently transferred to the university ("new for Summer 2027" vs a Summer 2028 cycle); Herzing's 12 online programs are
  counted under its Akron campus. Conflicts on schools' own pages (in each card's notes): Kent State MSN GPA (2.75 on kent.edu vs 3.0 on its
  online-degrees page, which also lists statistics), UToledo RN license (Ohio and Michigan vs state of residence/clinicals), Case Western
  credits and CRNA experience rules, Ohio State CRNA deadline and NNP format, Akron CRNA GPA (3.0 vs 3.4 in nursing courses), YSU GRE rule and
  accreditation labels, Ohio University CRNA deadline and FNP length, Mount Carmel PMHNP credits and deadlines, Xavier start terms, Miami
  PMHNP GPA wording, UC FNP experience wording, Ursuline MSN start terms, Walsh PMHNP state list, MVNU tuition.
- **Spot check (2026-12-10, against the cited pages):** Xavier MSN FNP (46 credits, 600 practicum hours, 28 months, 100% online, no minimum
  GPA with "a strong applicant will have a 3.0", no GRE, statistics with C, 1 year of experience, Spring 2027 Dec 18, 2026 / Summer 2027
  May 3, 2027 deadlines, $739 per credit 2026-27, CCNE: match), Ursuline/Somnia nurse anesthesia DNP (36 months hybrid with a yearly campus
  visit, 3.0 cumulative and 3.2 prerequisite GPA, 10-year recency, one year of critical care within three years of start, CCRN with the
  testing-suspension note, 8 hours shadowing, interview, January 2028 cohort due April 1, 2027, COA next review Spring 2029: match), Kent
  State MSN FNP (competitive, no exam, March 1/October 1/March 1 priority deadlines, 4-5 semesters, 35-credit concentration, CCNE, $631 per
  credit Ohio resident, pediatric primary care not accepting: match; GPA corrected from 2.75 to "2.75 or 3.0, check with the school" for all
  six Kent MSN records after the online-degrees page gave 3.0).
- **Admissions:** 119 records (115 filled, 4 placeholders: Ohio State's on-campus MSN tracks). Ohio now has 294 admissions records (277
  filled, 17 placeholders).
- **Tuition:** `OH.tuition` unchanged (62 schools); Antioch is graduate-only, so it has no Scorecard undergraduate tuition (left out, as
  with Frontier in Kentucky).

## Florida wave 1 — public institutions (added 2026-12-10)

**51 schools / 122 programs / 22 agreements** in `data/schools/fl.js` (verified 2026-12-10 from each school's own site by eight parallel
research agents), with structured admissions for every program. Florida is very large (313 approved RN programs, most of them private
for-profit), so it is split into waves: **wave 1 = every public institution** (the 28 Florida College System colleges, 10 state
universities, 13 district technical colleges) with its pre-licensure programs and RN-to-BSN; **wave 2 = private nonprofits**
(e.g. Keiser, Nova Southeastern, Barry, University of Miami, AdventHealth, Jacksonville, Herzing, Saint Leo, Southeastern, University of Tampa,
plus an ownership check of the small schools Scorecard doesn't list); **wave 3 = graduate APRN programs**.

- **Roster:** the Florida Board of Nursing's "Nursing Education Programs" search (mqa-internet.doh.state.fl.us/MQASearchServices/NursingPrograms,
  linked as "Program Search" from floridasnursing.gov/education-and-training-programs/; "View List" with no filters), read 2026-12-10: 313 RN
  programs (172 associate, 123 baccalaureate, 13 diploma, 5 direct-entry master's), status Accredited 171 / Approved 120 / Probationary 22.
  Board license numbers map to NCSBN program codes (704063 -> US70406300; five-digit numbers such as 70482 -> US70408200).
- **NCLEX-RN:** the NCSBN "Report 4 - Jurisdiction Program Summary of all First-Time Candidates" yearly files the board posts on the same page
  (calendar 2025: pdfs/2025 RN Report 4 ...; 2024: pdfs/Report4–RN-2024-JurisdictionProgramSummary.pdf; 2023: forms/2023 RN Report 4 ... (2).pdf).
  Each program page's grand-total row gives first-time tested/passed for the year; cards show 2023-2025 with counts. **Cross-check:** for 2025 the
  named programs plus the "special program codes" row add up to 17,412 tested / 14,244 passed against the board-posted annual Report 6 Florida
  total of 17,402 / 14,239 (within 0.06%). ADN and BSN figures are stored per school (`<id>|adn`, `<id>|bsn`), so a college's LPN/paramedic
  bridge and a university's accelerated BSN show the school's board figure (Florida reports one code per program). Palm Beach State (Lake Worth,
  Belle Glade) and College of Central Florida (Ocala, Lecanto) are shown by campus. Not used: FAU's second code US70517200 (not on the roster
  any more; 14 takers in 2025) and a second Tallahassee code US70416300 (no 2025 takers). New, no results yet: the RN diplomas at Immokalee,
  Lorenzo Walker, Pinellas, Suncoast, Withlacoochee, First Coast, RiverOak, Marion, Lively, Emerald Coast and Okaloosa technical colleges, and
  UWF's Direct Entry MSN. Big Bend and Fort Myers technical colleges have their first (2025) results.
- **Board probation (shown in the notes):** Miami Dade College ADN, Broward College ADN, South Florida State College ADN, Tallahassee State
  College ADN (Tallahassee's own page cites first-time rates of 71.7% and 69.89%).
- **Programs not recorded / closed:** UNF's accelerated second-degree BSN (discontinued; final cohort Spring 2025); USF's online RN-to-BSN (USF's
  current pathways page lists none; catalog blocked); FSU has no RN-to-BSN and no separate accelerated BSN today; FGCU lists no RN-to-BSN;
  USF Sarasota-Manatee's accelerated BSN is no longer accepting applications (Tampa and St. Petersburg still run); SCF's evening/weekend RN track
  is paused; Broward's part-time ADN is on hold; MDC's Professional Nursing (LPN-RN) certificate pages return 404 (not recorded).
- **Agreements:** 20 internal ADN-to-own-RN-to-BSN steps and 2 named articulations (Valencia and Seminole State concurrent ASN-to-BSN with
  UCF). UCF's statewide concurrent track (any Florida College System ASN), DirectConnect to UCF (general AA guarantee) and the statewide
  RN-to-BSN articulation agreement name no specific nursing partner, so they are not agreements.
- **Technical colleges:** typed community college (no technical-college type). Their RN diplomas are LPN-to-RN programs (`bridge_from: "lpn"`
  where the school's own page or program title says LPN-RN). **Couldn't be checked** (placeholders): Immokalee and Lorenzo Walker
  (collierschools.com 403), Pinellas (myptc.edu 403), Suncoast, Emerald Coast and RiverOak (pages built by script, title only), First Coast and
  Okaloosa (no RN page on the school's site although the board lists the program — owner may want to confirm), Big Bend (no exam/selection/
  deadline published), Tallahassee State's LPN bridge (catalog 403). Pinellas and Suncoast carry no `bridge_from` (only search snippets say LPN-only).
- **Odd items kept with "check with the school":** MDC's transition track is for holders of "a license or certificate in specific healthcare
  fields" (shown to LPN and paramedic starters); FGC runs two LPN bridges (day, and part-time evening `fgc-adn-lpn-bridge-evening`); MDC's
  Accelerated Option (`mdc-adn-accelerated`) is an AS for bachelor's holders; FIU's foreign-educated-physician track is stored as an ABSN;
  Pensacola State's college-wide sheet ranks by completion date while its program page uses points; FGC and Tallahassee State ADNs report ACEN
  "Continuing Accreditation with Conditions"; Valencia dropped its points rubric from Fall 2026 (TEAS 78, ranked by TEAS then prerequisite GPA).
- **Blocked catalogs (403):** Broward, Valencia, Lake-Sumter, Polk State, USF, SFSC, FGCU, Tallahassee State, FAMU, St. Johns River, Pensacola
  State; program pages were used instead.
- **Spot check (2026-12-10, against the schools' pages):** Valencia ADN (TEAS 78, 3 attempts in 12 months, ranking, 3.0 prerequisite GPA,
  course list, 4 semesters, ACEN, Summer 2027 window Jan 1-15, $15 fee, $4,460 non-tuition costs, UCF concurrent option — all confirmed from the
  admission guide PDF and program page); UF traditional BSN (3.0 GPAs, HESI A2 once/no minimum, Feb 1, 2027 deadline, eight prerequisites,
  bachelor's holders to the ABSN, $212.74/credit, CCNE confirmed; fixed the foreign-language wording and dropped an unstated "60 credits");
  UCF online RN-to-BSN (2.8 GPA, license, Mar 1/Jun 1/Nov 1 deadlines, 30 credits, prerequisites, all qualified admitted, UCF Online $179.19/credit
  2026-27, CCNE — confirmed).
- **Admissions:** 122 records: 112 filled from the schools' pages, 10 "couldn't be checked" placeholders (listed above).
- **Tuition:** College Scorecard 2025-26 for 38 schools (the 28 colleges and 10 universities, mapped by unit id). Florida College System
  colleges charge one statewide resident rate (no district rate), so they are labeled in-state. The 13 district technical colleges have no
  Scorecard tuition (clock-hour programs).
- **NLC:** Florida is a compact state (implemented Jan 19, 2018, nursecompact.com NLC map).

## Florida wave 2 — private nonprofits (added 2026-12-10)

**27 more schools / 55 more programs / 2 more agreements**, so Florida is now **78 schools / 177 programs / 24 agreements** (verified
2026-12-10 by six parallel research agents, each school's own site only). Same roster (board "Nursing Education Programs" search) and NCLEX
method (board-posted NCSBN Report 4 files, 2023-2025 first-time with counts) as wave 1. Wave 3 (graduate APRN programs) is still to come.

- **Included (ownership from College Scorecard, ownership 2 = private nonprofit, and the schools' own disclosures):** Keiser University (one
  school: ADN at 16 board-listed campuses and BSN at 14, shown by campus; its catalog calls it a 501(c)(3) not-for-profit), University of Miami,
  Barry, Nova Southeastern (BSN at Fort Lauderdale/Davie, Miami and Fort Myers), St. Thomas, Palm Beach Atlantic, Academy for Nursing and Health
  Occupations ("a private, not for profit college"), SABER College, Ana G. Méndez University (ADN at Orlando, Miami Lakes, Tampa Bay; online
  RN-to-BSN), Herzing (Orlando/Winter Park and Tampa: ADN, BSN, ABSN, LPN bridges, online RN-to-BSN), Ave Maria, AdventHealth University,
  Bethune-Cookman, Florida Southern, Southeastern University, Webber International, Inter American University of Puerto Rico's Orlando
  center (online, primarily Spanish; enrolled through a Puerto Rico campus), University of Tampa, Saint Leo (incl. a new direct-entry MSN),
  Florida College, Excelsior University (new hybrid pre-licensure BSN in St. Petersburg, Florida residents only), Lincoln Memorial
  University's Tampa/Brandon site (BSN, ABSN starting May 2027, RN-to-BSN), WGU's Florida pre-licensure BSN (board PROBATION) and RN-to-BSN,
  Jacksonville University (BSN, ABSN with hospital partners, direct-entry MSN with Mayo Clinic), The Baptist University of Florida (new ADN
  and BSN), Pensacola Christian College (CCNE program at a TRACS-accredited college) and Indiana State University (public; its online
  LPN-to-BSN track lists Florida as an eligible state — the roster's Indiana State listing has no Florida NCLEX code, so which ISU program it
  covers is unconfirmed).
- **Excluded — private for-profit (Scorecard ownership 3 or the school's own disclosures):** Chamberlain, Galen, Rasmussen, South College,
  South University, Arizona College, Jersey College, Florida National University, Miami Regional University, Daytona College, Southeastern
  College, Florida Academy of Nursing, HCA Florida Mercy Hospital College of Nursing (HCA), FVI, Cambridge, Concorde and others with
  Scorecard ownership 3. Grand Canyon University's Jacksonville BSN is excluded as in other states.
- **Excluded — ownership not confirmed (owner to decide):** several dozen small schools on the roster that College Scorecard does not list (not
  federal-aid schools), e.g. Aurora School of Nursing, Larkin School of Nursing LLC, Trinity School of Nursing, Trinity Global College, Palm
  Beach Career College, Sharron Nursing Academy, Brilliant Academy, Evolution Health Academy, Tampa Medical College, Hebron, Horizon
  Healthcare Institute, Northbridge, Emiraza, Gladstone and others; several have "LLC" or "Inc." in their roster names. They were not researched.
- **Closed or not admitting (not recorded; flagged):** Utica University's St. Petersburg ABSN and direct-entry MSN (Utica's own Florida page:
  Florida operations consolidate to New York effective August 31, 2026); Lincoln Memorial's Tampa ASN (no new ASN students from Spring 2027).
  **Nova Southeastern's direct-entry MSN** (board-listed at Miami and Fort Myers) appears nowhere on NSU's current site or 2026-27 catalog — not
  recorded; owner may want to check. Herzing's Miami/Hialeah BSN (board-listed, new) is not on Herzing's site (note on the Herzing BSN).
- **Not found / not recorded:** Florida Southern accelerated BSN and RN-to-BSN (catalog lists neither); AdventHealth accelerated BSN and
  RN-to-BSN (ahu.edu 403, not confirmed); RN-to-BSN at UM, Barry, NSU, PBA, UTampa, Saint Leo, Florida College, Bethune-Cookman (current catalog
  403) and Inter American Orlando. Herzing's online direct-entry MSN (Florida eligible) is not on the Florida roster, so not recorded. A
  discovery check of 11 other Florida private colleges (Florida Memorial, Edward Waters, Warner, Stetson, Rollins, Flagler, Lynn, Eckerd,
  Florida Tech, Trinity College of Florida, Everglades) found no RN-to-BSN (Warner, Stetson, Lynn and Florida Tech pages partly 403).
- **NCLEX notes:** Keiser, Nova Southeastern, Herzing (Orlando/Tampa) and Ana G. Méndez (only Tampa Bay has 2025 takers) are shown by campus;
  board BSN figures cover each school's accelerated BSN too. New, no results yet: St. Thomas ABSN, Inter American ADN/BSN, Saint Leo direct-entry
  MSN, Excelsior BSN, Baptist University of Florida ADN/BSN, LMU Tampa ABSN. Jacksonville's direct-entry MSN has no separate board figure; Indiana
  State has no Florida code. Board probation: Keiser ADN at Fort Myers, Miami and Sarasota and BSN at Pembroke Pines; WGU's Florida BSN.
- **Odd items kept with "check with the school":** Keiser's BSN accreditation (ACEN "initial accreditation" on its accreditation list vs.
  "candidacy" on some program pages) and Wonderlic retake rules (catalog 4 attempts vs. FAQ 3); St. Thomas catalog's two TEAS minimums and
  grade rules, and its RN-to-BSN price ($230 vs. $237 per credit); NSU fall deadline (Aug 7 vs. Aug 1); Bethune-Cookman's page shows low
  completion rates; Webber RN-to-BSN length; LMU per-credit price ($1,119 vs. $1,140).
- **Spot check (2026-12-10, against the schools' pages):** University of Tampa BSN (3.25/2.5 GPAs, TEAS no minimum and 2 attempts, Jul 15-Oct 15
  spring cycle, 92 seats, prerequisite list, $34,716 tuition, CCNE, 5 semesters/125 credits — all confirmed); ANHO ADN (96 weeks/72 credits,
  competency test, first come first served, $49,205.88, ACEN, nonprofit, age 17+ confirmed; fixed the class schedule — catalog says Mon-Thu, the
  schedule page Mon-Fri, both now shown — and dropped an unconfirmed "no wait list or point system"); St. Thomas online RN-to-BSN (12 months,
  2.5 GPA, license, 1/9/27 start with 12/18/26 deadline, $230 vs. $237, CCNE confirmed; fixed "36 nursing credits" to 30 nursing + 6
  university-required + 24 general education, added the two precepted practicums, and corrected the prerequisites wording).
- **Admissions:** 55 new records; 48 filled from the schools' pages, 7 placeholders (AdventHealth ADN/BSN and Southeastern ADN/BSN/RN-to-BSN:
  sites returned 403; Baptist University of Florida ADN/BSN: no criteria published).
- **Tuition:** College Scorecard 2025-26 added for 20 schools (Keiser mapped to its Fort Lauderdale main campus, Herzing to Orlando); ANHO and
  SABER have no Scorecard tuition; the out-of-state universities (Inter American, Excelsior, LMU, WGU, Indiana State) are left out because their
  Scorecard figures are for other states' campuses. Florida now has tuition for 58 schools.

## Florida wave 3 — graduate APRN programs (added 2026-12-11)

Florida now totals **78 schools / 272 programs / 24 agreements**. Wave 3 added **95 graduate APRN programs at 22 schools already on the
site** (no new schools; verified 2026-12-11 from each school's own site by eight parallel research agents; merged into the wave-1/2 file with
the same rules as build_state.py: graduate programs are open entry and carry no NCLEX figure; earlier records, pass rates, admissions and
tuition are unchanged). By credential: FNP 29, AGPCNP 17, PMHNP 16, AGACNP 14, CRNA 9, PNP 6, WHNP 4. No nurse-midwifery, neonatal NP or
CNS program is open in Florida, so those routes fall back out of state.

- **Roster:** the Florida board lists pre-licensure programs only, so each built school's own site was checked and cross-checked with COA's
  List of Accredited Educational Programs (Dec 1, 2026): nine Florida nurse anesthesia programs, all included — University of Miami,
  FGCU, Barry (Hollywood), UNF, FIU, Keiser (Naples), AdventHealth University (Orlando), FSU (Panama City) and USF (Lincoln Memorial's
  program is listed under Harrogate, TN; see below). ACME's directory lists no Florida midwifery program. Wolford College (Naples) is not
  on the COA list and has no current program.
- **Programs by school:** FIU 10 (MSN FNP, AGPCNP, AGACNP, primary care PNP, PMHNP; BSN-to-DNP FNP, AGPCNP, PNP, PMHNP; nurse anesthesia DNP),
  Herzing 12 (online MSN and BSN-to-DNP in FNP, AGACNP, AGPCNP, PMHNP, PNP, WHNP, counted under its Orlando/Tampa campuses as in Ohio; Florida
  listed as eligible), USF 7 (MSN and BSN-to-DNP FNP, AGACNP, AGPCNP; nurse anesthesiology DNP), University of Miami 7 (MSN and BSN-DNP FNP,
  AGACNP, AGPCNP; nurse anesthesia DNP), NSU 6 (MSN and BSN-to-DNP FNP, AGACNP, PMHNP), PBA 6 (MSN and BSN-entry DNP FNP, PMHNP, AGPCNP), UF 5
  (BSN-to-DNP FNP, AGACNP, acute and primary care PNP, PMHNP), Barry 5 (MSN and post-baccalaureate DNP FNP, AGACNP; nurse anesthesiology DNP),
  FAU 5, FGCU 4 (BSN-to-DNP FNP, PMHNP, new AGPCNP; nurse anesthesiology), Jacksonville 4, UNF 3, FSU 3 (BSN-to-DNP FNP, AGACNP; nurse anesthesia
  DNAP), UCF 3 (BSN-to-DNP FNP, AGPCNP, AGACNP), Keiser 3 (MSN FNP, WHNP; DNAP), Florida Southern 3, FAMU 2 (MSN AGPCNP, WHNP), UTampa 2, WGU 2
  (online MSN FNP, PMHNP; Florida eligible), AdventHealth 1 (DNAP), UWF 1 (MSN FNP), Ana G. Méndez 1 (MSN FNP).
- **No open APRN program:** Bethune-Cookman (MSN education only), St. Thomas (see below), Southeastern (MSN administration/education; seu.edu
  403), Saint Leo, Webber, Ave Maria, Excelsior, Baptist University of Florida, Florida College, Pensacola Christian (MSN education for employees),
  Inter American Orlando, all Florida College System and technical colleges. UCF has no MSN NP tracks and no nurse anesthesia program.
- **Left out (flagged for the owner):** **St. Thomas University** — its 2025-26 catalog still lists MSN FNP/AGNP/PMHNP and BSN-to-DNP, but its
  current site shows only post-master's routes, the old pages 404 and its CCNE statement names only baccalaureate, post-master's certificate and
  DNP programs (likely discontinued; check). **FSU PMHNP BSN-to-DNP** — the track page shows a BSN-to-DNP plan but also asks for an APRN
  license, and FSU's How to Apply page gives PMHNP requirements only for certified APRNs (unclear whether BSN applicants are admitted).
  **AdventHealth University's online MSN and BSN-to-DNP FNP** — ahu.edu returned 403 on every page, open status for the next term unconfirmed.
  **Lincoln Memorial's Tampa nurse anesthesia DNP** — in LMU's June 2026 Tampa catalog, but no first Tampa cohort is published, LMU says it is
  still seeking approval to add 25 students, and COA lists only the Harrogate program. **NSU nurse anesthesia DNP** — announced in October 2025,
  but the program page 404s and COA does not list it. Jacksonville's AGACNP ("not accepting new applications") and its BSN-to-DNP AGACNP. Ana G.
  Méndez–Gurabo's separate Florida branch FNP ("not admitting new students"). Post-master's certificates and DNPs, education/leadership MSNs and
  PhDs are out of scope.
- **Excluded — for-profit or ownership unconfirmed:** South University (Tampa MSN FNP; excluded as for-profit, as in wave 2), Miami Regional
  University and Florida National University (for-profit, wave 2), University of St. Augustine (Miami; not researched, ownership unconfirmed).
- **Known gaps:** ahu.edu returned 403, so AdventHealth's DNAP card carries only what COA's list states (36 months, May start, Orlando,
  continued accreditation to May 2030); its admissions record is a "couldn't be checked" placeholder. FAU's BSN-to-DNP admission pages load by
  script, so their GPA, deadline and start term are left blank (GRE not required is confirmed). catalog.fgcu.edu, catalog.uwf.edu,
  catalog.pba.edu, nursinghelp.stu.edu and nursing.flsouthern.edu refused or returned 403; the schools' program pages were used instead.
- **Conflicts on schools' own pages (in each card's notes, "check with the school"):** UF DNP credits (75-78 vs 75-76), UCF FNP/AGPCNP clinical
  hours and credits, FGCU BSN-to-DNP credits (72-74 vs 81/83), FAU AGPCNP MSN credits (52 vs 49), Keiser DNAP start months and FNP clinical
  hours, UM FNP statistics prerequisite and DNP length, Barry post-baccalaureate DNP requirements and CRNA chemistry rule, Barry AGACNP credits,
  Jacksonville BSN-to-DNP PMHNP (listed in catalog, missing from the DNP FAQ), UWF FNP clinical hours and GRE/MAT rule, Florida Southern PMHNP
  deadline year, FIU and FGCU nurse anesthesia review dates (school pages vs COA).
- **Spot check (2026-12-11, against the cited pages):** FIU nurse anesthesia DNP (nine semesters/110 credits, 3.0 in the last 60 credits, one
  year of critical care incl. PICU/NICU, CCRN, Feb 1 deadline, 55 admitted a year, COA continued accreditation to Fall 2033, 95% first-time pass
  and 19% attrition: match; tuition figures confirmed on FIU's Tuition & Aid page, now cited in the cost basis). Barry MSN FNP (48 credits, 3.0,
  nursing research and statistics with B or better, statistics within five years, one year of RN experience, one letter, interview, $1,050 per
  credit, CCNE: match; length now notes the three-year course plan vs "about 24 months", and the deadline now says complete by August 15 for
  fall, later applications space-available — fixed for the FNP and AGACNP MSNs). Jacksonville MSN FNP (24 months, fall-only on campus, GRE 290
  waived at a 3.0 nursing GPA, statistics, one year of RN experience before clinicals, interview, $825 per credit 2026-27 plus NP fees, Duval/St.
  Johns/Clay/Nassau placements: match; the 3.0 minimum is a nursing GPA, so the overall-GPA field became "see_text" on all four JU records).
- **Admissions:** 95 records (94 filled, 1 placeholder: AdventHealth DNAP). Florida now has 272 admissions records (254 filled, 18 placeholders).
- **Tuition:** `FL.tuition` unchanged (58 schools).

## West Virginia (added 2026-12-11)

**22 schools / 73 programs / 10 agreements** in `data/schools/wv.js` (verified 2026-12-11 from each school's own site by five parallel
research agents), with structured admissions for every program. One wave: pre-licensure programs, RN-to-BSNs and graduate APRN programs.

- **Roster:** West Virginia Board of Registered Nurses "WV State Approved Nursing Programs" page
  (wvrnboard.wv.gov/education/wv-state-approved-nursing-programs, read 2026-12-11) and its "Approved Prelicensure Nursing Education Programs
  List" PDF (wvrnboard.wv.gov/media/464/download, created Oct 30, 2026): 11 BSN schools, 21 ADN schools/sites and one diploma program
  (WVU Medicine Center for Nursing Education). Track-level detail (campuses, LPN/paramedic bridges, approval status, closed tracks) comes from the
  board's pass-rate table below. Graduate tracks were confirmed on each school's site and against the COA list (Dec 1, 2026: WVU DNP and
  CAMC/University of Charleston DNAP) and the ACME directory (no West Virginia program).
- **NCLEX-RN:** the board's "Nursing Education Programs NCLEX-RN Licensure Exam Pass Rate and Approval Status Table"
  (wvrnboard.wv.gov/media/130/download, linked from the In-State Nursing Education Program Resources page; created Nov 5, 2026): first-time
  pass rates for every program track by calendar year 2011-2025, with first-time counts ("x of y") for 2025 only. Parsed row by row (each row
  runs consecutively up to 2025); every 2025 rate matches its own count, and the 60 rows with 2025 counts add up to 1,430 of 1,658 against the
  board's printed state total of 1,429 of 1,657 (one tester apart). Cards show 2023-2025 by campus or track (2025 with counts). New, no
  graduates tested yet: WVU's Beckley/Keyser LPN-to-BSN, WVU Medicine's diploma (Morgantown, Martinsburg [board: Berkeley], Wheeling),
  Concord's BSN, WV State's LPN-to-BSN, Davis & Elkins's accelerated BSN, WV Wesleyan's LPN-to-BSN and Bethany campus BSN, Eastern's LPN-to-ADN
  hybrid and Southern's LPN-to-ADN. No board figure 2023-2025: Fairmont State BSN (last tested 2022), WV Northern's Wheeling LPN-to-ADN (none
  tested since 2014; the school advertises a May 2027 cohort) and Fairmont's Hybrid/Weekend ASN (no separate board row).
- **Scope and exclusions:** excluded as private for-profit: **Laurel College of Technology** (College Navigator 250027, private for-profit;
  catalog names an individual owner), **Salem University** (WV Economic Development Authority filing, July 2025: "a private for-profit
  university"), **West Virginia Junior College** (its Statement of Legal Control: "a private, proprietary corporation") and **Med-Care Training
  Center** (catalog lists an individual owner/administrator; nothing says nonprofit; its LPN-to-ADN is "upcoming" with provisional approval).
  **Valley College** is included: its 2026-27 catalog says it "achieved non-profit status from the US Department of Education" in 2025
  (owned since 2023 by Franciscan Services, a Hilbert College subsidiary), and College Scorecard lists Valley College-Beckley as private
  nonprofit. Not recorded: **Pierpont CTC** (provisional LPN/paramedic-to-ADN hybrids; its board minutes target an AY2027-28 start; no program
  page), **Glenville State** (provisional ADN; HLC review pending; no application yet), WV Northern's New Martinsville ADN ("No Admissions"),
  Marshall's MOVC BSN and the Glenville cooperative BSN (board: Closed), WVJC Bridgeport (Closed), Salem's original ADN (Closed), Shepherd's
  RN-to-BSN (discontinued), the Marshall/CAMC nurse anesthesia program (last students finish Spring 2026; CAMC now partners with UC), WVU's PMHNP
  (post-graduate certificate only), WVU/Marshall DNPs (post-master's), MSN education/leadership tracks, and BridgeValley's "Vo Tech Practical
  Nurse to ADN" and "High School to Accelerated ADN" (WIN Academy) tracks (no admission details readable).
- **Programs:** 7 public community/technical colleges and branch campuses (BridgeValley, Southern WV, New River, Blue Ridge, Eastern, WV
  Northern, WVU Parkersburg), 9 public universities (WVU incl. Beckley, Keyser and Bridgeport; Marshall; Shepherd; Concord; Bluefield State;
  WV State; Fairmont State; West Liberty), 4 private nonprofit colleges (Davis & Elkins, University of Charleston, WV Wesleyan, Wheeling),
  the St. Mary's/Marshall cooperative ADN (St. Mary's Medical Center, nonprofit; Marshall awards the degree), the WVU Medicine diploma school
  and Valley College. Graduate: FNP at WVU, Marshall, Shepherd (BSN-to-DNP), UC, WV Wesleyan (MSN and BSN-to-DNP) and Wheeling; PMHNP at
  Marshall, Shepherd and WV Wesleyan; nurse-midwifery at Marshall and WV Wesleyan; nurse anesthesia at WVU (DNP) and UC/CAMC (DNAP).
  **Marshall's and WV Wesleyan's PMHNP and nurse-midwifery tracks are delivered with Shenandoah University (Virginia)**, noted on the cards.
- **Agreements (10):** WVU RN-to-BSN partner pathways listed on WVU's page (BridgeValley 3+1, Blue Ridge, Eastern, New River, WV Northern;
  WV Northern also from a 2021-22 WVNCC/WVU articulation PDF) and internal steps (WVUP, Bluefield State, UC ADN to RN-BSN; Wheeling RN-BSN to
  MSN-FNP; WV Wesleyan BSN early assurance into its MSN).
- **Nurse Licensure Compact:** West Virginia **is** a member (board's Multistate Licensure page: "an active member of the Nurse Licensure
  Compact"). Added `WV` to `NLC`.
- **Admissions:** 73 of 73 programs filled; no "couldn't be checked" placeholders, but some records are thin: **BridgeValley** (the
  research agent's fetches got 403; the program page reads fine directly, so all three BridgeValley records use its general AAS
  requirements - 3.0 high-school / 2.5 college GPA, TEAS VII 60%, Feb 28 / Sept 15 priority deadlines - and say option-specific rules are in the
  unreadable catalog; an older 2021 advanced-placement PDF the agent cited is now 404 and was dropped), **Bluefield State's accelerated ADN**
  (page content loads by script: only the school's 2026 TEAS sheet, 58.7 minimum, was readable; GPA, prerequisites, length and deadline left
  blank rather than taken from search snippets), **St. Mary's** (st-marys.org fails with a certificate error; its packet couldn't be read),
  **Shepherd BSN** (prerequisites listed by course code only; titles couldn't be confirmed, so the codes are shown and filed as "other"),
  WV Wesleyan's Bethany cohort (no published criteria) and Concord's RN-to-BSN (2023 brochure). Concord's 70% TEAS was confirmed on the page
  directly. Deadlines keep only years the schools print.
- **Spot check (2026-12-11):** Southern WV CTC ADN (60 credits over four semesters from the curriculum sheet, $215 per credit in-state plus
  $75 per credit nursing fee 2026-27 from the business office page, TEAS 60%, 2.0 college GPA, October 2026 - March 15, 2027 window, ACEN
  continuing) matched; fixed: the high-school GPA counts when no college courses have been taken (the record had said "fewer than 12
  credits"). Marshall BSN (2.5 GPA + ACT 21, ACT 24+ automatic admit, Nov 15 - Jan 15, freshman courses C or better by July 15, score sheet
  points for CHM 205/BSC 227/BSC 228/MTH 121 grades, GPA by credit hours, ACT 22-24/25-29/30+ = 3/5/7, degree and LPN/medic points, ACEN)
  matched. UC/CAMC nurse anesthesia DNAP (36 months / nine semesters, 3.0 GPA, BSN, RN license, ICU experience and currently working in ICU,
  ACLS/BLS/PALS, Dec 14, 2026 deadline for Fall 2027, review then in-person interview, $35,655 per year 2026-27, COA) matched; fixed: the page
  asks for one year of ICU experience, not "full-time".
- **Tuition:** `WV.tuition` covers 18 schools (College Scorecard 2025-26). WV community and technical colleges charge one statewide in-state
  rate, so no in-district labels. Left out: WVU Medicine CNE and St. Mary's (hospital schools; Scorecard matched unrelated practical-nursing
  schools) and Valley College (Scorecard has no tuition figure).
- **Known gaps / owner attention:** **Low board pass rates** (board standard: 80% first-time): **Wheeling University BSN** 68.4% (2025),
  46.2% (2024), 28.6% (2023); Bluefield State LPN-to-ADN 50% (2025) and 66.7% (2024), Beckley LPN-to-ADN 70% (2025), Bluefield ADN 72.4% and
  Beckley ADN 78.3% (2025); BridgeValley ADN 72.4% and its Vo Tech PN-to-ADN 66.7% (2025); New River LPN-to-ADN 68.4% (2025); Shepherd BSN 78.1%
  (2025); Valley College Beckley 79.3% (2025); Blue Ridge accelerated ADN 77.8% (2024). **Fairmont:** the board's 2026 list calls the BSN school
  "Fairmont University" while the school still says Fairmont State University (no rename found). **New River's** page says initial ACEN
  accreditation while its March 2026 fact sheet says candidacy to March 2027. **WV State** calls its LPN-to-BSN provisionally approved (board
  table: full approval) and its deadline pages still show 2025 cohorts. **Eastern's** ADN admits every two years (Fall 2026 closed; next dates
  not posted). **Davis & Elkins's** "accelerated BSN" is a 3-year BSN for first-time students, recorded as a BSN, not a second-degree ABSN.
  Conflicting school pages are noted on the cards (WVU minimum grade C vs C-, Shepherd Sept 1 vs Sept 15 spring deadline, UC TEAS 58.7% vs 60%,
  Bluefield TEAS sheet vs page, WV Wesleyan graduate tuition, Wheeling second-degree cost).

## South Carolina (added 2026-12-11)

**34 schools / 86 programs / 21 agreements** in `data/schools/sc.js` (verified 2026-12-11 from each school's own site by five parallel
research agents), with structured admissions for every program. One wave: pre-licensure programs, RN-to-BSNs and graduate APRN programs.

- **Roster:** South Carolina Board of Nursing (SC LLR) "Registered Nursing Programs Approved by the State Board of Nursing for South
  Carolina" PDF (llr.sc.gov/nurse/pdf/NursingPrograms/RNPrograms.pdf, linked from the Board Approved Programs page; "Last Updated: July 2026"):
  every ADN/AAS, BSN and entry-level master's (MEPN / "MSN-RN") program with its board approval status (Initial, Full, Conditional, Seeking
  Approval) and national accreditation. Graduate APRN programs aren't on the roster; they come from each school's own site (MUSC's nurse
  anesthesia program from its own page, which states COA accreditation).
- **NCLEX-RN:** the board's two "NCLEX - RN Passing Rate" tables on its Examinations page: Associate Degree programs
  (llr.sc.gov/nurse/pdf/NursingPrograms/NCLEXRNPassRate.pdf) and Baccalaureate programs ("NCLEX for RN bsn LLR BON web page.pdf"); first-time
  takers testing Jan 1-Dec 31, calendar 2021-2025 with passed/tested counts. Cross-check: the per-program rows add up to the board's printed
  South Carolina totals exactly for 2023 (2,577 of 2,741) and 2024 (2,807 of 2,964); for 2025 the passed count matches (2,946) and tested is
  3,218 against the printed 3,215 (the three-tester gap sits in the garbled, excluded Southeastern College rows). Williamsburg Tech's row is
  run together in the PDF text ("9 9 100.00% 71 1 63.64% ... 77 100.00%") and was read as 7/11 (2022) and 7/7 (2025); each rate confirms its
  split. Every parsed rate was checked against the board's printed percentage. Cards show 2023-2025 (with counts); the board reports one
  figure per school (all campuses), so USC Columbia's BSN and MEPN and Coker's BSN and MSN-RN have their own rows but other schools' BSN and
  accelerated BSN tracks share one. BSN cards link the BSN table. New, no graduates tested yet: Coastal Carolina BSN, Clinton College BSN,
  Southern Wesleyan BSN.
- **Scope and exclusions:** excluded as private for-profit (College Scorecard ownership): **ECPI University** (Charleston ADN + BSN,
  Columbia, Greenville), **Fortis College** (Columbia), **Galen College of Nursing** (Daniel Island, Myrtle Beach), **South University**
  (Columbia), **Southeastern College** (Charleston, Columbia); **Arizona College of Nursing** (Greenville BSN, Initial) and **Chamberlain
  University** (Greenville, Seeking Approval) aren't on Scorecard yet in SC and are excluded as for-profit chains, as in other states. Not
  recorded: the **College of Charleston / MUSC BSN** (board: Seeking Approval; MUSC news says the SC Commission on Higher Education approved it
  Nov 5, 2026, first class fall 2027), **Francis Marion's MSN AGACNP** (catalog: no longer enrolling), **Bob Jones's MSN AGACNP** (enrollment
  contingent on approvals), **Southern Wesleyan's RN-to-BSN** (no longer offered), **USC Beaufort's RN-to-BSN** (not in the 2026-27 bulletin),
  **Trident Tech's LPN-to-ADN** (couldn't be confirmed: site 403), post-master's certificates and DNPs, MSN education/leadership/CNL tracks.
  **Claflin University** (private nonprofit, Orangeburg) was added for its online RN-to-BSN and MSN FNP (no pre-licensure program on the
  roster).
- **Programs:** 15 SC Technical College System colleges (ADNs; 12 LPN or LPN/paramedic bridges), USC Columbia (BSN incl. the USC Lancaster
  collaborative site, MEPN, online RN-BSN, MSN FNP/AGACNP/PMHNP with BSN-to-DNP paths, new nurse-midwifery, and the Doctor of Nurse Anesthesia
  Practice run with Prisma Health), USC Aiken (BSN also at USC Sumter and USC Union; RN-BSN), USC Beaufort (BSN at Bluffton, Beaufort and
  Salkehatchie), USC Upstate (BSN; the Palmetto College RN-BSN), Coastal Carolina (new BSN; RN-BSN), Clemson (BSN, accelerated second degree in
  Greenville, RN-BS, FNP/AGPCNP/PNP), MUSC (accelerated BSN, RN-BSN, MSN/DNP NP tracks incl. the new acute care PNP, nurse anesthesia DNAP),
  Francis Marion (BSN, RN-BSN, FNP, PMHNP), Lander (BSN, RN-BSN), The Citadel (cadet BSN and the civilian evening BSN), and private nonprofits
  Anderson (BSN, ABSN, RN-BSN, FNP and PMHNP as MSN and BSN-to-DNP), Bob Jones, Charleston Southern (BSN, ABSN), Clinton College (new BSN),
  Coker (BSN, Health Professional-to-BSN bridge, RN-BSN, MEPN), Columbia International (BSN, RN-BSN), Newberry (BSN, RN-BSN), Southern Wesleyan
  (new BSN) and Claflin.
- **Agreements (21):** technical-college ADN to university RN-to-BSN links documented on the schools' own pages: Greenville Tech's "BSN
  Bound" partners (Anderson, Clemson, Lander, MUSC, USC Aiken, USC Upstate), Lander's 2023 agreement with the SC Technical College System
  (Spartanburg, Tri-County, York, Aiken, Midlands, Piedmont), USC Upstate (Spartanburg's Upstate Direct Connect, Tri-County's articulation
  sheet, Piedmont, OCtech's AS RN-to-BSN transfer program), MUSC (Piedmont, Aiken), USC Aiken (Aiken), USC Columbia (Midlands) and Coastal
  Carolina (Horry-Georgetown: HGTC's University Transfer page still lists it, though Coastal's old "1+2+1" pages are gone). The statewide SC
  Nursing Transfer Block (at least 60 hours accepted from SC public ADN graduates) is noted on Francis Marion's RN-to-BSN card, not stored as agreements.
  Greenville Tech → Lander rests on a 2019 Lander news release (Lander's handbook says to contact the school about current agreements).
- **Nurse Licensure Compact:** South Carolina **is** a member (board's Nurse Licensure Compact page). Added `SC` to `NLC`.
- **Admissions:** 77 of 86 programs filled; 9 "couldn't be checked" placeholders: **Trident Tech ADN** (tridenttech.edu and its catalog
  403), **Central Carolina Tech** ADN and Transition (catalog 403; web pages state no criteria), **OCtech ADN** (its 2027-28 Admissions
  Overview PDFs are encrypted), **Williamsburg Tech ADN** (criteria sections don't render), **Columbia International** BSN and RN-BSN
  (catalog 403) and **Claflin** RN-BSN and FNP (nursing pages 404). Trident's program card rests only on the board roster (no school facts
  could be read; values seen only in search-engine summaries were not used). Several schools print application windows without years; the
  deadline text says so.
- **Spot check (2026-12-11):** Midlands Tech ADN (68 credits, ACEN continuing, $14,008 estimated tuition excluding fees, ENG 101/PSY 201/BIO
  210/MAT 110 with no grade below C, BIO/math within 5 years, 2.0 GPA, Jan 15-May 15 / May 25-Aug 25 / Sept 15-Jan 10 windows, retake rule)
  matched; fixed: length (the page lays the 68 credits over six semesters; "5 semesters / 28 months" is only its on-time completion goal).
  Clemson accelerated second degree (20 months, May start, Greenville, 3.0 cumulative or last-60-hours GPA, transfer application, Summer
  2028 window Aug 1-Sept 15, 2027) matched; fixed: Clemson's only published figure is a $1,000-per-semester program fee on top of tuition, so
  it is no longer shown as the program's cost (BSN and ABSN). MUSC nurse anesthesia DNAP (118 credits / nine semesters, 3.0 GPA, GRE below 3.6
  within 5 years, one year of critical care excluding ER/PACU, prerequisites within ten years with C or better, up to 40 a year, July 1-Sept
  15, 2027 for Summer 2028, $7,724 in-state per semester 2026-27 plus $1,600 fee, COA full accreditation June 2020) matched; fixed: an
  "admitted average 3.5 GPA / 24 months ICU" line that couldn't be found on the page was removed.
- **Tuition:** `SC.tuition` covers 33 schools (College Scorecard 2025-26). USC Columbia was matched by hand (UNITID 218663; the name match
  picked USC Aiken). Left out: MUSC (Scorecard has no tuition figure). SC technical colleges charge separate in-county rates, but College
  Navigator showed a high-traffic notice when checked, so their figures are labeled in-state rather than in-district (check before relabeling).
- **Known gaps / owner attention:** **Board approval status:** The Citadel BSN, Coker BSN and Newberry BSN are on **Conditional** approval
  (noted on the cards). **Low board pass rates** (board's 2025 deficiency line: 82.37%): **Florence-Darlington Tech ADN 52.5% (2025)**, Coker
  BSN 61.5% (2025) and 68.4% (2024), Coker MSN-RN 60% (2025, 10 tested), Newberry BSN 65.4% (2025), OCtech ADN 75.8% (2025), The Citadel 75%
  (2025 and 2024), Northeastern Tech 81.5% (2025). **Accreditation conflicts:** Francis Marion's 2026-27 catalog says ACEN, the board roster
  says CCNE; USC's nurse-midwifery page says both "preaccredited" by ACME and "the state's only accredited" program; Coker's programs hold
  NLN CNEA pre-accreditation (to Feb 28, 2027); Coastal Carolina states ACEN "Continuing Accreditation with Conditions"; Northeastern and
  Williamsburg Tech list no national nursing accreditation (matches the roster). **Conflicting school pages** are noted on the cards (Anderson
  graduate GPA 3.2 vs deadlines May 31/March 15; Coker RN-BSN GPA 3.0 vs 2.5; Charleston Southern TEAS vs Kaplan; York and TCL application
  windows; Piedmont 36 vs 32 seats; Aiken Tech PSY 203). **Blocked sites:** fmarion.edu (Francis Marion facts from its catalog PDF),
  tridenttech.edu, catalog.cctech.edu, catalog.ciu.edu, newberry.edu pages, bju.edu nursing page, several catalogs.

## Virginia (added 2026-12-12)

**50 schools / 153 programs / 71 agreements** in `data/schools/va.js` (verified 2026-12-12 from each school's own site by six parallel
research agents), with structured admissions for every program. One wave: pre-licensure programs, RN-to-BSNs and graduate APRN programs.

- **Roster:** Virginia Board of Nursing "RN/PN Education Programs" search (dhp.virginia.gov/Boards/Nursing/EducationPrograms/ProspectiveStudents/
  RNPNEducation/, read 2026-12-12 by degree type: 43 ADN rows, 39 BSN rows, 5 pre-licensure master's rows, each with its NCSBN program code and
  approval status: Current Active, Initial or Conditional). The page has no "revised" date. Graduate APRN programs aren't on the roster; they come
  from each school's own site (COA/ACME status as the school states it).
- **NCLEX-RN:** the board's "NCLEX Pass Rates for the Past 5 Years" spreadsheets on its Testing Pass Rates page: Associate Degree (ADN_PastFiveYears.xls,
  calendar 2022-2025, 2026 column empty) and Baccalaureate (BSN_Past5.xls, calendar 2021-2025; it also carries the pre-licensure master's rows), passed
  and tested counts by NCSBN program code. The spreadsheets don't say "first-time"; the board's matching current-year NCSBN reports (Report 4) count
  first-time candidates, and the cards say so. **Cross-check:** the tables print no state total, so every row's printed percentage was checked against
  passed/tested instead. Three cells disagree: Blue Ridge 2022 (38 passed of "35"; not shown), Bryant & Stratton Richmond 2023 (excluded) and **George
  Mason BSN 2023 (87/103 = 84.5% vs printed 83.65%; the card uses the counts)**. Cards show 2023-2025 with counts. Southside Virginia CC is shown by
  campus (Christanna, John H. Daniel, South Boston: the board reports each site); Radford's BSN by campus (Radford, Roanoke) and its Roanoke
  accelerated BSN on its own row; GMU, Liberty and Marymount BSN and accelerated BSN, Averett Danville (BSN) and Norfolk (ABSN), UVA's CNL master's
  and Sentara's Master's Entry have their own rows; other schools' tracks share one figure. New, no graduates tested yet: Riverside BSN (incl. its
  LPN track), Bon Secours, GWU and VCU master's entry programs.
- **Scope and exclusions:** excluded as private for-profit (College Scorecard ownership): **ECPI University** (5 ADN, 3 BSN sites), **Eastern Virginia
  Career College** (Fredericksburg, Glen Allen), **Fortis** (Norfolk), **Galen** (Richmond, Roanoke, ADN and LPN bridges), **Standard Healthcare Services
  College** (LPN-to-ADN), **American National University** (Salem BSN, Initial), **Arizona College of Nursing** (Falls Church, Chesapeake, Arlington),
  **Chamberlain** (Tysons Corner, Conditional) and **South University** (Glen Allen, Virginia Beach). **Bryant & Stratton** (Hampton, Richmond, Virginia
  Beach ADNs) is left out pending the owner's ownership decision, as in Ohio (Scorecard now lists it as nonprofit; Wisconsin excluded it as
  for-profit). **Saint Michael College of Allied Health** (Alexandria ADN) isn't on College Scorecard, so its ownership is unconfirmed: left out.
  **George Washington University** (a DC private nonprofit) is included because the Virginia board lists its Ashburn BSN and new Master's Entry; its
  cards say it is based in DC. Not recorded: **Centra's Transition program** (Initial; centrahealth.com blocked automated reading, so who it admits
  couldn't be confirmed), Mountain Empire's LPN track and Centra's RN-BSN (seen only in search excerpts), **Wytheville's LPN-RN bridge** (not accepting
  applications until Fall 2027), **Laurel Ridge's LPN advanced placement** (not taking 2027 applications), **GMU's adult-gerontology BSN-to-DNP**
  (admissions suspended), **GWU's AGACNP** (not accepting applications), **Marymount's RN-to-BSN** ("not accepting applications"), **Averett's MSN/FNP**
  (teach-out), Hampton's MSN FNP (couldn't confirm it still enrolls), Emory & Henry's MSN (pending SACSCOC approval), Longwood's RN-to-BSN (stopped
  admitting July 2023), EMU's RN-to-BS (runs from its Lancaster, PA site), Reynolds's old evening/weekend LPN-to-ADN code (no testers, not on its
  site), post-master's certificates, PhDs and leadership/education tracks.
- **Programs:** 22 VCCS community colleges (ADNs; 18 LPN bridges and Tidewater's paramedic/RT-to-RN), the hospital colleges (Riverside AAS and new
  BSN, Southside College of Health Sciences, Bon Secours BSN and DE-MSN, Sentara College of Health Sciences of Batten University BSN and Master's
  Entry, Centra ADN), public universities (UVA BSN, 2-year transfer BSN, CNL master's, RN-BSN, BSN-to-DNP AGACNP/FNP/NNP/PNP acute and primary/PMHNP,
  CNS; VCU BSN, new entry MSN, RN-BS, DNP FNP/AGACNP/PMHNP, nurse anesthesia; GMU BSN, ABSN, RN-BSN, FNP, PMHNP; ODU BSN, RN-BSN, MSN FNP/NNP/PNP/PMHNP/
  CNS, midwifery with Shenandoah, nurse anesthesia; Norfolk State; JMU BSN, Fast Flex BSN, RN-BSN, MSN/DNP FNP and AGPCNP, PMHNP and midwifery with
  Shenandoah; Longwood; Radford BSN at Radford and Roanoke, Roanoke ABSN, RN-BSN, FNP, PMHNP; UVA Wise; Virginia State RN-to-BSN) and private
  nonprofits (Liberty, Shenandoah incl. nurse-midwifery, Marymount, Hampton, Eastern Mennonite incl. LPN-to-BSN, Emory & Henry, Lynchburg, Averett,
  Ferrum, Randolph-Macon, GWU, and graduate/RN-BSN-only Mary Baldwin (nurse anesthesia), Bluefield and Regent). UVA's 2-year transfer program is stored
  as a BSN (it is not a second-degree program); JMU's Fast Flex is a BSN for the same reason.
- **Agreements (71):** ODU's concurrent-enrollment list (21 Virginia partners), UVA's guaranteed RN-BSN admission for VCCS nursing graduates (applied to
  every VCCS college; UVA's page names the system, not each college, and its Richmond RN-BSN site runs only through the Fall 2027 cohort), VCU's
  RN-to-B.S. co-enrollment (Brightpoint, Reynolds, Rappahannock, Southside Virginia), the colleges' own RN-to-BSN agreement pages (Blue Ridge, Germanna,
  NOVA, PVCC, Tidewater, Camp, Wytheville, Mountain Gateway, Virginia Western, VPCC, Southside Virginia), GWU's NOVA guarantee, and internal pathways
  (Riverside, Mary Baldwin, Bluefield). Radford's 2025 VCCS guaranteed-admission agreement names no colleges and is a note on its RN-BSN card.
- **Nurse Licensure Compact:** Virginia **is** a member (board's Nurse Licensure Compact page: the enhanced compact took effect Jan 19, 2018). Added
  `VA` to `NLC`.
- **Admissions:** 137 of 153 programs filled; 16 "couldn't be checked" placeholders: **Mountain Empire ADN** (site certificate error, catalog 403),
  **Mountain Gateway ADN** (packets on app.box.com don't load; catalog 403), **Camp's traditional ADN** (packet not linked), **Centra ADN** (403), **VCU**
  entry MSN, RN-BS and DNP FNP/AGACNP/PMHNP (the VCU Bulletin, where the criteria live, refused connections), **ODU** RN-BSN, PMHNP, midwifery and CNS
  (catalog refused connections), **Norfolk State BSN**, **JMU RN-BSN** and **UVA Wise BSN** (course lists only in catalogs that couldn't be read).
  Mountain Empire's and Centra's program cards rest only on the board roster (school facts seen only in search-engine summaries were not used).
- **Spot check (2026-12-12):** Tidewater ADN (4 semesters / 64 credits, Dec 15-Feb 15 and June 15-Aug 15 windows, 2.5 curriculum GPA, BIO 141/ENG
  111/PSY 230/MTH 154/SDV 101 with C, sciences within 6 years, TEAS twice per cycle and under 2 years old, service-region priority, ACEN continuing,
  $177 per credit in-state 2026-27) matched the program page, tuition page and the December 2026 admissions booklet. JMU traditional BSN (3.0
  prerequisite GPA, prerequisites with C-, 36 credits and a JMU semester to apply, 48 before entry, no exam, Dec 1 / July 1, 113 per term, competitive,
  CCNE) matched; noted: only one of BIO 270/290 is needed to apply (the other before entry; the admissions rows mark the timing "see text"), and the CCNE
  citation (BSN overview page) was added to the card. ODU nurse anesthesia DNP (36 months from May, 3.0 GPA, B-or-better prerequisites with chemistry
  and statistics within 10 years, GRE, two years of critical care, CCRN, cohorts of 30, July 15 deadline vs rolling/Sept 1 priority on the application
  page, COA through Fall 2034, no tuition on the page) matched.
- **Tuition:** `VA.tuition` covers 46 schools (College Scorecard 2025-26). Matched by hand: UVA (234076; the name match picked a for-profit), Hampton
  (232265) and Camp (233037). Left out: GWU (a DC school), Southside College of Health Sciences, Bon Secours and Sentara (Scorecard has no tuition
  figure). VCCS colleges charge one statewide in-state rate, so they're labeled in-state.
- **Known gaps / owner attention:** **Closing or paused:** UVA's CNL master's (direct entry) expects summer 2027 to be its final cohort (none planned for
  2028; a redesigned program may start in 2029); UVA's Richmond RN-BSN site ends after the Fall 2027 cohort; Wytheville's ADN page says 2026-27
  application requests are no longer being accepted (its grid still lists a March 2027 deadline). **Board approval status:** Mountain Gateway ADN,
  Paul D. Camp ADN, Averett Danville BSN, Ferrum BSN and Hampton BSN are on **Conditional** approval (the roster's word; Camp's and Averett's own pages say
  full approval; Hampton's page says both). **Accreditation:** New River's ADN is only an ACEN candidate (candidacy to Dec 31, 2026); Norfolk State BSN
  holds ACEN "Continuing Accreditation with Conditions"; GWU's nurse-midwifery is ACME pre-accredited; ODU's midwifery is delivered with Shenandoah (ACME
  accreditation is Shenandoah's). **Low board pass rates (2025):** Hampton BSN 52.9% (17 tested), Averett Danville 68.4%, Mountain Gateway 72.7%, GMU BSN
  73.9%, Marymount ABSN 73.7% and BSN 78.7%, New River 74.1%, Camp 75.8%, PVCC 77.6%, UVA Wise 79.2%. **Conflicting school pages** are on the cards
  (VPCC grades/GPA/TEAS between web pages and handbook, Danville TEAS 65% vs 75%, JMU FNP/AGPCNP GPA 2.8 vs 3.0, Tidewater paramedic window, ODU CRNA
  deadline, Sentara prerequisite timing, Averett ABSN grades, Bluefield PMHNP tuition). Hampton's BSN minimums come from a 2018 application packet its
  current page still links to; Radford's prerequisite list from its October 2024 application form. **Blocked sites:** centrahealth.com, mecc.edu,
  marymount.edu (2026-27 online catalog used), the VCU Bulletin and the JMU, Radford, GMU, ODU, NSU, UVA Wise, Reynolds, Laurel Ridge, Rappahannock and
  several other community-college catalogs.

## Pennsylvania wave 1 — public institutions, private two-year colleges and hospital diploma schools (added 2026-12-12)

**39 schools / 74 programs / 38 agreements** in `data/schools/pa.js` (verified 2026-12-12 from each school's own site by seven parallel
research agents), with structured admissions for every program (70 filled, 4 "couldn't be checked" placeholders). Pennsylvania is very
large (83 public/nonprofit schools on the board roster), so it is split like Florida: **wave 1** = public community colleges and universities,
the private two-year colleges and the hospital RN diploma schools, with their RN-to-BSNs; **wave 2** = private nonprofit universities (Drexel,
Jefferson, Penn, Villanova, Duquesne, Carlow, La Roche, Gannon, Mercyhurst, Mount Aloysius, Saint Joseph's, Harcum and the rest);
**wave 3** = graduate APRN programs.

- **Roster:** Pennsylvania State Board of Nursing, "Board Approved Professional Nursing Programs" (board-approved-rn-programs.pdf on the
  board's Nursing Education Programs page, pa.gov/agencies/dos/.../nursing/nursing-education-programs; "Updated 10/20/26"; 96 programs: 28
  associate degree, 49 baccalaureate, 14 RN diploma, 5 entry-level master's), with each program's approval status (Full, Initial, Provisional)
  and secondary sites.
- **NCLEX-RN:** the board's "2024-2025 NCLEX-RN 5 year spreadsheet" (same page): first-time test takers per program, years running October 1
  to September 30 (2020-21 to 2024-25), with tested/passed counts. Cards show the last three years, labeled by the year they end (2025 =
  Oct 2024-Sep 2025). Every row's printed percentage was checked against its counts. **Cross-check:** the 85 program rows add up to 7,757
  tested / 7,013 passed for 2024-25 against the board's PA Total of 7,797 / 7,051 (0.5% short). Earlier years differ more (2020-21: 7,951 vs
  8,467), which fits programs that have since closed being dropped from the rows but kept in the totals. Board rows are one per school and
  degree (Penn State, Pitt, CCAC and HACC report one figure for all campuses; Commonwealth University and PennWest rows are labeled
  Bloomsburg and Clarion but cover the merged universities). New, no testers yet: Slippery Rock's BSN (Initial approval, first cohort Fall 2026)
  and Penn College's RN Bridge (replacing its LPN-to-RN).
- **Scope and exclusions:** excluded as private for-profit (College Navigator / College Scorecard): **Conemaugh School of Nursing** (DLP
  Conemaugh Memorial Medical Center, Duke LifePoint), **Roxborough Memorial Hospital School of Nursing**, **Jersey College** (Jenkintown,
  Scranton, York) and **South College** (Cranberry Township ADN and BSN). **Meadville Medical Center Institute for Healthcare Professionals**
  (Initial approval) left out: not on College Navigator and its site doesn't say whether it is nonprofit (ownership unconfirmed). **Harcum
  College** moved to wave 2 (its whole site returned HTTP 402 to automated reading; ownership not yet checked). **Kutztown** has no nursing
  program on its current site (not recorded). Not recorded: Penn State's Fayette and Mont Alto sites (closing after spring 2027, no new
  students since fall 2025); agreements on Penn State's closing New Kensington, Fayette and Shenango campuses (CCAC 2015, Beaver 2024,
  Westmoreland 2016, Citizens 2015); Montgomery's 2017 Penn State Abington agreement (current status unconfirmed); partnerships with private
  universities (listed for wave 2); LPN-only programs. Pitt's School of Nursing and Temple have no RN-to-BSN; IUP's site shows none.
- **Programs:** 13 county community colleges (ADNs; Bucks, Montgomery, Northampton, Lehigh Carbon, HACC, Luzerne, CCAC, Beaver, Butler,
  Westmoreland LPN bridges; Community College of Philadelphia's post-baccalaureate and advanced-placement ADN options), Allegany College of
  Maryland's Bedford County campus in Everett (a Maryland college the PA board lists; classes start in odd-year falls), Lackawanna College
  (ASN, RN-BSN), Geisinger College (ADN at Lewistown; first Scranton cohort August 2027), Penn College (ADN day and part-time, RN Bridge, BSN,
  RN-BSN), Pitt-Bradford (ASN at Bradford and Titusville, LPN option, RN-BSN), the state-system universities (Commonwealth ASN incl. LPN-to-RN,
  BSN at Bloomsburg and Mansfield, RN-BSN; PennWest ASN and BSN at Clarion and Edinboro, RN-BSN; IUP BSN and LPN-to-BS; ESU; West Chester BSN,
  "M.S. in Nursing with Accelerated B.S.N." recorded as an accelerated BSN, RN-BSN; Slippery Rock new BSN and RN-BSN; Millersville RN-BSN),
  Penn State (BSN, second-degree BSN at Altoona, Harrisburg and Behrend, World Campus RN-BSN), Pitt (BSN at Pittsburgh, Greensburg,
  Johnstown; accelerated BSN), Temple (BSN, accelerated BSN), and 12 hospital diploma schools (AHN's Citizens and Western Pennsylvania
  Hospital schools; UPMC Mercy incl. Altoona, Shadyside incl. Harrisburg, St. Margaret, Jameson incl. Hamot, Washington; Heritage Valley,
  McCloskey (LVHN/Jefferson), St. Luke's, Reading Hospital).
- **Board approval flags shown in notes:** Temple BSN, Heritage Valley and McCloskey on **Provisional** approval; Slippery Rock BSN on
  Initial approval. Northampton's own page says "provisional approval" but the roster lists Full (noted, check with the school).
- **Agreements (38):** 4 internal (Commonwealth, PennWest, Penn College, Pitt-Bradford ADN to their own RN-BSN) and 34 articulations, mostly
  Slippery Rock's 3+1 and diploma articulations (CCAC, Beaver, Butler, Westmoreland, Montgomery, Bucks, Heritage Valley, West Penn and four
  UPMC schools), West Chester concurrent/transfer agreements (Bucks, Delaware County, Montgomery), Millersville (Bucks, Philadelphia, Reading,
  HACC concurrent enrollment), Commonwealth (Reading, Northampton, Lehigh Carbon, Butler, Luzerne), ESU (Bucks, Northampton, Luzerne's 2005
  agreement, flagged), PennWest (Beaver, Westmoreland, Heritage Valley, West Penn) and Penn State World Campus/Abington (Bucks, Northampton,
  McCloskey).
- **Known gaps:** blocked sites: **Penn State** (nursing.psu.edu and campus sites 403, bulletin refused connections: BSN campus list taken
  from the board roster, no admission criteria or cost; BSN and second-degree BSN admissions are placeholders), **Geisinger College**
  (admissions behind a Radware bot-check: placeholder), **Reading Hospital** (Tower Health 403: roster-only record and placeholder), AHN
  school pages (only their PDFs could be read, so no deadlines), Butler's catalog, ESU and West Chester catalogs. Delaware County CC posts only
  its Fall 2025 admission packet (recorded with a "may be out of date" note). Conflicts kept in notes: Westmoreland deadlines (checklist vs
  catalog), Luzerne TEAS 58.7% vs 60%, Heritage Valley TEAS 62% vs 65%, Philadelphia advanced-placement deadline May 15 vs May 31, Penn
  College RN Bridge first cohort (catalog August 2027 vs program page Fall 2028).
- **Spot check (2026-12-12):** HACC ADN against its RN-Adm.pdf (revised Aug 4, 2026): TEAS 70 valid 3 years, 2.5 GPA, BIOL 121 + AH 100 +
  second science with C or better, 105-point scale, Jan 15-Mar 9 and Apr 1-May 8, 2027 windows: all match. Temple accelerated BSN: 3.0 GPA,
  six prerequisites with C or better and a 10-year limit, March 1 NursingCAS deadline, 16 months / 63 credits, CCNE, no tuition on the page:
  all match. Millersville RN-BSN: 2.0 GPA, rolling admission with six starts, $347 per credit 2026-27, NLN CNEA: match; the statistics course
  is 3 or 4 credits (fixed in the length text).
- **Tuition:** College Scorecard 2025-26 for 33 schools (community colleges labeled in-district: their sponsoring-district rate). Penn State,
  Pitt and Temple use their main-campus figure. Left out: Geisinger College (Scorecard lists only its medical school unit), Allegany (a
  Maryland college; Everett students pay its Bedford/Fulton/Somerset rate, shown on the program card), Citizens, McCloskey and St. Luke's (no
  2025-26 tuition on Scorecard).
- **NLC:** Pennsylvania fully implemented the Nurse Licensure Compact on July 7, 2025 (board NLC page); added to `NLC`.

## Pennsylvania wave 2 — private nonprofit universities (added 2026-12-12)

**40 more schools / 100 more programs / 27 more agreements**, so Pennsylvania is now **79 schools / 174 programs / 65 agreements** (verified
2026-12-12 by six parallel research agents, each school's own site only), with structured admissions for every new program (93 filled, 7
"couldn't be checked" placeholders). Same roster (board "Board Approved Professional Nursing Programs", updated 10/20/26) and NCLEX method
(board five-year table, first-time, Oct-Sep years, counts) as wave 1. **Wave 3 (graduate APRN programs) is still to come.**

- **Included (all private nonprofit per College Scorecard, ownership 2):** Drexel (BSN, ACE accelerated BSN, online RN-BSN), Penn (BSN; Master of
  Professional Nursing = the roster's entry-level master's, Initial approval), Villanova (BSN; accelerated Express/Flex), Thomas Jefferson
  (BSN, two ABSN+ tracks, online RN-BSN; one board figure for all sites), La Salle (BSN and ACHIEVE part-time evening/weekend BSN; board
  **Provisional**), Saint Joseph's University's Lancaster campus (former Pennsylvania College of Health Sciences: ASN, LPN-to-ASN, BSN, online
  RN-BSN), Holy Family (BSN, three second-degree tracks, RN-BSN), Widener (BSN, ABSN), Neumann (BSN), Immaculata (BSN, ABSN, LPN-to-BSN,
  RN-BSN), Gwynedd Mercy (BSN, ABSN, weekend second-degree BSN, Direct-Entry MSN, online RN-BSN), Eastern (BSN; new Direct-Entry MSN, Initial
  approval), Chestnut Hill (new BSN and ABSN, Initial approval), **Harcum College** (ADN; nonprofit per Scorecard; its site still returned HTTP
  402, so the card shows roster and board facts only), DeSales (BSN, evening/weekend BSN, ABSN), Cedar Crest (BSN, ABSN, RN-BSN), Moravian (BSN,
  ABSN, RN-BSN), Alvernia (BSN, online RN-BSN), Marywood (BSN, LPN-to-BSN, RN-BSN), King's College (hybrid ABSN, RN-BSN; its four-year
  students start through Luzerne County CC), Scranton (BSN), Wilkes (BSN, ABSN, LPN-to-BSN), Messiah (BSN), Lebanon Valley (BSN; first class
  graduated May 2026, no board row yet), York College (BSN, ABSN, RN-BSN), Wilson (BSN, LPN-to-BSN, RN-BSN), Duquesne (BSN, second-degree BSN),
  Carlow (BSN, ABSN, RN-BSN), La Roche (Direct Entry MSN = the roster's entry-level master's), Robert Morris (BSN, second-degree BSN), Chatham
  (RN-BSN only; not on the pre-licensure roster), Waynesburg (BSN, LPN-to-BSN, second-degree BSN, RN-BSN), Seton Hill (BSN, ABSN, RN-BSN), Saint
  Vincent (new BSN and Direct-Entry MSN/CNL, Initial approval), Saint Francis (BSN, second-degree BSN), Mount Aloysius (ASN, Medical Provider
  to RN bridge for LPNs/paramedics, BSN, second-degree BSN, RN-BSN), Juniata (new BSN, Initial approval), Thiel (new BSN, Initial approval),
  Gannon (BSN, board **Provisional**; online RN-BSN) and Mercyhurst (ASN, LPN-to-ASN, BSN, RN-BSN; ASN and BSN board **Provisional**).
- **NCLEX-RN:** 39 more board rows mapped (one per school and degree; Gwynedd Mercy's and La Roche's DEMSN rows go on those programs; King's
  BSN row on its ABSN). Three rows print a percentage that differs slightly from their own counts (Drexel BSN 2024: 337/343 = 98.25% vs
  98.28% printed; Gwynedd Mercy BSN 2023: 224/245 = 91.43% vs 91.39%; Waynesburg BSN 2024: 53/55 = 96.36% vs 96.39%); cards use the
  counts. New programs with no testers yet: Chestnut Hill, Juniata, Saint Vincent, Thiel. Lebanon Valley, Penn's and Eastern's entry-level
  master's have no board row ("check with the school").
- **Not recorded / excluded:** **Misericordia University** (on the roster; every misericordia.edu page returned 403 to automated reading:
  no records, retry in a later run). Saint Joseph's Philadelphia (Hawk Hill) BSN (started fall 2024; the roster lists SJU's BSN only at
  Lancaster; owner to decide). Elizabethtown College (no current evidence its online RN-BSN is admitting; catalog 403). Programs the schools
  say are closed or not admitting: Duquesne RN-BSN, La Roche RN-BSN, Robert Morris RN-BSN, La Salle RN-BSN, Villanova online RN-BSN (ended
  2021), Drexel RN-BSN-MSN and NACT, Eastern second-degree BSN, Scranton RN-BSN and LPN-BSN ("under curriculum revision"), DeSales RN-BSN
  (closed 2019). Not confirmed as current: Widener RN-BSN (page 403, missing from listings), Messiah RN-BSN (only a 2022 news release), Saint
  Francis RN-BSN (not on current pages). Graduate APRN programs are wave 3.
- **Agreements (27):** 3 internal (Saint Joseph's, Mount Aloysius and Mercyhurst ASN to their own RN-BSN) and 24 articulations into private
  RN-BSNs: Carlow joint admission (Butler, CCAC, Beaver, HACC, Northampton, Westmoreland), Waynesburg automatic admission (Butler, CCAC, Beaver,
  Westmoreland, UPMC Mercy, Shadyside and St. Margaret), Alvernia (Reading Hospital, McCloskey, Reading Area CC, Lehigh Carbon, Delaware County),
  Moravian (St. Luke's), King's 1-2-1 (Luzerne), Seton Hill (Westmoreland), York (HACC), Drexel (Delaware County concurrent enrollment) and
  Chatham's Pathways to Nursing (UPMC Shadyside).
- **Known gaps:** Jefferson's admissions sections load by script and its catalog returned 403 (BSN and both ABSN+ admissions are placeholders;
  RN-BSN partly filled). La Salle's catalog refused connections (ACHIEVE admissions placeholder; BSN GPA from the transfer page only). Eastern's
  Direct-Entry MSN pages returned 403 (record from the roster and tuition page; admissions placeholder). Juniata and Harcum sites blocked
  (placeholders). Waynesburg, Seton Hill, Scranton, York, Alvernia and Saint Francis catalogs returned 403 (program pages used). Values seen
  only in search-result excerpts were removed in review (La Salle GPA, Juniata, Harcum, Eastern, Mount Aloysius catalog figures, King's,
  Waynesburg, Alvernia). Conflicts kept in notes: Immaculata ABSN credits/cost and recency, Chestnut Hill TEAS level and ABSN cost, Saint
  Vincent GPA and grade rules (site vs catalog), Thiel accreditation status (catalog vs department page), Mount Aloysius ABSN length and the
  Medical Provider to RN page, Wilson RN-BSN GPA, King's ABSN page vs handbook, Drexel ACE prerequisite dates, Carlow A&P time limit; Saint
  Vincent, Gannon and Mercyhurst say "approved" while the roster says Initial/Provisional.
- **Spot check (2026-12-12):** Mercyhurst ASN against its program page and nursing programs chart: 5 or 8 semesters / 68 credits, 2.5 GPA,
  TEAS 66%, $618 per credit, NLN CNEA, 16 high-school units: all match. Duquesne second-degree BSN: 12/16/20-month tracks, 67 credits, 3.0
  GPA, prerequisites with C (A&P within 5 years, the rest within 10), June 1 deadline (no year printed; fixed), $22,914 / $17,188 per
  semester 2026-27, CCNE: match. Alvernia online RN-BSN: 100% online, 12-15 months, $405 per credit, CCNE: match; "rolling admission" and
  "up to 90 transfer credits" were not on the page (removed); its 2.5 GPA is a progression rule, not an admission minimum.
- **Tuition:** College Scorecard 2025-26 for all 40 new schools (73 in Pennsylvania). Saint Joseph's uses its Lancaster unit (442356); the
  other universities their main campus.

## Pennsylvania wave 3 — graduate APRN programs (added 2026-12-12)

Pennsylvania now totals **79 schools / 284 programs / 65 agreements**. Wave 3 added **110 graduate APRN programs at 28 schools already on
the site** (no new schools; verified 2026-12-12 from each school's own site by six parallel research agents; merged into the wave-1/2 file
with the same rules as build_state.py: graduate programs are open entry and carry no NCLEX figure; earlier records, pass rates, admissions
and tuition are unchanged). By credential: FNP 31, AGACNP 15, PMHNP 15, CRNA 15, AGPCNP 11, PNP 8, WHNP 5, NNP 4, CNS 4, CNM 2.

- **Roster:** the PA State Board of Nursing's "Board Approved Certified Registered Nurse Practitioner Programs" (board-approved-crnp-programs.pdf
  on the board's Nursing Education Programs page; revised October 14, 2026; 118 programs), cross-checked with COA's List of Accredited
  Educational Programs (current status as of December 1, 2026) and the schools' own midwifery pages (ACME). Every program was confirmed on
  the school's own site; board entries marked "Not currently accepting applications" or certificate-only were not recorded. CNS programs
  are not on the board's CRNP list (the board approves NP programs only); DeSales, Widener and West Chester CNS tracks come from the schools.
- **Programs by school:** Jefferson 16 (MSN and online post-baccalaureate DNP in AGACNP, AGPCNP, FNP, NNP, pediatric primary care, PMHNP, WHNP;
  nurse anesthesia DNP; MS in Midwifery, ACME, which also admits non-nurses), Penn 10 (hybrid MSN AGACNP, AGPCNP, FNP, NNP, pediatric acute and
  primary care, PMHNP, WHNP; nurse-midwifery MSN, ACME; nurse anesthesia BSN-DNP), Drexel 10 (online MSN AGACNP, AGPCNP, FNP, FNP with
  emergency specialization, pediatric acute, primary and dual, PMHNP, WHNP; nurse anesthesia DNP), DeSales 8 (MSN and BSN-DNP FNP, AGACNP,
  PMHNP; BSN-DNP CNS; St. Luke's/DeSales nurse anesthesia), Widener 6 (MSN and BSN-DNP FNP, AGACNP, CNS), Villanova 5, Pitt 5 (new hybrid MSN
  AGACNP, FNP, PMHNP; NNP MSN; nurse anesthesia BSN-DNP), Cedar Crest 5, Duquesne 4, Scranton 4, York 4 (online MSN AGPCNP, FNP, PMHNP;
  WellSpan/York nurse anesthesia), Carlow 3, Commonwealth 3 (online MSN AGPCNP, FNP; Geisinger/Commonwealth nurse anesthesia at Danville,
  Pennsylvania residents only), La Salle 3, Moravian 3, Neumann 3, Wilkes 3, Gannon 2 (online MSN FNP; UPMC Hamot nurse anesthesia), Messiah 2,
  Saint Joseph's 2, Temple 2 (post-BSN DNP AGPCNP and FNP), La Roche 1 (DNAP), Saint Vincent 1 (Independence Health System School of
  Anesthesia DNAP), Millersville 1 (NLN CNEA), PennWest 1 (ACEN), Saint Francis 1, Immaculata 1, West Chester 1 (online AG-CNS MSN).
- **Not recorded (closed, paused or not admitting; flagged for the owner):** Pitt's BSN-to-DNP NP tracks ("no longer accepting applications";
  Pitt moved to the hybrid MSN) and its DNP CNS; Robert Morris BSN-to-DNP FNP and PMHNP ("not currently accepting new enrollment"); La Salle
  AGPCNP MSN ("not currently accepting applications"); Gwynedd Mercy AGPCNP, Family Health and PNP (board: not accepting; no NP program on its
  current site); the Einstein Montgomery/La Salle (Tornetta) nurse anesthesia program (COA: voluntary closure 12/31/2026) and the Allegheny
  School of Anesthesia (COA: voluntary closure 8/31/2026). Post-master's certificates and DNPs, education/leadership MSNs and PhDs are out
  of scope (La Roche's FNP is certificate-only).
- **Blocked:** **Penn State** (nursing.psu.edu, worldcampus.psu.edu and gradschool.psu.edu 403; bulletins refused connections): its
  board-listed BSN-DNP AGACNP, AGPCNP, FNP and PMHNP and the Hershey nurse anesthesia DNP (on COA's list) could not be confirmed and are not on
  the site. **Misericordia** (board-listed AGPCNP and FNP MSN and BSN-DNP tracks) is still not on the site (misericordia.edu 403).
- **Flagged for the owner:** Holy Family University's own site shows an MSN FNP track with an Apply link, but Holy Family is not on the
  board's CRNP list (not recorded). Alvernia's older resources page mentions an FNP specialization; its current MSN page lists none.
  PennWest's tuition page lists a "Doctoral Nurse Practitioner" rate, but the board lists no PennWest BSN-DNP (not recorded). Drexel's
  pediatric dual (primary/acute) and FNP-with-emergency tracks are separate Drexel programs not named separately on the board's list.
- **Known gaps:** Jefferson's admission-requirement sections load by script and its catalog returned 403, so its 16 admissions records are
  mostly "not published". Pitt's tuition site returned 403 (no cost on Pitt records). Temple's tuition schedule has no nursing row (cost left
  blank; the public-health rate is quoted in the note). West Chester's tuition and the Penn and Drexel nurse anesthesia totals are not
  recorded. Catalogs returned 403 or refused connections at Penn, Drexel, Jefferson, La Salle, Temple, Saint Joseph's, DeSales, York, Wilkes,
  Scranton, Saint Francis and West Chester (program pages used instead).
- **Conflicts on schools' own pages (in each card's notes, "check with the school"):** Jefferson MSN credits (36-42 vs 45) and anesthesia cost
  (2025-26 vs 2026-27 figures), Drexel nurse anesthesia start term vs deadline and AGACNP experience rule, DeSales nurse anesthesia
  accreditation dates (school vs COA), Widener campuses (board: Chester and Harrisburg; school pages: Chester), Immaculata GPA ("preferred" vs
  minimum), Moravian deadlines, Cedar Crest anesthesia cost table labels, Neumann's tuition row ("Nursing"), Messiah credits, Millersville
  references, Commonwealth RN-experience rule and anesthesia application dates, York anesthesia deadline, Scranton PMHNP DNP deadline and
  format, Gannon anesthesia statistics course, Pitt anesthesia deadline year, Temple credits (68 vs 77, the latter only in a search result).
- **Spot check (2026-12-12, against the cited pages):** Commonwealth MSN FNP (50 credits, six semesters full-time, 100% online, 3.0 GPA, no
  GRE, rolling admission two weeks before spring/summer/fall terms, CCNE, RN-experience conflict between the application list and the FAQ:
  match; the $557 rate is the tuition page's "Graduate Online" in-state rate, so the cost basis on both Commonwealth NP records was
  corrected and now names the $1,000 clinical fee per semester). Cedar Crest nurse anesthesia DNP (36 months, first two semesters online,
  GPA above 3.2, no GRE, one year of US ICU experience, CCRN, A&P I-II, chemistry and nursing research with B or better, 25 admitted a year,
  interview, apply by May 1, 2027 for Fall 2028, $1,319 per credit 2026-27, COA and CCNE: match). Saint Francis MSN FNP (48 credits, $625 per
  credit 2026-27, online with an orientation day and two residency days, 3.0 BSN GPA, statistics and physical assessment, one year of RN
  experience before clinical courses, essay, two references, interview, rolling spring/summer/fall starts, CCNE: match; "No GRE or GMAT
  required" added to the admissions record).
- **Admissions:** 110 records, all filled (Jefferson's mostly "not published"). Pennsylvania now has 284 admissions records (273 filled,
  11 "couldn't be checked" placeholders from waves 1-2).
- **Tuition:** `PA.tuition` unchanged (73 schools).

## Maryland (added 2026-12-13)

**30 schools / 74 programs / 53 agreements** in `data/schools/md.js` (verified 2026-12-13 from each school's own site by five parallel research
agents), with structured admissions for every program. One wave: pre-licensure programs, RN-to-BSNs and graduate APRN programs.

- **Roster:** Maryland Board of Nursing "Registered Nursing Programs" page (health.maryland.gov/mbon/Pages/rn-programs.aspx, updated 06/08/2026):
  15 Associate Degree programs, 13 Baccalaureate programs (Universidad Ana G. Méndez's Capital Campus is marked CLOSED), BSN Completion (all the BSN
  schools plus UMGC) and 3 Master's Entry programs (Johns Hopkins, Towson, UMSON). The board's Nursing Education Programs page (updated 9/25/2026)
  lists **Coppin State University** on **conditional approval** (NCLEX pass rates below the required rate two years running) and **Baltimore City
  Community College** under "Non-Compliance to the Code of Maryland Regulations"; both cards say so. Graduate APRN programs aren't on the roster;
  they come from each school's own site.
- **NCLEX-RN:** the board's yearly "NCLEX-RN 1st Time Candidate Performance for Maryland Schools" PDFs (education-nclex-stats.aspx), **fiscal years
  July 1-June 30** stored as "2025-26" etc.: nclex-rn-stats-fy2026.pdf (July 2025-June 2026; its title misprints "FY 2025" but the dates are right),
  fy2025 (July 2024-June 2025) and fy2024 (July 2023-June 2024; a scanned image, read by eye). First-time testers and number passing by program.
  **Cross-check:** for all three years the BSN, Direct Entry MSN and Associate Degree rows add up exactly to the board's printed subtotals and the
  "All Maryland RN Programs" total (2025-26: 2,987 tested / 2,595 passed; 2024-25: 2,841 / 2,564; 2023-24: 2,876 / 2,697). The FY2026 text has
  footnote digits glued to some names ("Coppin State University 2 43 30"); each such row was checked against its printed percentage. CCBC is
  reported as "Essex/Dundalk" from 2024-25 and as Catonsville/Essex and Dundalk in 2023-24 (three campus rows on its card). Frostburg's LPN-to-BSN
  has its own board row; its traditional BSN first appears in 2024-25. Accelerated BSNs share their school's BSN figure. New, no graduates tested
  yet: **Loyola** (first class Fall 2025) and **McDaniel** (launched Fall 2024) BSNs. The board's required passing rate was 77.98% for 2025-26.
- **Scope and exclusions:** the board's RN roster lists no for-profit schools. Not recorded: **Bowie State's MSN/FNP** ("Beginning Fall 2026 ...
  currently not admitting new students"), **Bowie State's RN-to-BS** (offline for curriculum revision), **Hood's MSN AGPCNP** (pages 404; reported
  closed to 2026-27 applicants), **Frederick's Transition-to-RN** (catalog refused connections; status unconfirmed), Salisbury's MSN FNP option
  (no details published; its DNP FNP is recorded), Allegany's Bedford County (Everett, PA) site, post-master's certificates and education/leadership
  tracks. The Uniformed Services University (Bethesda; military-only graduate school) isn't on the board's roster and wasn't researched.
- **Programs:** 15 community colleges (ADNs; 13 LPN/paramedic bridges; Howard's 14-month accelerated ADN; Cecil's accelerated ADN for bachelor's
  holders), Bowie State, Coppin State (BSN, ABSN, RN-BSN, BSN-DNP FNP), Frostburg (BSN, LPN-to-BSN, RN-BSN, MSN FNP and PMHNP), Morgan State, Salisbury
  (BSN, second-degree BSN, RN-BSN, DNP FNP), Towson (BSN, RN-BSN, Entry-Level Master's), UMGC (RN-BSN), the University of Maryland School of Nursing
  (BSN in Baltimore and at Shady Grove, RN-BSN, MSN Entry-into-Nursing, DNP FNP/AGACNP/AGPCNP/NNP/PNP acute and primary/PMHNP/CNS and nurse
  anesthesia), Johns Hopkins (Master's Entry only, see gaps) and private nonprofits (Hood, Loyola, McDaniel, Notre Dame of Maryland incl. ABSN and
  MSN FNP/AGPCNP, Stevenson, Washington Adventist). No nurse-midwifery or women's health NP program was found open in Maryland.
- **Agreements (53):** UMSON's RN-to-BSN dual admission (its academic-partnerships page names all 15 ADN colleges), Frostburg's ATB dual enrollment
  (11 colleges), Towson's ATB (8), Stevenson's ATB (9), CCBC→Notre Dame of Maryland, CSM→UMGC. Several groups emitted the same partnerships; duplicates
  were dropped, keeping the university's own record.
- **Nurse Licensure Compact:** Maryland **is** a member (board NLC page: first state to join, 1999; enhanced compact from Jan 19, 2018). Added `MD`
  to `NLC`.
- **Admissions:** 68 of 74 programs filled; 6 "couldn't be checked" placeholders: **BCCC ADN** (bccc.edu 403), **Johns Hopkins Master's Entry**
  (nursing.jhu.edu 403), **Morgan State BSN** (course list only in its catalog, 403), **Coppin State ABSN** (page lists no prerequisites; couldn't
  confirm none), **Harford LPN-to-RN** and **PGCC Paramedic-to-RN** (course lists not published for those tracks). Retake rules that cap attempts but
  don't say which grade counts are stored as "see text".
- **Spot check (2026-12-13):** Frederick ADN (70-74 credits, 38-point rubric with A&P/micro grades 6-8 points, GPA and Frederick County/military
  points, TEAS bonus point at 58.7/69/69, Jan 1-Mar 1 and Aug 1-Oct 1 windows, sciences twice in 5 years, $140 in-county per credit Spring 2027, ACEN)
  matched the program and tuition pages; "continuing accreditation" wasn't on the page and was removed. Salisbury BSN (two-step admission via
  NursingCAS, the eight required courses, pathophysiology C, one repeat in the prerequisite GPA, 3.0 "competitive" not a cutoff, Jan 15 first
  consideration / Mar 31, 2027 deadline, waitlist with 3+ courses pending, no exam) matched. Frostburg PMHNP (7 semesters full-time / 10 part-time,
  fall start, $37,200 estimate on 2026-27 rates, 3.0 GPA in the last 60 credits, statistics with a B, competitive with interview) matched; its CCNE
  citation is the MSN overview page and the card's note now points to the admission-process page.
- **Tuition:** `MD.tuition` covers 28 schools (College Scorecard 2025-26). Community colleges charge in-county / out-of-county / out-of-state rates,
  so they're labeled in-district. Left out: UMSON (the name match picked the College Park campus) and Johns Hopkins (undergraduate tuition doesn't
  fit a master's-entry program).
- **Known gaps / owner attention:** **Blocked sites:** nursing.jhu.edu (all 403: Hopkins' DNP NP tracks and nurse anesthesia are **not listed**
  and its Master's Entry card rests on the board roster only), bccc.edu, Chesapeake's program page (no readable text; admissions from its 2025
  PDF, Fall 2027 deadline unknown), catalog.morgan.edu, catalog.towson.edu, catalog.csmd.edu, catalog.pgcc.edu, Carroll's and Frederick's catalogs.
  **Low board pass rates (2025-26):** Hood 66.7%, Howard 68.8%, Coppin 69.8% (conditional approval), Frostburg LPN-to-BSN 71.8%, Frostburg BSN 79.3%
  (board footnotes mark Hood, Howard and Frostburg LPN-BSN as below the required rate for the first time). **Accreditation:** Loyola's BSN isn't
  accredited yet (CCNE candidacy planned); McDaniel holds NLN CNEA pre-accreditation; Carroll and Wor-Wic are NLN CNEA. **Possible missing program:**
  Cecil's 2026 admissions packet describes an LPN-to-RN option (NUR 130/131) that its nursing page doesn't mention; not added. **Conflicting school
  pages** are on the cards (Hood GPA 3.0/B vs 2.75/C, Coppin RN-BSN deadline Mar 1 vs July 15, Frostburg BSN credits, Harford accelerated length,
  Cecil accelerated 12 vs 13 months, Towson competitive TEAS range, Hagerstown LPN-RN experience rule, Montgomery 5-year rule).

## District of Columbia (added 2026-12-13)

**5 schools / 27 programs / 1 agreement** in `data/schools/dc.js` (verified 2026-12-13 from each school's own site by four parallel research
agents), with structured admissions for every program. One wave: pre-licensure programs, RN-to-BSNs and graduate APRN programs.

- **Roster:** DC Board of Nursing "2025 Approved APRN, RN, LPN Programs" (BON approved 9/4/2025, updated 9/03/2025), linked from the board's
  Approved Schools of Nursing page (dchealth.dc.gov/service/approved-schools-nursing). Registered nursing programs: Catholic University (BSN, APRN),
  George Washington University Graduate School of Nursing (APRN), Georgetown (BSN, CNL, APRN), Howard (BSN, APRN), Saint Michael College of Allied
  Health (ADN), Trinity Washington (BSN) and the University of the District of Columbia (ADN, marked "*" = **Conditional Approval**).
- **NCLEX-RN:** the board's yearly "NCLEX-RN United States-Educated First-time Pass Rates" tables (calendar years), all linked from the Approved
  Schools page: 2025 (OS-26-05-06-2 Degree School 2025 Pass Rates.pdf, rates only), 2024 (Attachment VI C1-2024 NCLEX Pass Rate, rates only) and
  2023 from the board-posted NCSBN "Candidates Educated in my Jurisdiction 2023 Summary" (Pearson VUE, data as of 15-Feb-2024, prior year = 2023:
  first-time takers and passes per program code). **Cross-check:** the 2023 per-program first-timer rows add up exactly to the jurisdiction total
  (262 tested / 229 passed), and Trinity's 2023 rate (89.74%) matches the 3-year figures in the board's May 6, 2026 open-session agenda. Board
  quirks, shown on the cards: the 2025 table gives one 100% figure for Georgetown's **BSN and CNL together**; it labels Trinity's row "ADN" although
  Trinity offers only baccalaureate nursing (roster and catalog say BSN); a second copy of the 2024 table on the board site (page_content "2024 NCLEX
  Pass Rate (1).pdf") shows Trinity at 79.03% instead of 84.78% (the linked version and the May 2026 agenda both say 84.78%, used here). Accelerated
  BSNs share their school's BSN figure. The board's required rate is 80%: **below it in 2025: Trinity 70.73%**; UDC was below it in 2023 (58.70%)
  and 2024 (73.63%) and is on conditional approval.
- **Scope and exclusions:** **Saint Michael College of Allied Health** (ADN; board 2025 rate 100%) is left out: College Scorecard lists it as
  **private for-profit** (UNITID 486424; in Virginia it was left out as "not on Scorecard"). Strayer (PN only, for-profit) is out of scope.
  **George Washington University** isn't added again: its board-approved APRN programs (and its Ashburn ABSN/master's entry/RN-BSN) are already in
  `va.js` as `gwu-virginia`, labeled DC-based; a DC student's routes won't list GWU unless the owner wants a DC copy. Not recorded: Catholic's MSN
  NP tracks (catalog: "closed to new students"; NP admission moved to the BSN-to-DNP in 2024), Georgetown's PMHNP (post-graduate certificate only),
  Howard's DNP tracks (require an MSN and NP certification), UDC's generic BSN (last class graduated 1997), post-master's certificates, PhDs and
  leadership tracks.
- **Programs:** Georgetown (Berkley School of Nursing: BSN, 12-month ABSN, MS Entry to Nursing = the former CNL, online MS and BSN-to-DNP in FNP,
  AG-ACNP, nurse-midwifery/WHNP and WHNP, and the DNAP nurse anesthesia program), Catholic (BSN, accelerated BSN, BSN-to-DNP AGACNP/FNP/PNP), Howard
  (BSN, LPN-to-BSN, RN-to-BSN, online MSN FNP), Trinity Washington (full-time BSN, part-time evening BSN, second-degree BSN, online RN-to-BSN) and
  UDC (AASN at UDC Community College's Lamond-Riggs campus, online RN-to-BSN). No PMHNP, neonatal NP or CNS program is open at these five schools (GWU's PMHNP is in `va.js`).
- **Agreements (1):** UDC AASN → UDC RN-to-BSN (internal). No published DC articulation agreements were found.
- **Nurse Licensure Compact:** DC is **not** a member (NurseCompact.com's member list names 43 jurisdictions, DC not among them). `NLC` unchanged.
- **Admissions:** 27 of 27 programs filled, no placeholders. Catholic's deadlines are "not published" (nursing.catholic.edu is 403; everything comes
  from the 2026-27 catalog at catholic.smartcatalogiq.com). Where a school wrote a number as a word, the quoted wording carries a bracketed number
  ("five [5] years").
- **Spot check (2026-12-13):** UDC AASN (four semesters after 22 prerequisite credits, 70 total, Lamond-Riggs campus, TEAS 58.7, GPA 3.0 and
  science 3.0 within five years, B or better, D/F rule, current Lamond-Riggs students, competitive, January-February and September-October windows,
  $117/$197/$332 per credit plus $430 fee on the Summer 2025 schedule, ACEN continuing) matched; the page also lists FSEM-101C (1 credit). Trinity
  BSN (two-step admission, the seven prerequisites at B-, TEAS Proficient, GPA 3.0 / science 2.75, Feb 1 / Oct 1, CCNE, 68 credits) matched; the
  card's "women's program" note was reworded: only Trinity's programs listing tags the day BSN "full-time, day-time, women" (part-time evening BSN
  "coed"). Georgetown online FNP (44 credits, 750 clinical hours, 4 OCIs, 3.0/3.0 GPA, statistics C, no GRE, Jan 4 / Aug 30, 2027 cohorts and
  deadlines, $2,758 per credit + $180 fee 2026-27, CCNE) matched.
- **Tuition:** `DC.tuition` covers all 5 schools (College Scorecard 2025-26; Howard and Catholic mapped by UNITID because the name match picked
  Saint Michael for Howard). UDC's figure is the university rate; its ADN card shows the lower Community College per-credit rate.
- **Known gaps / owner attention:** **Trinity's 2025 pass rate (70.73%)** is below the board's 80% and the board's agenda flags its decline; **UDC
  ADN on conditional approval**. **Conflicting school pages** on the cards: Georgetown ABSN five-year rule (#1-#4 vs "five") and January start,
  Georgetown DNAP 2027 cycle ("Closed" vs "open"), Catholic ABSN TEAS 57 vs 58.7, Howard BSN deadline (program page still Feb 28, 2025; handbook
  March 15/25) and TEAS VI vs VII, Trinity part-time BSN credits (110 vs 120). **Blocked:** nursing.catholic.edu and catholic.edu admissions (403).
  **Owner decision:** whether to add a DC copy of GWU's graduate programs.

## Delaware (added 2026-12-13)

**5 schools / 25 programs / 5 agreements** in `data/schools/de.js` (verified 2026-12-13 from each school's own site by four parallel research
agents), with structured admissions for every program. One wave: pre-licensure programs, RN-to-BSNs and graduate APRN programs.

- **Roster:** Delaware Board of Nursing "Approved Delaware Nursing Education & Refresher Programs" page (dpr.delaware.gov/boards/nursing/nursing-education-refresher-programs/,
  page modified 2026-07-08). RN programs: Beebe Healthcare's M. H. Rollins School of Nursing, Lewes (Diploma); Delaware State University (Bachelor of
  Science); Delaware Technical Community College Owens (Georgetown), Stanton (Newark) and Terry (Dover) campuses (Associate Degree; Terry also lists
  "Transition LPN/Paramedic to ADN" and "RN to BSN"); University of Delaware (Bachelor of Science). The other entries are PN-only (Delaware Skills Center,
  Dawn Career Institute on initial approval, Polytech Adult Education) or refresher courses, out of scope. The board's site rejects requests without a
  normal browser user-agent ("Request Rejected"); with one it serves the page normally (no captcha or challenge).
- **NCLEX-RN:** the board's "Annual NCLEX Statistics" (dpr.delaware.gov/boards/nursing/passrates/): first-time candidates educated in Delaware, by school,
  school years 2023 (Oct 1, 2022 - Sep 30, 2023), 2024 and 2025, with counts. **Cross-check:** in every year the per-school rows add up exactly to the
  board's program-type rows (2025: Associates 304 / 268, Baccalaureate 181 / 169, Diploma 18 / 16; 2024 and 2023 also match the "Delaware Total" row:
  524 / 490 and 589 / 543). The 2025 report's "Delaware Total" row says 451 passed (89.66%) where its own school and program-type rows add to 453; the
  2025 report also keeps the 2024 date and the 2024 period label on its program-type table (copy-over slips; the school rows are used). Delaware Tech's
  three campuses are shown separately; the LPN/Paramedic transition shares the ADN figures.
- **Scope and exclusions:** no for-profit RN programs on the roster (Dawn Career Institute is PN-only). **Wilmington University** (private nonprofit per
  Scorecard) has no pre-licensure program on the board list, so only its RN-to-BSN and graduate APRN programs are recorded. Not recorded: University of
  Delaware's accelerated BSN (UD's 2024-2029 School of Nursing strategic plan: on hiatus) and RN-to-BSN (retired; UD's pathways page says UD "does not
  offer an RN-BSN program"); UD's planned entry-level MSN (not launched); Delaware State has no accelerated BSN or stand-alone RN-to-BSN (its online
  RN-to-MSN pathway is described in the NP notes); post-master's certificates, PhDs and leadership/education tracks.
- **Programs:** Delaware Tech (ADN at Owens, Stanton and Terry; LPN/Paramedic-to-ADN, which the college's 8/5/26 handbook gives deadlines for at all
  three campuses although the board lists it at Terry; online RN-to-BSN), University of Delaware (BSN; MSN and BSN-to-DNP in FNP, AGPCNP, AGACNP, PNP and
  PMHNP; new MSN nurse-midwifery, ACME preaccreditation), Delaware State (BSN at the former Wesley campus in Dover; online MSN FNP and PMHNP, ACEN
  "continuing accreditation with conditions" for the master's), Beebe Rollins (diploma; two cohorts: transfer students and a joint University of Delaware
  Associate in Arts + diploma plan) and Wilmington University (RN-to-BSN; MSN and BSN-to-DNP FNP and PMHNP; BSN-to-DNP nurse anesthesiology with
  ChristianaCare, COA initial accreditation November 2025).
- **Agreements (5):** Delaware Tech ADN → Delaware Tech RN-to-BSN (internal); Delaware Tech ADN → Wilmington University RN-to-BSN (WilmU pathways PDF);
  Rollins diploma → Delaware Tech RN-to-BSN and → Wilmington University RN-to-BSN; UD BSN → UD MSN (guaranteed admission with a 3.0 GPA within two years).
  **Left out:** Delaware Tech's "Connected Degree" pages to a University of Delaware RN-to-BSN (established Feb 2022, expires Feb 2027) and a Delaware State
  RN-to-BSN (updated 01/2023) point at programs those universities no longer list (UD: retired; DSU: no stand-alone RN-to-BSN).
- **Nurse Licensure Compact:** Delaware is a member (board's Multistate License page: "Both Maryland and Delaware are NLC states as of January 19,
  2018"). Added to `NLC`.
- **Admissions:** 25 of 25 programs filled, no placeholders. University of Delaware's graduate 3.0 GPA is listed as "minimum recommended" and admission
  is "based on enrollment availability", so both are recorded as check-with-the-school (`see_text`), not hard cutoffs. Beebe: only the 2026-2027
  Enrollment Requirements Policy and partnership PDFs were readable, so selection method, GPA minimum and application deadline are "not published".
- **Spot check (2026-12-13):** Delaware Tech ADN (handbook 8/5/26: GPA 2.5, TEAS 58.7 valid three years with the highest score used, BIO 120 / math /
  HLH 123 at C or better, points max 16 = TEAS ÷ 10 + A&P grade + 2 for Delaware residency, +100 veterans' priority, ties by TEAS English, March 15 /
  August 15 at all three campuses, ACEN, 65 credits) matched; the ADN FAQ (file dated Sept 2026) divides the TEAS score by 11, shown on the card.
  Delaware State BSN (GPA 3.0, five sciences at B within five years, one science repeat, general education at C (Fall 2024 program of study), TEAS
  Advanced, at most 3 attempts, valid two years, ranked by TEAS total, packet due end of sophomore spring with no calendar date, 121-122 credits)
  matched. Wilmington University MSN FNP (3.0 desired / 2.75 considered, health assessment B, statistics C before GRN 8102, no GRE, two-stage review with
  interviews, May 1 / October 1, 55 credits, 750 clinical hours, CCNE, $564 per graduate credit on the 2026-2027 tuition page) matched.
- **Tuition:** `DE.tuition` covers 4 of 5 schools (College Scorecard 2025-26; Delaware Tech's figure is its Terry reporting unit, the college's
  statewide rate). Scorecard lists Rollins (UNITID 130837) as private nonprofit with no tuition figures. Delaware Tech has no district rates.
- **Known gaps / owner attention:** **Beebe's school pages (beebehealthcare.org/school-nursing) return 403** — Rollins cost and accreditation are not
  recorded. **Conflicting school pages** shown on the cards: Delaware Tech TEAS ÷ 10 (handbook) vs ÷ 11 (FAQ) and NUR 199 advanced credit 13 vs 15; UD
  midwifery fall deadline June 1 vs July 15 and cost $913 vs $1,149 per credit (midwifery page still says "Now open for Fall 2026 admissions"); UD DNP
  FNP credits 76 vs 68-74 and time limit 7 vs 5 years; Wilmington PMHNP "open, rolling" vs May 1 / Nov 1 deadlines. **Owner decision:** whether to keep
  Delaware Tech's two Connected Degree agreements out (they name RN-to-BSN programs the universities say they don't offer).

## New Jersey (added 2026-12-13)

**40 schools / 129 programs / 40 agreements** in `data/schools/nj.js` (verified 2026-12-13 from each school's own site by seven parallel research
agents), with structured admissions for every program. One wave: pre-licensure programs, RN-to-BSNs and graduate APRN programs.

- **Roster:** New Jersey Board of Nursing "Nursing Program Information" page (dca.njoag.gov/nur/nursing-program-information/), which links four
  PDFs: Associate Degree (22 entries), Baccalaureate (26), Diploma (6 sites) and Entry Level MSN (Georgian Court, Montclair State). The PDFs carry no
  revised date (file dates Oct 2025 to July 2026). The old njconsumeraffairs.gov address answers with an Imperva script page; it redirects to
  dca.njoag.gov, which serves pages normally (no challenge was bypassed).
- **NCLEX-RN:** the board's "NCLEX-RN Program Reports" page (dca.njoag.gov/nur/national-council-licensure-examination-nclex-rn-program-reports/):
  quarterly NCSBN "Report 4 - Jurisdiction Program Summary of all First-Time Candidates Licensed in All Jurisdictions". The Q4 file of each year is the
  full calendar year; cards show 2023-2025 with counts. **Cross-check:** the report prints no state total, so every program's graduation-date rows and
  quarter columns were checked to add up to its Total row (all 63 programs in 2025, 60 in 2024, 59 in 2023 matched exactly). Programs are matched by
  NCSBN code: Rutgers SON Newark and New Brunswick, Rutgers-Camden (Camden) and the Rutgers SON Blackwood 2+2 are separate rows; "Cumberland County
  College" and "Rowan College of South Jersey - Gloucester" are RCSJ's two campuses; "Trinitas School of Nursing" is RWJBarnabas Health School of Nursing
  (Elizabeth); "Thomas Edison State College" is TESU's accelerated BSN; "New Jersey City University - Fast Track" is Kean Jersey City's accelerated BSN;
  Seton Hall's "Freehold" and "ABSN - Nutley" rows are its one accelerated BSN. New with no results yet: Kean's Union BSN (board provisional approval)
  and Middlesex's LPN-to-RN track. FDU's entry-level MSN has no separate row ("not reported separately").
- **Scope and exclusions:** private for-profit per College Scorecard: Berkeley College, Best Care College, Chamberlain, Eastern International College,
  Eastwick College, Jersey College (991 of 4,548 first-time takers in 2025, about 22%). **UCNJ Union College** is not recorded as a school: its Associate
  in Science is awarded through the RWJBarnabas (Elizabeth) and JFK Muhlenberg (Plainfield) diploma programs, which admit the students. Not recorded
  (school pages say not admitting): Rutgers DNP adult-gerontology primary care, women's health NP and dual WHNP/midwifery. Not recorded (no current program
  page): Monmouth's RN-to-BSN and PMHNP, Felician's RN-to-BSN and AGPCNP, Stockton RN-to-BSN, a Saint Peter's DNP track, Seton Hall RN-to-BSN (it has an
  RN-to-MSN instead); Kean and Caldwell MSNs, Montclair standalone MSN NP, Saint Elizabeth MSN (non-APRN). No other New Jersey CRNA or midwifery program
  was found (Rutgers says it is the only doctoral nurse anesthesia program in the state).
- **Programs:** 25 ADN records (16 county colleges; 11 are LPN-only bridges, incl. Camden County College, whose only RN program is LPN-to-RN, and Salem, whose
  one-year RN AAS is described "for students who are licensed practical nurses"), 10 diploma records (4 of them LPN-to-RN tracks; Capital Health, Holy Name, JFK Muhlenberg, RWJBarnabas
  Elizabeth/Oceanport, Virtua Our Lady of Lourdes incl. its Rowan cooperative route), 18 BSN, 14 accelerated BSN, 3 entry-level master's, 14 RN-to-BSN
  and 45 graduate APRN programs (FNP 17, AGPCNP 10, PMHNP 7, AGACNP 3, PNP 3, CNM 2, CRNA 1, NNP 1 at TCNJ with Jefferson, WHNP 1 at FDU). Rutgers'
  "Family Nurse Practitioner in Emergency Care (DNP)" is recorded as an FNP program (`rutgers-son-fnp-2`): the site's tests expect no Emergency NP
  program in any covered state (as with South Alabama); owner to decide whether to add ENP records.
- **Agreements (40, all articulations to RN-to-BSN programs):** to William Paterson (CCM, Mercer, Holy Name, Bergen, Middlesex, Brookdale), TESU (CCM,
  Atlantic Cape, Brookdale, Mercer, Holy Name, Raritan Valley), Rowan (RCBC and RCSJ 3+1, Holy Name, Lourdes both routes), Ramapo (CCM, Hudson, Passaic,
  Bergen), Rutgers SON (CCM, Raritan Valley, Middlesex, RWJBarnabas dual admission), Kean (Hudson's NJCU joint admission, Raritan Valley, Ocean via Kean
  Ocean, JFK Muhlenberg), Montclair State (CCM, Hudson, Holy Name), Rutgers-Camden (Atlantic Cape, Camden, Mercer), Saint Elizabeth (CCM, Raritan Valley,
  Passaic), FDU (Raritan Valley) and Georgian Court (Brookdale). Dropped: three agreements naming RN-to-BSNs the partner doesn't offer (Seton Hall,
  Felician, Bloomfield); duplicates found by two agents were merged.
- **Nurse Licensure Compact:** New Jersey is a member (board's Nurse Licensure Compact page: "New Jersey is a member of the Nurse Licensure Compact").
  Added to `NLC`.
- **Admissions:** 120 filled + 9 "couldn't be checked" placeholders: Passaic County CC ADN and LPN Mobility (pccc.edu nursing pages and catalog 403),
  Salem CC (catalog and admission booklet behind a SharePoint login), Kean's Jersey City accelerated BSN (no admission details on kean.edu; njcu.edu gone),
  Georgian Court BSN, accelerated BSN, entry-level MSN and RN-to-BSN (catalog refused connections; program pages returned no text) and Caldwell's online
  RN-to-BSN (program page 404; still in the 2026-27 catalog). Deadlines the school prints without a year (Rutgers SON, Seton Hall, Stockton and William
  Paterson graduate programs) are shown without years. Essex LPN-RN's "take the TEAS once" rule is shown as check-the-text.
- **Spot check (2026-12-13):** Atlantic Cape ADN (2.5 overall and 3.0 prerequisite GPA, BIOL 220 within 10 years plus ENGL 101, PSYC 101, SOCL 101 at C,
  TEAS 63 within three years with one retest after 30 days, Atlantic/Cape May priority, Fall 2027 March 1 - June 1, 2027, 64 credits, ACEN; $189 per credit
  on the 2026-27 catalog tuition page) matched; the catalog still also prints the old 58.7 TEAS figure next to the 63.0 rule. Stockton accelerated BSN
  (15 months, fall/spring entry, 3.5 GPA "desired" vs "required" on the same page, NLN NEX from Sept 1, 2026 with no minimum, sciences C at Stockton/B
  elsewhere within 5 years, May 15 / October 15, undergraduate tuition, CCNE, move to Atlantic City in 2027) matched; the CCNE visit dates were removed
  (not on the page). Monmouth MSN FNP (43 credits, 3.0 GPA, no GRE, April 15 priority / July 1 late, cohort 24, online for NJ/PA/NY residents, CCNE, $995 per
  master's credit) matched; the 700/600 practicum-hour figures were removed (not on the program page).
- **Tuition:** `NJ.tuition` covers 37 of 40 schools (College Scorecard 2025-26; the 16 county colleges' resident figure labeled in-district). Capital
  Health has no Scorecard figures; RWJBarnabas and Lourdes are not on Scorecard. RCSJ uses its Gloucester campus unit; Rutgers SON uses Rutgers-New
  Brunswick.
- **Known gaps / owner attention:** **Capital Health School of Nursing** says it is "transitioning out of the cooperative agreement with Mercer County
  Community College" and its students are currently not eligible for federal financial aid. **Caldwell's online RN-to-BSN** may be winding down (program
  page 404, still in the catalog). **Saint Elizabeth** pages disagree on whether the BSN's board approval is full or provisional. **Kean** accelerated BSN page
  names both CCNE and ACEN; Kean's consumer-information page is out of date. **Montclair State's DNP** NP tracks are newly admitting and not yet
  CCNE-accredited. **Middlesex's LPN-to-RN** is new with provisional board approval. Hudson's NJCU joint admission is mapped to Kean (NJCU merged into Kean
  July 1, 2026). Blocked sites: pccc.edu (403), Salem SharePoint (401), catalog.georgian.edu (refused), catalogue.shu.edu, catalog.bergen.edu and Raritan
  Valley's catalog (403), Essex and Ocean catalogs (refused).

## New York wave 1 — public SUNY and CUNY programs (added 2026-12-14)

**54 schools / 90 programs / 76 agreements** in `data/schools/ny.js` (verified 2026-12-14 from each school's own site by six parallel research
agents), with structured admissions for every program (84 filled, 6 "couldn't be checked" placeholders). New York is very large (about 140 RN
programs), so it is split into waves: **wave 1** = every public (SUNY and CUNY) pre-licensure program and RN-to-BSN; **wave 2** = private
nonprofit colleges and universities plus the hospital-based nursing colleges (Cochran, Arnot-Ogden, Ellis Belanger, Helene Fuld, Maria, Crouse
Pomeroy, St. Elizabeth, St. Joseph's Syracuse, St. Peter's, Samaritan, Montefiore, Mount Sinai Phillips, Finger Lakes Health, Rochester General,
NYU, Columbia, Adelphi, Molloy, Pace, Rochester, St. John Fisher, Wagner, Utica, D'Youville, Excelsior and the rest; may need two runs);
**later wave** = graduate APRN programs (SUNY and CUNY ones were noted by the agents: Stony Brook incl. midwifery, Downstate FNP/WHNP, Upstate,
Binghamton DNP tracks, UB DNP incl. nurse anesthesia, Hunter, Lehman, CSI, Brockport, SUNY Poly).

- **Roster:** New York has no single board list of approved RN programs that can be read: NYSED's "Programs in Nursing Education" page lists only
  programs accredited solely by the Board of Regents, and its Inventory of Registered Programs search returned only 11 RN programs. So the roster
  is NYSED Office of the Professions' **RN NCLEX Results 2023-2027** page (op.nysed.gov, Registered Professional Nursing > Nursing Education > New
  York State Nursing Programs), which names every program with first-time test takers (associate, baccalaureate and master's tables; hospital
  diploma schools appear in the associate table), checked against each school's own site. Programs with no graduates yet don't appear there
  (CSI's new four-year BS is marked new).
- **NCLEX-RN:** the same page: first-time test takers per program, calendar years 2023-2025 with passed/tested counts. **Cross-check:** associate
  rows add up to 4,538/5,567 for 2025 against the page's summary of 4,537/5,566, and exactly to 4,540/5,432 for 2023 (2024: 4,571/5,259 vs
  4,652/5,343, so some 2024 rows are missing). The baccalaureate summary includes the master's table: 2025 baccalaureate + master's rows give
  4,861 passed (exact) of 5,846 tested (summary 5,851). One typo fixed: SUNY Adirondack's 2023 cell reads "96.2% 78/75"; used as 75 of 78
  (96.2%). Board rows are one per school and degree; split rows are shown by campus (Suffolk Brentwood/Selden, Erie City/North, Orange
  Middletown day/evening and Newburgh, North Country's three sites, Morrisville/Norwich, Jamestown's dual-degree row). Accelerated rows are used
  for Binghamton and UB's accelerated programs; SUNY Delhi's "DDP" row is its AAS/BSN dual degree (recorded as a BSN). The page still uses
  older names (SUNYC of Tech at Alfred, SUC Brockport, SUNY Health Science Center Brooklyn/Stony Brook).
- **Programs:** 33 community colleges (6 CUNY, 27 SUNY; ADNs, 13 LPN/paramedic bridges incl. LaGuardia's paramedic-to-RN; North Country's AAS
  admits only LPNs, its first year is the PN certificate; Jefferson is a 1+1 PN-then-AAS ladder; Nassau's RN program is now only the joint A.S./BSN
  with SUNY Empire) and 21 public universities: CUNY Hunter, Lehman, York, CSI (AAS, new BS, RN-BS), Medgar Evers and City Tech (AAS, RN-BS), CUNY
  SPS (online RN-BS); SUNY Binghamton, Buffalo, Stony Brook, Downstate (accelerated BS and RN-BS only), Upstate (RN-BS), Brockport, Plattsburgh,
  Farmingdale, Empire State, Poly (RN-BS), and the technology colleges Alfred State, Canton, Delhi and Morrisville. 7 accelerated BSNs.
- **Agreements (76):** 7 internal (dual degrees and own RN-to-BS) and 69 articulations (18 partnerships recorded by both partners' research groups were merged into one record each, 2026-12-14): CUNY dual/joint degrees (community colleges to CUNY SPS,
  Hunter, York, Lehman, City Tech), SUNY Empire's partnership list (24 colleges; the page doesn't say which are signed agreements and which are
  transfer guides, so the basis says so), Suffolk's NursingFirst joint admission with Stony Brook and RN NextStep with Farmingdale, Clinton's
  integrated dual degree with Plattsburgh, Fulton-Montgomery and Onondaga dual admission with Upstate, and the Delhi, Canton, SUNY Poly and Alfred
  State partner lists. Partnerships with private colleges are left for wave 2.
- **Search excerpts not used:** several schools block automated reading. Values seen only in search-result excerpts were removed, so these
  records are roster-only (program confirmed by the NYSED table, other fields left empty with a note): **University at Buffalo** BSN and
  accelerated BSN (nursing.buffalo.edu 403; UB's RN-to-BS and its five community-college agreements not recorded), **SUNY Plattsburgh** BSN and
  RN-to-BS (plattsburgh.edu 403; the RN-to-BS is confirmed by SUNY Adirondack's page), **SUNY Morrisville** AAS (morrisville.edu 403; its RN-B.S.
  and dual enrollment not recorded; admissions came from its readable prospective-student packet PDF). Also blanked: Hunter's accreditation and
  accelerated-BSN prerequisites/deadline (hunter.cuny.edu 403, catalog used), Dutchess's prerequisite grades, accreditation and tuition,
  Westchester's accreditation, Upstate RN-BS GPA and deadlines, Brockport accelerated BSN deadline and accreditation, Tompkins Cortland's SUNY
  Canton agreement (agreement page 404).
- **Admissions placeholders (6):** UB BSN and accelerated BSN, Plattsburgh BSN and RN-to-BS, Upstate RN-to-BS (sites 403), and SUNY Dutchess ADN
  (prerequisite courses unreadable; the readable 2027 application form's GPA 2.75, TEAS Proficient, about 56 seats and Feb 15 deadline are in the
  placeholder note).
- **Not included:** SUNY Fredonia, SUNY New Paltz (a new RN-to-BS was proposed in 2024 but no program page), Herkimer and Schenectady (Schenectady's
  nursing degree is awarded by Ellis Medicine's Belanger School: wave 2) have no RN program of their own; SUNY Poly's pre-licensure route runs
  through St. Elizabeth College of Nursing (wave 2). SUNY Old Westbury was not researched (no NCLEX row; check its RN-to-BS in wave 2). Upstate's
  separate accelerated RN-to-BS track is closed to new applicants; Stony Brook's RN-to-BS-to-Master's option is suspended. Upstate/Cayuga's
  accelerated BSN for bachelor's holders may be paused for Fall 2027 (seen only in a search excerpt; not recorded).
- **Flags in notes:** ACEN "continuing accreditation with conditions" for Corning, Onondaga and Canton's AAS page (Canton's other pages say
  continuing accreditation); Hostos announced first ACEN accreditation in May 2026; Clinton, North Country and Sullivan state NYSED registration but
  no ACEN accreditation. Conflicts kept: Corning TEAS minimum (65% vs none/62% vs 58.7%) and deadlines; BMCC exam (now HESI A2); Delhi RN-BSN GPA
  2.8 vs 2.6; Columbia-Greene exam (Kaplan in the catalog, TEAS on current pages); Nassau TEAS 65 per section (2027 chart) vs 58.7% (department
  page); North Country spring deadline.
- **Spot check (2026-12-14):** Hudson Valley CC ADN (selective-admission page): four options, HESI A2 70 with scores by Jan 15, Feb 1 deadline, no
  spring start, biology/chemistry/algebra thresholds, extra consideration for veterans and Capital-region health care workers, ACEN: all match
  (weekend-option class hours removed: not on the cited pages). Stony Brook accelerated BSN: 12 months, 69 credits, summer start, 2.8 GPA, seven C-or-
  better prerequisites, Summer 2027 applications closed (reopen Aug 1, 2027), CCNE, $7,070 2026-27 resident tuition estimate: match. Farmingdale
  RN-to-BS: online with clinical practicum courses, fall only rolling, 3.0 GPA (lower GPAs evaluated individually), CCNE: match; the $8,626 is
  Farmingdale's 2026-27 chart ($3,535 a semester plus fees, two semesters).
- **Tuition:** College Scorecard 2025-26 for 51 schools, labeled in-state (New York community colleges charge one resident rate to New York
  residents with a county certificate of residence, so no in-district label). Left out: CUNY SPS, Downstate and Upstate (no undergraduate tuition
  on Scorecard).
- **NLC:** New York is not a Nurse Licensure Compact member (it is not among the 43 jurisdictions on the NLC's own status PDF, nursecompact.com
  NLC_Map.pdf); `NLC` unchanged.
- **For-profit check needed in wave 2:** the NCLEX table also lists AMG School of Nursing, ASA College (closed), Bryant & Stratton (Henrietta,
  Liverpool), Monroe University, Plaza College, Swedish Institute and St. Paul's School of Nursing; check each one's ownership (College Navigator
  / Scorecard) before including it.

## New York wave 2 — private nonprofit colleges and hospital nursing colleges (added 2026-12-14)

**49 more schools / 98 more programs / 51 more agreements**, so New York is now **103 schools / 188 programs / 127 agreements** (verified
2026-12-14 by seven parallel research agents, each school's own site only), with structured admissions for every new program (95 filled, 3
"couldn't be checked" placeholders). Same roster and NCLEX method as wave 1 (NYSED Office of the Professions "RN NCLEX Results 2023-2027" page,
first-time, calendar 2023-2025, counts). **Graduate APRN programs (NP, CRNA, midwifery) are the next wave**; the agents listed them in their reports
(NYU incl. midwifery, Columbia incl. midwifery, Pace, Wagner, LIU, Adelphi, Molloy, Hofstra incl. nurse anesthesia, Iona, Dominican, Mount Saint
Mary, Russell Sage, Touro, Daemen, D'Youville, Niagara, St. John Fisher incl. nurse anesthesia, Rochester, Nazareth, Roberts Wesleyan, Keuka, Le
Moyne, Utica, Hartwick and others).

- **Ownership (College Scorecard, read from the wave 1 cache):** all 49 schools are private nonprofit (ownership 2), except SUNY Old Westbury (public,
  no nursing program of its own: not added). Rochester General College of Health Careers isn't on Scorecard; its catalog says nonprofit Rochester
  General Hospital is its sole member. **Excluded as for-profit:** AMG School of Nursing, Monroe University, Plaza College, Swedish Institute, St.
  Paul's School of Nursing (Queens, Staten Island). **Bryant & Stratton** (Henrietta, Liverpool) is listed as nonprofit on Scorecard but left out
  pending the owner's ownership decision, as in Ohio and Virginia. Closed: ASA College, College of New Rochelle, Alliance University; Memorial Hospital
  School of Nursing (Albany) merged into St. Peter's Hospital College of Nursing; "Philips Beth Israel" is Mount Sinai Phillips' old name.
- **Included:** hospital and specialty nursing colleges (Cochran, Helene Fuld incl. LPN-to-RN AAS and BS, Montefiore, Mount Sinai Phillips second-degree
  BSN, Belanger, Maria College, St. Peter's, Samaritan, Arnot Ogden, Pomeroy at Crouse incl. LPN advanced placement, Saint Elizabeth, St. Joseph's
  Syracuse incl. a new LPN pathway, Rochester General incl. LPN track, Finger Lakes Health, Trocaire), Touro (AAS, BS, new accelerated BS, RN-BS),
  Excelsior (online AAS for LPNs/paramedics/military, RN-BS), NYU, Columbia (Master's Direct Entry), Pace, Wagner, St. Francis (BS, LPN-to-BS,
  RN-BS), St. Joseph's University, LIU Brooklyn and Post, Mount Saint Vincent, Adelphi, Molloy (BS, ABSN, LPN-to-BS), Hofstra (new BS), NYIT, Mercy,
  Iona, Manhattanville, Russell Sage, Siena, Mount Saint Mary, Dominican, Le Moyne, Utica, Hartwick, Elmira, Rochester (ABSN, Master's Direct Entry,
  RN-BS), St. John Fisher, Nazareth, Roberts Wesleyan, Keuka (new BS), Daemen (RN-BS only), D'Youville, Niagara and St. Bonaventure (Master's
  Entry to Practice). 21 accelerated BSNs, 3 direct-entry master's, 8 LPN/paramedic bridges.
- **Dual degrees:** Siena and Le Moyne have no stand-alone pre-licensure program: students earn the RN-eligible associate degree at a partner
  hospital college (Siena with Belanger or Maria; Le Moyne with St. Joseph's or Pomeroy) and the BS at Siena/Le Moyne. Recorded as Siena/Le Moyne
  programs with the partner named, plus agreements; they have no NYSED row of their own (the partner's associate row counts their graduates; Belanger's
  "Dual Degree" row is the Siena program).
- **NCLEX-RN:** 60 board rows mapped (one per school and degree; accelerated "ASDBS" rows go on the accelerated program; LIU, Mercy, Pace, Utica,
  St. Joseph's, Belanger shown by campus/track). Rows that look relabeled by the board are shown as published: Mount Saint Vincent (2025 ASDBS 224
  testers vs traditional 64, the reverse of 2023-2024) and Hartwick (ASDBS rows 2023-2024, traditional only 2025; Hartwick's accelerated program
  appears discontinued and isn't recorded). Mercy's Bronx row is its accelerated program. New: Touro's accelerated BS (first cohort Fall 2026).
  No board row: LIU's accelerated BS, Siena, Le Moyne, Rochester's Master's Direct Entry.
- **Not recorded / flagged for the owner:** programs not confirmed as currently admitting: NYIT RN-BS (only course listings), Elmira RN-BS (2022
  course sheet only), Mount Sinai Phillips RN-BSN ("under revision", not on its admissions page), **Niagara RN-BS** (gone from Niagara's program
  list; was in the first research pass, removed in review). Not admitting: Dominican RN-BSN ("temporarily on hold"), Molloy RN programs ("on
  pause"), Mercy RN-to-BS (no new students since January 2026), Adelphi RN-to-BS (no longer offered), Excelsior LPN-to-BS dual degree (gone), Hartwick
  accelerated and RN-BS (not in current catalogs). Pace RN-to-BS pages 403 (not recorded). Houghton has no nursing major (D'Youville ABSN seats are
  noted). Excelsior's pre-licensure hybrid BS is for Florida residents only (not added).
- **Blocked sites:** sjny.edu (St. Joseph's University: roster-only BS record, admissions placeholder), www.sage.edu (catalog used), catalog sites for
  Niagara, Daemen, Hofstra, Adelphi, Elmira, Nazareth and Utica (403) and Le Moyne, D'Youville, St. Bonaventure, Pace, NYU (refused); Le Moyne RN-BS
  and Degree in 3 admissions are placeholders. Values seen only in search-result excerpts were removed in review.
- **Conflicts kept in notes:** Touro AAS deadlines (two pages), Mount Sinai Phillips "September 1, 2028" deadline (likely 2027), Maria entrance test
  (TEAS on the web page vs Accuplacer in the catalog), Dominican science grades (B- vs B), Mount Saint Vincent grades/TEAS/chemistry, Iona ABSN
  prerequisites (7 vs 10), Siena deadlines (Nov 1 / Apr 1 / Apr 15), Utica ABSN rates and science-GPA courses, Rochester MDE length, Roberts Wesleyan
  "total program" price, Columbia prerequisite grade. Finger Lakes Health's ABHES accreditation is listed "through February 2025"; Rochester General
  is not eligible for federal Title IV aid (catalog); Manhattanville's March 2026 CCNE visit result isn't posted.
- **Agreements (51):** internal (Excelsior, Touro), Siena and Le Moyne dual degrees, Maria's online BS partners (Belanger, Columbia-Greene,
  Fulton-Montgomery, Hudson Valley, Samaritan, Adirondack, Ulster, St. Peter's), St. Peter's/Samaritan junior-standing list (Sage, Siena, SUNY Poly,
  SUNY Empire), Pomeroy's RN-to-BS list (Upstate, SUNY Poly, Delhi, Excelsior, Keuka, Sage, Roberts Wesleyan, Binghamton, Le Moyne), Saint Elizabeth
  1+2+1 with SUNY Poly, Cochran and Montefiore partner lists (Excelsior, Delhi, Empire), Daemen 1+2+1 (Erie, Niagara, Genesee CCs), St. Bonaventure
  with Jamestown CC, Fisher (Monroe CC advising guide), Nazareth (Finger Lakes CC), Keuka (Corning CC), Mount Saint Mary (Dutchess, Ulster). St.
  Peter's/Samaritan's list is a general "may be admitted as a junior" list, not signed-agreement pages.
- **Spot check (2026-12-14):** Pomeroy AAS against its requirements, program-options, tuition and accreditation pages: 2 years day / 16 months
  evening-weekend, algebra/biology/chemistry/English, 85% high school / 2.75 college GPA, rolling (two weeks before target date), two references and
  essay, $23,935 2026-27 first-year cost, $535/$582 per credit, ACEN: all match (accreditation page added to notes). NYU Accelerated 15-Month BS:
  15 months, 64 credits, fall/spring entry, seven C-or-better prerequisites within 10 years, no test, deadlines, $80 fee, CCNE through 2027: match;
  "in person" wasn't stated (format reworded). St. John Fisher RN-to-BS online: 12-18 months, 2.00 GPA, rolling, $594 per credit 2026-27: match;
  "up to 90 transfer credits" was not on the page (replaced by the page's 30 + 30 nursing credits) and the accreditor isn't named on its pages (CCNE
  removed).
- **Tuition:** College Scorecard 2025-26 for 42 of the 49 new schools (93 in New York). Left out: Cochran, Montefiore, Mount Sinai Phillips,
  Excelsior and Arnot Ogden (no tuition figures on Scorecard), Columbia (undergraduate tuition doesn't apply to its master's entry) and Rochester
  General (not on Scorecard).

## New York wave 3 — graduate APRN programs (added 2026-12-14)

New York now totals **104 schools / 298 programs / 127 agreements**. Wave 3 added **110 graduate APRN programs at 33 schools already on the site
plus one new school, Albany Medical College** (verified 2026-12-14 from each school's own site by seven parallel research agents; merged into the
wave-1/2 file with the same rules as build_state.py: graduate programs are open entry and carry no NCLEX figure; earlier records, pass rates,
admissions and tuition are unchanged). By credential: FNP 34, PMHNP 20, AGPCNP 16, AGACNP 13, pediatric NP 9, nurse anesthesia 6, CNS 4,
nurse-midwifery 3, WHNP 3, neonatal NP 2. Admissions: 110 filled, 0 placeholders (New York total 289 filled + 9 placeholders).

- **Roster:** there is no current New York list of nurse practitioner programs that can be read: NYSED's "Doctoral Degree Programs" page names
  deans from decades ago and its Inventory of Registered Programs search is not usable. So every program was confirmed on the school's own
  current pages (several say they are registered by NYSED), cross-checked with COA's List of Accredited Educational Programs (Current Status as
  of December 1, 2026; all seven New York nurse anesthesia programs: Albany Medical College, University at Buffalo, Hofstra-Northwell, Columbia,
  Hunter-Bellevue, St. John Fisher, University of Rochester) and the schools' midwifery pages (ACME).
- **Programs by school:** Molloy 10 (MS and BS-to-DNP in FNP, AGPCNP, AGACNP, PMHNP, pediatric primary care), Stony Brook 7 (MS FNP, AGACNP,
  AGPCNP, PMHNP, NNP, pediatric acute and primary care), NYU 7 (MS incl. nurse-midwifery, ACME), Hunter 6 (MS and BS-to-DNP AGPCNP and PMHNP, MS
  CNS, nurse anesthesia DNP), Rochester 6 (MS NP tracks incl. pediatric/neonatal; new nurse anesthesia DNP, first cohort Summer 2027), St. John
  Fisher 6 (online MS NP tracks, AG-CNS, AGACNP/nurse anesthesia DNP), Columbia 5 (post-BS DNP AGACNP, FNP, PMHNP, midwifery, nurse anesthesia),
  Downstate 5 (MS and BS-DNP FNP and WHNP; MS Midwifery, ACME, also admits non-nurses), Binghamton 5 (BS-DNP only), Lehman 4, Hofstra 4 (incl.
  Hofstra-Northwell nurse anesthesia), Daemen 4, Russell Sage 4, Pace 3, D'Youville 3, Mount Saint Mary 3, and 1-2 each at CSI, SUNY Poly,
  Brockport, Touro, Mercy, LIU (Brooklyn and Post), Adelphi, Dominican, Le Moyne, Niagara, Wagner, Mount Saint Vincent, Iona (first cohort Fall
  2026), Manhattanville, Keuka, Nazareth (new WHNP) and Roberts Wesleyan. **Albany Medical College** (Center for Nurse Anesthesiology, entry-level
  DNP) is new: private not-for-profit per NCES College Navigator; no tuition figure (its cost table is an image).
- **Recording choices:** Binghamton's Community Health NP is recorded as an FNP (`binghamton-fnp-2`; the school says graduates are licensed in New
  York as community health primary care NPs and sit for national FNP certification). NYU's combined pediatric track (CPNP-PC and -AC eligible) is
  `nyu-pnp-ac`; Rochester's pediatric/neonatal track is recorded as NNP. Hunter's anesthesia DNP is a dual AGACNP/nurse anesthesia program.
- **Not recorded (closed, paused or not admitting; flagged for the owner):** Stony Brook nurse-midwifery MS ("not currently accepting new
  students"); NYU post-BS to DNP ("No Longer Accepting Applications"); Columbia pediatric primary care DNP (not accepting for 2026-27); LIU Brooklyn
  AGPCNP MS (no longer accepting); Adelphi in-person AGPCNP (paused) and BS-to-DNP AGPCNP/PMHNP (not accepting); Molloy AG-CNS MS (no longer
  accepting). Post-master's certificates and DNPs, education/leadership/informatics master's and PhDs are out of scope (Hunter FNP DNP, Hofstra
  DNP NP tracks and Wagner, Pace, Dominican, Le Moyne, CSI, Lehman, Stony Brook DNPs are post-master's). Hofstra's DNP NP tracks weren't confirmed
  as BSN-entry (not recorded).
- **Blocked (not on the site; retry later):** **University at Buffalo** (nursing.buffalo.edu, Graduate School and catalog 403: its BS-to-DNP NP
  tracks and the COA-accredited nurse anesthesia DNP are not recorded), **SUNY Upstate** (403), **Utica University** (every Utica site failed:
  503, TLS errors, refused), **St. Joseph's University** (sjny.edu 403), Plattsburgh and Morrisville (403; no graduate NP program found), Siena (TLS
  error/403; none found). Stony Brook's WHNP page returned 403 (not recorded). Hunter's own site returned 403, so its six programs rest on the
  CUNY graduate catalog and CUNY tuition page (deadlines and admitting status: check with the school). Russell Sage's records rest on its catalog
  site (www.sage.edu 403). Catalogs refused or returned 403 at Stony Brook, Binghamton, Daemen, Niagara, D'Youville, Hofstra, NYU, Pace and Le
  Moyne (program pages used instead). Values seen only in search-result excerpts were removed in review (incl. an unconfirmed CCNE action at Pace).
- **Accreditation to watch:** Touro's MSN FNP and BS-to-DNP are not yet accredited (pursuing initial CCNE, visit planned Spring 2027). Nazareth's
  WHNP master's names no accreditor (only its baccalaureate is CCNE). Wagner's 2026-27 handbook says the master's is ACEN-accredited but an older
  line says "through Spring 2024". Pace's nursing accreditation page returned 403. Mercy's PMHNP and Dominican's PMHNP rely on general CCNE
  statements. St. John Fisher's nurse anesthesia next COA review is October 2029 (five years after 2024).
- **Conflicts on schools' own pages (in each card's notes, "check with the school"):** Lehman deadlines and BS-to-DNP credits, CSI clinical hours,
  Binghamton GPA wording and a still-listed MS psych program, SUNY Poly FNP length and PMHNP format, Albany Med credits (112 vs 111) and next COA
  review, Columbia anesthesia start month (June vs COA's May), Mercy PMHNP start term, Hofstra MS deadline, Dominican PMHNP credits, Mount Saint
  Mary experience (2 vs 1.5 years), Russell Sage credits/hours, Keuka total vs per-credit price, Daemen DNP letters, Roberts Wesleyan start date
  (March 2, 2026 still shown).
- **Spot check (2026-12-14):** Stony Brook MS FNP against its program and FAQ pages: 45 credits, 3.0 GPA, NYS RN license, one year of experience
  preferred, statistics and health assessment courses, three letters, no exams, Summer 2027 applications closed and reopening August 1, 2027,
  CCNE: match; "hybrid-online" format was not on the pages (changed to "not stated"). Wagner MS FNP: 5/7 semesters, 45 credits, $1,400 per credit
  2026-27, fall-only February 15 deadline, two letters, resume, $60 fee: match; the nursing-research course, acute-care practice and 2-year
  experience rules are in the Graduate Nursing Handbook (updated 08/01/2026), not the admissions page (handbook now cited in the note). Roberts
  Wesleyan MS FNP: 36 months, 54 credits, 600 clinical hours, online except one 1-week class, 3.3 GPA, statistics B-, NYS RN license, employment
  and two years' experience, no GRE, $1,018 per credit 2026-27, CCNE, March 2, 2026 start date shown: match.
- **Tuition:** unchanged (Scorecard figures apply to entry programs only; Albany Medical College has none).

## Connecticut (added 2026-12-14)

**17 schools / 75 programs / 4 agreements** in `data/schools/ct.js` (verified 2026-12-14 from each school's own site by six parallel research
agents), with structured admissions for every program. One wave: pre-licensure programs, RN-to-BSNs and graduate APRN programs.

- **Roster:** Connecticut Board of Examiners for Nursing (Department of Public Health) "Registered Nurse Education Programs" page
  (portal.ct.gov/dph/public-health-hearing-office/board-of-examiners-for-nursing/registered-nurse-education-programs; no revised date), which lists
  master's (Yale GEPN, Fairfield), baccalaureate and associate degree programs. CT State Community College is one college since 2023; its six ADN
  campuses (Capital, Gateway, Naugatuck Valley, Northwestern, Norwalk, Three Rivers) are one program record (`ct-state-adn`) with board figures by campus.
- **NCLEX-RN:** the board's "NCLEX Pass Rates" page (same figures as its "NCLEX RN/LPN First Time Pass Rates" PDF, nclex-2026.pdf): first-time
  pass rate by program, **rates only (no counts)**, columns labeled 2022-2026 without saying which months each year covers; cards show 2024-2026.
  No cross-check is possible (no counts, no state total). The board splits BS and Accelerated columns (used for `-bsn` and `-absn`) and UConn's
  Certificate Entry into Nursing by campus (Storrs, Groton/Avery Point, Stamford, Waterbury). Figures the board marks with * "may change".
  Sacred Heart's AS in Nursing is still reported under the old name "St. Vincent's College"; its 2026 column shows 0 with no explanation (the program
  moved to Sacred Heart's Fairfield campus in July 2024 and is admitting), so 2026 is left out and the card says to check with the school. Goodwin's
  board BSN row is its accelerated BSN (Goodwin has no traditional BSN); its one ADN figure is used for the ADN and the LPN-to-RN track. New with no
  results yet: Eastern Connecticut State BSN (first graduates May 2027), Mitchell College BSN, Albertus Magnus BSN and LPN-to-BSN, University of
  Bridgeport ADN (approved 11-6-24) and Quinnipiac's New Careers in Nursing BSN at Hartford HealthCare's CESI. No board row: SCSU's part-time
  evening/weekend BSN, Quinnipiac's part-time BSN, WCSU's accelerated BSN (board "No data").
- **Scope and exclusions:** Arizona College of Nursing (East Hartford) excluded (private for-profit). Not recorded: Yale's new 16-month Master of
  Nursing (first cohort Spring 2027, still pending final board approval, not on the roster); Fairfield's Master's Entry to Practice Nursing (MEPN,
  on the board's master's list, but gone from Fairfield's current program and tuition pages; closure not confirmed: **owner to check**); Quinnipiac
  RN-to-BSN ("not accepting new applications") and nurse anesthesia DNP ("no longer offered"); UConn AGPCNP ("no longer accepting new
  applicants"); SCSU RN-to-BSN (page 403; search excerpt says not accepting applications; still in the 2026-27 catalog); USJ and Hartford
  RN-to-BSNs (only in old catalogs); Bridgeport has no NP program; UConn has no RN-to-BSN, CRNA or midwifery. Hartford HealthCare/Yale New Haven
  nurse anesthesia is recorded once, as CCSU's entry-level DNAP (`ccsu-crna`; CCSU confers the degree, the hospital schools hold COA accreditation).
- **Programs:** 5 ADN (CT State, Goodwin + Goodwin LPN-to-RN, Sacred Heart AS, Bridgeport's new part-time evening ADN), 17 BSN (incl. Albertus
  Magnus LPN-to-BSN, Quinnipiac CESI and part-time tracks, SCSU part-time), 10 accelerated BSN, 1 entry-level master's (Yale GEPN), 6 RN-to-BSN
  (Charter Oak, CCSU, WCSU, Goodwin, Bridgeport, Sacred Heart) and 36 graduate APRN programs (FNP 11, PMHNP 9, AGACNP 4, AGPCNP 3, PNP 2, CNM 2
  (Yale, Fairfield), CRNA 2 (Fairfield, CCSU), NNP 1 (UConn), WHNP 1 (Yale), CNS 1 (WCSU)).
- **Agreements (4):** CT State ADN → Charter Oak RN-to-BSN (Charter Oak's CT State nursing transfer guide; 2019 CSCU dual-admission guarantee),
  and internal routes at Goodwin, Bridgeport and Sacred Heart. Dropped: CT State → CCSU, WCSU and Sacred Heart RN-to-BSN (those pages cite the
  statewide Connecticut Nursing Articulation Plan but don't name CT State), and Naugatuck Valley's 2012 agreement charts (out of date).
- **Nurse Licensure Compact:** Connecticut is a member, implemented Oct 1, 2025 (DPH "Convert CT License to Multistate License" page). Added to `NLC`.
- **Admissions:** 74 filled + 1 "couldn't be checked" placeholder (USJ's M.S. PMHNP: its program page points to catalog.usj.edu, which returns
  403). Other blocked catalogs (catalog.uconn.edu, catalog.goodwin.edu, catalog.bridgeport.edu, catalog.ctstate.edu, catalog.hartford.edu and
  catalog.fairfield.edu 403; catalog.qu.edu and catalog.yale.edu refused connections) were worked around with program pages, handbooks, info
  packets and the Yale 2026-27 bulletin. Retake limits that don't say which grade counts (CCSU ABSN, Sacred Heart AS) are shown as check-the-text.
- **Spot check (2026-12-14):** CT State ADN (2.70 Nursing Admission GPA, TEAS adjusted individual total 58.7% with tests from Oct 1, 2023 - Feb 1,
  2027 for fall starts, ranking 25% TEAS / 25% BIO 2111 grade / 50% GPA, highest repeated grade used, ENG 1010 C, BIO 2111/2112 C+ within 5 years,
  MAT 1011/1200 C, Oct 1 - Feb 1 and June 1 - Sept 1, 2027 deadlines, 35 nursing credits in 4 semesters, ACEN, $4,608 + $610 per year) matched the
  2027-2028 info packet, selective-admissions and tuition pages (the tuition page is dated Nov 1, 2024). UConn CEIN (3.0 GPA, TEAS 72 within a year,
  two attempts, six prerequisites B-/C within 8 years, no more than two outstanding, NursingCAS Dec 1, 2026 / rolling Feb 1 / Sept 1, 2027, $867 per
  credit, CCNE) matched; fixed: campuses (the CEIN home page and bursar list Avery Point, Storrs and Waterbury only; Stamford kept as a check-with-
  the-school note), April 1, 2027 is the fee-waiver date (early applications get priority review), no December end date stated. Yale FNP (3.0
  NursingCAS GPA or GRE 50th percentile, statistics recommended, one year of experience highly recommended, CT RN license by Nov 1 of the first term,
  two academic years, Nov 1 / Apr 1 deadlines, $54,336, CCNE) matched the 2026-27 bulletin, admissions FAQ and tuition page.
- **Tuition:** `CT.tuition` covers all 17 schools (College Scorecard 2025-26). CT State is one statewide college with one tuition rate (labeled
  in-state, no district rate); UConn uses the Storrs unit (Scorecard's best name match was Avery Point).
- **Known gaps / owner attention:** **Goodwin's ADN is on board conditional approval** (Goodwin: 2025-26 NCLEX-RN pass rate 74.63%, below the
  board's 80%; ACEN visit Oct 2026, no result posted). **University of Bridgeport's** BSN pass rates are low (2026: 62% BS, 67% accelerated) and its
  School of Nursing page says the traditional BSN is for transfer students only; its new ADN is an ACEN candidate. **Fairfield MEPN** may have closed
  (see above). **Mitchell College** says ACEN "granted initial accreditation" and "candidacy status valid through Spring 2028" on the same page.
  **Eastern Connecticut State** calls its BSN CCNE-accredited on one page and pursuing initial accreditation on another. **Albertus Magnus**
  LPN-to-BSN credit for prior learning is 22 on the program page and 21 in the catalog. **UConn** has a PMHNP track director but no PMHNP program
  page (not recorded). **Yale's** GEPN-to-DNP pathway starts Fall 2027 and its dual midwifery/WHNP track is "offered through class of 2026" in
  the bulletin. **Gateway's** evening ADN option (on the board list) isn't mentioned on current CT State pages.

## Rhode Island (added 2026-12-15)

**7 schools / 26 programs / 4 agreements** in `data/schools/ri.js` (verified 2026-12-15 from each school's own site by five parallel research
agents), with structured admissions for every program. One wave: pre-licensure programs, RN-to-BSNs and graduate APRN programs.

- **Roster:** Rhode Island publishes no separate approved-program list that could be found. The roster is the Rhode Island Department of Health
  (Board of Nurse Registration and Nursing Education) "Nurses" licensing page (health.ri.gov/licensing/nurses), whose NCLEX Annual Pass Rates table
  names every RN program with graduates (CCRI, New England Institute of Technology, Rhode Island College, Salve Regina, URI, Johnson & Wales), plus
  **Providence College**, whose new BSN the board approved Sept 12, 2022 (per the college; first class graduates May 2027, so no board figure yet).
  A search for other public/nonprofit RN or APRN programs in Rhode Island found none.
- **NCLEX-RN:** the same table: first-time pass rate by school, calendar years ("January 1 to December 31"), 2021-2025, **rates only (no counts, no
  state total)**, so no cross-check is possible. Cards show 2023-2025. Johnson & Wales has only a 2025 figure (100%); its Providence program is an
  accelerated second-degree BSN, so that figure is shown on `jwu-absn`. CCRI's one figure covers its ADN and LPN-to-RN option.
- **Scope and exclusions:** Lincoln Technical Institute (LPN only, for-profit) is not an RN program. JWU's nonprofit status confirmed by College
  Scorecard (ownership: private nonprofit, Providence unit 217235); NEIT's on its own public-disclosure page. Not recorded: URI's on-campus RN-to-BS
  cohort ("not currently accepting applications") and in-person MS-to-DNP (suspended spring 2025); post-master's DNPs and certificates; Providence
  College's graduate pathway to MGH Institute (Boston, out of state); Salve's agreement with Bristol Community College (Massachusetts).
- **Programs:** 3 ADN (CCRI, CCRI LPN-to-RN option, NEIT AS), 4 BSN (RIC, URI, Salve Regina, Providence College), 1 accelerated BSN (JWU), 4 RN-to-BSN
  (NEIT, RIC, URI, Salve Regina) and 14 graduate APRN programs: FNP 6 (NEIT MSN and ASN-to-MSN bridge, RIC's BSN-to-DNP dual AGACNP/FNP, Salve MSN and
  BSN-to-DNP, URI MS), PMHNP 3 (URI, Salve MSN and BSN-to-DNP), AGACNP 1 (RIC MSN), AGPCNP 1 (URI), CNS 2 (RIC MSN and DNP), CRNA 1 (RIC's BSN-to-DNP
  with St. Joseph Hospital School of Nurse Anesthesia). No midwifery, pediatric, neonatal or women's health NP program in Rhode Island.
- **Agreements (4):** CCRI ADN → RIC online RN-to-BSN (announced May 2025), CCRI ADN → URI RN-to-BS (signed Oct 1, 2026; conditional admission
  after the first CCRI semester), and NEIT's internal routes (ADN → RN-to-BSN, ADN → ASN-to-MSN FNP bridge).
- **Nurse Licensure Compact:** Rhode Island is a member (NLC implementation Jan 8, 2024, nursecompact.com map). Added to `NLC`.
- **Admissions:** 26 filled, 0 placeholders. Blocked catalogs (catalog.neit.edu, catalog.salve.edu, catalog.providence.edu 403; catalog.jwu.edu
  refused) were worked around with program pages, handbooks and www4.jwu.edu copies of JWU's pages. CCRI's prerequisite retake limit (two
  attempts, then a five-year wait) doesn't say which grade counts, so it is shown as check-the-text.
- **Spot check (2026-12-15):** CCRI ADN (2.7 GPA; BIOL 2201 or BIOL 1010 + physiology, ENGL 1010, PSYC 2010 with C; six-year limit on the
  physiology/A&P courses; HESI A2 80% reading/math, 75% vocabulary/grammar, scores don't expire; 200-point system; two attempts per prerequisite then
  a five-year wait; Fall 2027 window Feb 1 - Mar 31, 2027, spring Aug 1 - Sep 30; ACEN continuing accreditation, next visit Fall 2027 on the nursing
  page) matched; program length isn't published (null). URI BSN (3.00 GPA and C in BIO 220-223, CHM 103, CMB 201, NUR 100 plus URI 101; competitive,
  seats limited, placement after summer session 2 for fall only, change majors after two years or 60 credits (2026-27 curriculum sheet); Early Action
  Dec 1 / Regular Feb 1; no transfers; 120 credits in four years; $15,684 in-state 2026-27 and $950 per semester nursing charge in years 2-4 on the
  tuition page) matched. Salve Regina MSN-FNP (48 credits, as few as 28 months online, 3.0 GPA, statistics 3 credits within 8 years with C, BSN and RN
  license, rolling admission with six starts a year, CCNE; $869/$821 per credit and $1,000 one-time MSN fee on the 2026-2027 bursar page) matched;
  the bursar page is now cited in the notes of both Salve MSN records, and CCRI's nursing page in the ADN notes.
- **Tuition:** `RI.tuition` covers all 7 schools (College Scorecard 2025-26). CCRI is one statewide college (no district rate). JWU uses the
  Providence unit (Scorecard's best name match was JWU-Online).
- **Known gaps / owner attention:** **RIC nurse anesthesia** accreditation conflict: RIC's page says COA accreditation runs "through May 2026", the
  St. Joseph partner site says May 2036; RIC's page also shows Oct 5, 2026 interviews while the partner site gives a Spring 2027 application round
  (April 1 - July 1) and Fall 2027 interviews. **Salve Regina's 2025 board pass rate is 78.57%** (88.71% in 2024), the lowest of the Rhode Island RN programs that year.
  **URI RN-to-BS tuition** conflict: $433 per credit on the College of Nursing page (no year) vs $631 per credit (2025/26) on URI Online; and URI
  Online admits only residents of RI, CT, MA, NJ and NY. **RIC's BSN** application form is still the Fall 2026 one (Apr 15, 2026); the next
  deadline isn't posted. **JWU** lists no cohort after Spring 2027. **NEIT** MSN pages give ACEN status as both "Continuing" and "Initial". **CCRI**
  warns of upcoming Biology prerequisite changes without details, and its two pages disagree on which campuses run day vs evening/weekend cohorts.
  **Salve Regina's** BSN-to-DNP PMHNP credit total could not be confirmed (catalog 403; the DNP page says 72 for both tracks).

## Vermont (added 2026-12-15)

**3 schools / 14 programs / 3 agreements** in `data/schools/vt.js` (verified 2026-12-15 from each school's own site by four parallel research
agents plus a completeness sweep), with structured admissions for every program. One wave: pre-licensure programs, RN-to-BSNs and graduate APRN programs.

- **Roster:** the Vermont Board of Nursing (Office of Professional Regulation) "Nursing Education Programs in Vermont" PDF, linked from
  sos.vermont.gov/nursing/education-info (outside.vermont.gov/.../vermont_school_nursing_programs.pdf; "Rev. 7/2024, 6/2026, Reviewed 3/2025"). It names
  three schools with RN programs: University of Vermont (baccalaureate, master's, doctoral), Vermont State University (associate, baccalaureate,
  RN-to-BSN, master's, practical nursing) and Norwich University (baccalaureate, RN-to-BSN, graduate). A sweep of Champlain, Saint Michael's, CCV,
  Middlebury, Bennington, Landmark, Sterling, Vermont Law and Graduate School, closed colleges (Goddard, College of St. Joseph, Southern Vermont, Green
  Mountain) and the hospitals found no other public or nonprofit RN, RN-to-BSN or APRN program in Vermont, and no for-profit RN program. The COA list
  (Dec 1, 2026) has no Vermont nurse anesthesia program and the ACME list no Vermont midwifery program.
- **NCLEX-RN:** the board publishes **no per-program figures** (none on its pages; searches found only school announcements). As in Arizona, cards show
  each school's own published rate (BRIEF rule 6 exception): Vermont State A.S. 92% (2024; program page, footnoted to the Class of 2024 survey; a May 7,
  2025 school news post gives 142 of 154 first-attempt passes), Vermont State BSN (Castleton) 100% / 92.98% / 94.59% (2024 / 2023 / 2022), UVM BSN
  98.7% / 96.49% / 96.15% (2025 / 2024 / 2023; the page doesn't say first-time, so the card says so). UVM's direct-entry pages show 100% worded for
  all UVM nursing graduates, so no figure is shown on them. Norwich publishes no NCLEX-RN rate. A Jan 28, 2026 Vermont State news post gives
  ASN 90.30% (121 of 134) and BSN 100% (20 of 20) without a year; kept in the notes only.
- **Scope and exclusions:** practical nursing certificates (Vermont State) are PN-only. Not recorded: Vermont State's online MSN (nurse education),
  Norwich's MSN Nurse Educator and Clinical Nurse Leader tracks and post-graduate certificates, UVM's online generalist M.S., DNP Executive Nurse Leader,
  post-graduate DNP/APRN certificate and PhD. **UVM's RN-to-BS is not recorded**: its old page redirects to a 404, no current nursing page or the
  2026-27 handbook addendum mentions it (catalogue.uvm.edu returned 503 all day, so the catalogue status couldn't be read).
- **Programs:** 1 ADN (Vermont State A.S., **PN license required**: the second year of its 1+1+2 PN → A.S. → BSN track, at ten sites), 3 BSN (UVM,
  Vermont State at Castleton, Norwich), 1 accelerated BSN (Norwich, 18 months, also open to associate-degree holders), 2 direct-entry for non-nurses
  (UVM MEPN: pre-licensure year then the online M.S.; UVM DEPN: pre-licensure year then the FNP or AGNP DNP), 2 RN-to-BSN (Vermont State, Norwich,
  both online) and 5 graduate APRN (UVM BSN-to-DNP FNP and AGPCNP; Norwich online MSN FNP, AGACNP, PMHNP).
- **Agreements (3):** Vermont State A.S. → its online RN-to-BSN (Direct Progression Policy), UVM DEPN → UVM DNP FNP and AGPCNP. No Vermont State →
  UVM/Norwich articulation is published; employer partnerships (UVM Health Network with Vermont State and Norwich) aren't program agreements.
- **Nurse Licensure Compact:** member since Feb 1, 2022 (nursecompact.com map). Added to `NLC`.
- **Admissions:** 14 filled, 0 placeholders. catalog.vermontstate.edu (403) and catalogue.uvm.edu (503) were unreadable; program and admissions pages
  were used instead. Vermont State's Accuplacer minimums for health majors (261 English sections, 243 QAS) apply to the A.S. and RN-to-BSN.
- **Spot check (2026-12-15):** Vermont State A.S. (PN license required; one year, 70 credits minimum; ten sites; NLN CNEA continuing; 92% in 2024 and
  142/154 on the news post; C+ in BIO 2011/2012, BIO 1030, PSY 2070 from Fall 2025, science within 10 years; Accuplacer 261/243; Dec 1 priority
  deadline; $682 per credit / $16,368 a year in-state 2026-27) matched. UVM BSN (123 credits on campus; CCNE; 98.7/96.49/96.15%; Nov 1, 2026 and
  Jan 15, 2027 deadlines, transfer June 1, 2027; $16,938 resident / $46,655 out-of-state 2026-27, $3,058 comprehensive fee, $1,000 CNHS program fee;
  biology, chemistry and four years of math incl. trigonometry or pre-calculus) matched; "test-optional" wasn't on the cited pages and was removed.
  Norwich MSN FNP (online; CCNE; BSN, unencumbered RN license, 3.0 GPA or 3.0 in the last 60 hours, no GRE, letter of intent and recommendation;
  statistics and research with C+ on the program page; $825 per credit and $350 per term technology fee 2026-27; nursing starts Jan 18, May 10 and
  Aug 30, 2027) matched; the program page's "Credit Hours: 57" conflicts with the catalog's 45, now noted on the record.
- **Tuition:** `VT.tuition` covers all 3 schools (College Scorecard 2025-26). Vermont State is one statewide university (no district rate).
- **Known gaps / owner attention:** **UVM RN-to-BS** appears closed (see above): please confirm. **Vermont State's A.S. takes only licensed PNs**, so
  a brand-new student's Vermont State route starts with its PN certificate (not listed) or its Castleton BSN. **Vermont State BSN accreditation:** the
  BSN page says NLN CNEA *preaccreditation* while the RN-to-BSN (same "Bachelor's Degree in Nursing Program (system)") says continuing accreditation.
  **Norwich:** MSN FNP credits 45 (catalog) vs 57 (program page); statistics/research prerequisite grade C+ (program pages) vs B (2025-26 graduate
  handbook "Beginning Fall 2026"); the accelerated BSN's only published price is $23,430 per term (Summer 2026), so the card shows school-wide tuition;
  RN-to-BSN per-credit range $250-$415 unexplained. **UVM:** DNP deadline March 30 (program page) vs March 1 (Graduate College deadlines page); DNP
  tuition $720 per credit is a projected rate with no year (Graduate College lists $706 for 2026-27); Fall 2027 DNP curricula list 76.25 credits but
  their sections add to 80.25, and the AGNP page still shows 69.5. **Vermont State RN-to-BSN** length: "18 months" and "two-year program" on one page.

## Maine (added 2026-12-16)

**16 schools / 44 programs / 12 agreements** in `data/schools/me.js` (verified 2026-12-16 from each school's own site by four parallel research
agents plus a completeness sweep), with structured admissions for every program. One wave: pre-licensure programs, RN-to-BSNs and graduate APRN programs.

- **Roster:** the Maine State Board of Nursing's "RN Nursing Programs" page (maine.gov/boardofnursing/education/rn-nursing-programs, "Approved
  Educational Programs in Professional Nursing", associate and baccalaureate lists; no revision date on the page, read 2026-12-16). Associate: Beal
  University, Central Maine CC, Eastern Maine CC, Kennebec Valley CC, Maine College of Health Professions (formerly CMMC), Northern Maine CC, Purdue
  Global (Maine), Southern Maine CC, Washington County CC, York County CC. Baccalaureate: Beal, Husson, Saint Joseph's College, University of Maine,
  UM Augusta, UM Fort Kent, University of New England, University of Southern Maine. (The board's site answered automated requests with a CloudFront
  403 early in the run and then normally; nothing was worked around.) A sweep found no other public or nonprofit RN or APRN program (Thomas College,
  Unity, Maine Maritime and College of the Atlantic have none; UMPI hosts UMFK's BSN, UM Farmington and UM Machias host UMA's BSN).
- **NCLEX-RN:** the board's yearly "NCLEX-RN 'First Time' Test Takers Pass Rate" PDFs (calendar 2023, 2024, 2025, quarterly rows plus totals, linked
  from maine.gov/boardofnursing/education/maine-nursing-program-nclex-pass-rates). **Cross-check:** the per-program totals add up exactly to the
  board's statewide figures every year (2023: 972 tested / 889 passed; 2024: 935 / 860; 2025: 936 / 840), and match the board's 2023-2025 3-year
  average table. Washington County CC (0 takers in 2025, ACEN candidate from July 2026) is labeled new; York County CC has 2024-2025 only.
  The board reports one figure per school for BSN tracks (UMFK, USM, UNE, Saint Joseph's accelerated BSNs share their school's row).
- **Excluded:** **Beal University** (private for-profit per College Navigator, Bangor and Wilton; ADN, BSN and online RN-to-BSN/MSN not recorded).
  Not recorded: Saint Joseph's online RN-to-BSN ("currently not accepting applications") and its online AGACNP/AGPCNP/PMHNP/RN-to-MSN tracks (not on the
  board roster; PMHNP page refers to an October 2022 term); UNE's PMHNP MSN (in the 2025-26 catalog but gone from the nursing page, online pages 404)
  and its MaineHealth accelerated BSN partnership (0 students expected Aug 2026); UMaine's DNP-FNP (applications closed until 2027) and PhD (starts
  January 2027); post-master's DNPs (UMFK, USM), education/leadership tracks and certificates. Husson's RN-to-MSN (on the board page) and RN-to-BSN
  (2022 news item) aren't on Husson's current site.
- **Programs:** 13 ADN (8 community colleges incl. LPN bridges at KVCC, NMCC and SMCC; MCHP ADN and its LPN/paramedic bridge; Purdue Global's Maine
  ASN; York County CC roster-only), 8 BSN (UMaine, UMA at six sites, UMFK at Fort Kent and UMPI plus its LPN-to-BSN, USM, Husson, Saint Joseph's, UNE),
  4 accelerated BSN (UMFK, USM, Saint Joseph's hybrid, UNE), 6 RN-to-BSN (UMA, UMFK online and YourPace, USM, MCHP, Purdue Global) and 13 graduate APRN
  (FNP at UMaine, USM, Husson, Saint Joseph's, Purdue Global; AGACNP at UMFK, USM, Husson; PMHNP at UMFK, USM, Husson; Purdue Global AGPCNP; UNE DNP
  nurse anesthesia, the state's only CRNA program). No midwifery, pediatric, neonatal or CNS program is open in Maine.
- **Agreements (12):** CMCC → UMFK (2+2, June 2024-June 2027), USM (2025), UMA (STAT Transfer form) and Purdue Global (effective Jan 1, 2022 for five
  years); EMCC → UMFK and USM; NMCC → UMFK (news items 2015/2022) and USM (Nov 2023 transfer map); SMCC → UMFK (2+2, June 2024-June 2027); MCHP and
  Purdue Global ADN → their own RN-to-BSN; USM BSN → USM PMHNP (3.3 GPA). Not recorded: YCCC → USM (expired April 2026), SMCC → USM and SMCC →
  Purdue Global/Saint Joseph's (PDFs 404), out-of-state partners (SNHU, WGU).
- **Nurse Licensure Compact:** member (board's RN licensure requirements, rev. 7.8.25: "The State of Maine is a member of the Nurse Licensure
  Compact"). Added to `NLC`.
- **Admissions:** 42 filled, 2 placeholders (York County CC: yccc.edu 403 on every page; UMFK LPN-to-BSN: criteria only in catalog.umfk.edu, 403).
  Purdue Global's and Husson's catalogs timed out (program-page facts only); catalog.uma.edu, catalog.umfk.edu and catalog.sjcme.edu returned 403.
- **Spot check (2026-12-16):** Southern Maine CC ADN (TEAS 66.1/72.3/68.8/57.4/66.7%, 3 attempts 30 days apart; B- in A&P I with lab, English
  Composition and Dosage Calculations; Apr 1 / Sept 1 review-form deadlines, next seats South Portland Fall 2027 and Brunswick Spring 2028; Brunswick
  cohort 16 months; ACEN on the program page) matched; "69 credits" wasn't on any SMCC page read and was removed, and the program's source now points to
  its program page. USM accelerated BS (CCNE; 3.0 GPA from the latest degree; Statistics, A&P I and II (no lab), Microbiology with lab at C or better,
  may be in progress until the May start; Oct 1 deadline, early-January decisions; $483 per credit in-state 2026-27 = $14,490 / 30 credits) matched;
  the bonus point is for "each Supportive Course" (the page doesn't name them), so the wording was corrected. UNE DNP nurse anesthesia (36 months from
  September; COA through fall 2031; $1,830 per credit and $69,540 / $75,030 / $31,110 / $7,320 by year, 2026-27; 3.0 cumulative and science GPA; B in
  upper-division biochemistry within 5 years, C in statistics; 18 months critical care, ACLS and PALS, three letters, interview by invitation; Feb 1,
  2027 deadline) matched.
- **Tuition:** `ME.tuition` covers 14 schools (College Scorecard 2025-26; the Maine Community College System charges one statewide in-state rate, so
  no district rate). Left out: Maine College of Health Professions (not on Scorecard's Maine list) and Purdue Global (its federal record is filed
  under Indiana; its card shows its own $315 per quarter credit).
- **Known gaps / owner attention:** **Maine College of Health Professions** was part of the Central Maine Healthcare sale to Prime Healthcare
  Foundation; its Nov 13, 2026 notice says federal Title IV aid is currently unavailable pending reinstatement (students made whole through May 2027),
  and its RN-to-BSN page shows an ACEN candidacy that expired 12/19/2025. **Saint Joseph's College** carries a NECHE notation (Nov 21, 2024) about
  financial resources; it is open and admitting. **UNE** awaits ACEN's reaccreditation decision after a March 2026 visit. **Washington County CC**'s
  page claims an 89% 2025 licensure pass rate while the board shows no 2025 takers. **Purdue Global's Maine ASN site:** Bangor (availability notice),
  Augusta (form message) or Waterville (board roster). **Central Maine CC:** minimum points 19 (catalog) vs 32 and 45 (admissions page); fall-only
  (catalog) vs fall and spring cohorts. **Eastern Maine CC:** fall-only (applicant page) vs summer and fall (program page); Dec 30 vs Dec 31 priority
  date; TEAS scores "preferred minimum" vs "minimum". **USM:** accelerated BS 15 vs 16 months; AGACNP fall deadline April 1 vs August 1; BSN page
  shows only passed 2026 deadlines. **KVCC's LPN-to-ADN** is recorded as LPN-only (it admits graduates of a board-approved PN program; the page doesn't
  say a license is required). The **UMFK LPN-to-BSN** and **York County CC** records hold only what the board roster confirms.
