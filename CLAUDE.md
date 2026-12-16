# Nursing Pathways — notes for Claude Code

A static website that maps every nursing career path, from CNA to doctorate, with take-home pay, school cost, time and practical details for the western US. A second page shows real schools, prerequisites and transfer routes toward a chosen job in **Colorado, Arizona, California, Missouri, Washington, Oregon, Nevada, Idaho, Utah, Montana, Wyoming, New Mexico, Alaska, Hawaii, North Dakota, South Dakota, Nebraska, Kansas, Oklahoma, Texas, Minnesota, Iowa, Arkansas, Louisiana, Wisconsin, Illinois, Mississippi, Michigan, Indiana, Kentucky, Alabama, Ohio, Florida, West Virginia, South Carolina, Virginia, Pennsylvania, Maryland, the District of Columbia, Delaware, New Jersey, New York, Connecticut, Rhode Island, Vermont and Maine**. Live at https://nursingpaths.com.

The owner is not a developer. Explain choices in plain language, show results (screenshots, a running preview) instead of describing code, and ask before big structural changes.

## Files

```
index.html          Career map page (markup only)
schools.html        Schools and programs page (route through real programs toward a job)
css/site.css        All styles for the map page; schools.css builds on its tokens
css/schools.css
js/data.js          Data + pure calculations: roles (N), edges (E), pay (PAY), taxes (FED, STAX, net),
                    cost of living (RPP), loan rates (RATE), costs (COST, STEP, ROUTES), value (VAL)
js/app.js           Everything that touches the page: tiered map, job details panel, glossary popups. Also holds some content tables (GATES, COMPETITIVE, AID,
                    LIFE, practice rules NLC/NPFPA/CRNAOPT, STARTS, GLOSS, SYN)
js/schools.js       Schools page script
data/schools/       School, program and transfer data, one file per state: co.js, az.js, ca.js, mo.js, wa.js, or.js, nv.js, id.js, ut.js, mt.js, wy.js, nm.js, ak.js, hi.js, nd.js, sd.js, ne.js, ks.js, ok.js, tx.js, mn.js, ia.js, ar.js, la.js, wi.js, il.js, ms.js, mi.js, in.js, ky.js, al.js, oh.js, fl.js, wv.js, sc.js, va.js, pa.js, md.js, dc.js, de.js, nj.js, ny.js, ct.js, ri.js, vt.js, me.js
docs/               SCHOOLS_SPEC.md, DATA_SOURCES.md, QA_HISTORY.md, START_PROMPT.md
tests/smoke.py      Playwright check of the main flows on laptop, phone and 200% zoom
tests/check_data.js Data rules for every data/schools/*.js file; tests/check_links.py monthly source-link check
tools/state-build/  Adding a state: BRIEF.md (research rules), build_state.py, add_tuition.py; admissions: ADMISSIONS_BRIEF.md,
                    admissions_inputs.js, apply_admissions.js (not published)
docs/ADD_A_STATE.md Standard procedure for adding a state; docs/STATE_QUEUE.md = order (west to east) and status
```

`data.js` and `app.js` are plain (non-module) scripts, so their top-level `const`s are shared and the
site works from a double-clicked file as well as from a web server. Keep it that way unless there is a
clear reason; `fetch()` of JSON needs a server, so the schools page should either serve over HTTP
(fine once hosted) or load its data as `.js` files.

## Run it

