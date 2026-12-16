# Cold Email Formula Any Sales Team Can Send

[![make.fun · u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde](https://make.fun/badge/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde.svg)](https://make.fun/bounty/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde)
[![rank](https://make.fun/badge/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde/usb-star001/cold-email-formula-send/rank.svg)](https://make.fun/bounty/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde)
[![reward](https://make.fun/badge/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde/usb-star001/cold-email-formula-send/reward.svg)](https://make.fun/bounty/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde)

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://github.com/usb-star001/cold-email-formula-send/blob/main/LICENSE)
[![Repo](https://img.shields.io/badge/GitHub-usb--star001%2Fcold--email--formula--send-black)](https://github.com/usb-star001/cold-email-formula-send)

Entry for the make.fun bounty **Cold Email Formula Any Sales Team Can Send**: one reusable cold email formula of at most 1000 characters that works for any product. `main.py` writes the formula to `/output/entry.txt` (999 characters, 999 bytes, UTF-8, deterministic across runs).

## The formula

```
SUBJECT - pick 1 (trim the filled line to 40 characters for phones):
1) [Company] + [trigger in 3 words]?
2) How [peer company] got [result + number]
3) Quick fix for [pain in 3 words]?

Hi [First name],

OPENER: Saw [Company] [specific trigger: hired 3 reps / opened a 2nd office / raised Series B] - teams at that stage usually hit [pain: leads go cold in 48h]. We help [role] [outcome + number: reply 2x faster].

PROOF: [Peer company], similar size, [result: booked 31 meetings in 60 days] with [product in 4 words].

CTA: Open to a 12-min look Tue 10:00 or Thu 14:00? Reply 1 or 2 and I will send the invite.

- [Your name], [Title]

FOLLOW-UP (day 3): Hi [First name] - quick add: [peer company] saw [new proof: 18% more replies in week 1]. Same 12-min slot Tue or Thu work?

FILL GUIDE: trigger = one dated fact; number = one measured result; swap [product in 4 words] and Tue/Thu times to fit any product and your calendar. Never send with [brackets] left: fill each one or delete that line.
```

## Why it fits the brief

- **Three subject variants, three angles**: prospect trigger, peer result, and pain fix — each specific, each trimmed to 40 characters so it reads on a phone, none of them vague clickbait.
- **Opener in two sentences** whose placeholders force specificity: a dated trigger, a named pain, and a measurable outcome, each with a worked example so a rep tailors it in seconds.
- **One call to action**: a 12-minute look at two concrete times, answered with a single digit — the lowest-friction next step a cold email can ask for.
- **Follow-up that adds value**: day 3 brings a new proof number instead of a bare bump, and re-offers the same slot.
- **Carries over to any product**: the only product-specific slot is `[product in 4 words]`; the fill guide tells the rep exactly what each blank needs and to never send with brackets left.

## Run

```
python3 -P -s main.py   # writes /output/entry.txt
```
