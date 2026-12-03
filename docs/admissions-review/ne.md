# NE admissions re-research: differences from the earlier records

What each school publishes now, compared with the program records the site showed before. Cards now show the
re-researched details (NE.admissions in data/schools/ne.js). Closures or paused admissions are flagged here,
never removed automatically.

## Research of 2026-12-03

### Central Community College: Nursing Education - Associate Degree in Nursing (ADN) (`central-cc-ne-adn`)

No substantive change. BIOS 1010 is not an application requirement itself (it is the course prerequisite for BIOS 2250, skipped if A&P I is done), so it is not listed as a prerequisite row here. New detail: the TEAS page says the most recent TEAS score is used at the time of application.

### Mid-Plains Community College: Associate Degree Nursing (RN) (`mid-plains-adn`)

No substantive change. The existing record's course code MATH 0090 for Math for Health Occupations was not shown on the program page (code set to null here). Not previously noted: applicants not placed in the August class are put on candidacy status for the next year.

### Northeast Community College: Associate Degree Nursing (ADN) (`northeast-cc-ne-adn`)

Selection recorded as a published weighted formula (points) rather than 'competitive ranked'; same weights as before. The conflict persists: Jan 10 (selective admissions page, which also says the program 'starts every summer semester') vs. Feb 1 for fall (program page/FAQ). New detail: TEAS testing window June 1 of the previous year to January 31, retakes allowed with at least 14 days between attempts.

### Western Nebraska Community College: Nursing (Associate's Degree), Traditional Option (AD-N) (`wncc-adn`)

No substantive change to requirements. Sources updated: the 2026-2027 ADN handbook (replaces the 2025-26 handbook) confirms the same exams, GPA, attempt limit and validity. The criteria PDF (file name '2025', created March 2026) is still the one linked. 'College Algebra Ready' is a placement requirement, not a course, so it is moved to notes.

### Western Nebraska Community College: Nursing (Advanced Placement LPN to RN, Associate's Degree) (`wncc-adn-lpn-bridge`)

Existing record had no prerequisite list and no deadline. The advanced-placement admission criteria PDF (linked from the program page; file name '24') lists the prerequisite courses (34 credit hours) and says applications must be received by May 15. Exam/GPA rules unchanged and confirmed in the 2026-2027 handbook.

### Metropolitan Community College: Nursing - Associate Degree (ASNAS) (`metro-cc-ne-adn`)

New: seat counts (up to 64 fall, 40 summer) and the rule that the most recent grade is used in ranking; course substitutions listed. 'Completion of an approved practical nursing program' is not a course, so it is moved to notes.

### Southeast Community College: Associate Degree Nursing (ADN), Associate of Applied Science (`southeast-cc-ne-adn`)

Requirements match the existing record (2.75 prerequisite GPA on Anatomy, Physiology, Written Communication; CNA; math placement). Unresolved conflict: the ADN checklist dated rev 10/26 and the program page still describe a direct-entry 4-term ADN with Fall/Spring starts, while the Program Updates sheet says from Fall 2026 the PN diploma year is the 'Required starting point for all students who intend to pursue the ADN', with the last ADN intake of the prior curriculum in Spring 2026 (new curriculum 'PENDING ACCREDITATIONS APPROVAL'). Min grades changed to see_text: the checklist's C rule is stated only for transfer evaluation. The updates sheet also accepts BIOS 2250/BIOS 2260 in place of BIOS 1140/BIOS 2130 (added as one_of alternatives).

### Southeast Community College: Associate Degree Nursing - LPN to ADN (`southeast-cc-ne-adn-lpn-bridge`)

New in the LPN-ADN checklist (rev 2, 10/26): summer part-time cohorts start May 2028 (Beatrice, Lincoln) and May 2029 in odd-numbered years only (Learning Centers at Falls City and York); Fall full-time is 2 terms, summer part-time 4 terms. Next LPN intake still Fall (August) 2027, applications from February 1, 2027. Min grades changed to see_text (C stated only for transfer evaluation).

### Herzing University (Omaha): MSN-FNP Program (BSN to MSN) - Family Nurse Practitioner (`herzing-ne-fnp`)

No change to GPA or requirements. The existing note that Herzing's RN-to-MSN FNP (ADN entry) is not open to Nebraska is outdated: the RN-to-MSN FNP page (https://www.herzing.edu/nursing/rn-to-msn/fnp) now lists Nebraska among eligible states.