- Quick look: open `index.html` in a browser.
- Like the hosted site: `python3 -m http.server 8000` in this folder, then open http://localhost:8000
- Test: `pip install playwright && python -m playwright install chromium && python tests/smoke.py`
- Data rules: `node tests/check_data.js` (sources, dates, ids, links between records; `--stale-days=270` lists
  records due for re-checking). Source links: `python tests/check_links.py` (honest user agent; 403s are "couldn't
  check", not broken).
- **Publishing:** GitHub Pages builds from the `Test and deploy` workflow (.github/workflows/deploy.yml): every push
  to `main` runs the data rules + smoke test and only publishes if both pass (only site files are published, not
  tests/docs). `Monthly data check` (1st of each month) opens a GitHub issue listing broken source links and
  records older than 270 days.
- **Report an error:** `REPORT_FORM` at the top of js/data.js holds the owner's Google Form address and the two
  `entry.NNNN` field ids (from the form's "Get pre-filled link"). Empty = no report links shown.

## Standing decisions (from the owner — keep these)

1. **Facts come first.** Every number has a published source or is labeled "Estimate". Never invent a
   figure, school, course, requirement or agreement. If something can't be confirmed, say so on the page.
2. **All pay is take-home (after federal, FICA and state tax).** No gross/net toggle.
3. **Cost of living** is an optional checkbox that adjusts what pay *buys*; it never changes the paycheck.
4. **The map is a six-step tiered layout** (Start here → Nursing school → RN license → Work as an RN →
   More school → Advanced roles). Lines appear only for the selected job, with its route drawn thicker.
   "Start here" shows CNA/LPN under "Optional: work first as" and, below them, what you actually need to start
   nursing school (labels, not jobs): "High school diploma or GED" (ADN, BSN, Diploma RN) and "Bachelor's degree in
   another field" (accelerated BSN, direct-entry MSN). A school route draws a solid line from its requirement;
   CNA/LPN → school lines are dotted (optional), so the map never reads "you need a CNA first" (owner, 2026-11-11).
5. **Phones:** tapping a job keeps you on the map; a "↓ details below" pill appears and the details stay at
   the bottom of the page. The owner rejected a pop-up bottom sheet and an inline summary card — don't
   bring those back without asking.
6. **Reset map** exists in two places (pinned to the map's top-right corner, and in the job details on phones).
7. **The old "route builder" with real schools was removed** because it confused people on the career map.
   Real schools belong on `schools.html` only. The map page links there with one button per job.
8. Plain language throughout, 12px minimum text, works at 200% zoom with no sideways scrolling,
   light and dark mode, reduced-motion respected.
9. **The map is the focus.** The owner removed the four quick-question buttons ("What pays most?" etc.), the
   "Show only jobs that are…" schedule filters and the Map/List toggle with the list view (2026-11-11). Don't bring
   them back without asking. Each job's details still show its schedule tags and pay.
   Later the same day the owner also removed the search box, "My situation" (state picker, "I'm starting as",
   cost-of-living toggle, the chip row and "next steps") and the "Read top to bottom" note. The map now always uses
   US-average pay and taxes; saved state/start choices from older visits are cleared. The owner may add a search bar
   back later — the old search code is in git history (before this change). The schools page keeps its own pickers.

## Data rules for the schools page

- Every school fact carries `source_url` and `last_verified` (YYYY-MM-DD), and the page shows both.
- Prefer primary sources: state boards of nursing, school catalogs and program pages, signed
  articulation agreements, IPEDS/College Navigator. Secondary sources only to find primary ones.
- Prerequisites, costs and pass rates change yearly — store the academic year they apply to.
- When sources disagree or are unclear, record it in a `notes` field and show "Check with the school".

## Current state

- Map page: done and user-tested (3 rounds, see docs/QA_HISTORY.md). Published earlier as a Claude artifact.
- Schools page: route view is built. It reads `?job=&state=&finish=&school=&start=`. `start` is the map's
  "I'm starting as" key (shown as a picker on the page too): RN holders (`adnrn`/`bsnrn`/`msnap`) get no
  starting school and a route that begins after the credentials they hold; `bach` lists schools with an
  ABSN/direct-entry program; `lpn` shows a note that LPN bridges aren't listed yet. With no `school`, the
  page opens on **"Help me choose"**: a card per starting school in the state (entry program, length, latest
  NCLEX pass rate, published cost, programs-to-goal) with sort/filter, each with "See this route". The school
  dropdown is grouped by institution type. Every route starts with a **"Your route at a glance"** strip
  linking to each step card. `costUnit()` decides whether a cost.amount is per credit / per year / whole
  program (a basis that merely mentions "credit" is not enough). Each state file ends with `XX.tuition`:
  school-wide yearly tuition from the College Scorecard API (2025-26; see docs/DATA_SOURCES.md), shown only
  for entry programs without a published price and as the comparison's fallback cost / "Lowest yearly
  tuition" sort. It uses the career map's credential
  graph (shared `to`/`byId` from data.js) to sequence credentials through the RN license, then renders a
  numbered route of real programs with prerequisites, admission, cost, NCLEX pass rates, accreditation,
  the connection to each next school, and a source link + "last checked" date on every record. Data lives
  one file per state (`data/schools/co.js`, attached to `window.SCHOOLS`). **Colorado is complete** (verified
  2026-11-05, 28 schools / 53 programs, ~27 start schools), built against the Colorado Board of Nursing's
  authoritative approved-program lists (dpo.colorado.gov/Nursing/Education — RN Associate, RN Baccalaureate,
  Direct-Entry MSN), which also supply the board-verified NCLEX pass rates stored on each program. It covers
  every board-approved, accredited pre-licensure route: all ADN community colleges, every university
  Traditional + Accelerated BSN (CU Anschutz, UCCS, UNC, CSU Pueblo, Colorado Mesa, MSU Denver, Adams State,
  Regis, Colorado Christian, AdventHealth, Concordia-Denver, Colorado Mountain, Denver College of Nursing),
  the one Direct-Entry MSN (CSU Pueblo 3+2), 8 RN-to-BSN completions, CU Anschutz's APRN specialties + UNC
  FNP, and Rocky Vista's CRNA. New interim-approval programs (Red Rocks, Community College of Aurora) are
  included and labeled. **Deliberately excluded** (private for-profit / unaccredited chains, per
  SCHOOLS_SPEC scope): Arizona College of Nursing, Grand Canyon, Galen, Concorde, Casa Loma. Community
  College of Denver is excluded too (no standalone ADN — only LPN + a transfer pathway). Not yet added: the
  LPN/CNA entry tier and LPN-to-ADN bridges (a separate layer). `open_entry:true` marks a program that admits
  anyone holding the prior credential (route offers it with no per-school agreement); same-school steps use
  `agreements` (type "internal"); a `BSNEQ` (BSN/ABSN) start skips the RN-to-BSN step. The route walks only
  the EDUCATION backbone (RN→BSN→grad), ignoring the career map's experience shortcuts, and shows "other
  verified options" per step. Unconfirmed facts and source conflicts (e.g. FRCC/Lamar accreditation and GPA)
  are shown honestly, never guessed. See docs/SCHOOLS_SPEC.md and docs/DATA_SOURCES.md.
- Arizona: built in `data/schools/az.js` (same format; attached to `window.SCHOOLS.AZ`). 15 schools / 42
  programs (verified 2026-11-05): all four universities' pre-licensure BSN + Accelerated BSN (ASU, UArizona,
  NAU, GCU) with their APRN/NP specialties (FNP, PMHNP each at 4 schools; CRNA at ASU + UArizona; CNM at
  UArizona; Adult-Gero, Peds, Women's Health) and two Direct-Entry MSNs (ASU MEPN, UArizona MEPN); the
  MaricopaNursing consortium (shared AAS at 8 metro-Phoenix colleges) plus 8 more community-college ADNs
  (Pima, Central Arizona, Eastern Arizona, Mohave, Yavapai, Arizona Western, Coconino, Cochise, Northland
  Pioneer); RN-to-BSN completions (ASU, NAU, Yavapai); and Creighton's Phoenix ABSN. Arizona's signature
  route is the **Concurrent Enrollment Program (CEP)** — earn a community-college ADN and a university BSN
  at the same time (ASU/NAU/GCU) — noted on the Maricopa ADN. The AZ Board of Nursing list/NCLEX table sit
  behind Cloudflare, so facts (incl. each school's own published pass rate) come from the schools' own
  sites. Excluded (private for-profit): Arizona College of Nursing, Chamberlain, West Coast University;
  GCU is included and labeled (its nonprofit status is contested). AZ uses many entrance exams (HESI, TEAS,
  NLN, Kaplan). See docs/DATA_SOURCES.md.
- California: built in `data/schools/ca.js` (attached to `window.SCHOOLS.CA`; loaded by schools.html).
  **128 schools / 278 programs / 94 agreements** (waves 1-2 verified 2026-11-06; wave 3 added 2026-11-16 = every
  remaining public or non-profit school on the BRN roster: 72 community colleges, 13 more CSU campuses incl. the
  RN-to-BSN-only CSU Monterey Bay and Cal Poly Humboldt, 19 private non-profits; details in DATA_SOURCES). Wave 1: the CSU
  pre-licensure BSN backbone (Long Beach, San Diego State, Sacramento State, SF State, Fullerton) + Fullerton
  Accelerated BSN + SF State Entry-Level Master's; three community-college ADNs; five RN-to-BSN completions.
  Wave 2: UCLA, UC Irvine, UCSF, UC Davis, Samuel Merritt, Loma Linda, USF, USD, Azusa Pacific and five more
  community-college ADNs (Santa Rosa, Sacramento City, Fresno City, Mt. SAC, Riverside), adding the graduate
  APRN layer — FNP, PMHNP, Adult-Gero primary/acute, Peds, Neonatal NP, CNS, Nurse-Midwifery (UCSF, ACME-
  conditional) and CRNA (Samuel Merritt, Loma Linda, UC Davis). WHNP has no open California program yet (routes
  fall back out of state, flagged). Paused/pending and excluded: UCSF MEPN (paused) and MS (closed), SDSU ASBSN. Built from the **California BRN
  approved-program list** (rn.ca.gov/education/rnprograms.shtml) and the **BRN by-school NCLEX pass-rate table**
  (rn.ca.gov/education/passrates.shtml); ASSIST.org for CC→CSU/UC transfer. **California is NOT an NLC state** —
  the cross-state hand-off tells movers they need licensure by endorsement; CA RN-to-BSN programs require a CA
  RN license and several online ones are CA-residents-only (noted on each card). Excluded (for-profit /
  unaccredited chains, per scope): West Coast, Chamberlain, Carrington, Unitek, Stanbridge, Gurnick, Arizona
  College of Nursing, etc.; SDSU's Accelerated 2nd-Bachelor's (pending BRN/CCNE approval) and SF State's
  concurrent ADN-BSN are not yet included. **California State University, Fresno ("Fresno State")** was
  added 2026-11-06 — pre-licensure BSN (impacted; BRN-approved, CCNE), RN-to-BSN, and the MSN Family NP
  option. Its PMHNP and FNP post-master's certificates require an already-licensed NP, so they're add-on
  certs, not entry routes, and were deliberately left out; Fresno City College (the community-college ADN)
  was already a separate institution. `NLC` (compact member states) moved from app.js to data.js so the
  schools page shares it. Later waves: UC + private universities, more community-college ADNs by region, and
  APRN/CRNA/CNM specialties.
- Missouri: built in `data/schools/mo.js` (`window.SCHOOLS.MO`), **47 schools / 168 programs / 58 agreements**
  (verified 2026-11-11) from the Missouri State Board of Nursing roster and its per-program NCLEX reports (2023-2025).
  Introduces `bridge_from` on LPN/paramedic bridge programs (shown only to "LPN / LVN" starters). Missouri is an NLC
  state. Exclusions and gaps are in docs/DATA_SOURCES.md. `MO.tuition` covers 43 schools (the rest are explained in DATA_SOURCES). The career
  map's pay-state list has no Missouri (no BLS pay data there yet), so map links don't preselect Missouri.
- Washington: built in `data/schools/wa.js` (`window.SCHOOLS.WA`), **44 schools / 91 programs / 17 agreements**
  (verified 2026-11-11) from the Washington State Board of Nursing roster (Nov 9, 2026) and its NCLEX school report
  (2023-2025). 28 community/technical colleges (many offer LPN bridges and their own RN-to-BSN), UW/WSU/EWU and the
  private nonprofits (Gonzaga CRNA, Seattle U and UW midwifery). NLC state. `WA.tuition` covers 43 schools.
  Exclusions and gaps are in docs/DATA_SOURCES.md.
- Oregon: built in `data/schools/or.js` (`window.SCHOOLS.OR`), **27 schools / 50 programs / 17 agreements**
  (verified 2026-11-12) from the Oregon State Board of Nursing approved-programs list and its NCLEX pass-rate PDF
  (2023-2025, OHSU shown by campus). 17 community colleges (OCNE co-admission to OHSU; seven now award their own RN-to-BSN),
  OHSU's six campuses and DNP APRN programs, and the private nonprofits. Not an NLC state. `OR.tuition` covers 23
  schools. Exclusions and gaps are in docs/DATA_SOURCES.md.
- Nevada: built in `data/schools/nv.js` (`window.SCHOOLS.NV`), **9 schools / 31 programs / 6 agreements**
  (verified 2026-11-13) from the Nevada State Board of Nursing program list (Sept 23, 2026) and its yearly NCSBN program
  reports (2023-2025). Four community/state colleges (CSN, TMCC and GBC run their own RN-to-BSN), Nevada State, UNLV
  (incl. Direct Entry MSN, CNM, CRNA), UNR (Reno + Lake Tahoe), Roseman and Touro (graduate/RN-to-BSN only). About
  40% of Nevada's 2025 first-time NCLEX-RN takers came from excluded for-profit schools. Not an NLC state. `NV.tuition` covers 7
  schools. Exclusions and gaps are in docs/DATA_SOURCES.md.
- Idaho: built in `data/schools/id.js` (`window.SCHOOLS.ID`), **9 schools / 25 programs / 10 agreements**
  (verified 2026-11-14) from the Idaho Board of Nursing program list (dopl.idaho.gov/bon) and its NCLEX table (2023-2025).
  Four district community colleges (ADNs, most with LPN bridges), Boise State, Idaho State (incl. Accelerated BSN, DNP
  FNP/PMHNP and the new nurse anesthesia DNAP), Lewis-Clark State (incl. a new Direct-Entry MSN), BYU-Idaho and NNU.
  Excluded for-profits (Carrington, Eagle Gate) were about 24% of 2025 first-time NCLEX-RN takers. NLC state.
  `ID.tuition` covers 8 schools (BYU-Idaho left out: two-tier church/non-member tuition). Details in docs/DATA_SOURCES.md.
- Utah: built in `data/schools/ut.js` (`window.SCHOOLS.UT`), **12 schools / 43 programs / 8 agreements**
  (verified 2026-11-16). Utah approves programs by accreditation and keeps no separate list, so the roster is DOPL's
  NCLEX-RN table (2023-2025; per-program rows match the state totals exactly). Public universities and colleges (U of U
  DNP NP/midwifery tracks, USU, Weber, SUU, Utah Tech, Snow, UVU, SLCC), BYU, Westminster (CRNA), Roseman South Jordan
  and WGU. Excluded for-profits (Nightingale, Joyce, Provo College, Eagle Gate and others) were about 56% of 2025
  first-time NCLEX-RN takers. NLC state. `UT.tuition` covers 10 schools (BYU and Roseman left out). Details in docs/DATA_SOURCES.md.
- Montana: built in `data/schools/mt.js` (`window.SCHOOLS.MT`), **14 schools / 26 programs / 2 agreements**
  (verified 2026-11-16) from the Montana Board of Nursing roster (Sept 11, 2026) and its per-program NCLEX table (2023-2025).
  Six two-year colleges, three tribal colleges (typed community college), MSU Bozeman (5 campuses, accelerated BSN, DNP
  FNP/PMHNP/midwifery), MSU-Northern, Montana Tech, Carroll and Touro Montana (new BSN). No for-profit RN programs in
  Montana; University of Providence excluded (closing after 2026-27). No CRNA program in the state. NLC state.
  `MT.tuition` covers 12 schools. Details in docs/DATA_SOURCES.md.
- Wyoming: built in `data/schools/wy.js` (`window.SCHOOLS.WY`), **8 schools / 16 programs / 7 agreements**
  (verified 2026-11-17) from the Wyoming State Board of Nursing program list (wsbn.wyo.gov/education) and its yearly NCLEX
  statistics (2023-2025). Seven community colleges (all ADN; Casper and Central Wyoming LPN bridges, LCCC and Northwest
  LPN advanced placement) and the University of Wyoming (BSN, accelerated BRAND, online BSN Completion, DNP FNP/PMHNP).
  Every college ADN feeds UW's BSN Completion through the statewide ReNEW curriculum. No for-profit, CRNA or midwifery
  programs in Wyoming. NLC state. `WY.tuition` covers all 8 schools. Details in docs/DATA_SOURCES.md.
- New Mexico: built in `data/schools/nm.js` (`window.SCHOOLS.NM`), **22 schools / 40 programs / 14 agreements**
  (verified 2026-11-17) from the New Mexico Board of Nursing program list (July 2026) and its End of Year 2025 NCLEX table
  (2023-2025; UNM's BSN shown by site). Community and branch colleges (ADNs; CNM, Doña Ana, Clovis and NMJC LPN bridges), UNM
  (BSN, accelerated BSN, DNP FNP/AGACNP/PNP/PMHNP/midwifery), NMSU (BSN, accelerated, DNP FNP/PMHNP and the state's only
  CRNA), WNMU, NNMC, ENMU and NMHU (RN-to-BSN/FNP) and GCU's Albuquerque site (labeled). Signature route: **NMNEC** dual
  degree — students at six colleges co-enroll in UNM's BSN. Excluded for-profits: Brookline, Carrington, Pima Medical.
  NLC state. `NM.tuition` covers 21 schools. Details in docs/DATA_SOURCES.md.
- Alaska: built in `data/schools/ak.js` (`window.SCHOOLS.AK`), **2 schools / 8 programs / 1 agreement**
  (verified 2026-11-18). The board's web pages are behind bot protection, so the roster and NCLEX figures come from its own
  meeting PDFs (January 2026 meeting book: calendar-year chart 2022-2025, rates only). University of Alaska Anchorage (AAS at
  12 distance sites, BSN at Anchorage/Fairbanks/Mat-Su, online RN to BS, MS FNP and PMHNP) and Alaska Pacific University (ADN,
  LPN-to-RN bridge, RN-to-BSN). Excluded: Charter College (for-profit). Not an NLC state (the 2026 compact bill didn't pass).
  `AK.tuition` covers both schools. Details in docs/DATA_SOURCES.md.
- Hawaii: built in `data/schools/hi.js` (`window.SCHOOLS.HI`), **8 schools / 33 programs / 8 agreements**
  (verified 2026-11-18) from the Hawaii Board of Nursing's recognized-schools list (Feb 2026) and its 2025 NCLEX report (the
  board publishes only the latest year, so cards show 2025 only). Three UH community colleges (ADN + LPN bridge each; all feed
  UH Mānoa's/UH Hilo's RN-to-BS), UH Maui College (new BSN, first cohort Fall 2026; LPN-to-ASN), UH Hilo (BSN, RN-to-BSN, DNP
  FNP), UH Mānoa (BS, Graduate Entry Program, online RN-to-BS, DNP FNP/AGPCNP/PMHNP), Chaminade (BSN, MSN/DNP FNP/PNP/PMHNP)
  and HPU (BSN, LPN-to-BSN, RN-to-BSN, online MSN/DNP FNP/PMHNP/AGACNP under a CCNE show-cause directive). No for-profit RN
  programs on the roster; no CRNA or midwifery program in Hawaii. Not an NLC state. `HI.tuition` covers all 8 schools.
  Details in docs/DATA_SOURCES.md.
- North Dakota: built in `data/schools/nd.js` (`window.SCHOOLS.ND`), **11 schools / 30 programs / 25 agreements**
  (verified 2026-11-19) from the North Dakota Board of Nursing approved-programs page (ndbon.org/academic/nursing-programs)
  and its Nursing Education Annual Reports (NCLEX by **fiscal year**, FY2022-23 to FY2024-25, shown as "2024-25" etc.).
  The four Dakota Nursing Program consortium colleges (1+1 ladder: PN year, then the AAS RN year), NDSCS (ADN + LPN-to-RN),
  NDSU (Fargo + Bismarck BSN, accelerated BSN, LPN-to-BSN, RN-to-BSN, DNP FNP), UND (BSN, RN-to-BSN, MS/DNP FNP and PMHNP,
  DNP nurse anesthesia), Minot State, Dickinson State (new traditional BSN), University of Mary and University of Jamestown
  (new ASN and direct-entry MSN in Fargo). Excluded: Rasmussen University (for-profit). NLC state. `ND.tuition` covers all
  11 schools. `new_programs` in nclex.json now also accepts single program ids. Details in docs/DATA_SOURCES.md.
- South Dakota: built in `data/schools/sd.js` (`window.SCHOOLS.SD`), **12 schools / 32 programs / 9 agreements**
  (verified 2026-11-19) from the South Dakota Board of Nursing approved-programs page (sdbon.org, updated Oct 9, 2026) and its 2025
  Annual Nursing Education Report (the board posts only the latest year, so cards show 2025 only; Oglala Lakota's 7 takers get counts,
  no rate). Four technical colleges (LPN-to-RN bridges only; the statewide 2023 agreement feeds SDSU's and USD's RN-to-BSN), Oglala
  Lakota, Dakota Wesleyan (new A.S. in Rapid City/Sioux Falls, BSN, RN-to-BSN), Northern State (new BSN), SDSU (BSN at three sites,
  accelerated, new online BSN for SD residents, RN-to-BSN, DNP FNP/PMHNP), USD (BSN, LPN-BSN, RN-BSN, DNAP), Augustana (BSN, ABSN, MSN
  AGACNP/CNS), Mount Marty (BSN, MSN FNP/PMHNP, DNAP) and University of Sioux Falls (site blocked automated reading). No for-profit RN
  programs on the roster. NLC state. `SD.tuition` covers all 12 schools. Details in docs/DATA_SOURCES.md.
- Nebraska: built in `data/schools/ne.js` (`window.SCHOOLS.NE`), **18 schools / 68 programs / 17 agreements**
  (verified 2026-11-20) from the Nebraska Board of Nursing approved-programs PDF (Oct 2026). The board's site posts no per-program NCLEX table,
  so ADN cards use the board's 2021-2025 NCLEX-RN table as posted by Mid-Plains CC (ADN rows only; passed counts match NCSBN's Nebraska totals)
  and BSN cards show the school's own published rate or "check with the school". Six community colleges (four LPN-to-ADN bridges; Central and
  Metro are PN-then-RN ladders), UNMC (BSN at five campuses, ABSN, RN-to-BSN, MSN/DNP FNP/AGACNP/PNP/PMHNP), Creighton (BSN, ABSN, DNP NP
  tracks incl. NNP), Clarkson and Bryan (CRNA), Nebraska Methodist, College of Saint Mary, Midland, Nebraska Wesleyan, Union Adventist, WGU,
  Herzing (graduate NP only) and Bellevue (RN-to-BSN). No for-profit RN programs on the roster. NLC state. `NE.tuition` covers 15 schools.
  Details in docs/DATA_SOURCES.md.
- Kansas: built in `data/schools/ks.js` (`window.SCHOOLS.KS`), **37 schools / 81 programs / 80 agreements**
  (verified 2026-11-20) from the Kansas State Board of Nursing prelicensure roster (rev 2025-12) and its Multi-Year Pass Rates RN table
  (2023-2025, rates only, no counts). 15 community colleges and 5 technical colleges (many "1 + 1" PN-then-RN ladders or bi-level programs,
  13 LPN/paramedic bridges), KU (BSN at Kansas City and Salina, DNP FNP/AGACNP/PMHNP/midwifery, nurse anesthesia; Community College Nursing
  Partnership with 8 colleges), Wichita State (incl. the K-State Manhattan site), Washburn, Fort Hays State (guaranteed RN-to-BSN admission
  from 16 colleges), Pittsburg State, Emporia State and 11 private nonprofits (Newman CRNA, Saint Mary FNP/PMHNP). Excluded: Chamberlain,
  Galen, Rasmussen (for-profit), Donnelly (no new admits), KU and MNU direct-entry MSNs (not on the roster yet). NLC state.
  `KS.tuition` covers 36 schools. Details in docs/DATA_SOURCES.md.
- Oklahoma: built in `data/schools/ok.js` (`window.SCHOOLS.OK`), **32 schools / 88 programs / 17 agreements**
  (verified 2026-11-21) from the Oklahoma Board of Nursing ADN/BSN lists (rev 09/23/26) and APRN list, and its ten-year NCLEX-RN table
  (cards show 2023-2025; 2025 has counts). 14 two-year colleges (each with an LPN or LPN/paramedic bridge; online bridge rows shown by
  track), Mid-America Christian (new ADN), OU (BSN at six sites, ABSN, LPN-BSN, RN-BSN, DNP FNP/PMHNP/NNP/CNS), Oklahoma State (new BSN),
  UCO, NWOSU (DNP FNP), SWOSU, RSU, Langston, ECU, NSU (new BSN), Southeastern (RN-BSN only), Tulsa (BSN, online ABSN, DNP FNP/AGACNP/CRNA),
  OCU (DNP FNP/AGACNP/PMHNP), ORU, OBU, Oklahoma Christian, OKWU, SNU. Excluded: ATA College and Central Oklahoma College (for-profit), OU's
  CRNA (COA accreditation pending, not enrolling). Several sites blocked automated reading (RSU, UCO, OSU, OSU-OKC, NEO, OSUIT). NLC state.
  `OK.tuition` covers all 32 schools. Details in docs/DATA_SOURCES.md.
- Texas (wave 1): built in `data/schools/tx.js` (`window.SCHOOLS.TX`), **107 schools / 228 programs / 93 agreements**
  (verified 2026-11-21) from the Texas Board of Nursing approved-RN-programs roster (11/12/26) and its five-year NCLEX-RN table (cards show
  2023-2025 with counts; 2025 and 2024 rows match the board totals exactly). Wave 1 = every public/nonprofit pre-licensure program (55 two-year
  colleges, 29 public universities, 23 private nonprofits incl. Covenant's diploma; UT Austin and Texas Lutheran alternate/direct-entry MSNs) and
  their RN-to-BSNs; 64 LVN/paramedic bridges. **Graduate APRN programs are wave 2.** Excluded: 15 for-profit schools (Galen, Chamberlain, Baptist Health
  SHP, South University, Rio Grande Valley College and others); Texas Health School and Texas School of Health Sciences not researched
  (ownership unconfirmed). NLC state. `TX.tuition` covers 98 schools (community colleges in-district). Details in docs/DATA_SOURCES.md.
- Texas (wave 2, 2026-11-22): graduate APRN layer added from the BON's 2025 graduate program survey (DSHS/TCNWS): 94 NP/CRNA/CNM/CNS
  programs at 33 schools, incl. new Baylor College of Medicine and Texas Wesleyan (nurse anesthesia) and Lubbock Christian (RN-to-BSN,
  FNP); Texas A&M-Victoria and Texas A&M-Central Texas added for their RN-to-BSNs. Texas now **112 schools / 325 programs / 98 agreements**; FNP, PMHNP, peds, AGACNP, CRNA
  (8 programs), CNM (Baylor, TTUHSC), CNS (UT Austin) and WHNP (TWU) routes stay in Texas. `TX.tuition` covers 102 schools.
- Minnesota: built in `data/schools/mn.js` (`window.SCHOOLS.MN`), **46 schools / 104 programs / 60 agreements**
  (verified 2026-11-22) from the Minnesota Board of Nursing approved-professional-programs page and its 2025 annual education report
  (roster + APRN list), with NCLEX-RN from the board's 2022-2025 table (cards show 2023-2025 with counts). 22 Minnesota State/tribal colleges
  (18 LPN bridges in all), the Minnesota State universities (St. Cloud State's RN-to-BS memo covers 22 colleges; Bemidji State's Operation
  LEAD), UMN (BSN, Master of Nursing entry, DNP NP/CNS/midwifery/anesthesia), St. Catherine, St. Thomas (new BSN + entry MSN), St. Scholastica,
  Mayo (nurse anesthesia) and other private nonprofits. Excluded: Rasmussen, Chamberlain, Capella, Walden (for-profit); Minneapolis School of
  Anesthesia (new DNAP not yet enrolling). Not an NLC state. `MN.tuition` covers 45 schools. Details in docs/DATA_SOURCES.md.
- Iowa: built in `data/schools/ia.js` (`window.SCHOOLS.IA`), **37 schools / 86 programs / 44 agreements**
  (verified 2026-11-23). The board's roster sheet link was dead ("410 Gone"), so the roster is the board's Nursing Education & Licensing
  Data Report (approved program sites) checked against its "RN Program Data 2025" NCLEX-RN table (calendar 2021-2025 with counts; cards show
  2023-2025; 2024 rows match NCSBN's Iowa total). 15 community colleges (PN-then-ADN ladders; 8 LPN-only entries; UI's RN-BSN 3+1 with 14
  colleges), the University of Iowa (BSN, Master's entry, DNP NP tracks and nurse anesthesia), Iowa State (new ABSN, RN-to-BSN), UNI (new BSN
  and ABSN), Purdue Global's Iowa ASN (public per IPEDS; operated with Kaplan) and 18 private nonprofits (Allen, Mercy, St. Luke's, Briar Cliff, Morningside
  and others). Excluded: Iowa Wesleyan (closed), Upper Iowa (RN-to-BSN closed), Clarke DNP (teach-out). No for-profit RN programs on the roster.
  NLC state. `IA.tuition` covers 35 schools. Details in docs/DATA_SOURCES.md.
- Arkansas: built in `data/schools/ar.js` (`window.SCHOOLS.AR`), **36 schools / 94 programs / 33 agreements**
  (verified 2026-11-23) from the Arkansas State Board of Nursing approved-program pages (ADN, BSN, post-baccalaureate) and its 5-year NCLEX
  tables (fiscal years July-June, shown as "2025-26" etc.; rows add up exactly to the board totals). 19 two-year colleges (ARNEC consortium and
  many LPN/paramedic-only RN programs; 25 bridges in all), Arkansas State (ADN, BSN, ABSN, FNP/AGACNP/PMHNP, nurse anesthesia), UAMS (BSN, ABSN,
  MNSc and DNP NP tracks, new midwifery, nurse anesthesia), UARK, UCA (RN-to-BSN list covers 16 colleges), ATU, HSU, UAFS, UAM, UALR, SAU,
  UAPB (RN-BSN only) and private nonprofits (Harding incl. MEPN, JBU, Ouachita, Philander Smith, Baptist Health, Jefferson Regional).
  Excluded: Southeast Arkansas College and UAPB's BSN (closed to new admissions). No for-profit RN programs on the roster. NLC state.
  `AR.tuition` covers 33 schools. Details in docs/DATA_SOURCES.md.
- Louisiana: built in `data/schools/la.js` (`window.SCHOOLS.LA`), **31 schools / 111 programs / 19 agreements**
  (verified 2026-11-24) from the Louisiana State Board of Nursing approved-programs PDF and its annual reports' per-program NCLEX-RN tables
  (calendar 2023-2025 with counts; rows add up exactly to the board totals). 10 two-year colleges (each with an LPN-to-RN track; 20 bridges in
  all), Baton Rouge General's diploma school, NSU (ASN, BSN, ABSN, MSN NP tracks, nurse anesthesia; RN-to-BSN list covers 10 schools), LSU Health
  New Orleans (BSN, CARE accelerated, DNP NP/CNS/midwifery/anesthesia), the ICMSN universities (McNeese, Nicholls, Southeastern, UL Lafayette),
  ULM, Grambling, Southern (Baton Rouge, New Orleans, Shreveport), LSUA, Louisiana Tech and private nonprofits (FranU CRNA, Loyola, Tulane's new
  ABSN, Dillard, Holy Cross, Louisiana Christian, Herzing Metairie, William Carey's Baton Rouge site). Excluded: Chamberlain (for-profit).
  Dillard is on board probation. NLC state. `LA.tuition` covers 28 schools. Details in docs/DATA_SOURCES.md.
- Wisconsin: built in `data/schools/wi.js` (`window.SCHOOLS.WI`), **39 schools / 132 programs / 140 agreements**
  (verified 2026-11-24) from the Wisconsin Board of Nursing's Approved In-State Nursing Schools list (dsps.wi.gov, rev Aug 26, 2026) and
  its yearly NCLEX-RN tables (2025 on the board's NCLEX page; 2023-2024 from the board's yearly PDFs via web.archive.org after the DSPS site
  moved). The board counts "exams delivered" per program and doesn't say they're first-time only; its totals don't match NCSBN's Wisconsin
  first-time figures (it seems to count Wisconsin programs' graduates wherever they test), so cards say so. 16 WTCS technical colleges (PN-exit
  ADN ladders; 14 LPN and 3 paramedic bridges) and Lac Courte Oreilles (tribal), the UW System (Madison, Milwaukee incl. Parkside/Waukesha sites
  and Direct Entry MN, Eau Claire, Oshkosh incl. nurse anesthesia, Green Bay; Stevens Point and Superior RN-to-BSN only), and private
  nonprofits (Marquette CNM/CRNA, Viterbo and Edgewood CRNA, Alverno, Bellin, Carroll incl. a Milwaukee ADN, Concordia, Herzing's three
  campuses, Lakeland's new BSN with Moraine Park and others). Most agreements come from the 2021 WTCS → UW BSN@Home statewide agreement.
  Excluded: Arizona College of Nursing, Bryant & Stratton, Rasmussen (for-profit). NLC state. `WI.tuition` covers all 39 schools.
  Details in docs/DATA_SOURCES.md.
- Illinois (wave 1): built in `data/schools/il.js` (`window.SCHOOLS.IL`), **78 schools / 147 programs / 79 agreements**
  (verified 2026-12-07) from IDFPR's Illinois Approved Nursing Education Programs list (rev Nov 24, 2026) and its five-year NCLEX table
  (first-time, calendar 2021-2025 with counts; cards show 2023-2025; 2025 rows within 6 of the state total). Wave 1 = every public/nonprofit
  pre-licensure program and RN-to-BSN: 39 district community colleges (29 LPN/paramedic bridges in all), the public universities (UIC with
  regional sites and its MSN for non-RNs, Illinois State, NIU, EIU, WIU, Chicago State, SIU Carbondale, SIUE, Governors State RN-to-BSN) and
  private nonprofits (Loyola, DePaul, Rush, North Park, Elmhurst, Aurora, Lewis, USF, Bradley, Methodist, the OSF and HSHS hospital colleges,
  Trinity QC, Blessing-Rieman, Lakeview and others; 13 entry-level master's). **Graduate APRN programs are wave 2.** Excluded: Chamberlain
  and Rasmussen (for-profit); CAAN Academy and Ambria College of Nursing at Judson (ownership unconfirmed); Trinity Christian (closed),
  Graham's diploma (phasing out), NEIU's entry-level master's (not admitting yet). Every program has an admissions record (147 filled).
  Not an NLC state. `IL.tuition` covers 70 schools (community colleges in-district). Details in docs/DATA_SOURCES.md.
- Illinois (wave 2, 2026-12-07): graduate APRN layer added (roster = the Illinois Nursing Workforce Center's 2022 advanced-practice grid,
  checked against each school's current site): 88 NP/CRNA/CNM/CNS programs at 21 schools (UIC DNP tracks incl. midwifery and new nurse
  anesthesia; Rush; Loyola; DePaul with Endeavor Health/NorthShore anesthesia; Rosalind Franklin; Bradley; Lewis; both OSF colleges; SIUE;
  Millikin and others) plus RN-to-BSNs at new schools McKendree and Benedictine. Illinois now **80 schools / 237 programs / 79 agreements**;
  FNP, PMHNP, adult-gero, peds, neonatal, CRNA (6), CNM (UIC), WHNP and CNS routes stay in Illinois. `IL.tuition` covers 72 schools.
- Mississippi: built in `data/schools/ms.js` (`window.SCHOOLS.MS`), **25 schools / 70 programs / 20 agreements** (verified 2026-12-07,
  one wave). In Mississippi the IHL Board of Trustees (not the Board of Nursing) approves nursing degree programs, so the roster and the
  NCLEX-RN figures come from the IHL 2026 Annual Report for Nursing Degree Programs (calendar 2023-2025, **rates only, all test takers incl.
  repeats**). 15 community colleges (ADNs, most with LPN/paramedic bridges; Coahoma admits only LPNs), Alcorn and MUW ASNs, BSNs at UMMC,
  USM, William Carey, MUW, Mississippi Christian University (formerly Mississippi College), Belhaven, Alcorn, Delta State and Blue Mountain
  Christian, MSU Meridian's entry-level MSN, and graduate FNP/PMHNP/AGACNP/PNP plus nurse anesthesia (USM, UMMC). UMMC's RN-to-BSN Early
  Entry links 13 colleges. Delta State, East Mississippi and East Central sites couldn't be read (placeholders). No for-profit RN programs
  on the roster. NLC state. `MS.tuition` covers 23 schools. Details in docs/DATA_SOURCES.md.
- Michigan (wave 1): built in `data/schools/mi.js` (`window.SCHOOLS.MI`), **57 schools / 106 programs / 101 agreements** (verified
  2026-12-08) from the Michigan Board of Nursing's approved-programs list (Sept 3, 2026) and its NCLEX program summaries (first-time,
  calendar 2024-2025 with counts; rows add up exactly to the state totals; the 2023 file couldn't be found). Wave 1 = every public/nonprofit
  pre-licensure program and RN-to-BSN: 29 community colleges (22 LPN/paramedic bridges; KBOCC tribal), 14 public universities (new BSNs at
  Central Michigan and Michigan Tech) and 14 private nonprofits (Detroit Mercy's Novi master's entry, Baker, Davenport, Madonna and others).
  **Graduate APRN programs are wave 2.** Excluded: Arizona College, Chamberlain, Dorsey (for-profit); Siena Heights (closed 2026). UM-Flint,
  EMU and University of Michigan admissions pages blocked automated reading (placeholders). Not an NLC state. `MI.tuition` covers all 57
  schools (community colleges in-district). Details in docs/DATA_SOURCES.md.
- Michigan (wave 2, 2026-12-08): graduate APRN layer added from each school's own site (cross-checked with the COA and ACME lists): 63
  NP/CRNA/CNM/CNS programs at 12 schools (UMich incl. midwifery, MSU, Wayne State, Oakland-Beaumont, Detroit Mercy, GVSU, Madonna and
  others; no new schools). Michigan now **57 schools / 169 programs / 101 agreements**; FNP, adult-gero, peds, PMHNP, neonatal, CNS, CRNA (4)
  and CNM (UMich) routes stay in Michigan. UM-Flint and EMU graduate programs left out (sites blocked); UMich admissions are placeholders.
- Indiana (wave 1): built in `data/schools/in.js` (`window.SCHOOLS.IN`), **34 schools / 77 programs / 6 agreements** (verified 2026-12-08)
  from the Indiana State Board of Nursing's approved-schools list (printed July 16, 2026) and its ASN/BSN annual pass-rate tables (cards show
  2023-2025 with counts; totals match NCSBN's Indiana first-time figures within about 1%; nine Ivy Tech campuses' 2024 cells repeat 2023 and are
  left out). Wave 1 = every public/nonprofit pre-licensure program and RN-to-BSN: **Ivy Tech is one statewide college** (one ASN record for 23
  locations, one "Transition to ASN" bridge), Vincennes, the IU campuses (core-campus BSN shares one board row), Ball State, Indiana State, Purdue,
  Purdue Northwest, USI, WGU's Indiana BSN, Purdue Global (RN-to-BSN) and 17 private nonprofits (Saint Francis now owns Leffler Academy; Butler and
  Saint Mary's entry-level master's). **Graduate APRN programs are wave 2.** Excluded: Caris, Fortis, Jersey College, South College, Chamberlain
  (for-profit). Goshen's site blocked automated reading (placeholders). NLC state. `IN.tuition` covers 32 schools. Details in docs/DATA_SOURCES.md.
- Indiana (wave 2, 2026-12-08): graduate APRN layer added from each school's own site (cross-checked with the COA and ACME lists): 53
  NP/CRNA/CNS programs at 21 schools (IU and four regional campuses, Purdue, USI, Purdue Global, WGU, UIndy incl. neonatal NP, Marian and
  Evansville nurse anesthesia, and others; no new schools). Indiana now **34 schools / 130 programs / 6 agreements**; FNP, adult-gero, peds,
  PMHNP, WHNP, neonatal, CNS and CRNA (2) routes stay in Indiana; no midwifery program in Indiana. Goshen's FNP left out (site blocked).
- Kentucky: built in `data/schools/ky.js` (`window.SCHOOLS.KY`), **37 schools / 119 programs / 70 agreements** (verified 2026-12-09,
  one wave incl. graduate APRN) from the Kentucky Board of Nursing's Approved Nursing Programs list (which also lists MSN/DNP programs) and its
  program pass-rate table (first-time, calendar 2021-2025 with counts, only takers within a year of finishing; rows reproduce the board's yearly
  averages exactly; cards show 2023-2025). The 16 KCTCS colleges (12 LPN/paramedic bridges; four KCTCS-wide RN-to-BSN guides: NKU, Kentucky
  State, UofL concurrent enrollment, Thomas More), UK and UofL (NP tracks; UofL nurse anesthesia), EKU, WKU (LPN-to-ASN, MEPN), NKU, Morehead,
  Murray State (nurse anesthesia), Kentucky State and private nonprofits (Bellarmine nurse anesthesia, Frontier midwifery/FNP/PMHNP/WHNP,
  Spalding, Thomas More, Midway, Campbellsville, Lindsey Wilson, Cumberlands, Union, UPIKE, Berea, KCU, Asbury's new BSN). Excluded: ATA,
  American National, Beckfield, Galen, Sullivan (for-profit); LMU's Corbin ADN (closing); UofL's MEPN (status unclear). Admissions 119 filled.
  NLC state. `KY.tuition` covers 35 schools (Berea and Frontier left out). Details in docs/DATA_SOURCES.md.
- Alabama: built in `data/schools/al.js` (`window.SCHOOLS.AL`), **40 schools / 123 programs / 24 agreements** (verified 2026-12-09,
  one wave incl. graduate APRN) from the Alabama Board of Nursing's CY2025 approved pre-licensure and graduate program reports, with NCLEX-RN
  from the board's yearly reports (calendar 2023-2025, **rates only**, the board doesn't say whether repeat takers count). The 21 Alabama
  Community College System colleges (18 LPN/paramedic mobility bridges), UAB (NP tracks incl. neonatal and women's health, midwifery, nurse
  anesthesia, Accelerated Master's), South Alabama (NP tracks, CNS, LPN-to-BSN), UAH, UA (MEPN; direct freshman admission from 2027), Auburn,
  AUM, Troy (ASN, AMSN), JSU, UNA, UWA, Montevallo (new BSN), Athens State (RN-BSN only) and private nonprofits (Samford and University of
  Mobile nurse anesthesia, Tuskegee, Oakwood, Spring Hill, Faulkner's new BSN, Herzing Birmingham). Excluded: Arizona College, Jersey
  College, South University (for-profit per Scorecard). South Alabama's dual FNP/Emergency NP track is a note on its FNP card (an ENP record
  would break the site's "no verified program" tests; owner to decide). Admissions 123 filled. NLC state. `AL.tuition` covers 39 schools.
  Details in docs/DATA_SOURCES.md.
- Ohio wave 1: built in `data/schools/oh.js` (`window.SCHOOLS.OH`), **79 schools / 175 programs / 64 agreements** (verified 2026-12-09;
  pre-licensure + RN-to-BSN; graduate APRN programs are wave 2) from the Ohio Board of Nursing's approved RN programs list (Sept 17, 2026),
  with NCLEX-RN from the board's yearly "within 6 months" spreadsheets (2023-2025, counts, matched by NCLEX program code; 2025 checked against
  the board's pass-rate memo because the sheet's Grand Total cell is wrong). 21 community/technical colleges (many with their own RN-to-BSN),
  15 career-center LPN-to-RN diplomas plus Firelands and Trinity hospital diplomas, 8 private nursing colleges, 33 universities (6
  direct-entry master's), Heidelberg (RN-BSN only). Excluded: 18 for-profits (Fortis, Galen, Felbry, Hondros, Chamberlain, Arizona College,
  etc.); Bryant & Stratton pending ownership check (Scorecard now says nonprofit); Lourdes (closing); Franklin (site 403). Admissions 162
  filled + 13 placeholders. NLC state (Jan 1, 2023). `OH.tuition` covers 62 schools (career centers have none on Scorecard). Details in
  docs/DATA_SOURCES.md.
- Ohio (wave 2, 2026-12-10): graduate APRN layer added from each school's own site (cross-checked with the COA and ACME lists): 119
  NP/CRNA/CNM/CNS programs at 22 schools (Case Western incl. midwifery and two nurse anesthesia programs, Ohio State incl. midwifery, UC incl.
  midwifery, Kent State, Herzing Akron's online tracks, Akron, Wright State, Cedarville, UToledo, Ursuline, YSU with St. Elizabeth anesthesia and
  others), plus one new school, **Antioch University** (Otterbein's former NP programs; not yet CCNE-accredited). Ohio now **80 schools / 294
  programs / 64 agreements**; all nine COA nurse anesthesia programs included. Ohio State's on-campus BSN-to-DNP tracks, Malone's MSN and
  Franklin (site 403) left out; Ohio State's four on-campus MSN tracks are admissions placeholders (nursing.osu.edu 403).
- Florida wave 1: built in `data/schools/fl.js` (`window.SCHOOLS.FL`), **51 schools / 122 programs / 22 agreements** (verified 2026-12-10;
  public institutions only; private nonprofits are wave 2, graduate APRN programs wave 3) from the Florida Board of Nursing's Nursing Education
  Programs search (313 RN programs, most private for-profit) with NCLEX-RN from the board-posted NCSBN "Report 4" yearly per-program files (first-time,
  calendar 2023-2025 with counts; 2025 sum within 0.06% of the board's annual total). The 28 Florida College System colleges (ADNs, 27 LPN/paramedic
  bridges, each college's own RN-to-BSN; Valencia and Seminole State concurrent ASN-to-BSN with UCF), 10 state universities (BSNs, 7 accelerated
  BSNs, UWF Direct Entry MSN) and 13 district technical colleges (new LPN-to-RN diplomas). Board probation: MDC, Broward, SFSC, Tallahassee State
  ADNs. Admissions 112 filled + 10 placeholders (mostly technical colleges). NLC state. `FL.tuition` covers 38 schools (technical colleges have
  none on Scorecard). Details in docs/DATA_SOURCES.md.
- Florida wave 2 (2026-12-10): private nonprofits added (27 schools / 55 programs): Keiser (one school, ADN at 16 and BSN at 14 board-listed
  campuses, board figures by campus), University of Miami, Barry, Nova Southeastern, St. Thomas, Palm Beach Atlantic, ANHO, SABER, Ana G. Méndez,
  Herzing, Ave Maria, AdventHealth, Bethune-Cookman, Florida Southern, Southeastern, Webber, Inter American (Orlando, Spanish), UTampa, Saint Leo,
  Florida College, Jacksonville, Baptist University of Florida, Pensacola Christian, and the Florida programs of Excelsior, LMU, WGU and Indiana State.
  Florida now **78 schools / 177 programs / 24 agreements**; `FL.tuition` covers 58 schools. Utica's St. Petersburg site (closed), LMU's Tampa ASN
  (closing) and NSU's direct-entry MSN (not on NSU's site) not recorded; small schools not on College Scorecard left out (ownership unconfirmed).
  **Graduate APRN programs are wave 3.**
- Florida wave 3 (2026-12-11): graduate APRN layer added from each school's own site (cross-checked with the COA and ACME lists): 95
  NP/CRNA programs at 22 schools (FIU, Herzing's online tracks, USF, UM, NSU, PBA, UF, Barry, FAU, FGCU, JU, UNF, FSU, UCF, Keiser and others; no
  new schools). Florida now **78 schools / 272 programs / 24 agreements**; FNP, adult-gero, peds, PMHNP, WHNP and CRNA (all nine COA programs)
  routes stay in Florida; no midwifery, neonatal NP or CNS program is open in Florida. St. Thomas's MSN NP tracks, FSU's BSN-to-DNP PMHNP,
  AdventHealth's online FNP (site 403) and LMU Tampa/NSU nurse anesthesia (not on COA's list) left out and flagged.
- West Virginia: built in `data/schools/wv.js` (`window.SCHOOLS.WV`), **22 schools / 73 programs / 10 agreements** (verified 2026-12-11; one
  wave incl. graduate APRN) from the WV Board of Registered Nurses' approved-programs list (Oct 30, 2026) with NCLEX-RN from the board's program
  pass-rate table (first-time, calendar 2023-2025; 2025 with counts, rows sum within one tester of the state total). 7 community/technical
  colleges, 9 public universities, 4 private nonprofits, the St. Mary's/Marshall cooperative ADN, the WVU Medicine diploma school and Valley
  College (nonprofit since 2025); graduate FNP/PMHNP/CNM/CRNA (Marshall and WV Wesleyan PMHNP/midwifery delivered with Shenandoah, VA).
  Laurel, Salem, WVJC and Med-Care excluded (for-profit); Pierpont and Glenville not yet admitting. Admissions 73 filled. NLC state.
  `WV.tuition` covers 18 schools. Details in docs/DATA_SOURCES.md.
- South Carolina: built in `data/schools/sc.js` (`window.SCHOOLS.SC`), **34 schools / 86 programs / 21 agreements** (verified 2026-12-11; one
  wave incl. graduate APRN) from the SC Board of Nursing's approved RN programs list (July 2026) with NCLEX-RN from the board's ADN and BSN
  passing-rate tables (first-time, calendar 2021-2025 with counts; cards show 2023-2025; rows match the board totals exactly for 2023-2024).
  15 technical colleges (12 LPN/paramedic bridges), USC Columbia (MEPN, NP tracks, nurse-midwifery, nurse anesthesia with Prisma Health),
  USC Aiken/Beaufort/Upstate, Coastal Carolina, Clemson, MUSC (nurse anesthesia), Francis Marion, Lander, The Citadel and private nonprofits
  (Anderson, Bob Jones, Charleston Southern, Clinton, Coker, Columbia International, Newberry, Southern Wesleyan, Claflin). ECPI, Fortis,
  Galen, South University, Southeastern, Arizona College and Chamberlain excluded (for-profit); College of Charleston/MUSC BSN not yet
  approved. Citadel, Coker and Newberry BSNs on board Conditional approval. Admissions 77 filled + 9 placeholders. NLC state.
  `SC.tuition` covers 33 schools (MUSC left out). Details in docs/DATA_SOURCES.md.
- Virginia: built in `data/schools/va.js` (`window.SCHOOLS.VA`), **50 schools / 153 programs / 71 agreements** (verified 2026-12-12; one
  wave incl. graduate APRN) from the Virginia Board of Nursing's RN/PN Education Programs search (ADN, BSN and pre-licensure master's) with NCLEX-RN
  from the board's five-year ADN and BSN tables (calendar 2023-2025 with counts; no state total printed, so each row's percentage was checked against its
  counts). 22 VCCS colleges (19 LPN/paramedic bridges; ODU concurrent enrollment and UVA's VCCS guarantee), hospital colleges (Riverside, Southside,
  Bon Secours, Sentara/Batten, Centra), UVA (CNL master's ending after 2027, DNP NP tracks, CNS), VCU (entry MSN, nurse anesthesia), GMU, ODU (nurse
  anesthesia, midwifery with Shenandoah), Norfolk State, JMU, Longwood, Radford, UVA Wise, Virginia State, private nonprofits (Liberty, Shenandoah
  midwifery, Marymount, Hampton, EMU, Emory & Henry, Lynchburg, Averett, Ferrum, Randolph-Macon, Mary Baldwin nurse anesthesia, Bluefield, Regent) and
  GWU's Ashburn campus (labeled DC-based). ECPI, EVCC, Fortis, Galen, Standard, American National, Arizona College, Chamberlain, South University
  excluded (for-profit); Bryant & Stratton pending ownership check (as in Ohio); Saint Michael not on Scorecard. Admissions 137 filled + 16
  placeholders. NLC state. `VA.tuition` covers 46 schools. Details in docs/DATA_SOURCES.md.
- Pennsylvania wave 1: built in `data/schools/pa.js` (`window.SCHOOLS.PA`), **39 schools / 74 programs / 38 agreements** (verified 2026-12-12;
  public institutions, private two-year colleges and hospital diploma schools; private nonprofit universities are wave 2, graduate APRN wave 3)
  from the PA State Board of Nursing's approved professional nursing programs list (updated 10/20/26) with NCLEX-RN from the board's five-year
  table (first-time, Oct-Sep years 2022-23 to 2024-25 with counts; rows within 0.5% of the board total). 13 county community colleges (10 LPN
  bridges), Allegany College of Maryland's Everett campus, Lackawanna, Geisinger College, Penn College, Pitt-Bradford, the state-system
  universities (Commonwealth, PennWest, IUP, ESU, West Chester, Slippery Rock, Millersville RN-BSN), Penn State, Pitt, Temple and 12 hospital
  diploma schools (AHN, UPMC, Heritage Valley, McCloskey, St. Luke's, Reading Hospital). Excluded: Conemaugh, Roxborough, Jersey College, South
  College (for-profit); Meadville (ownership unconfirmed); Harcum moved to wave 2 (site 402). Penn State, Geisinger and Reading Hospital sites
  blocked automated reading. Admissions 70 filled + 4 placeholders. NLC state (July 7, 2025). `PA.tuition` covers 33 schools. Details in
  docs/DATA_SOURCES.md.
- Pennsylvania wave 2 (2026-12-12): private nonprofit universities added (40 schools / 100 programs / 27 agreements): Drexel, Penn, Villanova,
  Jefferson, La Salle, Saint Joseph's (Lancaster ASN and BSN), Holy Family, Widener, Gwynedd Mercy, Duquesne, Carlow, La Roche, Mount Aloysius,
  Mercyhurst, Harcum, Chatham (RN-BSN only) and 24 more. Pennsylvania now **79 schools / 174 programs / 65 agreements**; `PA.tuition` covers 73
  schools; admissions 93 filled + 7 placeholders for the wave. Misericordia not added (site 403); SJU's Philadelphia BSN left out (not on the
  roster). **Graduate APRN programs are wave 3.**
- Pennsylvania wave 3 (2026-12-12): graduate APRN layer added from each school's own site (cross-checked with the board's CRNP program list,
  COA and ACME): 110 NP/CNS/CNM/CRNA programs at 28 schools (Jefferson incl. midwifery, Penn incl. midwifery, Drexel, DeSales, Widener,
  Villanova, Pitt, Cedar Crest, Duquesne, Scranton, York and others; no new schools). Pennsylvania now **79 schools / 284 programs / 65
  agreements**; 15 nurse anesthesia programs (all open COA programs except Penn State's). Penn State (site 403) and Misericordia (403) not
  confirmable; closed or not-admitting tracks (Pitt BSN-DNP NP, Robert Morris, La Salle AGPCNP, Gwynedd Mercy, two closing anesthesia
  schools) left out and flagged. Admissions 110 filled. Details in docs/DATA_SOURCES.md.
- Maryland: built in `data/schools/md.js` (`window.SCHOOLS.MD`), **30 schools / 74 programs / 53 agreements** (verified 2026-12-13; one
  wave incl. graduate APRN) from the Maryland Board of Nursing's Registered Nursing Programs page (updated 06/08/2026) with NCLEX-RN from the board's
  yearly first-time PDFs (fiscal years July-June, shown as "2025-26" etc.; 2023-24 to 2025-26 with counts; rows add up exactly to the board totals).
  15 community colleges (13 LPN/paramedic bridges; UMSON, Frostburg, Towson and Stevenson dual-enrollment/ATB routes), Bowie State, Coppin State
  (board conditional approval), Frostburg (incl. LPN-to-BSN, FNP/PMHNP), Morgan State, Salisbury (DNP FNP), Towson (entry-level master's), UMGC (RN-BSN),
  UMSON (BSN at Baltimore and Shady Grove, MSN entry, DNP NP tracks, CNS, nurse anesthesia), Johns Hopkins (master's entry only: site 403, its
  graduate programs not listed) and private nonprofits (Hood, Loyola and McDaniel new BSNs, Notre Dame of Maryland, Stevenson, Washington Adventist).
  No for-profit RN programs on the roster; BCCC listed for non-compliance with board regulations. Admissions 68 filled + 6 placeholders. NLC state.
  `MD.tuition` covers 28 schools (community colleges in-district). Details in docs/DATA_SOURCES.md.
- District of Columbia: built in `data/schools/dc.js` (`window.SCHOOLS.DC`), **5 schools / 27 programs / 1 agreement** (verified 2026-12-13; one
  wave incl. graduate APRN) from the DC Board of Nursing's 2025 approved-programs list (BON approved 9/4/2025) with NCLEX-RN from the board's yearly
  first-time tables (calendar 2023-2025; 2023 with counts from the board-posted NCSBN report, rows add up exactly to the DC total; 2024-2025 rates
  only). Georgetown (BSN, ABSN, MS Entry to Nursing, online MS and BSN-to-DNP FNP/AG-ACNP/midwifery-WHNP/WHNP, DNAP nurse anesthesia), Catholic
  (BSN, ABSN, BSN-to-DNP AGACNP/FNP/PNP), Howard (BSN, LPN-to-BSN, RN-to-BSN, MSN FNP), Trinity Washington (BSN, part-time BSN, second-degree BSN,
  RN-to-BSN; 2025 pass rate below the board's 80%) and UDC (AASN on board conditional approval, RN-to-BSN). Saint Michael College of Allied Health
  excluded (for-profit per Scorecard); GWU's board-approved APRN programs are already in va.js (`gwu-virginia`), not duplicated. Admissions 27
  filled. Not an NLC jurisdiction. `DC.tuition` covers all 5 schools. Details in docs/DATA_SOURCES.md.
- Delaware: built in `data/schools/de.js` (`window.SCHOOLS.DE`), **5 schools / 25 programs / 5 agreements** (verified 2026-12-13; one wave
  incl. graduate APRN) from the Delaware Board of Nursing's Approved Delaware Nursing Education Programs page (updated 2026-07-08) with NCLEX-RN
  from the board's Annual NCLEX Statistics (school years Oct-Sep 2023-2025, counts; per-school rows add up to the board's program-type rows;
  the 2025 "Delaware Total" row says 451 passed where its rows add to 453). Delaware Tech (ADN at Owens/Stanton/Terry, LPN/Paramedic-to-ADN, RN-to-BSN),
  University of Delaware (BSN; MSN and BSN-to-DNP in FNP, AGPCNP, AGACNP, PNP, PMHNP; new MSN nurse-midwifery, ACME preaccredited), Delaware State
  (BSN, online MSN FNP and PMHNP), Beebe's Margaret H. Rollins School of Nursing (diploma; beebehealthcare.org pages 403, cost and accreditation
  not recorded) and Wilmington University (graduate-only here: RN-to-BSN, MSN and BSN-to-DNP FNP/PMHNP, BSN-to-DNP nurse anesthesiology; not on
  the board's pre-licensure list). No for-profit RN programs on the roster. NLC member (board Multistate License page; NLC state as of Jan 19, 2018). Admissions 25
  filled. `DE.tuition` covers 4 of 5 schools (Scorecard has no figures for Rollins). Details in docs/DATA_SOURCES.md.
- New Jersey: built in `data/schools/nj.js` (`window.SCHOOLS.NJ`), **40 schools / 129 programs / 40 agreements** (verified 2026-12-13; one
  wave incl. graduate APRN) from the New Jersey Board of Nursing's program lists (Associate Degree, Baccalaureate, Diploma, Entry Level MSN PDFs on
  its Nursing Program Information page) with NCLEX-RN from the board's NCLEX-RN Program Reports (NCSBN Report 4, all first-time candidates, calendar
  2023-2025 with counts; every program's rows add up to its totals; no state total is printed). 16 county colleges (UCNJ left out: its nursing runs only
  through the RWJBarnabas and JFK Muhlenberg diploma schools), five hospital diploma schools (Capital Health is leaving its Mercer County College
  cooperative and its students can't get federal aid now), Rutgers School of Nursing (BSN Newark/New Brunswick, Blackwood 2+2 with Camden County
  College, second-degree BS, DNP NP tracks, the state's only nurse anesthesia and midwifery programs), Rutgers-Camden, TCNJ (incl. neonatal NP),
  Rowan (RN-BSN and MSN NP only), TESU, Montclair State (entry-level MSN; new DNP not yet CCNE-accredited), Bloomfield College of MSU, Kean (new
  BSN; Jersey City accelerated BSN from the former NJCU), Ramapo, Stockton, William Paterson and private nonprofits (Seton Hall, FDU, Felician,
  Caldwell, Georgian Court, Monmouth, Saint Elizabeth, Saint Peter's). Rutgers' "FNP in Emergency Care" is recorded as an FNP (site has no ENP records).
  Excluded (for-profit per Scorecard): Berkeley, Best Care, Chamberlain, Eastern International, Eastwick, Jersey College (about 22% of 2025 first-time
  takers). Admissions 120 filled + 9 placeholders. NLC member (board's Nurse Licensure Compact page). `NJ.tuition` covers 37 schools (county colleges
  in-district). Details in docs/DATA_SOURCES.md.
- New York wave 1: built in `data/schools/ny.js` (`window.SCHOOLS.NY`), **54 schools / 90 programs / 76 agreements** (verified 2026-12-14;
  public SUNY and CUNY programs only; private nonprofits and hospital nursing colleges are wave 2, graduate APRN programs a later wave). NYSED has no
  readable approved-program list, so the roster is NYSED Office of the Professions' RN NCLEX Results 2023-2027 page (first-time, calendar 2023-2025
  with counts; associate rows within one tester of the 2025 total and exact for 2023), checked against each school's site. 33 community colleges
  (13 LPN/paramedic bridges; North Country's AAS is LPN-only, Jefferson a PN-then-AAS ladder, Nassau's RN program now a joint A.S./BSN with SUNY
  Empire) and 21 public universities (Hunter, Lehman, York, CSI, Medgar Evers, City Tech, CUNY SPS; Binghamton, Buffalo, Stony Brook, Downstate,
  Upstate, Brockport, Plattsburgh, Farmingdale, Empire State, Poly, Alfred State, Canton, Delhi, Morrisville). UB, Plattsburgh and Morrisville
  sites blocked automated reading (roster-only records; search-excerpt values not used). Admissions 84 filled + 6 placeholders. Not an NLC state.
  `NY.tuition` covers 51 schools. Details in docs/DATA_SOURCES.md.
- New York wave 2 (2026-12-14): private nonprofit colleges and hospital nursing colleges added (49 schools / 98 programs / 51 agreements):
  Cochran, Helene Fuld, Montefiore, Mount Sinai Phillips, Belanger, Maria, St. Peter's, Samaritan, Arnot Ogden, Pomeroy, Saint Elizabeth, St.
  Joseph's Syracuse, Rochester General, Finger Lakes Health, Trocaire, Touro, Excelsior, NYU, Columbia (Master's Direct Entry), Pace, Wagner, LIU,
  Adelphi, Molloy, Hofstra, Mercy, Iona, Rochester, St. John Fisher, D'Youville, St. Bonaventure and others; Siena and Le Moyne are dual degrees
  with hospital colleges. New York now **103 schools / 188 programs / 127 agreements**; admissions 95 filled + 3 placeholders for the wave;
  `NY.tuition` covers 93 schools. AMG, Monroe, Plaza, Swedish Institute, St. Paul's excluded (for-profit); Bryant & Stratton pending ownership
  check (as in Ohio/Virginia). St. Joseph's University site 403 (roster-only). **Graduate APRN programs are the next wave.**
- New York wave 3 (2026-12-14): graduate APRN layer added from each school's own site (no readable NYSED NP program list; cross-checked
  with COA and ACME): 110 NP/CNS/CNM/CRNA programs at 33 schools (Molloy, Stony Brook, NYU incl. midwifery, Hunter, Rochester, St. John Fisher,
  Columbia incl. midwifery, Downstate incl. midwifery, Binghamton, Lehman, Hofstra and others) plus new **Albany Medical College** (nurse
  anesthesia DNP). New York now **104 schools / 298 programs / 127 agreements**; six of the seven COA nurse anesthesia programs (UB's site 403).
  Not confirmable: University at Buffalo, SUNY Upstate, Utica, St. Joseph's University (sites blocked); closed or not-admitting tracks (Stony
  Brook midwifery, NYU post-BS DNP, Columbia pediatric DNP, LIU AGPCNP, Adelphi, Molloy CNS) left out and flagged; Touro's NP programs not yet
  accredited. Admissions 110 filled. Details in docs/DATA_SOURCES.md.
