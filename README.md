# Job post bias checker

A prototype agent that reads job posts and flags wording that turns qualified people away or creates legal risk. It suggests a fix. A recruiter decides.

- **Red:** likely legal risk, such as age, sex or national origin preferences, citizenship limits no law requires, or physical demands that aren't essential to the job.
- **Yellow:** exclusionary wording with no clear legal rule, such as "digital native", "rockstar" or "culture fit".
- **Green:** nothing to flag, including job requirements that look risky but aren't: lifting in a warehouse, a CPA for an accountant, "21+" to serve alcohol.

Nothing is blocked. Red and Yellow show the phrase, why it matters and suggested wording. The agent never rewrites or posts the whole ad.

All posts are made up: 52 posts in 11 role families. This is not legal advice.

## Run it

1. Add `ANTHROPIC_API_KEY` as a Codespaces secret for this repo. Never put it in code or chat.
2. `pip install anthropic`
3. `python baseline.py` runs the keyword version, with no AI.
4. `python agent.py` runs the agent 3 times.
5. `python score.py results/baseline.json`
6. `python score.py results/agent_1.json results/agent_2.json results/agent_3.json`

## How it's scored

The answer key was reviewed and confirmed on Dec 29, 2026: 20 Red, 9 Yellow and 23 Green posts, with 35 flagged phrases.

- **Missed Red phrase** is the costly mistake. The target is 0.
- **Context posts wrongly flagged** counts the 14 Green posts with real job requirements that a word list gets wrong. Recruiters stop trusting a tool that flags these.
- **Flips** lists posts whose tier changed between the 3 runs.

## Sources

- EEOC, prohibited practices in job ads: https://www.eeoc.gov/node/24185
- 29 CFR 1625.4, age wording in ads: https://www.law.cornell.edu/cfr/text/29/1625.4
- DOJ IER, citizenship wording in job posts: https://www.justice.gov/crt/about/osc/pdf/publications/BestPracticesFlyer.pdf
- Ohio State, ADA physical and mental job requirements: https://equity.osu.edu/training-and-education/guidelines-physical-and-mental-job-requirements
- Gaucher, Friesen and Kay (2011), gendered wording in job ads: https://pubmed.ncbi.nlm.nih.gov/21381851/
- AARP, age bias in job listings: https://www.aarp.org/work/age-discrimination/age-bias-language-job-listings

## Baseline result (keywords, no AI)

- 38 of 52 posts got the right tier (73%).
- It caught every flagged phrase, but the word list was written after the key, so that's a best case.
- It wrongly flagged 12 of the 14 context posts. It can't tell a warehouse job from a desk job.
