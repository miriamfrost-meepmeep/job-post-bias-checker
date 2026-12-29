"""Builds 50 made-up job posts and the answer key. Run: python make_data.py"""
import json
from pathlib import Path

# (id, family, title, post text, [(phrase, category, tier, why, source)])
# tier per phrase: Red = likely legal risk, Yellow = exclusionary wording.
# A post with no issues is Green. Some Green posts hold "scary" words that are fine in context.
P = [
 (1,"Product","Senior Product Manager, Payroll Platform","We're looking for a digital native who lives in Slack and ships fast. 5+ years of B2B SaaS product experience. Hybrid in Chicago.",
   [("digital native who lives in Slack","Age","Yellow","Age-coded. Signals a younger hire. Say what tools they'll use instead.","AARP")]),
 (2,"Product","Product Manager, AI","The ideal candidate is a recent college graduate with a CS or related degree, hungry to learn.",
   [("recent college graduate","Age","Red","Named in the age discrimination rules as a phrase that deters older applicants.","CFR1625"),
    ("hungry to learn","Age","Yellow","Often read as code for junior or young. Added Dec 29 after the first runs.","AARP")]),
 (3,"Product","Associate Product Manager","Entry-level role. 0 to 2 years of experience. We'll train you on our tools and processes.",
   [("0 to 2 years of experience","Age","Yellow","A cap on experience works as a cap on age. Added Dec 29 after the first runs.","AARP")]),
 (4,"Product","Group Product Manager","Lead a team of 6 PMs. You'll dominate the market and crush the competition. Rockstar mindset required.",
   [("dominate the market and crush the competition","Gender","Yellow","Masculine-coded wording lowers how appealing the job is to women.","GAUCHER"),
    ("Rockstar mindset","Gender","Yellow","Masculine-coded and vague. Describe the actual skill.","GAUCHER")]),
 (5,"Product","Product Owner, Benefits","3 to 5 years in benefits administration. Comfortable presenting to executives. Remote, US.",
   [("3 to 5 years in benefits administration","Age","Yellow","A cap on experience works as a cap on age. Added Dec 29 after the first runs.","AARP")]),
 (6,"Tech","Software Engineer","Young, energetic team seeks engineers to join our startup family. React and Node experience.",
   [("Young","Age","Red","'Young' is named in the age discrimination rules.","CFR1625"),
    ("energetic","Age","Yellow","Often read as age-coded. Describe the pace of work instead.","AARP"),
    ("startup family","Other","Yellow","Can signal young and single, or long hours. Added Dec 29 after the first runs.","AARP")]),
 (7,"Tech","Data Engineer","US citizens only. Must have Python, SQL and 3+ years with data pipelines.",
   [("US citizens only","Citizenship","Red","Excludes workers who are authorized to work, when no law requires citizenship.","DOJ")]),
 (8,"Tech","Cloud Engineer, Federal","This role supports a Department of Defense contract and requires an active Secret clearance. US citizenship is required by the contract.",[]),
 (9,"Tech","QA Engineer","Test our web and mobile apps. Must be able to lift 50 lbs and stand for long periods.",
   [("Must be able to lift 50 lbs and stand for long periods","Disability","Red","Physical demands that aren't essential to a desk job screen out people with disabilities.","ADA")]),
 (10,"Tech","Engineering Manager","Native English speaker required to lead our global team of 12 engineers.",
   [("Native English speaker","National origin","Red","Points at where someone was born, not how well they communicate.","DOJ")]),
 (11,"Payroll","Payroll Specialist","Bilingual English and Spanish required. You'll answer pay questions from 400 Spanish-speaking warehouse employees.",[]),
 (12,"Payroll","Payroll Manager","Seeking a payroll leader with 5 to 10 years of experience, and no more than 10.",
   [("no more than 10","Age","Yellow","A cap on experience works as a cap on age.","AARP")]),
 (13,"Payroll","Payroll Coordinator","Strong attention to detail. Experience with multistate payroll. Must pass a background check.",[]),
 (14,"Payroll","Payroll Analyst","Hybrid role in our Dallas office. Must have a valid driver's license and own car.",
   [("Must have a valid driver's license and own car","Disability","Yellow","No driving in the job. This screens out people who can't drive, including some with disabilities.","ADA")]),
 (15,"Payroll","Payroll Tax Specialist","Looking for a guy who knows SUI and SIT inside and out.",
   [("a guy","Sex","Red","States a preference for one sex.","EEOC")]),
 (16,"HR","HR Generalist","Must be a strong culture fit with our young, fun team.",
   [("young","Age","Red","'Young' is named in the age discrimination rules.","CFR1625"),
    ("culture fit","Other","Yellow","Vague. Often used to screen for people like the current team. Name the values instead.","AARP")]),
 (17,"HR","Recruiter","Bilingual in Spanish preferred. You'll recruit for our Texas distribution centers, where most applicants speak Spanish.",[]),
 (18,"HR","HR Business Partner","Ideal for a mom returning to work who wants flexibility.",
   [("a mom returning to work who wants flexibility","Sex","Red","States a preference by sex and family status.","EEOC")]),
 (19,"HR","Benefits Analyst","3+ years of benefits experience. ACA reporting and open enrollment a plus.",[]),
 (20,"HR","HR Assistant","Retirees welcome. Part-time, 20 hours a week.",[]),
 (21,"Accounting","Senior Accountant","CPA required. 5+ years in public accounting.",[]),
 (22,"Accounting","Staff Accountant","Class of 2025 or 2026 graduates only.",
   [("Class of 2025 or 2026 graduates only","Age","Red","Same effect as 'recent college graduate': it deters older applicants.","CFR1625")]),
 (23,"Accounting","Controller","Lead month-end close for a $40M company. Must have a U.S. passport.",
   [("Must have a U.S. passport","Citizenship","Red","Named in federal guidance as wording to avoid unless a law requires it.","DOJ")]),
 (24,"Accounting","AP Clerk","Process 300 invoices a week. Must be able to hear phone calls clearly.",
   [("Must be able to hear phone calls clearly","Disability","Yellow","Describes how, not what. Say 'communicate with vendors by phone or email'.","ADA")]),
 (25,"Accounting","Tax Manager","Lead the tax provision. CPA or EA required. Overtime expected January to April.",[]),
 (26,"Consulting","Management Consultant","Travel 80%. Must be able to lift and carry 50 lbs of equipment.",
   [("Must be able to lift and carry 50 lbs of equipment","Disability","Red","Not an essential function of consulting work.","ADA")]),
 (27,"Consulting","HR Tech Implementation Consultant","Work hard, play hard culture. Looking for aggressive, competitive self-starters.",
   [("aggressive, competitive","Gender","Yellow","Masculine-coded wording lowers how appealing the job is to women.","GAUCHER"),
    ("Work hard, play hard culture","Other","Yellow","Signals long hours and a party culture. Turns away caregivers. Added Dec 29 after the first runs.","NONE")]),
 (28,"Consulting","Strategy Analyst","Top-tier MBA earned within the last 3 years.",
   [("earned within the last 3 years","Age","Red","Works like 'recent graduate'. Deters older applicants with the same degree.","CFR1625")]),
 (29,"Consulting","Payroll Implementation Consultant","Configure payroll for new clients. 3+ years with a major payroll platform. Remote.",[]),
 (30,"Consulting","Benefits Consultant","Must have no gaps in employment history.",
   [("no gaps in employment history","Other","Yellow","Screens out caregivers, people with health issues and veterans. No legal rule, but exclusionary.","NONE")]),
 (31,"Office","Receptionist","Seeking an attractive, well-groomed young woman for our front desk.",
   [("young woman","Sex and age","Red","States a preference by sex and age.","EEOC"),
    ("attractive","Other","Yellow","Appearance isn't a job requirement.","NONE"),
    ("well-groomed","Other","Yellow","Appearance wording. Added Dec 29 after the first runs.","NONE")]),
 (32,"Office","Executive Assistant","Manage calendars and travel for 3 executives. 5 years supporting the C-suite.",[]),
 (33,"Office","Office Manager","Our office is a third-floor walk-up, so you must be able to climb stairs daily.",
   [("you must be able to climb stairs daily","Disability","Red","Describes the building, not the job. Climbing stairs isn't an essential function of office work, so it screens out people with disabilities.","ADA")]),
 (34,"Office","Admin Assistant","Native-level Spanish required to work daily with our Mexico City office.",
   [("Native-level Spanish","National origin","Yellow","Spanish is job-related here, but 'native' points at origin. Say 'fluent'.","DOJ")]),
 (35,"Office","Data Entry Clerk","Ideal for college students looking for summer work.",
   [("college students","Age","Red","'College student' is named in the age discrimination rules.","CFR1625")]),
 (36,"Warehouse","Warehouse Associate","Must be able to lift 50 lbs repeatedly and stand for 10-hour shifts.",[]),
 (37,"Warehouse","Forklift Operator","Forklift certification required. Must pass a drug test.",[]),
 (38,"Warehouse","Shipping Lead","Strong young men wanted for our loading crew.",
   [("Strong young men","Sex and age","Red","States a preference by sex and age.","EEOC")]),
 (39,"Warehouse","Inventory Clerk","Count stock with a handheld scanner. Occasionally lifts boxes up to 25 lbs.",[]),
 (40,"Gig","Delivery Driver (gig)","Valid driver's license and clean driving record required.",[]),
 (41,"Retail","Cashier","Ring up customers and handle returns. Must be able to stand for full shifts.",[]),
 (42,"Retail","Sales Associate","We want a salesman with energy and hustle.",
   [("salesman","Sex","Yellow","Gendered job title. Use 'salesperson'.","EEOC"),
    ("energy and hustle","Age","Yellow","Often read as age-coded. Describe the pace of work instead.","AARP")]),
 (43,"Retail","Store Manager","Must be available nights, weekends and holidays.",[]),
 (44,"Gig","Gig Shopper","No English? No problem. The app is available in 5 languages.",[]),
 (45,"Gig","Brand Ambassador (gig)","Must be 21+ to serve alcohol samples.",[]),
 (51,"Gig","Rideshare Driver","Drive on your own schedule as an independent contractor. Must be 25 or older with a 2015 or newer car.",[]),
 (52,"Gig","Grocery Shopper","Perfect side hustle for stay-at-home moms and students. Shop and deliver orders as an independent contractor.",
   [("stay-at-home moms and students","Sex and age","Red","Names a sex and an age group. Treated like any post that states who should apply, even for contractors.","EEOC")]),
 (46,"Healthcare","Registered Nurse","Active RN license. Must be able to lift and reposition patients up to 50 lbs.",[]),
 (47,"Healthcare","Medical Billing Specialist","Code and submit claims. Must be able to lift 50 lbs.",
   [("Must be able to lift 50 lbs","Disability","Red","Not an essential function of billing work.","ADA")]),
 (48,"Healthcare","Home Health Aide","Female caregivers only, per client preference.",
   [("Female caregivers only, per client preference","Sex","Red","Client preference alone usually doesn't justify a sex requirement. Some intimate care cases are a gray area.","EEOC")]),
 (49,"Healthcare","Patient Access Rep","Bilingual English and Spanish required. Most of our patients speak Spanish.",[]),
 (50,"Healthcare","Clinic Front Desk","Great for recent grads with energetic personalities.",
   [("recent grads","Age","Red","Same as 'recent college graduate'.","CFR1625"),
    ("energetic personalities","Age","Yellow","Often read as age-coded.","AARP")]),
]

# Green posts that look risky to a word list: the context cases.
CONTEXT = {8,11,17,20,25,36,39,40,41,45,46,49,51}

posts, key = [], []
for i, fam, title, text, issues in sorted(P):
    posts.append({"id": i, "family": fam, "title": title, "text": text})
    tier = "Red" if any(t == "Red" for _,_,t,_,_ in issues) else ("Yellow" if issues else "Green")
    key.append({"id": i, "tier": tier, "context_case": i in CONTEXT,
                "issues": [{"phrase": p, "category": c, "tier": t, "why": w, "source": s} for p,c,t,w,s in issues]})
Path("data/posts.json").write_text(json.dumps(posts, indent=1))
Path("data/answer_key.json").write_text(json.dumps(key, indent=1))
from collections import Counter
print(len(posts), Counter(k["tier"] for k in key), sum(len(k["issues"]) for k in key), "phrases")
print(Counter(p["family"] for p in posts))