- Connecticut: built in `data/schools/ct.js` (`window.SCHOOLS.CT`), **17 schools / 75 programs / 4 agreements** (verified 2026-12-14; one
  wave incl. graduate APRN) from the Connecticut Board of Examiners for Nursing's Registered Nurse Education Programs page with NCLEX-RN from its
  NCLEX Pass Rates page (first-time, **rates only**, years as the board labels them; cards show 2024-2026). CT State Community College is one
  record with six ADN campuses (board figures by campus; ADN → Charter Oak RN-to-BSN guarantee), UConn (BS, CEIN accelerated by campus, online
  FNP/AGACNP/NNP), CCSU (incl. the entry-level DNAP with the Yale New Haven and Hartford hospital anesthesia schools), SCSU, WCSU (NP tracks, CNS),
  Eastern (new BSN), Charter Oak (RN-to-BSN) and private nonprofits (Yale GEPN and MSN specialties incl. midwifery and WHNP, Quinnipiac incl. the
  Hartford HealthCare CESI cohort, Fairfield incl. nurse anesthesia and midwifery, Sacred Heart incl. the former St. Vincent's AS, Goodwin,
  Bridgeport, USJ, Hartford, Albertus Magnus and Mitchell new BSNs). Excluded: Arizona College of Nursing (for-profit). Not recorded: Yale's new
  Master of Nursing (pending board approval), Fairfield's MEPN (apparently no longer offered), closed/paused Quinnipiac RN-to-BSN and CRNA, UConn
  AGPCNP. Goodwin's ADN is on board conditional approval. Admissions 74 filled + 1 placeholder. NLC member (implemented Oct 1, 2025). `CT.tuition`
  covers all 17 schools. Details in docs/DATA_SOURCES.md.