### Herzing University (Omaha): RN to MSN-AGACNP - Adult Gerontology Acute Care Nurse Practitioner (`herzing-ne-agacnp-rn-to-msn`)

Start date now consistent with Herzing's other pages (next start January 11); the earlier September 8 search-snippet discrepancy no longer appears on the program page. No other changes.

### Western Governors University (Nebraska): Nursing (Prelicensure) B.S. (Prelicensure Nursing BSN) (`wgu-ne-bsn`)

Program page now lists eligible states explicitly (Nebraska included, Omaha clinical district) and states the selection factors (academic experience and nursing entrance exam scores). Pre-nursing science courses (A&P I/II with lab, Microbiology with lab, Pathophysiology) carry a 5-years-before-start rule; they are part of the program, not admission prerequisites. Minimum age 16 (18 by clinicals) added.

### Western Governors University (Nebraska): Nursing - Family Nurse Practitioner (BSN-to-MSN Program) - M.S. (`wgu-ne-fnp`)

Experience wording now reads "Have one year of clinical experience and be actively working as an RN at the time of application" (strongly preferred, a competitive factor). Nebraska now explicitly appears among states where the program is currently offered (excluded: CA, DC, LA, NY, ND, WA). Third recommender must be a board-certified practicing provider (APRN, NP, PA, MD, DO), not an RN.

### Western Governors University (Nebraska): Nursing - Psychiatric Mental Health Nurse Practitioner (BSN to MSN) (`wgu-ne-pmhnp`)

Prerequisite credit hours now shown (4, 4, 3, 3, 2). Experience wording: "Have one year of clinical experience and be actively working as an RN at the time of application" (strongly preferred). Otherwise unchanged.

### University of Nebraska Medical Center College of Nursing: Traditional Bachelor of Science in Nursing (BSN) (`unmc-bsn`)

No change to GPA (3.0 prerequisite), C minimum, 17 courses/58 credits, 7-year courses, or deadlines. Pathways page no longer says seats are reserved: it now says only that early admission pathways offer "a direct route" to the BSN; no GPA or other conditions stated there (existing notes say pathways "reserve BSN seats").

### University of Nebraska Medical Center College of Nursing: Accelerated Bachelor of Science in Nursing (`unmc-absn`)

No change to GPA, prerequisites or deadline pattern. Program page lists campuses as Omaha, Lincoln, Kearney and Norfolk (consistent with "not offered at Scottsbluff").

### University of Nebraska Medical Center College of Nursing: RN-to-BSN (`unmc-rnbsn`)

Existing record says "2.0 GPA and 7-year rules waived" for applicants working in nursing. School pages disagree: how-to-apply-rn-bsn says the 7-year rule does not apply to applicants "actively working in a nursing program during the year prior" and lists no GPA exception; the prerequisite-courses page says the GPA requirement does not apply to those who worked in nursing / were enrolled in a nursing program the previous year. gpa_prereq_min set to see_text for that reason.

### University of Nebraska Medical Center College of Nursing: MSN - Family Nurse Practitioner (`unmc-fnp`)

No change to GPA (3.0 preferred, 2.5-2.9 provisional), first-come first-qualified selection, or deadlines.

### University of Nebraska Medical Center College of Nursing: BSN-to-DNP - Family Nurse Practitioner (`unmc-fnp-dnp`)

No change to GPA (3.0 preferred, 2.5-2.9 provisional), first-come first-qualified selection, or deadlines.

### University of Nebraska Medical Center College of Nursing: MSN - Adult-Gerontology Acute Care Nurse Practitioner (`unmc-agacnp`)

No change to GPA (3.0 preferred, 2.5-2.9 provisional), first-come first-qualified selection, or deadlines.

### University of Nebraska Medical Center College of Nursing: BSN-to-DNP - Adult-Gerontology Acute Care Nurse Practitioner (`unmc-agacnp-dnp`)

No change to GPA (3.0 preferred, 2.5-2.9 provisional), first-come first-qualified selection, or deadlines.

### University of Nebraska Medical Center College of Nursing: MSN - Pediatric Primary Care Nurse Practitioner (`unmc-pnp`)

No change to GPA (3.0 preferred, 2.5-2.9 provisional), first-come first-qualified selection, or deadlines. Conflict: the MSN overview page says "Applicants must have one year of bedside nursing experience," while the graduate how-to-apply page only requires bedside experience "prior to beginning clinical courses."

