import os

TEXT = """SUBJECT - pick 1 (trim the filled line to 40 characters for phones):
1) [Company] + [trigger in 3 words]?
2) How [peer company] got [result + number]
3) Quick fix for [pain in 3 words]?

Hi [First name],

OPENER: Saw [Company] [specific trigger: hired 3 reps / opened a 2nd office / raised Series B] - teams at that stage usually hit [pain: leads go cold in 48h]. We help [role] [outcome + number: reply 2x faster].

PROOF: [Peer company], similar size, [result: booked 31 meetings in 60 days] with [product in 4 words].

CTA: Open to a 12-min look Tue 10:00 or Thu 14:00? Reply 1 or 2 and I will send the invite.

- [Your name], [Title]

FOLLOW-UP (day 3): Hi [First name] - quick add: [peer company] saw [new proof: 18% more replies in week 1]. Same 12-min slot Tue or Thu work?

FILL GUIDE: trigger = one dated fact; number = one measured result; swap [product in 4 words] and Tue/Thu times to fit any product and your calendar. Never send with [brackets] left: fill each one or delete that line."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
