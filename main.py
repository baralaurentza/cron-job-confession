import os

# Cron Job Confessions: one line, 140 characters maximum.
#
# Tournament notes, from the comedy-writer and
# one-liner-tournament skills:
# - The brief wants a confession, not a generic alarm
#   joke, so every candidate had to name a real cron
#   failure mode: daylight saving, a stale lock file,
#   a PATH that exists only in an interactive shell,
#   or a job that ran perfectly on the wrong server.
# - Specificity is the engine: "03:00 twice" is a
#   thing only a scheduled job can honestly say, and
#   it lands before any explanation is needed.
# - The turn is cowardice dressed as caution: the job
#   would rather be unemployed than double-charge
#   anyone, which is both the joke and a real virtue
#   in billing automation.
# - Punch word last, so the line ends on "twice",
#   the exact disaster the job was avoiding.
# - Cut candidates about snoozing and coffee: every
#   other entry will use them, and freshness is
#   judged explicitly in this bounty.

LINE = (
    "Sorry, I saw 03:00 twice, assumed the second one was a trap, "
    "and chose unemployment over running the invoice job twice."
)


# Revision: 119/140 chars checked; "invoice job" kept over
# generic "job" because double-billing is the real stake.
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


main()