### University of Nebraska Medical Center College of Nursing: BSN-to-DNP - Pediatric Primary Care Nurse Practitioner (`unmc-pnp-dnp`)

No change to GPA (3.0 preferred, 2.5-2.9 provisional), first-come first-qualified selection, or deadlines. Conflict: the MSN overview page says "Applicants must have one year of bedside nursing experience," while the graduate how-to-apply page only requires bedside experience "prior to beginning clinical courses."

### University of Nebraska Medical Center College of Nursing: MSN - Pediatric Primary & Acute Care Nurse Practitioner (Dual) (`unmc-pnp-dual`)

No change to GPA (3.0 preferred, 2.5-2.9 provisional), first-come first-qualified selection, or deadlines.

### University of Nebraska Medical Center College of Nursing: BSN-to-DNP - Pediatric Primary & Acute Care Nurse Practitioner (Dual) (`unmc-pnp-dual-dnp`)

No change to GPA (3.0 preferred, 2.5-2.9 provisional), first-come first-qualified selection, or deadlines.

### University of Nebraska Medical Center College of Nursing: MSN - Psychiatric Mental Health Nurse Practitioner (`unmc-pmhnp`)

No change to GPA (3.0 preferred, 2.5-2.9 provisional), first-come first-qualified selection, or deadlines.

### University of Nebraska Medical Center College of Nursing: BSN-to-DNP - Psychiatric Mental Health Nurse Practitioner (`unmc-pmhnp-dnp`)

No change to GPA (3.0 preferred, 2.5-2.9 provisional), first-come first-qualified selection, or deadlines.

### Bellevue University: Online RN to BSN (Bachelor of Science in Nursing) (`bellevue-ne-rnbsn`)

No admission changes vs. existing record. New context: June 10, 2026 Bellevue news release says the RN to BSN was streamlined to 95 total credits (60+ transferred, as few as 35 at Bellevue); it restates the RN license + 60 semester hours (English, math, science, social science) requirements.

### Creighton University (Omaha): Bachelor of Science in Nursing (BSN) (`creighton-ne-bsn`)

No substantive changes vs. existing record. Deadlines page adds Mar 15, 2027 scholarship deadline and May 1, 2027 reservation deadline; no regular-decision deadline published.

### Creighton University (Omaha): Accelerated Bachelor of Science in Nursing (ABSN) (`creighton-ne-absn`)

Mostly matches existing record. New details: Omaha cohort up to 48 seats (Phoenix 50-80); no TEAS/HESI; waitlists after each deadline; intro/survey/combined GOB chemistry not accepted; CLEP not accepted; P/NP only if P = C or better. Grand Island still not mentioned on the ABSN, costs (2026-27) or nursing admissions pages - only Omaha and Phoenix.

### Creighton University (Omaha): Doctor of Nursing Practice (DNP) — Family Nurse Practitioner (`creighton-ne-fnp`)

No changes vs. existing record.

### Creighton University (Omaha): Doctor of Nursing Practice (DNP) — Adult-Gerontology Acute Care Nurse Practitioner (`creighton-ne-agacnp`)

No changes vs. existing record.

### Creighton University (Omaha): Doctor of Nursing Practice (DNP) — Pediatric Primary and Acute Care Nurse Practitioner (dual track) (`creighton-ne-pnp`)

No changes vs. existing record.

### Creighton University (Omaha): Doctor of Nursing Practice (DNP) — Neonatal Nurse Practitioner (`creighton-ne-nnp`)

No changes vs. existing record.

### Creighton University (Omaha): Doctor of Nursing Practice (DNP) — Psychiatric Mental Health Across the Lifespan Nurse Practitioner (`creighton-ne-pmhnp`)

No changes vs. existing record.

### Clarkson College: Bachelor of Science in Nursing (BSN) (`clarkson-bsn`)

No substantive change. Confirmed 2.5 cumulative GPA, no TEAS, rolling admissions, CNA earns application points. The 2.5 math/science GPA appears in the 2026-27 catalog (AD-1) but not on the program page; recorded as see_text because it covers math and science courses together. No points rubric is published, so selection recorded as competitive rather than points.

### Clarkson College: Bachelor of Science in Nursing (LPN to BSN) (`clarkson-bsn-lpn-bridge`)