- Rhode Island: built in `data/schools/ri.js` (`window.SCHOOLS.RI`), **7 schools / 26 programs / 4 agreements** (verified 2026-12-15; one
  wave incl. graduate APRN). No separate approved-program list was found, so the roster is the RI Department of Health Nurses page NCLEX table
  (first-time, calendar years, **rates only**; cards show 2023-2025) plus Providence College's new BSN. CCRI (ADN at four campuses, LPN-to-RN option;
  CCRI → RIC and URI RN-to-BSN agreements), NEIT (AS, RN-to-BSN, MSN FNP and ASN-to-MSN bridge), RIC (BSN, RN-to-BSN, AGACNP, CNS, dual AGACNP/FNP
  DNP, nurse anesthesia DNP with St. Joseph), URI (BSN, RN-to-BS, MS FNP/AGPCNP/PMHNP), Salve Regina (BSN, RN-to-BS, MSN and BSN-to-DNP FNP/PMHNP),
  Johnson & Wales (accelerated BSN) and Providence College (new BSN). Admissions 26 filled. NLC member (Jan 8, 2024). `RI.tuition` covers all 7
  schools. Details in docs/DATA_SOURCES.md.
- Vermont: built in `data/schools/vt.js` (`window.SCHOOLS.VT`), **3 schools / 14 programs / 3 agreements** (verified 2026-12-15; one wave incl.
  graduate APRN) from the Vermont Board of Nursing's "Nursing Education Programs in Vermont" list (rev 6/2026: UVM, Vermont State University,
  Norwich). The board publishes **no per-program NCLEX-RN figures**, so cards show each school's own published rate where it has one (VTSU A.S. and
  BSN, UVM BSN; Norwich publishes none). Vermont State's A.S. admits **only licensed PNs** (its 1+1+2 PN → A.S. → BSN ladder; `bridge_from: lpn`), so
  the state's brand-new-student starts are the three BSNs, Norwich's accelerated BSN and UVM's two direct-entry programs (MEPN master's; DEPN into
  the FNP/AGNP DNP). Graduate: UVM DNP FNP and AGPCNP, Norwich online MSN FNP/AGACNP/PMHNP. No CRNA or midwifery program in Vermont. UVM's RN-to-BS
  is not recorded (pages gone/404). Admissions 14 filled. NLC member (Feb 1, 2022). `VT.tuition` covers all 3 schools. Details in docs/DATA_SOURCES.md.
