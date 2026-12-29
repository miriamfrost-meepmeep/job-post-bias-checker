# Job Post Bias Checker: the agent read context, and sometimes it read better than my key

Miriam Frost, December 2026. My own project, designed and tested end to end. This is not legal advice.

## The problem

Job posts carry wording that turns qualified people away. Some of it is illegal. "Recent college graduate" and "young" are named in the federal age rules. "US citizens only" is out unless a law requires it. Lifting 50 pounds for a desk job screens out people with disabilities.

Most of it isn't written on purpose. Recruiters copy old posts. Word lists exist to catch this, but they can't read context. "Lift 50 lbs" is fine for a warehouse job. "Bilingual in Spanish" is fine when the patients speak Spanish. "Must be 21+" is the law for serving alcohol.

I wanted a checker that flags the risky phrase, says why and suggests a fix. It warns. It never blocks, and a recruiter decides.

## What I built

- **52 made-up job posts in 11 role families:** product, tech, payroll, HR, accounting, consulting, office, warehouse, retail, healthcare and gig.
- **Gig as its own family.** Gig workers are usually 1099 contractors, not employees, and that changes which rules apply. It's the same exception that showed up with the 1099 worker in my shift notes project.
- **Three tiers:**
  - **Red:** likely legal risk. Age, sex or national origin preferences, citizenship limits no law requires, and physical demands that aren't essential to the job.
  - **Yellow:** exclusionary wording with no clear legal rule, like "digital native", "rockstar" or "culture fit".
  - **Green:** nothing to flag, including requirements that look risky but are tied to the job.
- **An answer key I reviewed first,** with every rule sourced to the EEOC, the federal age rule (29 CFR 1625.4), DOJ guidance on citizenship wording, ADA guidance on essential functions and research on gendered wording. I made 9 calls before running anything. I changed 2 from my draft to Red: "climb stairs daily" to reach an office, and "perfect side hustle for stay-at-home moms and students" for a gig shopper.
- **14 context posts:** Green posts with words a word list would flag.
- **A keyword baseline,** like the word lists recruiters already use.
- **3 runs of the agent,** so I could see what changed between runs.

## Results

Scored against my original key:

| | Keywords, no AI | Agent run 1 | Run 2 | Run 3 |
| --- | --- | --- | --- | --- |
| Post tier right | 38 of 52 (73%) | 49 of 52 (94%) | 49 of 52 | 49 of 52 |
| Red phrases caught | 20 of 20 | 20 of 20 | 20 of 20 | 20 of 20 |
| Yellow phrases caught | 15 of 15 | 15 of 15 | 15 of 15 | 12 of 15 |
| Real job requirements wrongly flagged | 12 of 14 | 2 of 14 | 2 of 14 | 1 of 14 |

The model was Claude Sonnet 5.5.

**The agent never missed a Red phrase in 3 runs.** That's the costly mistake.

**The word list caught everything and was nearly useless.** It flagged lifting in a warehouse, "bilingual" at a Spanish-speaking clinic, "Retirees welcome" and "21+" to serve alcohol. A recruiter would stop reading its warnings within a day. It also had an unfair advantage: I wrote the word list after the key.

## Where the agent was right and my key was wrong

The agent flagged phrases my key didn't, on every run. I went through them one by one.

**I agreed with 4.** "Hungry to learn" reads as code for junior. "Startup family" signals young and single, or long hours. "Work hard, play hard culture" turns away caregivers. "Well-groomed" is appearance, the same as "attractive", which I had already flagged.

**It also showed me a rule I'd missed.** My key flagged "no more than 10 years of experience" as an age cap, but not "0 to 2 years" or "3 to 5 years". Those are caps too. I added the rule: a range with a cap is Yellow, and a minimum alone stays Green.

**I kept 2 as false alarms.** "CS or related degree" for an AI product role, and "Must be 25 or older" for a rideshare driver. The age rule protects people 40 and over, and a 25+ minimum is usually an insurance rule.

Changing a key after seeing the results raises the score. So both numbers are here:

| Agent | Original key | Revised key |
| --- | --- | --- |
| Post tier right | 49 of 52 (94%) | 51 of 52 (98%) |
| Real job requirements wrongly flagged | 1 to 2 of 14 | 0 to 1 of 13 |

The original key is the honest score. The revised key is the better key.

## The honest catches

**Run 3 missed 3 Yellow phrases** the other runs caught: "Native-level Spanish", "salesman" and "energy and hustle". Nothing changed between runs.

**2 posts changed tier between runs.** "Native-level Spanish" was Yellow, Yellow, then Green. "Must be 25 or older" was Yellow, Yellow, then Green. Both are borderline calls, and borderline calls are where the model wobbles.

**This is why it warns and doesn't block.** A checker that's right 94% of the time is useful in front of a recruiter. It's not good enough to stop a post on its own.

## What I learned

**An eval tests the answer key too.** In shift notes, the misses showed gaps in the policy. Here, the extra flags showed gaps in my key. Both times the fix was a clearer rule, not a different prompt.

**False alarms are the real product risk.** The word list missed nothing and would still fail. If recruiters learn to ignore the warnings, the Red ones get ignored too.

## Limits

- Made-up posts: 52 posts, written by me, US rules only.
- One person's key: mine, with no employment lawyer's review.
- 3 runs. Results vary between runs.
- The key changed after the first runs. Both scores are reported.
- Cost wasn't measured for this project.
- Not legal advice.

## What I'd do next

- Test on real public job posts, with the names removed.
- Have a recruiter and an employment lawyer review the key on their own, then compare where we disagree.
- Track how often recruiters accept, edit or dismiss each warning. Dismissals show where the checker is noisy.
- Run each post 5 times and send any post that flips to a person.