Adds the catalog's 2.5 math/science GPA (not in the existing record). Otherwise unchanged.

### Clarkson College: Bachelor of Science in Nursing (RN to BSN) (`clarkson-rnbsn`)

Deadline now confirmed as rolling admissions (existing record had null). Otherwise unchanged.

### Clarkson College: Doctor of Nursing Practice, BSN to DNP — Family Nurse Practitioner (`clarkson-fnp-dnp`)

Selection wording not found on the BSN-DNP or admissions-requirements pages; recorded as not_published. Otherwise unchanged.

### Clarkson College: Doctor of Nursing Practice, BSN to DNP — Adult Gerontology Acute Care Nurse Practitioner (`clarkson-agacnp-dnp`)

Selection wording not found on the BSN-DNP or admissions-requirements pages; recorded as not_published. Otherwise unchanged.

### Clarkson College: Doctor of Nursing Practice, BSN to DNP — Psychiatric-Mental Health Nurse Practitioner (`clarkson-pmhnp-dnp`)

Selection wording not found on the BSN-DNP or admissions-requirements pages; recorded as not_published. Otherwise unchanged.

### Clarkson College: BSN to DNP, Nurse Anesthesia (`clarkson-crna`)

Existing record listed only Scholarly Writing and Graduate Statistics as prerequisites. The dedicated admission-requirements page adds a prerequisite list for the 3.0 prerequisite GPA (College Mathematics, Pharmacology, Microbiology, Anatomy, Physiology, Pathophysiology, Chemistry, Physical Assessment) and says Scholarly Writing and graduate statistics need only be completed after acceptance, before enrolling. Dec 1, 2026 deadline has passed.

### Nebraska Methodist College: Bachelor of Science in Nursing (BSN) (`nmc-bsn`)

No GPA/deadline change (2.5 cumulative; 12/4/2026, 4/23/2027, 6/1/2027 confirmed). Prerequisite list rebuilt from the June 2025 Traditional BSN pre/co-requisite sheet: adds PSY 101, BIO 315 Pathophysiology and SCI 320 Pharmacology (the sheet says these A&S courses must be done before 100-level nursing courses). No minimum grades published.

### Nebraska Methodist College: Accelerated Bachelor of Science in Nursing (ABSN) (`nmc-absn`)

Prerequisite list expanded from 5 codes to the full 43-credit list in the 2026-27 ABSN packet (adds COM 101, HUM 210/213, BIO 240, PSY 101, PSY 215, SOC 101, MAT 110, MAT 260, SSC 370, plus 12 elective credits; COM 102 for associate-prepared). CHE 100 is no longer listed. Minimum grade C- now known. New priority deadline 2/1/2027 between early bird and standard.

### Nebraska Methodist College: LPN to BSN (`nmc-bsn-lpn-bridge`)

Minimum grade C- now known for all 7 prerequisites (same 7 courses as existing record). GPA (2.5 cumulative, 2.5 math/science) and 6/1/2027 deadline unchanged.

### Nebraska Methodist College: RN to BSN (`nmc-rnbsn`)

Deadlines now published (Spring 2027 12/4/2026; Fall 2027 6/1/2027); existing record had none. Prerequisites and 2.5 GPA unchanged.

### Nebraska Methodist College: BSN to DNP — Family Nurse Practitioner (`nmc-fnp`)

None: GPA rule (3.0, individual consideration 2.75-2.99), interview, and Spring 2027 12/4/2026 / Fall 2027 6/1/2027 deadlines confirmed.

### Nebraska Methodist College: BSN to DNP — Adult Gerontology Primary Care Nurse Practitioner (`nmc-agpcnp`)

None: GPA rule (3.0, individual consideration 2.75-2.99), interview, and Spring 2027 12/4/2026 / Fall 2027 6/1/2027 deadlines confirmed.

### Nebraska Methodist College: BSN to DNP — Adult Gerontology Clinical Nurse Specialist (`nmc-cns`)

None in substance; note the AG-CNS page itself no longer says "No GRE" (it simply lists no exam), so exam is recorded as none from the full requirements list.

### Bryan College of Health Sciences: Bachelor of Science in Nursing (BSN) (`bryan-bsn`)

None in GPA, selection or application window. Prerequisite rows now itemized from the catalog gen-ed list (57 credits incl. GSTU101); these are completed within Bryan's plan of study before Semester 5, not before applying.

