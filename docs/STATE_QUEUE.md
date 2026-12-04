# State queue for the schools page

**Restarted (owner, 2026-11-24) with a new first job.** Each run of the scheduled task (every 6 hours) first works
through the **Admissions refresh** table below (docs/REFRESH_ADMISSIONS.md: re-research one built state's admissions
details, or one wave of a big state). When every refresh row is `done`, it goes back to adding new states from the
**New states** table (docs/ADD_A_STATE.md, which now includes the admissions research).

## Admissions refresh (built states, west to east)

Status values: `done` · `todo` · `in progress (branch admissions/xx), wave N of M next` · `PR open (#n)` · `blocked: reason`.

| # | State | Code | Programs | Waves | Status | Notes |
|---|---|---|---|---|---|---|
| — | Colorado | CO | 53 | 1 | done | Pilot, PR #32: 50 filled, 3 unreachable (Lamar, AdventHealth, CSU Pueblo 3+2) |
| 1 | Arizona | AZ | 42 | 1 | done | PR #34: 42 filled, 0 placeholders; ASU nurse anesthesia DNP pending COA accreditation; NAU campus/format closures and DNP not admitting (flagged) |
| 2 | California | CA | 278 | 3 | done | PR #35: 250 filled, 28 placeholders. Wave 1 (2026-11-24): 93 programs, 76 filled, 17 placeholders (12 LA Community College District programs + CCSF + Fresno City: sites return 403; USD entry-level MSN: pages unreadable; SFSU BSN + ELM: bulletin refused connections). Spot check passed (Pasadena ADN, SDSU BSN, UCLA DNP-FNP).  Wave 2 (2026-11-25): 94 programs, 91 filled, 3 placeholders (De Anza, Ohlone, Madera: sites return 403). Spot check: CSUB BSN and DNP-FNP matched; Palomar ADN corrected (ESL-only Fall 2020 date; GE recency). Flagged: College of the Sequoias year-round RN paused; Merced LVN-to-RN paused; Bakersfield LVN-RN not accepting applications; Mission College LVN-RN application closed with no next dates; Saddleback Fall 2027 is the final cohort under current criteria; Merritt Fall 2027 rules much stricter (3.0 GPAs, B grades). Wave 3 (2026-11-25): 91 programs, 83 filled, 8 placeholders (Simpson 2 and Pacific Union 4: sites return 403; Fresno Pacific RN-BSN: 403; Cal State LA ADN-BSN Collaborative: 403, only a 2022 brochure readable). Spot check: Weimar ASN, SJSU BSN, CSUSB DNP-FNP matched (Weimar science recency set to see_text: page says 5 and 7 years). Flagged: Point Loma not admitting transfers/LVN-to-BSN through 2026-27 and MSN-FNP not taking applications; Cal State LA standalone RN-BSN on hold; Sonoma traditional RN-to-BSN not admitting; SJSU LVN 30-unit not accepting; Westmont MEPN pending CCNE; Vanguard paused summer 2026; WesternU MSN-PMHNP not on the site |
| 3 | Missouri | MO | 168 | 2 | done | PR #36: 148 filled, 20 placeholders. Wave 1 (2026-11-25): 84 programs, 69 filled, 15 placeholders (Missouri State all 10: catalog.missouristate.edu returns 403; Mizzou traditional BSN: catalog refused connections; UMSL RN-BSN and 68C-BSN: bulletin refused connections; St. Charles ADN + LPN bridge: catalog 403). Spot check passed (OTC ADN, UMKC BSN, Mizzou FNP DNP). Flagged: Franklin Tech RN diploma applications closed, no next cycle posted; UMKC BSN-to-DNP paused for every track except CRNA until Aug 2027; UMKC CRNA values from an undated 2022 University Health PDF (program page 403); conflicts: Lincoln BSN fall/spring deadlines swapped between page and form, SEMO BSN deadlines swapped between page and handbook, MCC-KC prerequisite grade B vs C and three different Summer 2027 bridge deadlines, State Tech ACT/Accuplacer minimums differ between admissions page and handbook, Missouri State ABSN deadline Feb 1 vs Apr 1. Wave 2 (2026-11-25): 84 programs, 79 filled, 5 placeholders (Maryville Freshman and Fast Track BSN: catalog 403; College of the Ozarks BSN: catalog 403; Mercy Cape Girardeau ADN + LPN bridge: site 403). Spot check passed (Hannibal-LaGrange ASN, Missouri Western BSN, Goldfarb CRNA; CRNA PACU wording corrected). Flagged: no closures; Maryville Evening/Weekend BSN status unclear; Goldfarb CRNA now requires CCRN; WGU BSN lists no pre-application courses; SLU NP rolling admission; page-vs-handbook conflicts at Missouri Southern, Stephens, Park, Avila, Goldfarb, Truman, Missouri Western (see DATA_SOURCES.md) |
| 4 | Washington | WA | 91 | 1 | done | PR #37, 2026-11-26: 78 filled, 13 placeholders (WSU 4 and Gonzaga 5: sites return 403; Seattle Pacific: 403 and catalog refused connections; Whatcom: 403; Bellevue RN-BSN: 403, handbook defers to catalog; Walla Walla CC LPN bridge: pages 403, guide gives no LPN prerequisite list). Spot check passed (Skagit ADN, EWU BSN, UW DNP-FNP). Flagged: PLU BSN not accepting transfer applications for Spring or Fall 2027; WWCC LPN-ADN admission may be affected by curriculum revision; Centralia spring LPN entry every other year; conflicts at Shoreline, Bellingham Tech, Edmonds, Grays Harbor, Olympic, Pierce, LCC, CBC, Green River, Seattle U, Walla Walla U, UW Tacoma/Bothell (see DATA_SOURCES.md) |
| 5 | Oregon | OR | 50 | 1 | done | PR #38, 2026-11-26: 46 filled, 4 placeholders (Mt. Hood: 403 and catalog refused connections; Rogue: 403; Klamath ADN: catalog 403; Blue Mountain: prerequisite and points files need a login, catalog 403). Spot check passed (Clatsop ADN, Linfield BSN, OHSU DNP-FNP). Flagged: Oregon Coast LPN-to-RN not accepting applications in 2027; Klamath LPN-to-RN on hold for 2027; OHSU CRNA and CNM closed for this cycle; SWOCC prerequisites changed; OHSU RN-BSN now lists prerequisites; conflicts at Clackamas, Tillamook Bay, Bushnell, Lane, Umpqua, TVCC, OHSU, Walla Walla U, George Fox (see DATA_SOURCES.md) |
| 6 | Nevada | NV | 31 | 1 | done | PR #39 (merged 2026-12-01 once the local smoke test could run): 23 filled, 8 placeholders (TMCC 2: tmcc.edu 403 and catalog refused connections; UNLV 6 graduate programs: catalog.unlv.edu 403, and program pages defer to it). Spot check passed after two fixes (WNC ADN points ranges; UNR BSN 10-year CHEM/BIOL limit added); Touro MSN-FNP matched. No closures. Conflicts at WNC, GBC, Nevada State, UNR, Roseman, CSN (see DATA_SOURCES.md) |
| 7 | Idaho | ID | 25 | 1 | done | PR #40, 2026-12-01: 25 filled, 0 placeholders (9 agents, one per school). Spot check passed after fixes (CSI ADN prerequisites must be done before applying; ISU nurse anesthesia needs one chemistry course, not both); LCSC BSN matched. No closures. Conflicts at Boise State, BYU-Idaho, CSI, CEI, CWI, ISU, LCSC, NIC, NNU (see DATA_SOURCES.md) |
| 8 | Utah | UT | 43 | 1 | done | PR #41, 2026-12-01: 43 filled, 0 placeholders (4 agents). Spot check passed (Snow ADN, USU BSN, U of U DNP-FNP). No closures. Flagged: U of U four-semester BSN track ends after Spring 2028; BYU BSN prerequisites changed for Fall 2027; SLCC LPN bridge now needs the SJT; UVU ADN now a 3.0 prerequisite GPA plus interview; Weber RN-BSN prerequisite list emptied (courses are point criteria); conflicts at U of U, USU, Utah Tech, Snow, BYU, Roseman, WGU (see DATA_SOURCES.md) |
| 9 | Montana | MT | 26 | 1 | done | PR #42, 2026-12-01: 26 filled, 0 placeholders (6 agents). Spot check passed (Helena ADN, Montana Tech BSN, MSU DNP-FNP; Helena retake limit set to see_text: packet says both one retake each and two per course). No closures. Flagged: Carroll ABSN cost page says Summer 2027 cohort "Paused" while the program page takes applications; Missoula LPN bridge became the "Transition to RN Bridge" (more pathways; old URL 404); Blackfeet BSN still on conditional board approval; next-cycle packets not posted yet at MSU-Northern, MSUB, GFC, Helena, Blackfeet, Aaniiih Nakoda; conflicts at MSU Bozeman, Missoula, FVCC, GFC, Salish Kootenai, Montana Tech (see DATA_SOURCES.md) |
| 10 | Wyoming | WY | 16 | 1 | done | 2026-12-02: 16 filled, 0 placeholders (6 agents). Spot check passed (CWC ADN, UW BSN, UW DNP-FNP). No closures. Flagged: UW BRAND ABSN deadline moved to the second Thursday of October (May 2027 cycle closed); Eastern Wyoming publishes no deadline; Casper guide vs page prerequisite and GPA conflicts; conflicts at LCCC, Northwest, Western, Northern, CWC (see DATA_SOURCES.md) |
| 11 | New Mexico | NM | 40 | 1 | done | PR #44, 2026-12-02: 40 filled, 0 placeholders (5 agents; UNM read from its Spanish-language site copy after a certificate error; Mesalands only partly readable). Spot check passed after fixes (San Juan ADN, WNMU BSN timing and retake scope, UNM DNP deadline years). No closures. Flagged: UNM PNP-PC every-other-year cohort unclear for Fall 2027; UNM-Valencia 2027 dates TBA and policy vs page conflict; Luna and UNM-Valencia "approval with warning"; Navajo Tech first cycle (Aug 2026) likely passed; NMSU-Alamogordo and GCU Albuquerque still initial approval; CNM uses a random lottery; conflicts at SFCC, Clovis, NMSU, DACC, UNM-Taos, UNM-Gallup, NMJC (see DATA_SOURCES.md) |
| 12 | Alaska | AK | 8 | 1 | done | PR #45, 2026-12-02: 8 filled, 0 placeholders (4 agents). Spot check passed (UAA AAS, UAA BS, UAA MS-FNP; one ADN course label corrected). No closures. catalog.uaa.alaska.edu and APU's handbook, worksheet, flyer and catalog returned 403, so repeat-course rules are not_published. Flagged: UAA BS lists Spring 2027 sites but no spring deadline; UAA AAS 2027 sites "to be announced"; APU RN-BSN GPA 2.5 with exceptions and interview mentioned on only one page; APU Utqiagvik site not on the nursing page (see DATA_SOURCES.md) |
| 13 | Hawaii | HI | 33 | 1 | done | PR #46, 2026-12-02: 32 filled, 1 placeholder (UH Manoa GEPN: requirements page now shows Dental Hygiene). 4 agents. Spot check passed (Hawai'i CC ASN after a fix: prerequisite timing set to see_text because the info sheet and program page disagree; UH Manoa BSN; Chaminade MSN-FNP). Flagged: UH Manoa GEPN permanently closing after the Fall 2027 cohort; UH Maui LPN-to-ASN still "coming soon"; Hawai'i CC LPN-to-RN cohort not confirmed; Kaua'i CC no Fall 2027 application posted; UH Hilo BSN Fall 2027 deadline passed; HPU graduate CCNE show-cause notice; conflicts at Hawai'i CC, UH Hilo, UH Maui, Kaua'i CC, UH Manoa, Chaminade, HPU (see DATA_SOURCES.md) |
| 14 | North Dakota | ND | 30 | 1 | done | PR #47, 2026-12-03: 25 filled, 5 placeholders (University of Mary 4: catalog and online requirement pages 403; UND RN-to-BSN: prerequisites mentioned but not listed, catalog refused connections). 5 agents. Spot check passed after fixes (Bismarck State ADN: rubric total and Predictor attempts; Minot State BSN: Comp I/II one slot; UND nurse anesthesia matched). Flagged: University of Mary accelerated BSN missing from the 2026-27 handbook (possible closure); Dickinson State Oct 15 window passed; NDSU LPN-BSN Spring 2027 deadlines passed; NDSCS catalog dropped deadline dates; conflicts at Dakota Nursing Program, NDSU, UND, Jamestown (see DATA_SOURCES.md) |
| 15 | South Dakota | SD | 32 | 1 | done | 2026-12-03: 27 filled, 5 placeholders (University of Sioux Falls 3: every page 403; USD LPN-BSN and RN-BSN: catalog 403, criteria not on reachable pages). 6 agents. Spot check passed after deadline-year fixes (Western Dakota Tech ADN, Northern State BSN, Mount Marty DNAP). No closures. Flagged: Mount Marty RN-to-BSN only in the catalog; Northern State LPN-BSN still says Fall 2026; Oglala Lakota only 2025-26 documents; conflicts at Oglala Lakota (Kaplan 55% vs 60%), Dakota Wesleyan, SDSU, Mount Marty, Southeast Tech, USD (see DATA_SOURCES.md) |
| 16 | Nebraska | NE | 68 | 1 | done | 2026-12-03: 67 filled, 1 placeholder (Midland LPN-to-BSN: midlandu.edu 403). 7 agents. Spot check passed (Central CC ADN, Nebraska Methodist ABSN, UNMC MSN-FNP). No closures. Flagged: Southeast CC ADN now PN-year first per updates sheet vs checklist; Midland LPN-to-BSN may not be enrolling; Creighton ABSN no Grand Island; WGU BSN Nebraska listing conflict; Clarkson CRNA Dec 1, 2026 deadline passed; conflicts at Northeast, Nebraska Wesleyan, Nebraska Methodist, Clarkson, UNMC, Bellevue (see DATA_SOURCES.md) |
| 17 | Kansas | KS | 81 | 1 | done | PR #50, 2026-12-03: 74 filled, 7 placeholders (JCCC 2: jccc.edu 403, catalog 503; Bethel: site 403; Wichita State RN-BSN: catalog 503; Pittsburg State RN-BSN: no criteria published, handbook not checked; Fort Hays State BSN and hybrid BSN: catalog 403). 8 agents. Spot check passed after deadline-year fixes (KCKCC ADN, Emporia State BSN, Newman DNAP). No closures. Flagged: KU nurse-midwifery accreditation on probation; Southwestern approval/accreditation status; Seward conditional approval; Saint Mary and Dodge City still show Fall 2026 cycles; Washburn LPN-BSN prerequisites under review; many page-vs-packet conflicts (see DATA_SOURCES.md) |
| 18 | Oklahoma | OK | 88 | 1 | done | PR #51, 2026-12-04: 72 filled, 16 placeholders (UCO 3: uco.edu 403, catalog certificate error; Oklahoma State 2: okstate.edu 403, catalog refused connections; OSU-OKC 2, Rogers State 3, NEO 2, OSUIT 2: sites 403; Tulsa CC traditional ADN: info sheet too large to read, catalog 403; TU ABSN: prerequisites only in the bulletin, certificate error). 9 agents. Spot check passed (Rose State ADN, NWOSU BSN, OU DNP-FNP; Rose State deadline years removed). No closures. Flagged: TU paused RN-BSN and RN-MSN (not listed on the site); TU ABSN only for residents within 90 miles of Tulsa; NSU BSN provisional OBN approval; SWOSU LPN-BSN conditional OBN approval; Langston "Full Approval with Warning" (Tulsa conditional); OU NNP has no posted deadline; many page-vs-packet conflicts (see DATA_SOURCES.md) |
| 19 | Texas | TX | 325 | 3 | in progress (branch admissions/tx), wave 2 of 3 next | Wave 1 (2026-12-04): 110 programs, 100 filled, 10 placeholders (Tyler JC 3: tjc.edu and catalog 403; St. Edward's 3: prerequisite lists only in unreadable Box degree plans; Wayland BSN and LVN-BSN: catalog 403, no course list elsewhere; ACU BSN: catalog 403; Tarrant Fast Track: page "being updated", no requirements posted). 10 agents. Spot check passed (McLennan ADN, UIW CRNA matched; St. Mary's BSN A&P II/Chemistry timing corrected to "by end of first year at St. Mary's"). No closures. Flagged: UIW CRNA page still says first enrollment Fall 2026; Trinity Valley drops HESI for TEAS from Sept 2026 (no TEAS cut scores yet); WGU BSN now TEAS only; Howard Payne and Grayson show only passed deadlines; Galveston handbook inconsistent (HESI vs TEAS); conflicts at Grayson, Navarro, Lamar State Orange, Lamar State Port Arthur, Schreiner, Wharton, San Jacinto, Vernon. Wave 1 also set the OK row to done. |
| 20 | Minnesota | MN | 104 | 1 | todo | |
| 21 | Iowa | IA | 86 | 1 | todo | |
| 22 | Arkansas | AR | 94 | 1 | todo | |
| 23 | Louisiana | LA | 111 | 1 | todo | |
| 24 | Wisconsin | WI | 132 | 2 | todo | |