- Maine: built in `data/schools/me.js` (`window.SCHOOLS.ME`), **16 schools / 44 programs / 12 agreements** (verified 2026-12-16; one wave
  incl. graduate APRN) from the Maine State Board of Nursing's RN Nursing Programs page with NCLEX-RN from the board's yearly first-time reports
  (calendar 2023-2025 with counts; rows add up exactly to the board totals). Seven Maine Community College System colleges (LPN bridges at KVCC, NMCC,
  SMCC; RN-to-BSN 2+2s with UMFK and USM), Maine College of Health Professions (ADN, LPN/paramedic bridge, RN-to-BSN; federal aid currently paused
  after its sale to Prime Healthcare Foundation), Purdue Global's Maine ASN, the University of Maine System (UMaine BSN and FNP; UMA BSN at six sites;
  UMFK BSN incl. UMPI, accelerated, LPN-to-BSN, AGACNP, PMHNP; USM BS, accelerated BS, FNP/PMHNP/AGACNP), Husson (BSN, NP tracks), Saint Joseph's
  (BSN, hybrid ABSN, FNP) and UNE (BSN, ABSN, the state's only nurse anesthesia DNP). Excluded: Beal University (for-profit). Admissions 42 filled +
  2 placeholders (York County CC site 403; UMFK LPN-to-BSN). NLC member. `ME.tuition` covers 14 schools. Details in docs/DATA_SOURCES.md.
- **Structured admissions (2026-11-24, Colorado pilot):** `XX.admissions` blocks (docs/ADMISSIONS_FIELDS.md,
  tools/state-build/ADMISSIONS_BRIEF.md, apply_admissions.js; checked by check_data.js) hold machine-readable
  prerequisites and admission rules for a future "where can I get in?" tool. States with one: CO, AZ, CA, MO, WA, OR, NV, ID, UT, MT, WY, NM, AK, HI, ND, SD, NE, KS, OK, TX, MN, IA, AR, LA, WI, IL, MS, MI, IN, KY, AL, OH, FL, WV, SC, VA, PA, MD, DC, DE, NJ, NY, CT, RI, VT, ME. The scheduled task
  re-researches the other built states one per run (docs/REFRESH_ADMISSIONS.md; queue in docs/STATE_QUEUE.md), then new states
  get the block as part of docs/ADD_A_STATE.md step 5b. Program cards (js/schools.js `admAdmissionHTML`/`admPrereqHTML`) show it in place of the
  older prerequisite/admission text; unreachable schools keep the old text plus a "couldn't re-check" note. Owner approved
  correcting the live records (2026-11-24). "When to apply" uses the record's own `deadline` (newest cycle) when present, else the program's `admission.deadline` (CO has none yet; 20 CO deadlines were updated by hand).
- **Adding states (restarted 2026-11-24: admissions refresh first, then new states):** a scheduled task ("Add next state", every 6 hours: 2am, 8am, 2pm, 8pm) follows docs/ADD_A_STATE.md and opens one
  pull request per state and merges it once every check passes (owner's decision, 2026-11-16; he reviews after it's
  live). It never pushes directly to main or merges with a failing check. The state list lives
  in `SCHOOL_STATES` (js/data.js) plus one `<script>` tag in schools.html.
- Hosting: live at https://nursingpaths.com (GitHub Pages, repo znelson88/nursing-pathways, published by the
  `Test and deploy` workflow after each push to `main` passes its checks). See README.md.