### Bryan College of Health Sciences: Bachelor of Science in Nursing (Accelerated) (`bryan-absn`)

Prerequisites now itemized (the BSN gen-ed list minus GSTU101) with C+ minimum; GPA 3.0 cumulative and 3.0 math/science unchanged.

### Bryan College of Health Sciences: Doctor of Nurse Anesthesia Practice (DNAP) (`bryan-crna`)

Source updated to the 2026-27 graduate catalog admission page (existing record cited the 2025-26 PDF). Requirements unchanged: 3.0 overall GPA, 3.2 science preferred, GRE, B in physiology, 1 year critical care, class limited to 25. Clarification: the B minimum applies to physiology (or both semesters of combined A&P), not to all prerequisites.

### College of Saint Mary: Nursing (BSN) (`csm-bsn`)

Course min grade changed from 'C' to see_text: the catalog states no minimum letter grade, only 'no more than 1 C-/D/F/W' in program-required math/science in the past 5 years. Otherwise matches the existing record (no admission GPA, no exam, rolling + waitlist, sciences within 5 years).

### College of Saint Mary: Bachelor of Science in Nursing (LPN-to-BSN) (`csm-bsn-lpn-bridge`)

Min grades changed from 'C' to see_text (school states only the 1 C-/D/F/W limit). The '3.0 in program-required science/math' GPA hinted at in the existing record does not appear on any CSM page checked: GPA not_published. Science 5-year limit is waived for PN graduates within the past five years (within_years see_text).

### Midland University: Nursing - Traditional (Bachelor of Science in Nursing) (`midland-bsn`)

Matches the existing record (HS 3.0 / transfer 2.75, personal statement, two references, repeat and D/F/W limits). Clarification: the catalog lists these courses as 'support courses' under 'Requirements once accepted in the BSN Program' (including Pharmacology CHE290 and Pathophysiology BIO325), not as courses due at application, so by_when is see_text. GPA fields set to see_text because the minimum depends on applicant type (HS vs transfer).

### Midland University: Nursing - LPN to BSN (`midland-bsn-lpn-bridge`)

Existing record's 2.75 GPA, LPN license and references came from https://www.midlandu.edu/academics/college-of-health-professions/school-of-nursing/lpn-to-bsn-program-option/admissions/, which returned HTTP 403 today; only the experience rule could be re-confirmed (catalog). GPA set to not_published. Prerequisite list is empty because none are published on a readable page, not because the school says there are none. Catalog (BNLP; Fremont, Omaha, Online): applicants with less than one year of experience in an acute care setting and/or with experience only in a long-term care setting are evaluated case by case for placement; applicants meet with an advisor to plan their program of study. Program may not be actively enrolling - check with the school.

### Nebraska Wesleyan University: Nursing Traditional (B.S.N.) (`nebraska-wesleyan-bsn`)

Conflict between school pages: the 2026-27 catalog still lists an unnamed entrance exam, essay and professional references, but the BSN application-process page lists a video response to admission questions and no entrance exam (exam set to see_text). The catalog requires two professional references (Priority Status section); the application page does not mention references. Otherwise matches (3.0 GPA, C in prerequisites, CNA, Nov 1-Feb 1, up to 75% priority).

### Union Adventist University: Nursing, BSN (`union-adventist-bsn`)

No substantive change. Clarifications: prerequisites may be in progress at application (by_when 'start'); ENGL 212 is a research-writing course, categorized eng2. Note: uau.edu/guarantee says nursing is excluded from the 'Guaranteed Education' (second-degree) program - that is separate from Guaranteed Nursing Admission, which the bulletin still lists.

### Union Adventist University: BSN Completion Program: LPN-BSN (`union-adventist-bsn-lpn-bridge`)

No substantive change. by_when set to see_text (bulletin: sequencing 'assumes that the student has completed prerequisites'); GPA see_text because the 2.75 rule appears under general Nursing Program eligibility, not the BSN Completion section.

### Union Adventist University: BSN Completion Program: RN-BSN (`union-adventist-rnbsn`)

Existing record lists no prerequisites, but the bulletin says BSN Completion sequencing 'assumes that the student has completed prerequisites' (the Nursing Program prerequisite list), so they are added with by_when see_text. GPA see_text (2.75 general eligibility rule not restated for BSN Completion).

