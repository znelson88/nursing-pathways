"""Smoke test for Nursing Pathways. Run from the project folder: python tests/smoke.py
Starts a local server, then checks the main flows on a laptop, a phone and at 200% zoom."""
import http.server, threading, functools, pathlib, re, sys
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(ROOT)))
threading.Thread(target=srv.serve_forever, daemon=True).start()
BASE = f"http://127.0.0.1:{srv.server_port}"
fails = []
def pickState_none(page):
    return page.evaluate("()=>pickState==='none' && adj===false")
def check(name, ok):
    print(("PASS " if ok else "FAIL ") + name)
    if not ok: fails.append(name)

with sync_playwright() as p:
    import os
    exe = os.environ.get("CHROME_PATH")
    b = p.chromium.launch(executable_path=exe) if exe else p.chromium.launch()
    errs = []
    d = b.new_page(viewport={"width": 1360, "height": 900}); d.on("pageerror", lambda e: errs.append(str(e)))
    d.goto(BASE + "/index.html"); d.evaluate("()=>{localStorage.clear()}"); d.reload(); d.wait_for_timeout(500)
    check("map has 64 chips", d.evaluate("()=>document.querySelectorAll('#tiers .rchip').length") == 64)
    check("map footer is one line linking to How the numbers work", d.evaluate("()=>!!document.querySelector('footer a[href=\"how-it-works.html\"]') && document.querySelector('footer').innerText.length < 400"))
    d.goto(BASE + "/how-it-works.html"); d.wait_for_timeout(300)
    check("How the numbers work page loads with its sections and sources",
          d.evaluate("()=>document.querySelectorAll('.doc h2').length>=5 && document.querySelectorAll('.doc a[href^=\"https\"]').length>=25 && document.documentElement.scrollWidth<=innerWidth"))
    d.goto(BASE + "/index.html"); d.wait_for_timeout(300)
    check("map page has no search box, My situation or how-to bar", d.evaluate("()=>!document.getElementById('q') && !document.getElementById('pzbtn') && !document.querySelector('.viewbar')"))
    # Choices saved by earlier visits have no control any more, so they must not apply.
    d.evaluate("()=>{localStorage.setItem('np-state','CA');localStorage.setItem('np-start','adnrn');localStorage.setItem('np-adj','1')}"); d.reload(); d.wait_for_timeout(400)
    d.click('.rchip[data-id="fnp"]'); d.wait_for_timeout(200)
    href0 = d.get_attribute(".schoolsbtn", "href") or ""
    check("old saved state / starting point no longer apply", "state=" not in href0 and "start=" not in href0 and pickState_none(d))
    d.click('.rchip[data-id="crna"]'); d.wait_for_timeout(200)
    check("CRNA route drawn", d.evaluate("()=>curRoute.nodes.includes('rn')&&document.querySelectorAll('#tlines path').length>0"))
    href = d.get_attribute(".schoolsbtn", "href") or ""
    check("schools button links with job", "schools.html?job=crna" in href)
    d.click(".schoolsbtn"); d.wait_for_timeout(400)
    check("schools page opens for CRNA", "Nurse anesthetist" in d.inner_text("h1"))
    # A job with no verified program in any covered state (Emergency NP) must say so honestly.
    d.goto(BASE + "/schools.html?job=enp&state=CO"); d.wait_for_timeout(400)
    check("schools: no-data job shows honest 'not verified yet' gap (no made-up program)",
          "don't have a verified" in d.inner_text("#route"))
    # No school picked yet -> "Help me choose" compares every starting school in the state.
    d.goto(BASE + "/schools.html?job=fnp&state=CO"); d.wait_for_timeout(400)
    check("schools compare: opens on 'help me choose' with a card per Colorado start school",
          d.eval_on_selector("#startSchool", "el=>el.value") == "" and d.evaluate("()=>document.querySelectorAll('#route .ccard').length") >= 20)
    check("schools compare: school list grouped by type", d.evaluate("()=>document.querySelectorAll('#startSchool optgroup').length") >= 2)
    check("schools compare: no broken numbers", not any(x in d.inner_text("#route") for x in ["NaN", "Infinity", "undefined"]))
    check("schools compare: sorted by pass rate, highest first",
          d.evaluate("()=>{const v=[...document.querySelectorAll('#route .ccard')].map(c=>{const m=(c.querySelector('.cstats div:nth-child(3) dd').innerText.match(/\d+(?=%)/g)||[]).map(Number);return m.length?m.reduce((a,b)=>a+b)/m.length:-1});return v.every((x,i)=>i===0||x<=v[i-1])}"))
    d.select_option('[data-cmp="type"]', "cc"); d.wait_for_timeout(200)
    check("schools compare: 'Community colleges' filter shows only community colleges",
          d.evaluate("()=>[...document.querySelectorAll('#route .ccard .pinst')].every(p=>/Community college/.test(p.textContent))"))
    d.select_option('[data-cmp="type"]', "all"); d.wait_for_timeout(200)
    d.click('#route [data-pick="trinidad-state"]'); d.wait_for_timeout(300)
    check("schools compare: 'See this route' picks the school", d.eval_on_selector("#startSchool", "el=>el.value") == "trinidad-state")
    check("schools route: at-a-glance summary links to every step",
          d.evaluate("()=>document.querySelectorAll('#route .glance a').length===document.querySelectorAll('#route .step').length && document.querySelectorAll('#route .step').length>0"))
    d.click("#route .tocmp"); d.wait_for_timeout(300)
    check("schools route: 'Compare all' returns to the comparison", d.evaluate("()=>document.querySelectorAll('#route .ccard').length") >= 20)
    d.goto(BASE + "/schools.html?job=rn&state=CO&school=pikes-peak"); d.wait_for_timeout(300)
    check("schools: a full-program cost isn't labeled per credit", "$19,733/credit" not in d.inner_text("#route"))
    # Re-researched admissions details (CO.admissions) replace the older prerequisite/admission text.
    check("schools admissions: card shows checked admission details with recency and retake rule",
          d.evaluate("()=>{const t=document.querySelector('#route .pcard').innerText;return /Admission details checked \\d{4}-\\d{2}-\\d{2}/.test(t) && /within 7 years/.test(t) && /Repeated courses:/.test(t) && /When to apply:/.test(t)}"))
    d.goto(BASE + "/schools.html?job=rn&state=CO&school=lamar"); d.wait_for_timeout(300)
    check("schools admissions: a school whose site couldn't be read says so",
          "couldn't re-check this school's website" in d.inner_text("#route .pcard"))
    # School-wide tuition (College Scorecard) fills the cost gap, labeled and sourced.
    d.goto(BASE + "/schools.html?job=fnp&state=CA"); d.wait_for_timeout(400)
    check("schools tuition: nearly every California start school shows a cost",
          d.evaluate("()=>[...document.querySelectorAll('#route .ccard')].filter(c=>/Not published/.test(c.querySelector('.cstats div:nth-child(4) dd').innerText)).length") <= 2)
    d.select_option('[data-cmp="sort"]', "tuition"); d.wait_for_timeout(200)
    check("schools tuition: 'Lowest yearly tuition' puts a community college first",
          "Community college" in d.inner_text("#route .ccard .pinst"))
    d.goto(BASE + "/schools.html?job=fnp&state=CO&school=trinidad-state"); d.wait_for_timeout(400)
    check("schools tuition: entry card shows school-wide tuition with a Scorecard source",
          d.evaluate("()=>{const t=document.querySelector('#route .tuit');return !!t && /\$4,618/.test(t.innerText) && !!t.querySelector('a[href*=\"collegescorecard.ed.gov\"]')}"))
    check("schools tuition: not shown on graduate program cards",
          d.evaluate("()=>document.querySelectorAll('#route .tuit').length")==1)
    d.select_option("#startState", "AZ"); d.wait_for_timeout(300)
    check("schools: finish state follows the starting state", d.eval_on_selector("#finishState", "el=>el.value") == "AZ")
    # "Report an error": every program card links to the Google Form, pre-filled with the program and page.
    d.goto(BASE + "/schools.html?job=fnp&state=CO&school=trinidad-state"); d.wait_for_timeout(300)
    check("report link on every program card",
          d.evaluate("()=>[...document.querySelectorAll('#route .pcard')].every(c=>!!c.querySelector('a.report'))"))
    href = d.evaluate("()=>{const a=document.querySelector('#route .pcard a.report');return a?a.href:''}")
    import urllib.parse as _u
    q = _u.parse_qs(_u.urlparse(href).query)
    check("report link pre-fills the program and the page link",
          href.startswith("https://docs.google.com/forms/d/e/") and q.get("usp") == ["pp_url"]
          and "Trinidad" in q.get("entry.1061208494", [""])[0]
          and "schools.html" in q.get("entry.978238469", [""])[0])
    d.goto(BASE + "/index.html"); d.wait_for_timeout(300)
    check("career map footer has a report link", d.evaluate("()=>!document.getElementById('reportfoot').hidden && !!document.querySelector('#reportfoot a.report')"))
    # Missouri (fourth state): board roster, board NCLEX figures, LPN bridges only for LPNs.
    d.goto(BASE + "/schools.html?job=fnp&state=MO"); d.wait_for_timeout(400)
    check("schools MO: comparison lists 40+ Missouri start schools", d.evaluate("()=>document.querySelectorAll('#route .ccard').length") >= 40)
    check("schools MO: no bridge program offered to someone new to nursing",
          d.evaluate("()=>![...document.querySelectorAll('#route .ccard .cstats div:first-child dd')].some(e=>/LPN|bridge|Paramedic/i.test(e.innerText))"))
    d.goto(BASE + "/schools.html?job=fnp&state=MO&start=lpn&school=stlcc"); d.wait_for_timeout(400)
    check("schools MO: an LPN at STLCC starts with its LPN-to-RN bridge",
          "Bridge" in d.inner_text("#route .step .pchead h3") and "starts with an LPN-to-RN bridge" in d.inner_text("#route"))
    d.goto(BASE + "/schools.html?job=fnp&state=MO&school=semo"); d.wait_for_timeout(400)
    check("schools MO: pass rates come from the Missouri board report",
          d.evaluate("()=>!!document.querySelector('#route .pcard a[href*=\"pr.mo.gov\"]')") and "2025" in d.inner_text("#route .pcard"))
    d.goto(BASE + "/schools.html?job=fnp&state=CO&finish=MO&school=trinidad-state"); d.wait_for_timeout(400)
    check("schools MO: Colorado to Missouri hand-off says the compact license carries over",
          "Nurse Licensure Compact" in d.inner_text("#route") and d.evaluate("()=>[...document.querySelectorAll('#route .pstate')].some(b=>b.textContent.trim()==='Missouri')"))
    # Washington (fifth state): board roster, board NCLEX figures, LPN bridges only for LPNs.
    d.goto(BASE + "/schools.html?job=fnp&state=WA"); d.wait_for_timeout(400)
    check("schools WA: comparison lists 35+ Washington start schools", d.evaluate("()=>document.querySelectorAll('#route .ccard').length") >= 35)
    check("schools WA: no NaN or undefined in the comparison", not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=fnp&state=WA&start=lpn&school=pierce"); d.wait_for_timeout(400)
    check("schools WA: an LPN at Pierce starts with its LPN-to-RN bridge",
          "LPN to RN" in d.inner_text("#route .step .pchead h3") and "starts with an LPN-to-RN bridge" in d.inner_text("#route"))
    d.goto(BASE + "/schools.html?job=fnp&state=WA&school=wsu"); d.wait_for_timeout(400)
    check("schools WA: pass rates come from the Washington board report",
          d.evaluate("()=>!!document.querySelector('#route .pcard a[href*=\"nursing.wa.gov\"]')") and "2025" in d.inner_text("#route .pcard")
          and not re.search(r"NaN|undefined", d.inner_text("#route")))
    # Oregon (sixth state): board roster, board NCLEX figures, LPN bridges only for LPNs, not a compact state.
    d.goto(BASE + "/schools.html?job=fnp&state=OR"); d.wait_for_timeout(400)
    check("schools OR: comparison lists 20+ Oregon start schools", d.evaluate("()=>document.querySelectorAll('#route .ccard').length") >= 20)
    check("schools OR: no NaN or undefined in the comparison", not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=fnp&state=OR&start=lpn&school=lane-cc"); d.wait_for_timeout(400)
    check("schools OR: an LPN at Lane starts with its LPN-to-RN bridge",
          "LPN to RN" in d.inner_text("#route .step .pchead h3") and "starts with an LPN-to-RN bridge" in d.inner_text("#route"))
    d.goto(BASE + "/schools.html?job=fnp&state=OR&school=ohsu"); d.wait_for_timeout(400)
    check("schools OR: pass rates come from the Oregon board report",
          d.evaluate("()=>!!document.querySelector('#route .pcard a[href*=\"oregon.gov/osbn\"]')") and "2025" in d.inner_text("#route .pcard")
          and not re.search(r"NaN|undefined", d.inner_text("#route")))
    # Nevada (seventh state): board roster, board NCLEX figures (NCSBN program report), LPN bridges only for LPNs, not a compact state.
    d.goto(BASE + "/schools.html?job=fnp&state=NV"); d.wait_for_timeout(400)
    check("schools NV: comparison lists 8+ Nevada start schools", d.evaluate("()=>document.querySelectorAll('#route .ccard').length") >= 8)
    check("schools NV: no NaN or undefined in the comparison", not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=fnp&state=NV&start=lpn&school=csn"); d.wait_for_timeout(400)
    check("schools NV: an LPN at CSN starts with its LPN-to-RN bridge",
          "starts with an LPN-to-RN bridge" in d.inner_text("#route"))
    d.goto(BASE + "/schools.html?job=fnp&state=NV&school=unr"); d.wait_for_timeout(400)
    check("schools NV: pass rates come from the Nevada board report",
          d.evaluate("()=>!!document.querySelector('#route .pcard a[href*=\"nevadanursingboard.org\"]')") and "2025" in d.inner_text("#route .pcard")
          and not re.search(r"NaN|undefined", d.inner_text("#route")))
    # Idaho (eighth state): board roster on the Idaho BON page, board NCLEX table (DOPL PDF), LPN bridges only for LPNs, compact state.
    d.goto(BASE + "/schools.html?job=fnp&state=ID"); d.wait_for_timeout(400)
    check("schools ID: comparison lists 8+ Idaho start schools", d.evaluate("()=>document.querySelectorAll('#route .ccard').length") >= 8)
    check("schools ID: no NaN or undefined in the comparison", not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=fnp&state=ID&start=lpn&school=isu"); d.wait_for_timeout(400)
    check("schools ID: an LPN at Idaho State starts with its LPN-to-RN bridge",
          "starts with an LPN-to-RN bridge" in d.inner_text("#route"))
    d.goto(BASE + "/schools.html?job=fnp&state=ID&school=boise-state"); d.wait_for_timeout(400)
    check("schools ID: pass rates come from the Idaho board table",
          d.evaluate("()=>!!document.querySelector('#route .pcard a[href*=\"dopl.idaho.gov\"]')") and "2025" in d.inner_text("#route .pcard")
          and not re.search(r"NaN|undefined", d.inner_text("#route")))
    # Utah (ninth state): roster = DOPL's NCLEX-RN table (Utah approves programs by accreditation), LPN bridges only for LPNs, compact state.
    d.goto(BASE + "/schools.html?job=fnp&state=UT"); d.wait_for_timeout(400)
    check("schools UT: comparison lists 10+ Utah start schools", d.evaluate("()=>document.querySelectorAll('#route .ccard').length") >= 10)
    check("schools UT: no NaN or undefined in the comparison", not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=fnp&state=UT&start=lpn&school=weber"); d.wait_for_timeout(400)
    check("schools UT: an LPN at Weber State starts with its LPN-to-RN bridge",
          "starts with an LPN-to-RN bridge" in d.inner_text("#route"))
    d.goto(BASE + "/schools.html?job=fnp&state=UT&school=snow"); d.wait_for_timeout(400)
    check("schools UT: pass rates come from the Utah DOPL table",
          d.evaluate("()=>!!document.querySelector('#route .pcard a[href*=\"commerce.utah.gov\"]')") and "2025" in d.inner_text("#route .pcard")
          and not re.search(r"NaN|undefined", d.inner_text("#route")))
    # Montana (tenth state): Montana Board of Nursing roster and per-program NCLEX-RN table, LPN bridges only for LPNs, compact state.
    d.goto(BASE + "/schools.html?job=fnp&state=MT"); d.wait_for_timeout(400)
    check("schools MT: comparison lists 12+ Montana start schools", d.evaluate("()=>document.querySelectorAll('#route .ccard').length") >= 12)
    check("schools MT: no NaN or undefined in the comparison", not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=fnp&state=MT&start=lpn&school=missoula-college"); d.wait_for_timeout(400)
    check("schools MT: an LPN at Missoula College starts with its LPN-to-RN bridge",
          "starts with an LPN-to-RN bridge" in d.inner_text("#route"))
    d.goto(BASE + "/schools.html?job=fnp&state=MT&school=helena-college"); d.wait_for_timeout(400)
    check("schools MT: pass rates come from the Montana Board of Nursing table",
          d.evaluate("()=>!!document.querySelector('#route .pcard a[href*=\"boards.bsd.dli.mt.gov\"]')") and "2025" in d.inner_text("#route .pcard")
          and not re.search(r"NaN|undefined", d.inner_text("#route")))
    # Wyoming (eleventh state): Wyoming State Board of Nursing roster and yearly NCLEX statistics, ReNEW, compact state.
    d.goto(BASE + "/schools.html?job=fnp&state=WY"); d.wait_for_timeout(400)
    check("schools WY: comparison lists all 8 Wyoming start schools", d.evaluate("()=>document.querySelectorAll('#route .ccard').length") >= 8)
    check("schools WY: no NaN or undefined in the comparison", not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=fnp&state=WY&start=lpn&school=casper-college"); d.wait_for_timeout(400)
    check("schools WY: an LPN at Casper College starts with its LPN-to-RN bridge",
          "starts with an LPN-to-RN bridge" in d.inner_text("#route"))
    d.goto(BASE + "/schools.html?job=fnp&state=WY&school=central-wyoming"); d.wait_for_timeout(400)
    check("schools WY: pass rates come from the Wyoming State Board of Nursing",
          d.evaluate("()=>!!document.querySelector('#route .pcard a[href*=\"wsbn.wyo.gov\"]')") and "2025" in d.inner_text("#route .pcard")
          and not re.search(r"NaN|undefined", d.inner_text("#route")))
    # New Mexico (twelfth state): NM Board of Nursing roster and End of Year NCLEX table, NMNEC dual degree with UNM, compact state.
    d.goto(BASE + "/schools.html?job=fnp&state=NM"); d.wait_for_timeout(400)
    check("schools NM: comparison lists 18+ New Mexico start schools", d.evaluate("()=>document.querySelectorAll('#route .ccard').length") >= 18)
    check("schools NM: no NaN or undefined in the comparison", not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=fnp&state=NM&start=lpn&school=cnm"); d.wait_for_timeout(400)
    check("schools NM: an LPN at CNM starts with its LPN-to-RN bridge",
          "starts with an LPN-to-RN bridge" in d.inner_text("#route"))
    d.goto(BASE + "/schools.html?job=fnp&state=NM&school=san-juan"); d.wait_for_timeout(400)
    check("schools NM: pass rates come from the New Mexico Board of Nursing table",
          d.evaluate("()=>!!document.querySelector('#route .pcard a[href*=\"bon.nm.gov\"]')") and "2025" in d.inner_text("#route .pcard")
          and not re.search(r"NaN|undefined", d.inner_text("#route")))
    # Alaska (thirteenth state): Alaska Board of Nursing meeting-book NCLEX chart; UAA and Alaska Pacific; not a compact state.
    d.goto(BASE + "/schools.html?job=fnp&state=AK"); d.wait_for_timeout(400)
    check("schools AK: comparison lists both Alaska start schools", d.evaluate("()=>document.querySelectorAll('#route .ccard').length") >= 2)
    check("schools AK: no NaN or undefined in the comparison", not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=fnp&state=AK&school=uaa"); d.wait_for_timeout(400)
    check("schools AK: pass rates come from the Alaska Board of Nursing",
          d.evaluate("()=>!!document.querySelector('#route .pcard a[href*=\"commerce.alaska.gov\"]')") and "2025" in d.inner_text("#route .pcard")
          and not re.search(r"NaN|undefined", d.inner_text("#route")))
    # Hawaii (fourteenth state): Hawaii Board of Nursing 2025 NCLEX report; UH system, Chaminade, HPU; not a compact state.
    d.goto(BASE + "/schools.html?job=fnp&state=HI"); d.wait_for_timeout(400)
    check("schools HI: comparison lists the Hawaii start schools", d.evaluate("()=>document.querySelectorAll('#route .ccard').length") >= 7)
    check("schools HI: no NaN or undefined in the comparison", not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=fnp&state=HI&school=kapiolani-cc"); d.wait_for_timeout(400)
    check("schools HI: pass rates come from the Hawaii Board of Nursing",
          d.evaluate("()=>!!document.querySelector('#route .pcard a[href*=\"cca.hawaii.gov\"]')") and "2025" in d.inner_text("#route .pcard")
          and not re.search(r"NaN|undefined", d.inner_text("#route")))
    # North Dakota (fifteenth state): ND Board of Nursing annual education reports (fiscal-year NCLEX); Dakota Nursing Program, universities; compact state.
    d.goto(BASE + "/schools.html?job=fnp&state=ND"); d.wait_for_timeout(400)
    check("schools ND: comparison lists the North Dakota start schools", d.evaluate("()=>document.querySelectorAll('#route .ccard').length") >= 8)
    check("schools ND: no NaN or undefined in the comparison", not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=fnp&state=ND&school=minot-state"); d.wait_for_timeout(400)
    check("schools ND: pass rates come from the North Dakota Board of Nursing",
          d.evaluate("()=>!!document.querySelector('#route .pcard a[href*=\"ndbon.org\"]')") and "2024-25" in d.inner_text("#route .pcard")
          and not re.search(r"NaN|undefined", d.inner_text("#route")))
    # South Dakota (sixteenth state): SD Board of Nursing 2025 annual education report; technical colleges, universities; compact state.
    d.goto(BASE + "/schools.html?job=fnp&state=SD"); d.wait_for_timeout(400)
    check("schools SD: comparison lists the South Dakota start schools", d.evaluate("()=>document.querySelectorAll('#route .ccard').length") >= 8)
    check("schools SD: no NaN or undefined in the comparison", not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=fnp&state=SD&school=augustana"); d.wait_for_timeout(400)
    check("schools SD: pass rates come from the South Dakota Board of Nursing",
          d.evaluate("()=>!!document.querySelector('#route .pcard a[href*=\"sdbon.org\"]')") and "2025" in d.inner_text("#route .pcard")
          and not re.search(r"NaN|undefined", d.inner_text("#route")))
    # Nebraska (seventeenth state): board's 2021-2025 NCLEX-RN table (ADN rows; BSN rates as the schools publish them); compact state.
    d.goto(BASE + "/schools.html?job=fnp&state=NE"); d.wait_for_timeout(400)
    check("schools NE: comparison lists the Nebraska start schools", d.evaluate("()=>document.querySelectorAll('#route .ccard').length") >= 12)
    check("schools NE: no NaN or undefined in the comparison", not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=fnp&state=NE&school=mid-plains"); d.wait_for_timeout(400)
    check("schools NE: ADN pass rates come from the Nebraska Board of Nursing table",
          d.evaluate("()=>!!document.querySelector('#route .pcard a[href*=\"associate_degree_pass_rates_2025\"]')") and "2025" in d.inner_text("#route .pcard")
          and not re.search(r"NaN|undefined", d.inner_text("#route")))
    # Kansas (eighteenth state): KSBN roster (rev 2025-12) and its Multi-Year Pass Rates RN table (2023-2025); compact state.
    d.goto(BASE + "/schools.html?job=fnp&state=KS"); d.wait_for_timeout(400)
    check("schools KS: comparison lists the Kansas start schools", d.evaluate("()=>document.querySelectorAll('#route .ccard').length") >= 25)
    check("schools KS: no NaN or undefined in the comparison", not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=fnp&state=KS&school=pittsburg-state"); d.wait_for_timeout(400)
    check("schools KS: pass rates come from the Kansas State Board of Nursing",
          d.evaluate("()=>!!document.querySelector('#route .pcard a[href*=\"ksbn.kansas.gov\"]')") and "2025" in d.inner_text("#route .pcard")
          and not re.search(r"NaN|undefined", d.inner_text("#route")))
    # Oklahoma (nineteenth state): Oklahoma Board of Nursing ADN/BSN lists (rev 09/23/26) and its ten-year NCLEX-RN table; compact state.
    d.goto(BASE + "/schools.html?job=fnp&state=OK"); d.wait_for_timeout(400)
    check("schools OK: comparison lists the Oklahoma start schools", d.evaluate("()=>document.querySelectorAll('#route .ccard').length") >= 25)
    check("schools OK: no NaN or undefined in the comparison", not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=fnp&state=OK&school=tcc"); d.wait_for_timeout(400)
    check("schools OK: pass rates come from the Oklahoma Board of Nursing table",
          d.evaluate("()=>!!document.querySelector('#route .pcard a[href*=\"nclexpass1\"]')") and "2025" in d.inner_text("#route .pcard")
          and not re.search(r"NaN|undefined", d.inner_text("#route")))
    # Texas wave 1 (twentieth state): Texas BON approved-RN-programs roster (11/12/26) and its five-year NCLEX-RN table; compact state.
    d.goto(BASE + "/schools.html?job=rn&state=TX"); d.wait_for_timeout(600)
    check("schools TX: comparison lists 80+ Texas start schools", d.evaluate("()=>document.querySelectorAll('#route .ccard').length") >= 80)
    check("schools TX: no NaN or undefined in the comparison", not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=rn&state=TX&school=mclennan"); d.wait_for_timeout(400)
    check("schools TX: pass rates come from the Texas Board of Nursing table",
          d.evaluate("()=>!!document.querySelector('#route .pcard a[href*=\"bon.texas.gov\"]')") and "2025" in d.inner_text("#route .pcard")
          and not re.search(r"NaN|undefined", d.inner_text("#route")))
    # Texas wave 2 (graduate APRN programs from the Texas BON 2025 graduate survey roster): NP, CRNA and midwifery routes stay in Texas.
    d.goto(BASE + "/schools.html?job=fnp&state=TX&school=mclennan"); d.wait_for_timeout(400)
    check("schools TX: a Family NP route from a Texas college stays in Texas",
          d.evaluate("()=>document.querySelectorAll('#route .pcard').length>=2 && [...document.querySelectorAll('#route .pstate')].every(b=>b.textContent.trim()==='Texas')")
          and not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=crna&state=TX&school=mclennan"); d.wait_for_timeout(400)
    check("schools TX: a nurse anesthesia route finishes at a Texas program",
          d.evaluate("()=>document.querySelectorAll('#route .pcard').length>=2 && [...document.querySelectorAll('#route .pstate')].every(b=>b.textContent.trim()==='Texas')"))
    d.goto(BASE + "/schools.html?job=cnm&state=TX&school=mclennan"); d.wait_for_timeout(400)
    check("schools TX: a nurse-midwifery route renders without NaN or undefined",
          d.evaluate("()=>document.querySelectorAll('#route .pcard').length>=2") and not re.search(r"NaN|undefined", d.inner_text("#route")))
    # Minnesota (twenty-first state): MN Board of Nursing approved-programs list and its 2022-2025 NCLEX-RN table; not a compact state.
    d.goto(BASE + "/schools.html?job=rn&state=MN"); d.wait_for_timeout(500)
    check("schools MN: comparison lists 35+ Minnesota start schools", d.evaluate("()=>document.querySelectorAll('#route .ccard').length") >= 35)
    check("schools MN: no NaN or undefined in the comparison", not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=fnp&state=MN&school=rctc"); d.wait_for_timeout(400)
    check("schools MN: pass rates come from the Minnesota Board of Nursing table",
          d.evaluate("()=>!!document.querySelector('#route .pcard a[href*=\"RN_NCLEX\"]')") and "2025" in d.inner_text("#route .pcard")
          and not re.search(r"NaN|undefined", d.inner_text("#route")))
    # Iowa (twenty-second state): Iowa Board of Nursing approved-program sites and its "RN Program Data 2025" NCLEX-RN table; compact state.
    d.goto(BASE + "/schools.html?job=rn&state=IA"); d.wait_for_timeout(500)
    check("schools IA: comparison lists 28+ Iowa start schools", d.evaluate("()=>document.querySelectorAll('#route .ccard').length") >= 28)
    check("schools IA: no NaN or undefined in the comparison", not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=fnp&state=IA&school=kirkwood"); d.wait_for_timeout(400)
    check("schools IA: pass rates come from the Iowa Board of Nursing table",
          d.evaluate("()=>!!document.querySelector('#route .pcard a[href*=\"nursing-program-statistics\"]')") and "2025" in d.inner_text("#route .pcard")
          and not re.search(r"NaN|undefined", d.inner_text("#route")))
    # Arkansas (twenty-third state): Arkansas State Board of Nursing approved-program pages and its 5-year NCLEX-RN tables (fiscal years); compact state.
    d.goto(BASE + "/schools.html?job=rn&state=AR"); d.wait_for_timeout(500)
    check("schools AR: comparison lists 20+ Arkansas start schools", d.evaluate("()=>document.querySelectorAll('#route .ccard').length") >= 20)
    check("schools AR: no NaN or undefined in the comparison", not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=fnp&state=AR&school=npc"); d.wait_for_timeout(400)
    check("schools AR: pass rates come from the Arkansas State Board of Nursing table",
          d.evaluate("()=>!!document.querySelector('#route .pcard a[href*=\"nclex-exam\"]')") and "2025-26" in d.inner_text("#route .pcard")
          and not re.search(r"NaN|undefined", d.inner_text("#route")))
    # Louisiana (twenty-fourth state): Louisiana State Board of Nursing approved-programs list and its annual-report NCLEX-RN tables; compact state.
    d.goto(BASE + "/schools.html?job=rn&state=LA"); d.wait_for_timeout(500)
    check("schools LA: comparison lists 20+ Louisiana start schools", d.evaluate("()=>document.querySelectorAll('#route .ccard').length") >= 20)
    check("schools LA: no NaN or undefined in the comparison", not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=fnp&state=LA&school=nsula"); d.wait_for_timeout(400)
    check("schools LA: pass rates come from the Louisiana State Board of Nursing annual reports",
          d.evaluate("()=>!!document.querySelector('#route .pcard a[href*=\"lsbn.state.la.us\"]')") and "2025" in d.inner_text("#route .pcard")
          and not re.search(r"NaN|undefined", d.inner_text("#route")))
    # Wisconsin (twenty-fifth state): Wisconsin Board of Nursing approved in-state schools list and its yearly NCLEX-RN tables; compact state.
    d.goto(BASE + "/schools.html?job=rn&state=WI"); d.wait_for_timeout(500)
    check("schools WI: comparison lists 25+ Wisconsin start schools", d.evaluate("()=>document.querySelectorAll('#route .ccard').length") >= 25)
    check("schools WI: no NaN or undefined in the comparison", not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=fnp&state=WI&school=madison-college"); d.wait_for_timeout(400)
    check("schools WI: pass rates come from the Wisconsin Board of Nursing NCLEX tables",
          d.evaluate("()=>!!document.querySelector('#route .pcard a[href*=\"dsps.wi.gov\"]')") and "2025" in d.inner_text("#route .pcard")
          and not re.search(r"NaN|undefined", d.inner_text("#route")))
    # Illinois (twenty-sixth state, wave 1): IDFPR approved nursing education programs list and its five-year NCLEX table; not a compact state.
    d.goto(BASE + "/schools.html?job=rn&state=IL"); d.wait_for_timeout(500)
    check("schools IL: comparison lists 50+ Illinois start schools", d.evaluate("()=>document.querySelectorAll('#route .ccard').length") >= 50)
    check("schools IL: no NaN or undefined in the comparison", not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=fnp&state=IL&school=cod"); d.wait_for_timeout(400)
    check("schools IL: pass rates come from the IDFPR NCLEX table",
          d.evaluate("()=>!!document.querySelector('#route .pcard a[href*=\"idfpr.illinois.gov\"]')") and "2025" in d.inner_text("#route .pcard")
          and not re.search(r"NaN|undefined", d.inner_text("#route")))
    # Illinois wave 2 (graduate APRN programs, roster = Illinois Nursing Workforce Center graduate grid): NP, CRNA and midwifery routes stay in Illinois.
    d.goto(BASE + "/schools.html?job=fnp&state=IL&school=cod"); d.wait_for_timeout(400)
    check("schools IL: a Family NP route from an Illinois college stays in Illinois",
          d.evaluate("()=>document.querySelectorAll('#route .pcard').length>=2 && [...document.querySelectorAll('#route .pstate')].every(b=>b.textContent.trim()==='Illinois')")
          and not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=crna&state=IL&school=cod"); d.wait_for_timeout(400)
    check("schools IL: a nurse anesthesia route finishes at an Illinois program",
          d.evaluate("()=>document.querySelectorAll('#route .pcard').length>=2 && [...document.querySelectorAll('#route .pstate')].every(b=>b.textContent.trim()==='Illinois')"))
    d.goto(BASE + "/schools.html?job=cnm&state=IL&school=cod"); d.wait_for_timeout(400)
    check("schools IL: a nurse-midwifery route renders without NaN or undefined",
          d.evaluate("()=>document.querySelectorAll('#route .pcard').length>=2") and not re.search(r"NaN|undefined", d.inner_text("#route")))
    # Mississippi (twenty-seventh state): IHL Annual Report for Nursing Degree Programs (roster and NCLEX-RN table); compact state.
    d.goto(BASE + "/schools.html?job=rn&state=MS"); d.wait_for_timeout(500)
    check("schools MS: comparison lists 20+ Mississippi start schools", d.evaluate("()=>document.querySelectorAll('#route .ccard').length") >= 20)
    check("schools MS: no NaN or undefined in the comparison", not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=fnp&state=MS&school=hinds-cc"); d.wait_for_timeout(400)
    check("schools MS: pass rates come from the IHL nursing annual report",
          d.evaluate("()=>!!document.querySelector('#route .pcard a[href*=\"mississippi.edu\"]')") and "2025" in d.inner_text("#route .pcard")
          and not re.search(r"NaN|undefined", d.inner_text("#route")))
    # Michigan wave 1 (twenty-eighth state): Board of Nursing approved-programs list and its NCLEX program summaries; not a compact state.
    d.goto(BASE + "/schools.html?job=rn&state=MI"); d.wait_for_timeout(500)
    check("schools MI: comparison lists 40+ Michigan start schools", d.evaluate("()=>document.querySelectorAll('#route .ccard').length") >= 40)
    check("schools MI: no NaN or undefined in the comparison", not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=rn&state=MI&school=schoolcraft"); d.wait_for_timeout(400)
    check("schools MI: pass rates come from the Michigan Board of Nursing NCLEX summaries",
          d.evaluate("()=>!!document.querySelector('#route .pcard a[href*=\"michigan.gov\"]')") and "2025" in d.inner_text("#route .pcard")
          and not re.search(r"NaN|undefined", d.inner_text("#route")))
    # Michigan wave 2 (graduate APRN programs checked on each school's site): NP, CRNA and midwifery routes stay in Michigan.
    d.goto(BASE + "/schools.html?job=fnp&state=MI&school=grcc"); d.wait_for_timeout(400)
    check("schools MI: a Family NP route from a Michigan college stays in Michigan",
          d.evaluate("()=>document.querySelectorAll('#route .pcard').length>=2 && [...document.querySelectorAll('#route .pstate')].every(b=>b.textContent.trim()==='Michigan')")
          and not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=crna&state=MI&school=grcc"); d.wait_for_timeout(400)
    check("schools MI: a nurse anesthesia route finishes at a Michigan program",
          d.evaluate("()=>document.querySelectorAll('#route .pcard').length>=2 && [...document.querySelectorAll('#route .pstate')].every(b=>b.textContent.trim()==='Michigan')"))
    d.goto(BASE + "/schools.html?job=cnm&state=MI&school=grcc"); d.wait_for_timeout(400)
    check("schools MI: a nurse-midwifery route renders without NaN or undefined",
          d.evaluate("()=>document.querySelectorAll('#route .pcard').length>=2") and not re.search(r"NaN|undefined", d.inner_text("#route")))
    # Indiana wave 1 (twenty-ninth state): Indiana State Board of Nursing approved-schools list and its ASN/BSN pass-rate tables; compact state.
    d.goto(BASE + "/schools.html?job=rn&state=IN"); d.wait_for_timeout(500)
    check("schools IN: comparison lists 25+ Indiana start schools", d.evaluate("()=>document.querySelectorAll('#route .ccard').length") >= 25)
    check("schools IN: no NaN or undefined in the comparison", not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=rn&state=IN&school=ivy-tech"); d.wait_for_timeout(400)
    check("schools IN: pass rates come from the Indiana State Board of Nursing tables",
          d.evaluate("()=>!!document.querySelector('#route .pcard a[href*=\"in.gov/pla\"]')") and "2025" in d.inner_text("#route .pcard")
          and not re.search(r"NaN|undefined", d.inner_text("#route")))
    # Indiana wave 2 (graduate APRN programs checked on each school's site): NP, CRNA and neonatal routes stay in Indiana.
    d.goto(BASE + "/schools.html?job=fnp&state=IN&school=ivy-tech"); d.wait_for_timeout(400)
    check("schools IN: a Family NP route from Ivy Tech stays in Indiana",
          d.evaluate("()=>document.querySelectorAll('#route .pcard').length>=2 && [...document.querySelectorAll('#route .pstate')].every(b=>b.textContent.trim()==='Indiana')")
          and not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=crna&state=IN&school=ivy-tech"); d.wait_for_timeout(400)
    # Indiana has only two CRNA programs, so the folded "other options" (.pcard.alt) may list out-of-state ones; the route itself stays in Indiana.
    check("schools IN: a nurse anesthesia route finishes at an Indiana program",
          d.evaluate("()=>document.querySelectorAll('#route .pcard:not(.alt)').length>=2 && [...document.querySelectorAll('#route .pcard:not(.alt) .pstate')].every(b=>b.textContent.trim()==='Indiana')"))
    d.goto(BASE + "/schools.html?job=nnp&state=IN&school=ivy-tech"); d.wait_for_timeout(400)
    check("schools IN: a neonatal NP route renders without NaN or undefined",
          d.evaluate("()=>document.querySelectorAll('#route .pcard').length>=2") and not re.search(r"NaN|undefined", d.inner_text("#route")))
    # Kentucky (thirtieth state, one wave incl. graduate APRN): Kentucky Board of Nursing roster and its program pass-rate table; compact state.
    d.goto(BASE + "/schools.html?job=rn&state=KY"); d.wait_for_timeout(500)
    check("schools KY: comparison lists 25+ Kentucky start schools", d.evaluate("()=>document.querySelectorAll('#route .ccard').length") >= 25)
    check("schools KY: no NaN or undefined in the comparison", not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=rn&state=KY&school=bluegrass-ctc"); d.wait_for_timeout(400)
    check("schools KY: pass rates come from the Kentucky Board of Nursing table",
          d.evaluate("()=>!!document.querySelector('#route .pcard a[href*=\"kbn.ky.gov\"]')") and "2025" in d.inner_text("#route .pcard")
          and not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=fnp&state=KY&school=bluegrass-ctc"); d.wait_for_timeout(400)
    check("schools KY: a Family NP route from Bluegrass stays in Kentucky",
          d.evaluate("()=>document.querySelectorAll('#route .pcard:not(.alt)').length>=2 && [...document.querySelectorAll('#route .pcard:not(.alt) .pstate')].every(b=>b.textContent.trim()==='Kentucky')")
          and not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=crna&state=KY&school=bluegrass-ctc"); d.wait_for_timeout(400)
    check("schools KY: a nurse anesthesia route finishes at a Kentucky program",
          d.evaluate("()=>document.querySelectorAll('#route .pcard:not(.alt)').length>=2 && [...document.querySelectorAll('#route .pcard:not(.alt) .pstate')].every(b=>b.textContent.trim()==='Kentucky')"))
    d.goto(BASE + "/schools.html?job=cnm&state=KY&school=bluegrass-ctc"); d.wait_for_timeout(400)
    check("schools KY: a nurse-midwifery route renders without NaN or undefined",
          d.evaluate("()=>document.querySelectorAll('#route .pcard').length>=2") and not re.search(r"NaN|undefined", d.inner_text("#route")))
    # Alabama (thirty-first state, one wave incl. graduate APRN): Alabama Board of Nursing roster and its yearly pass-rate report; compact state.
    d.goto(BASE + "/schools.html?job=rn&state=AL"); d.wait_for_timeout(500)
    check("schools AL: comparison lists 25+ Alabama start schools", d.evaluate("()=>document.querySelectorAll('#route .ccard').length") >= 25)
    check("schools AL: no NaN or undefined in the comparison", not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=rn&state=AL&school=wallace-hanceville"); d.wait_for_timeout(400)
    check("schools AL: pass rates come from the Alabama Board of Nursing report",
          d.evaluate("()=>!!document.querySelector('#route .pcard a[href*=\"abn.alabama.gov\"]')") and "2025" in d.inner_text("#route .pcard")
          and not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=fnp&state=AL&school=wallace-hanceville"); d.wait_for_timeout(400)
    check("schools AL: a Family NP route from Wallace State stays in Alabama",
          d.evaluate("()=>document.querySelectorAll('#route .pcard:not(.alt)').length>=2 && [...document.querySelectorAll('#route .pcard:not(.alt) .pstate')].every(b=>b.textContent.trim()==='Alabama')")
          and not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=crna&state=AL&school=wallace-hanceville"); d.wait_for_timeout(400)
    check("schools AL: a nurse anesthesia route finishes at an Alabama program",
          d.evaluate("()=>document.querySelectorAll('#route .pcard:not(.alt)').length>=2 && [...document.querySelectorAll('#route .pcard:not(.alt) .pstate')].every(b=>b.textContent.trim()==='Alabama')"))
    # Ohio wave 1 (thirty-second state): Ohio Board of Nursing approved RN programs list and its yearly 6-month pass-rate spreadsheets; compact state.
    d.goto(BASE + "/schools.html?job=rn&state=OH"); d.wait_for_timeout(500)
    check("schools OH: comparison lists 50+ Ohio start schools", d.evaluate("()=>document.querySelectorAll('#route .ccard').length") >= 50)
    check("schools OH: no NaN or undefined in the comparison", not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=rn&state=OH&school=sinclair"); d.wait_for_timeout(400)
    check("schools OH: pass rates come from the Ohio Board of Nursing spreadsheets",
          d.evaluate("()=>!!document.querySelector('#route .pcard a[href*=\"nursing.ohio.gov\"]')") and "2025" in d.inner_text("#route .pcard")
          and not re.search(r"NaN|undefined", d.inner_text("#route")))
    # Ohio wave 2 (graduate APRN programs checked on each school's site): NP, CRNA and midwifery routes stay in Ohio.
    d.goto(BASE + "/schools.html?job=fnp&state=OH&school=sinclair"); d.wait_for_timeout(400)
    check("schools OH: a Family NP route from Sinclair stays in Ohio",
          d.evaluate("()=>document.querySelectorAll('#route .pcard').length>=2 && [...document.querySelectorAll('#route .pstate')].every(b=>b.textContent.trim()==='Ohio')")
          and not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=crna&state=OH&school=sinclair"); d.wait_for_timeout(400)
    check("schools OH: a nurse anesthesia route finishes at an Ohio program",
          d.evaluate("()=>document.querySelectorAll('#route .pcard:not(.alt)').length>=2 && [...document.querySelectorAll('#route .pcard:not(.alt) .pstate')].every(b=>b.textContent.trim()==='Ohio')"))
    d.goto(BASE + "/schools.html?job=cnm&state=OH&school=sinclair"); d.wait_for_timeout(400)
    check("schools OH: a nurse-midwifery route renders without NaN or undefined",
          d.evaluate("()=>document.querySelectorAll('#route .pcard').length>=2") and not re.search(r"NaN|undefined", d.inner_text("#route")))
    # Florida wave 1 (thirty-third state): public colleges, universities and technical colleges on the Florida Board of
    # Nursing's approved-program search; NCLEX = the board's yearly NCSBN Report 4 per-program tables; compact state.
    d.goto(BASE + "/schools.html?job=rn&state=FL"); d.wait_for_timeout(500)
    check("schools FL: comparison lists 35+ Florida start schools", d.evaluate("()=>document.querySelectorAll('#route .ccard').length") >= 35)
    check("schools FL: no NaN or undefined in the comparison", not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=rn&state=FL&school=valencia"); d.wait_for_timeout(400)
    check("schools FL: pass rates come from the Florida Board of Nursing reports",
          d.evaluate("()=>!!document.querySelector('#route .pcard a[href*=\"floridasnursing.gov\"]')") and "2025" in d.inner_text("#route .pcard")
          and not re.search(r"NaN|undefined", d.inner_text("#route")))
    # Florida wave 2: private nonprofits (Keiser's many campuses as one school; board figures shown by campus).
    d.goto(BASE + "/schools.html?job=rn&state=FL"); d.wait_for_timeout(500)
    check("schools FL: comparison now lists 60+ Florida start schools incl. private nonprofits",
          d.evaluate("()=>document.querySelectorAll('#route .ccard').length") >= 60 and "Keiser" in d.inner_text("#route"))
    d.goto(BASE + "/schools.html?job=rn&state=FL&school=keiser"); d.wait_for_timeout(400)
    check("schools FL: Keiser route shows board pass rates by campus without NaN or undefined",
          d.evaluate("()=>!!document.querySelector('#route .pcard a[href*=\"floridasnursing.gov\"]')") and "Tallahassee" in d.inner_text("#route")
          and not re.search(r"NaN|undefined", d.inner_text("#route")))
    # Florida wave 3 (graduate APRN programs checked on each school's site): NP and nurse anesthesia routes stay in Florida.
    d.goto(BASE + "/schools.html?job=fnp&state=FL&school=valencia"); d.wait_for_timeout(400)
    check("schools FL: a Family NP route from Valencia stays in Florida",
          d.evaluate("()=>document.querySelectorAll('#route .pcard').length>=2 && [...document.querySelectorAll('#route .pstate')].every(b=>b.textContent.trim()==='Florida')")
          and not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=crna&state=FL&school=valencia"); d.wait_for_timeout(400)
    check("schools FL: a nurse anesthesia route finishes at a Florida program",
          d.evaluate("()=>document.querySelectorAll('#route .pcard:not(.alt)').length>=2 && [...document.querySelectorAll('#route .pcard:not(.alt) .pstate')].every(b=>b.textContent.trim()==='Florida')"))
    d.goto(BASE + "/schools.html?job=pmhnp&state=FL&school=valencia"); d.wait_for_timeout(400)
    check("schools FL: a psychiatric NP route renders without NaN or undefined",
          d.evaluate("()=>document.querySelectorAll('#route .pcard').length>=2") and not re.search(r"NaN|undefined", d.inner_text("#route")))
    # West Virginia (thirty-fourth state, one wave incl. graduate APRN): WV Board of Registered Nurses approved-programs list
    # and its program pass-rate and approval table (2011-2025); compact state.
    d.goto(BASE + "/schools.html?job=rn&state=WV"); d.wait_for_timeout(500)
    check("schools WV: comparison lists 15+ West Virginia start schools", d.evaluate("()=>document.querySelectorAll('#route .ccard').length") >= 15)
    check("schools WV: no NaN or undefined in the comparison", not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=rn&state=WV&school=southern-wv-ctc"); d.wait_for_timeout(400)
    check("schools WV: pass rates come from the WV Board of Registered Nurses table",
          d.evaluate("()=>!!document.querySelector('#route .pcard a[href*=\"wvrnboard.wv.gov\"]')") and "2025" in d.inner_text("#route .pcard")
          and not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=fnp&state=WV&school=southern-wv-ctc"); d.wait_for_timeout(400)
    check("schools WV: a Family NP route from Southern WV stays in West Virginia",
          d.evaluate("()=>document.querySelectorAll('#route .pcard').length>=2 && [...document.querySelectorAll('#route .pstate')].every(b=>b.textContent.trim()==='West Virginia')")
          and not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=crna&state=WV&school=southern-wv-ctc"); d.wait_for_timeout(400)
    check("schools WV: a nurse anesthesia route finishes at a West Virginia program",
          d.evaluate("()=>document.querySelectorAll('#route .pcard:not(.alt)').length>=2 && [...document.querySelectorAll('#route .pcard:not(.alt) .pstate')].every(b=>b.textContent.trim()==='West Virginia')"))
    # South Carolina (thirty-fifth state, one wave incl. graduate APRN): SC Board of Nursing approved RN programs list
    # (July 2026) and its ADN and BSN NCLEX-RN passing-rate tables (2021-2025); compact state.
    d.goto(BASE + "/schools.html?job=rn&state=SC"); d.wait_for_timeout(500)
    check("schools SC: comparison lists 25+ South Carolina start schools", d.evaluate("()=>document.querySelectorAll('#route .ccard').length") >= 25)
    check("schools SC: no NaN or undefined in the comparison", not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=rn&state=SC&school=greenville-tech"); d.wait_for_timeout(400)
    check("schools SC: pass rates come from the SC Board of Nursing table",
          d.evaluate("()=>!!document.querySelector('#route .pcard a[href*=\"llr.sc.gov\"]')") and "2025" in d.inner_text("#route .pcard")
          and not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=fnp&state=SC&school=greenville-tech"); d.wait_for_timeout(400)
    check("schools SC: a Family NP route from Greenville Tech stays in South Carolina",
          d.evaluate("()=>document.querySelectorAll('#route .pcard').length>=2 && [...document.querySelectorAll('#route .pstate')].every(b=>b.textContent.trim()==='South Carolina')")
          and not re.search(r"NaN|undefined", d.inner_text("#route")))
    # Virginia (thirty-sixth state, one wave incl. graduate APRN): Virginia Board of Nursing approved RN/PN education programs
    # search (ADN, BSN, pre-licensure master's) and its five-year ADN and BSN NCLEX-RN tables; compact state.
    d.goto(BASE + "/schools.html?job=rn&state=VA"); d.wait_for_timeout(500)
    check("schools VA: comparison lists 35+ Virginia start schools", d.evaluate("()=>document.querySelectorAll('#route .ccard').length") >= 35)
    check("schools VA: no NaN or undefined in the comparison", not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=rn&state=VA&school=tidewater-cc"); d.wait_for_timeout(400)
    check("schools VA: pass rates come from the Virginia Board of Nursing table",
          d.evaluate("()=>!!document.querySelector('#route .pcard a[href*=\"dhp.virginia.gov\"]')") and "2025" in d.inner_text("#route .pcard")
          and not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=fnp&state=VA&school=tidewater-cc"); d.wait_for_timeout(400)
    check("schools VA: a Family NP route from Tidewater stays in Virginia",
          d.evaluate("()=>document.querySelectorAll('#route .pcard').length>=2 && [...document.querySelectorAll('#route .pstate')].every(b=>b.textContent.trim()==='Virginia')")
          and not re.search(r"NaN|undefined", d.inner_text("#route")))
    # Pennsylvania wave 1 (thirty-seventh state): public colleges and universities, private two-year colleges and hospital
    # diploma schools on the PA State Board of Nursing roster; NCLEX = the board's five-year table; compact state.
    d.goto(BASE + "/schools.html?job=rn&state=PA"); d.wait_for_timeout(500)
    check("schools PA: comparison lists 30+ Pennsylvania start schools", d.evaluate("()=>document.querySelectorAll('#route .ccard').length") >= 30)
    check("schools PA: no NaN or undefined in the comparison", not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=rn&state=PA&school=hacc"); d.wait_for_timeout(400)
    check("schools PA: pass rates come from the Pennsylvania State Board of Nursing table",
          d.evaluate("()=>!!document.querySelector('#route .pcard a[href*=\"pa.gov\"]')") and "2025" in d.inner_text("#route .pcard")
          and not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=rn&state=PA&school=upmc-shadyside-son"); d.wait_for_timeout(400)
    check("schools PA: a hospital diploma school route renders without NaN or undefined",
          d.evaluate("()=>document.querySelectorAll('#route .pcard').length>=1") and not re.search(r"NaN|undefined", d.inner_text("#route")))
    # Pennsylvania wave 2: private nonprofit universities (Drexel, Penn, Villanova, Duquesne, Mount Aloysius and others).
    d.goto(BASE + "/schools.html?job=rn&state=PA"); d.wait_for_timeout(500)
    check("schools PA: comparison now lists 65+ Pennsylvania start schools incl. private nonprofits",
          d.evaluate("()=>document.querySelectorAll('#route .ccard').length") >= 65 and "Drexel" in d.inner_text("#route"))
    d.goto(BASE + "/schools.html?job=rn&state=PA&school=duquesne"); d.wait_for_timeout(400)
    check("schools PA: a private university route shows the board's pass rates without NaN or undefined",
          d.evaluate("()=>!!document.querySelector('#route .pcard a[href*=\"pa.gov\"]')") and "2025" in d.inner_text("#route .pcard")
          and not re.search(r"NaN|undefined", d.inner_text("#route")))
    # Pennsylvania wave 3 (graduate APRN programs checked on each school's site, cross-checked with the board's CRNP list and COA/ACME).
    d.goto(BASE + "/schools.html?job=fnp&state=PA&school=hacc"); d.wait_for_timeout(400)
    check("schools PA: a Family NP route from HACC stays in Pennsylvania",
          d.evaluate("()=>document.querySelectorAll('#route .pcard').length>=2 && [...document.querySelectorAll('#route .pstate')].every(b=>b.textContent.trim()==='Pennsylvania')")
          and not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=crna&state=PA&school=hacc"); d.wait_for_timeout(400)
    check("schools PA: a nurse anesthesia route finishes at a Pennsylvania program",
          d.evaluate("()=>document.querySelectorAll('#route .pcard:not(.alt)').length>=2 && [...document.querySelectorAll('#route .pcard:not(.alt) .pstate')].every(b=>b.textContent.trim()==='Pennsylvania')"))
    d.goto(BASE + "/schools.html?job=cnm&state=PA&school=hacc"); d.wait_for_timeout(400)
    check("schools PA: a nurse-midwifery route renders without NaN or undefined",
          d.evaluate("()=>document.querySelectorAll('#route .pcard').length>=2") and not re.search(r"NaN|undefined", d.inner_text("#route")))
    # Maryland (thirty-eighth state, one wave incl. graduate APRN): Maryland Board of Nursing approved RN programs list and its
    # yearly NCLEX-RN tables (fiscal years July-June); compact state.
    d.goto(BASE + "/schools.html?job=rn&state=MD"); d.wait_for_timeout(500)
    check("schools MD: comparison lists 25+ Maryland start schools", d.evaluate("()=>document.querySelectorAll('#route .ccard').length") >= 25)
    check("schools MD: no NaN or undefined in the comparison", not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=rn&state=MD&school=aacc"); d.wait_for_timeout(400)
    check("schools MD: pass rates come from the Maryland Board of Nursing tables",
          d.evaluate("()=>!!document.querySelector('#route .pcard a[href*=\"health.maryland.gov\"]')") and "2025-26" in d.inner_text("#route .pcard")
          and not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=fnp&state=MD&school=aacc"); d.wait_for_timeout(400)
    check("schools MD: a Family NP route from Anne Arundel stays in Maryland",
          d.evaluate("()=>document.querySelectorAll('#route .pcard').length>=2 && [...document.querySelectorAll('#route .pstate')].every(b=>b.textContent.trim()==='Maryland')")
          and not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=crna&state=MD&school=aacc"); d.wait_for_timeout(400)
    check("schools MD: a nurse anesthesia route finishes at a Maryland program",
          d.evaluate("()=>document.querySelectorAll('#route .pcard:not(.alt)').length>=2 && [...document.querySelectorAll('#route .pcard:not(.alt) .pstate')].every(b=>b.textContent.trim()==='Maryland')"))
    # District of Columbia (thirty-ninth, one wave incl. graduate APRN): DC Board of Nursing approved-programs list and its
    # yearly NCLEX-RN tables (calendar years); not a compact jurisdiction.
    d.goto(BASE + "/schools.html?job=rn&state=DC"); d.wait_for_timeout(500)
    check("schools DC: comparison lists the 5 District of Columbia start schools", d.evaluate("()=>document.querySelectorAll('#route .ccard').length") >= 5)
    check("schools DC: no NaN or undefined in the comparison", not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=rn&state=DC&school=udc"); d.wait_for_timeout(400)
    check("schools DC: pass rates come from the DC Board of Nursing tables",
          d.evaluate("()=>!!document.querySelector('#route .pcard a[href*=\"dchealth.dc.gov\"]')") and "2025" in d.inner_text("#route .pcard")
          and not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=fnp&state=DC&school=udc"); d.wait_for_timeout(400)
    check("schools DC: a Family NP route from UDC stays in the District of Columbia",
          d.evaluate("()=>document.querySelectorAll('#route .pcard:not(.alt)').length>=2 && [...document.querySelectorAll('#route .pcard:not(.alt) .pstate')].every(b=>b.textContent.trim()==='District of Columbia')")
          and not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=crna&state=DC&school=howard-university"); d.wait_for_timeout(400)
    check("schools DC: a nurse anesthesia route finishes at a District of Columbia program",
          d.evaluate("()=>document.querySelectorAll('#route .pcard:not(.alt)').length>=2 && [...document.querySelectorAll('#route .pcard:not(.alt) .pstate')].every(b=>b.textContent.trim()==='District of Columbia')"))
    # Delaware (fortieth, one wave incl. graduate APRN): Delaware Board of Nursing approved-programs page and its Annual
    # NCLEX Statistics (school years Oct-Sep); compact member.
    d.goto(BASE + "/schools.html?job=rn&state=DE"); d.wait_for_timeout(500)
    check("schools DE: comparison lists the 4 Delaware start schools", d.evaluate("()=>document.querySelectorAll('#route .ccard').length") >= 4)
    check("schools DE: no NaN or undefined in the comparison", not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=rn&state=DE&school=delaware-tech"); d.wait_for_timeout(400)
    check("schools DE: pass rates come from the Delaware Board of Nursing statistics",
          d.evaluate("()=>!!document.querySelector('#route .pcard a[href*=\"dpr.delaware.gov\"]')") and "2025" in d.inner_text("#route .pcard")
          and not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=fnp&state=DE&school=delaware-tech"); d.wait_for_timeout(400)
    check("schools DE: a Family NP route from Delaware Tech stays in Delaware",
          d.evaluate("()=>document.querySelectorAll('#route .pcard:not(.alt)').length>=2 && [...document.querySelectorAll('#route .pcard:not(.alt) .pstate')].every(b=>b.textContent.trim()==='Delaware')")
          and not re.search(r"NaN|undefined", d.inner_text("#route")))
    # New Jersey (forty-first, one wave incl. graduate APRN): New Jersey Board of Nursing program lists and its NCLEX-RN
    # Program Reports (calendar years); compact member.
    d.goto(BASE + "/schools.html?job=rn&state=NJ"); d.wait_for_timeout(500)
    check("schools NJ: comparison lists 30+ New Jersey start schools", d.evaluate("()=>document.querySelectorAll('#route .ccard').length") >= 30)
    check("schools NJ: no NaN or undefined in the comparison", not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=rn&state=NJ&school=bergen-cc"); d.wait_for_timeout(400)
    check("schools NJ: pass rates come from the New Jersey Board of Nursing reports",
          d.evaluate("()=>!!document.querySelector('#route .pcard a[href*=\"dca.njoag.gov\"]')") and "2025" in d.inner_text("#route .pcard")
          and not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=fnp&state=NJ&school=bergen-cc"); d.wait_for_timeout(400)
    check("schools NJ: a Family NP route from Bergen stays in New Jersey",
          d.evaluate("()=>document.querySelectorAll('#route .pcard:not(.alt)').length>=2 && [...document.querySelectorAll('#route .pcard:not(.alt) .pstate')].every(b=>b.textContent.trim()==='New Jersey')")
          and not re.search(r"NaN|undefined", d.inner_text("#route")))
    # New York wave 1 (forty-second): public SUNY and CUNY programs; roster and NCLEX-RN = NYSED Office of the Professions'
    # RN NCLEX Results 2023-2027 table (calendar years); not a compact state.
    d.goto(BASE + "/schools.html?job=rn&state=NY"); d.wait_for_timeout(500)
    check("schools NY: comparison lists 45+ New York start schools", d.evaluate("()=>document.querySelectorAll('#route .ccard').length") >= 45)
    check("schools NY: no NaN or undefined in the comparison", not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=rn&state=NY&school=hudson-valley-cc"); d.wait_for_timeout(400)
    check("schools NY: pass rates come from the NYSED Office of the Professions table",
          d.evaluate("()=>!!document.querySelector('#route .pcard a[href*=\"op.nysed.gov\"]')") and "2025" in d.inner_text("#route .pcard")
          and not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=rn&state=NY&school=buffalo"); d.wait_for_timeout(400)
    check("schools NY: a roster-only university route (blocked site) renders without NaN or undefined",
          d.evaluate("()=>document.querySelectorAll('#route .pcard').length>=1") and not re.search(r"NaN|undefined", d.inner_text("#route")))
    # New York wave 2: private nonprofit colleges/universities and hospital nursing colleges (same NYSED table).
    d.goto(BASE + "/schools.html?job=rn&state=NY"); d.wait_for_timeout(500)
    check("schools NY: comparison now lists 90+ New York start schools incl. private and hospital colleges",
          d.evaluate("()=>document.querySelectorAll('#route .ccard').length") >= 90 and "Pomeroy" in d.inner_text("#route"))
    d.goto(BASE + "/schools.html?job=rn&state=NY&school=pomeroy"); d.wait_for_timeout(400)
    check("schools NY: a hospital nursing college route shows the NYSED pass rates without NaN or undefined",
          d.evaluate("()=>!!document.querySelector('#route .pcard a[href*=\"op.nysed.gov\"]')") and "2025" in d.inner_text("#route .pcard")
          and not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=rn&state=NY&school=nyu"); d.wait_for_timeout(400)
    check("schools NY: a private university route (NYU) renders without NaN or undefined",
          d.evaluate("()=>document.querySelectorAll('#route .pcard').length>=1") and not re.search(r"NaN|undefined", d.inner_text("#route")))
    # New York wave 3 (graduate APRN programs checked on each school's own site, cross-checked with COA's list).
    d.goto(BASE + "/schools.html?job=fnp&state=NY&school=hudson-valley-cc"); d.wait_for_timeout(400)
    check("schools NY: a Family NP route from Hudson Valley CC stays in New York",
          d.evaluate("()=>document.querySelectorAll('#route .pcard').length>=2 && [...document.querySelectorAll('#route .pstate')].every(b=>b.textContent.trim()==='New York')")
          and not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=crna&state=NY&school=hudson-valley-cc"); d.wait_for_timeout(400)
    check("schools NY: a nurse anesthesia route finishes at a New York program",
          d.evaluate("()=>document.querySelectorAll('#route .pcard:not(.alt)').length>=2 && [...document.querySelectorAll('#route .pcard:not(.alt) .pstate')].every(b=>b.textContent.trim()==='New York')"))
    d.goto(BASE + "/schools.html?job=cnm&state=NY&school=hudson-valley-cc"); d.wait_for_timeout(400)
    check("schools NY: a nurse-midwifery route renders without NaN or undefined",
          d.evaluate("()=>document.querySelectorAll('#route .pcard').length>=2") and not re.search(r"NaN|undefined", d.inner_text("#route")))
    # Connecticut (forty-third, one wave incl. graduate APRN): Board of Examiners for Nursing RN program list and its NCLEX
    # pass-rate page (rates only); compact member since Oct 1, 2025.
    d.goto(BASE + "/schools.html?job=rn&state=CT"); d.wait_for_timeout(500)
    check("schools CT: comparison lists 10+ Connecticut start schools", d.evaluate("()=>document.querySelectorAll('#route .ccard').length") >= 10)
    check("schools CT: no NaN or undefined in the comparison", not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=rn&state=CT&school=ct-state"); d.wait_for_timeout(400)
    check("schools CT: pass rates come from the Connecticut Board of Examiners for Nursing",
          d.evaluate("()=>!!document.querySelector('#route .pcard a[href*=\"portal.ct.gov\"]')") and "2026" in d.inner_text("#route .pcard")
          and not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=fnp&state=CT&school=ct-state"); d.wait_for_timeout(400)
    check("schools CT: a Family NP route from CT State stays in Connecticut",
          d.evaluate("()=>document.querySelectorAll('#route .pcard:not(.alt)').length>=2 && [...document.querySelectorAll('#route .pcard:not(.alt) .pstate')].every(b=>b.textContent.trim()==='Connecticut')")
          and not re.search(r"NaN|undefined", d.inner_text("#route")))
    # Rhode Island (forty-fourth, one wave incl. graduate APRN): RI Department of Health NCLEX pass-rate table names every RN
    # program (rates only); compact member since Jan 8, 2024.
    d.goto(BASE + "/schools.html?job=rn&state=RI"); d.wait_for_timeout(500)
    check("schools RI: comparison lists 5+ Rhode Island start schools", d.evaluate("()=>document.querySelectorAll('#route .ccard').length") >= 5)
    check("schools RI: no NaN or undefined in the comparison", not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=rn&state=RI&school=ccri"); d.wait_for_timeout(400)
    check("schools RI: pass rates come from the Rhode Island Department of Health",
          d.evaluate("()=>!!document.querySelector('#route .pcard a[href*=\"health.ri.gov\"]')") and "2025" in d.inner_text("#route .pcard")
          and not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=fnp&state=RI&school=ccri"); d.wait_for_timeout(400)
    check("schools RI: a Family NP route from CCRI stays in Rhode Island",
          d.evaluate("()=>document.querySelectorAll('#route .pcard:not(.alt)').length>=2 && [...document.querySelectorAll('#route .pcard:not(.alt) .pstate')].every(b=>b.textContent.trim()==='Rhode Island')")
          and not re.search(r"NaN|undefined", d.inner_text("#route")))
    # Vermont (forty-fifth, one wave incl. graduate APRN): Vermont Board of Nursing roster names three schools; the board
    # publishes no per-program NCLEX-RN figures, so cards show each school's own published rate; compact member since Feb 1, 2022.
    d.goto(BASE + "/schools.html?job=rn&state=VT"); d.wait_for_timeout(500)
    check("schools VT: comparison lists 3 Vermont start schools", d.evaluate("()=>document.querySelectorAll('#route .ccard').length") >= 3)
    check("schools VT: no NaN or undefined in the comparison", not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=rn&state=VT&school=uvm"); d.wait_for_timeout(400)
    check("schools VT: UVM shows its own published pass rate",
          d.evaluate("()=>!!document.querySelector('#route .pcard a[href*=\"uvm.edu\"]')") and "2025" in d.inner_text("#route .pcard")
          and not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=fnp&state=VT&school=vtsu"); d.wait_for_timeout(400)
    check("schools VT: a Family NP route from Vermont State stays in Vermont",
          d.evaluate("()=>document.querySelectorAll('#route .pcard:not(.alt)').length>=2 && [...document.querySelectorAll('#route .pcard:not(.alt) .pstate')].every(b=>b.textContent.trim()==='Vermont')")
          and not re.search(r"NaN|undefined", d.inner_text("#route")))
    # Maine (forty-sixth, one wave incl. graduate APRN): Maine State Board of Nursing RN programs page plus its yearly NCLEX-RN
    # reports (calendar 2023-2025 with counts; rows add up exactly to the board totals); compact member.
    d.goto(BASE + "/schools.html?job=rn&state=ME"); d.wait_for_timeout(500)
    check("schools ME: comparison lists 10+ Maine start schools", d.evaluate("()=>document.querySelectorAll('#route .ccard').length") >= 10)
    check("schools ME: no NaN or undefined in the comparison", not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=rn&state=ME&school=smcc-maine"); d.wait_for_timeout(400)
    check("schools ME: pass rates come from the Maine State Board of Nursing",
          d.evaluate("()=>!!document.querySelector('#route .pcard a[href*=\"maine.gov/boardofnursing\"]')") and "2025" in d.inner_text("#route .pcard")
          and not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=fnp&state=ME&school=smcc-maine"); d.wait_for_timeout(400)
    check("schools ME: a Family NP route from Southern Maine CC stays in Maine",
          d.evaluate("()=>document.querySelectorAll('#route .pcard:not(.alt)').length>=2 && [...document.querySelectorAll('#route .pcard:not(.alt) .pstate')].every(b=>b.textContent.trim()==='Maine')")
          and not re.search(r"NaN|undefined", d.inner_text("#route")))
    # California wave 3 (every remaining non-profit/public school on the BRN roster): community colleges, CSUs, private nonprofits.
    d.goto(BASE + "/schools.html?job=rn&state=CA"); d.wait_for_timeout(600)
    check("schools CA: comparison lists 80+ California start schools", d.evaluate("()=>document.querySelectorAll('#route .ccard').length") >= 80)
    check("schools CA: no NaN or undefined in the comparison", not re.search(r"NaN|undefined", d.inner_text("#route")))
    d.goto(BASE + "/schools.html?job=fnp&state=CA&start=lpn&school=grossmont"); d.wait_for_timeout(400)
    check("schools CA: an LVN at Grossmont starts with its LVN-to-RN bridge",
          "starts with an LPN-to-RN bridge" in d.inner_text("#route"))
    d.goto(BASE + "/schools.html?job=fnp&state=CA&school=grossmont"); d.wait_for_timeout(400)
    check("schools CA: wave-3 pass rates come from the California BRN table",
          d.evaluate("()=>!!document.querySelector('#route .pcard a[href*=\"rn.ca.gov\"]')") and not re.search(r"NaN|undefined", d.inner_text("#route")))
    # Verified Colorado route view: Trinidad State -> Family NP
    d.goto(BASE + "/schools.html?job=fnp&state=CO&school=trinidad-state"); d.wait_for_timeout(400)
    check("schools route: three program steps", d.evaluate("()=>document.querySelectorAll('#route .step').length") == 3)
    check("schools route: starts at Trinidad ADN", "Associate Degree Nursing" in d.inner_text("#route"))
    check("schools route: RN-license milestone shown", d.evaluate("()=>!!document.querySelector('#route .milestone')"))
    check("schools route: reaches an FNP program", "Family Nurse Practitioner" in d.inner_text("#route"))
    check("schools route: offers alternative options", d.evaluate("()=>!!document.querySelector('#route .alts')"))
    check("schools route: every program card cites a source",
          d.evaluate("()=>[...document.querySelectorAll('#route .pcard')].every(c=>!!c.querySelector('.src a'))"))
    # CRNA now reaches a real, verified program (Rocky Vista), not the 'not verified' gap.
    d.goto(BASE + "/schools.html?job=crna&state=CO&school=trinidad-state"); d.wait_for_timeout(400)
    check("schools route: CRNA reaches the Rocky Vista program", "Nurse Anesthesia Practice" in d.inner_text("#route"))
    # Starting at a 4-year BSN school keeps the selection and skips the RN-to-BSN step.
    d.goto(BASE + "/schools.html?job=fnp&state=CO"); d.wait_for_timeout(300)
    d.select_option("#startSchool", "colorado-mesa"); d.wait_for_timeout(300)
    check("schools route: BSN start keeps its dropdown selection",
          d.eval_on_selector("#startSchool", "el=>el.value") == "colorado-mesa")
    check("schools route: BSN start skips the RN-to-BSN step",
          d.evaluate("()=>{const h=[...document.querySelectorAll('#route .step .pchead h3')].map(x=>x.textContent);return h[0].includes('Traditional BSN') && !h.some(t=>/RN-to-BSN|RN-BSN/.test(t))}"))
    # "I'm starting as" (?start= from the map) changes where the route begins.
    d.evaluate("()=>{localStorage.clear()}")
    d.goto(BASE + "/schools.html?job=fnp&state=CO&start=adnrn"); d.wait_for_timeout(400)
    check("schools start=adnrn: picker shows ADN RN, school picker disabled",
          d.eval_on_selector("#startAs", "el=>el.value") == "adnrn" and d.eval_on_selector("#startSchool", "el=>el.disabled"))
    check("schools start=adnrn: route begins at RN-to-BSN, no NCLEX milestone",
          d.evaluate("()=>{const h=[...document.querySelectorAll('#route .step .pchead h3')].map(x=>x.textContent);return /RN-to-BSN/.test(h[0]) && !document.querySelector('#route .milestone')}"))
    d.goto(BASE + "/schools.html?job=fnp&state=CO&start=bsnrn"); d.wait_for_timeout(400)
    check("schools start=bsnrn: one step, straight to an FNP program",
          d.evaluate("()=>document.querySelectorAll('#route .step').length") == 1 and "Family Nurse Practitioner" in d.inner_text("#route"))
    d.goto(BASE + "/schools.html?job=icu&state=CO&start=adnrn"); d.wait_for_timeout(400)
    check("schools start=adnrn + ICU goal: says no more school needed", "No more school needed" in d.inner_text("#route"))
    d.goto(BASE + "/schools.html?job=fnp&state=CO&start=bach"); d.wait_for_timeout(400)
    check("schools start=bach: only schools with an accelerated or direct-entry start are compared",
          d.evaluate("()=>{const c=[...document.querySelectorAll('#route .ccard')];return c.length>0 && c.every(x=>/Accelerated BSN|Direct-entry MSN/.test(x.innerText))}"))
    d.goto(BASE + "/schools.html?job=fnp&state=CO&start=lpn"); d.wait_for_timeout(400)
    check("schools start=lpn: honest note about bridge programs", "LPN-to-RN bridge" in d.inner_text("#route"))
    check("schools header names all covered states", all(n in (d.text_content("#covered") or "") for n in d.evaluate("()=>SCHOOL_STATES.map(s=>US_STATE_NAMES[s])")))
    # Arizona dataset loads and routes (separate per-state file)
    d.goto(BASE + "/schools.html?job=fnp&state=AZ&school=asu"); d.wait_for_timeout(400)
    check("schools AZ: dataset loaded with many start schools",
          d.evaluate("()=>document.querySelectorAll('#startSchool option').length") >= 10)
    check("schools AZ: route renders program steps", d.evaluate("()=>document.querySelectorAll('#route .step').length") >= 2)
    check("schools AZ: reaches an FNP program", "Family Nurse Practitioner" in d.inner_text("#route"))
    d.goto(BASE + "/schools.html?job=pmhnp&state=AZ"); d.wait_for_timeout(300)
    d.select_option("#startSchool", "pima"); d.wait_for_timeout(300)
    check("schools AZ: ADN start reaches a Psych NP program",
          "Psychiatric Mental Health" in d.inner_text("#route") and d.evaluate("()=>!!document.querySelector('#route .milestone')"))
    # A job offered in no covered state is still honest: no made-up program, and it names coverage.
    d.goto(BASE + "/schools.html?job=enp&state=AZ"); d.wait_for_timeout(300)
    txt = d.inner_text("#route")
    check("schools: unavailable job gives honest no-data gap naming all covered states",
          "don't have a verified" in txt and all(n in txt for n in d.evaluate("()=>SCHOOL_STATES.map(s=>US_STATE_NAMES[s])")))
    # Start/finish state model: a starting state that cascades the school list, and a finishing state.
    d.goto(BASE + "/schools.html?job=fnp&state=AZ"); d.wait_for_timeout(400)
    check("schools: start and finish state selectors offer CO + AZ",
          d.evaluate("()=>{const g=id=>[...document.querySelectorAll('#'+id+' option')].map(o=>o.value);const s=g('startState'),f=g('finishState');return s.includes('CO')&&s.includes('AZ')&&f.includes('CO')&&f.includes('AZ')}"))
    az_starts = d.evaluate("()=>document.querySelectorAll('#startSchool option').length")
    check("schools: starting-school list is limited to the starting state", az_starts >= 10)
    # Change the starting state -> the school list cascades to the other state's schools.
    d.select_option("#startState", "CO"); d.wait_for_timeout(300)
    co_starts = d.evaluate("()=>document.querySelectorAll('#startSchool option').length")
    check("schools: changing starting state cascades the school list", co_starts >= 2 and co_starts != az_starts)
    d.select_option("#startSchool", "trinidad-state"); d.wait_for_timeout(300)
    check("schools: CO start builds a Colorado route with a state badge",
          d.evaluate("()=>document.querySelectorAll('#route .step').length") >= 2 and "Colorado" in d.inner_text("#route"))
    check("schools: program cards carry a state badge", d.evaluate("()=>!!document.querySelector('#route .pcard .pstate')"))
    # Cross-state transfer: start in Colorado, finish in Arizona -> a handoff after the RN license.
    d.goto(BASE + "/schools.html?job=fnp&state=CO&finish=AZ&school=trinidad-state"); d.wait_for_timeout(400)
    rt = d.inner_text("#route")
    check("schools: cross-state plan shows a move-to-finish handoff",
          d.evaluate("()=>!!document.querySelector('#route .agr.handoff')"))
    check("schools: handoff cites the compact license carry-over", "Nurse Licensure Compact" in rt)
    check("schools: after the handoff a program lands in the finish state (Arizona)",
          d.evaluate("()=>[...document.querySelectorAll('#route .step .pcard .pstate')].some(b=>b.textContent.trim()==='Arizona')"))
    # California dataset (wave 1): loads, lists start schools, and routes.
    d.goto(BASE + "/schools.html?job=fnp&state=CA&school=csulb"); d.wait_for_timeout(400)
    check("schools CA: dataset loaded with start schools",
          d.evaluate("()=>document.querySelectorAll('#startSchool option').length") >= 8)
    check("schools CA: route renders program steps and the RN-license milestone",
          d.evaluate("()=>document.querySelectorAll('#route .step').length") >= 2 and d.evaluate("()=>!!document.querySelector('#route .milestone')"))
    check("schools CA: program cards carry a California state badge",
          d.evaluate("()=>[...document.querySelectorAll('#route .step .pcard .pstate')].some(b=>b.textContent.trim()==='California')"))
    # California is NOT a compact state: a Colorado->California plan must flag licensure by endorsement.
    d.goto(BASE + "/schools.html?job=fnp&state=CO&finish=CA&school=trinidad-state"); d.wait_for_timeout(400)
    ca_rt = d.inner_text("#route")
    check("schools CA: non-compact hand-off flags licensure by endorsement",
          d.evaluate("()=>!!document.querySelector('#route .agr.handoff')") and "endorsement" in ca_rt)
    # Wave 2: California now resolves NP goals in-state (last step lands in California, not out of state).
    d.goto(BASE + "/schools.html?job=fnp&state=CA&finish=CA&school=csulb"); d.wait_for_timeout(400)
    check("schools CA: FNP goal resolves to an in-state California program",
          d.evaluate("()=>{const b=[...document.querySelectorAll('#route .step .pcard .pstate')];return b.length && b[b.length-1].textContent.trim()==='California'}")
          and d.evaluate("()=>/Family Nurse Practitioner/.test(document.querySelector('#route').innerText)"))
    m = b.new_page(viewport={"width": 390, "height": 844}, is_mobile=True, has_touch=True); m.on("pageerror", lambda e: errs.append(str(e)))
    m.goto(BASE + "/index.html"); m.evaluate("()=>{localStorage.clear()}"); m.reload(); m.wait_for_timeout(500)
    m.locator('.rchip[data-id="fnp"]').scroll_into_view_if_needed(); y = m.evaluate("()=>scrollY")
    m.locator('.rchip[data-id="fnp"]').tap(); m.wait_for_timeout(400)
    check("phone: tap keeps place", abs(m.evaluate("()=>scrollY") - y) < 5)
    check("phone: details pill shows", m.is_visible("#nudge"))
    m.tap("#nudge"); m.wait_for_timeout(900)
    check("phone: pill scrolls to details", m.evaluate("()=>panel.getBoundingClientRect().top") < 200)
    for w in (195, 320):
        z = b.new_page(viewport={"width": w, "height": 500}); z.goto(BASE + "/index.html"); z.wait_for_timeout(400)
        z.evaluate("()=>{select('fnp');panel.querySelector('[data-tab=money]').click()}"); z.wait_for_timeout(100)
        check(f"no sideways scroll at {w}px", z.evaluate("()=>document.documentElement.scrollWidth-innerWidth") <= 0)
    check("no script errors", not errs)
    if errs: print(errs)
    b.close()
srv.shutdown()
sys.exit(1 if fails else 0)