## New states

Work order: **west to east**. Once the admissions refresh is finished, the scheduled task (every 6 hours: 2am, 8am, 2pm, 8pm) takes the first state marked
`todo`, follows docs/ADD_A_STATE.md, opens a pull request, and merges it once every check
passes (owner's decision, 2026-11-16; he reviews after it's live). It never pushes directly to `main`. Only one
state pull request is open at a time.

Status values: `done` · `todo` · `in progress (branch state/xx)` · `PR open (#n)` · `blocked: reason` ·
`wave 1 merged` (big states split into waves) · add `tuition pending` when Scorecard was rate-limited.

| # | State | Code | Status | Notes |
|---|---|---|---|---|
| — | Colorado | CO | done | 28 schools / 53 programs |
| — | Arizona | AZ | done | 15 / 42 |
| — | California | CA | done | 128 / 278 (94 agreements); every public/non-profit school on the BRN roster (wave 3, 2026-11-16) |
| — | Missouri | MO | done | 47 / 168 |
| — | Washington | WA | done | 44 / 91 (17 agreements); NLC member |
| — | Oregon | OR | done | 27 / 50 (17 agreements); not NLC (checked nursecompact.com) |
| — | Nevada | NV | done | 9 / 31 (6 agreements); not NLC (no compact law; 2025 bills died) |
| — | Idaho | ID | done | 9 / 25 (10 agreements); NLC member (DOPL issues multistate licenses) |
| — | Utah | UT | done | 12 / 43 (8 agreements); NLC member since 2018 (nursecompact.com); roster = DOPL NCLEX table (Utah approves by accreditation) |
| — | Montana | MT | done | 14 / 26 (2 agreements); NLC member since 2015; University of Providence excluded (closing 2027); no for-profit RN programs |
| — | Wyoming | WY | done | 8 / 16 (7 agreements); NLC member since 2018 (nursecompact.com map); no for-profit RN programs |
| — | New Mexico | NM | done | 22 / 40 (14 agreements); NLC member since 2018 (nursecompact.com map); NMNEC dual degree with UNM |
| — | Alaska | AK | done | 2 / 8 (1 agreement); not NLC (2026 compact bill didn't pass); roster/NCLEX from board meeting PDFs (web pages bot-protected); Charter College excluded (for-profit) |
| — | Hawaii | HI | done | 8 / 33 (8 agreements); not NLC (2026 compact bills stalled in committee); NCLEX = board's 2025 report only; no for-profit RN programs on the roster |
| — | North Dakota | ND | done | 11 / 30 (25 agreements); NLC member since 2004 (ndbon.org); NCLEX by fiscal year from the board's annual education reports; Rasmussen excluded (for-profit) |
| — | South Dakota | SD | done | 12 / 32 (9 agreements); NLC member (sdbon.org); NCLEX = board's 2025 annual education report only; no for-profit RN programs on the roster; tech-college RN programs are LPN bridges |
| — | Nebraska | NE | done | 18 / 68 (17 agreements); NLC member since 2018 (dhhs.ne.gov); ADN NCLEX = board table posted by Mid-Plains (BSN rows not published; school-published rates shown); no for-profit RN programs on the roster |
| — | Kansas | KS | done | 37 / 81 (80 agreements); NLC member since 2019 (ksbn.kansas.gov); NCLEX = KSBN Multi-Year Pass Rates RN (rates only); Chamberlain, Galen, Rasmussen excluded (for-profit); Donnelly excluded (no new admits) |
| — | Oklahoma | OK | done | 32 / 88 (17 agreements); NLC member since 2018 (oklahoma.gov/nursing); NCLEX = board ten-year table (2025 counts); ATA College and Central Oklahoma College excluded (for-profit); OU CRNA excluded (COA pending) |
| — | Texas | TX | done | 112 / 325 (98 agreements); wave 1 (2026-11-21) = every public/nonprofit pre-licensure program + RN-to-BSN; wave 2 (2026-11-22) = 94 graduate APRN programs + 3 RN-to-BSN-only universities; NLC member (bon.texas.gov); NCLEX = board five-year table; 15 for-profit schools excluded |
| — | Minnesota | MN | done | 46 / 104 (60 agreements); not NLC (HF 1925 never passed); NCLEX = board 2022-2025 table; Rasmussen, Chamberlain, Capella, Walden excluded (for-profit); Minneapolis School of Anesthesia excluded (new DNAP not enrolling yet) |
| — | Iowa | IA | done | 37 / 86 (44 agreements); NLC member (Iowa Code ch. 152E); roster = board data report program sites + RN Program Data 2025 (roster sheet link dead); no for-profit RN programs on the roster; Iowa Wesleyan closed, Upper Iowa RN-BSN closed |
| — | Arkansas | AR | done | 36 / 94 (33 agreements); NLC member since 2018 (board Compact page); NCLEX = board 5-year tables (fiscal years); no for-profit RN programs on the roster; Southeast Arkansas College and UAPB BSN closed to new admissions |
| — | Louisiana | LA | done | 31 / 111 (19 agreements); NLC member since 2019 (board Compact page); NCLEX = board annual reports (calendar 2023-2025, rows match totals); Chamberlain excluded (for-profit); Dillard on board probation; merged as PR #28 but its deploy hit a GitHub Pages error, so it is published by the next merge (Wisconsin, PR after #28) |
| — | Wisconsin | WI | done (PR #29) | 39 / 132 (140 agreements); NLC member (implemented Jan 19, 2018); roster = board Approved In-State Schools (rev Aug 26, 2026); NCLEX = board yearly tables 2023-2025 (2023-2024 via archived board PDFs; counts are exams delivered, not stated as first-time); Arizona College of Nursing, Bryant & Stratton, Rasmussen excluded (for-profit) |
| 22 | Illinois | IL | todo | large: plan waves |
| 23 | Mississippi | MS | todo | |
| 24 | Michigan | MI | todo | large |
| 25 | Indiana | IN | todo | |
| 26 | Kentucky | KY | todo | |
| 27 | Tennessee | TN | todo | |
| 28 | Alabama | AL | todo | |
| 29 | Ohio | OH | todo | large |
| 30 | Georgia | GA | todo | |
| 31 | Florida | FL | todo | very large: plan waves |
| 32 | West Virginia | WV | todo | |
| 33 | South Carolina | SC | todo | |
| 34 | North Carolina | NC | todo | large |
| 35 | Virginia | VA | todo | |
| 36 | Pennsylvania | PA | todo | very large: plan waves |
| 37 | Maryland | MD | todo | |
| 38 | District of Columbia | DC | todo | |
| 39 | Delaware | DE | todo | |
| 40 | New Jersey | NJ | todo | |
| 41 | New York | NY | todo | very large: plan waves |
| 42 | Connecticut | CT | todo | |
| 43 | Rhode Island | RI | todo | |
| 44 | Massachusetts | MA | todo | |
| 45 | Vermont | VT | todo | |
| 46 | New Hampshire | NH | todo | |
| 47 | Maine | ME | todo | |

NLC notes are from the site's `NLC` list in js/data.js for western states; confirm every state's current compact
status on ncsbn.org when adding it (membership changes through state legislation).
