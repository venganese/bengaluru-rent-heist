# 🔑 Answers

> ## ⛔ Spoilers ahead
> Everything is in this folder: the duplicates, every scam, all the pricing rules and the 10 verdicts.
> **Finish the challenge first.** Once you've seen an answer, you can't unsee it.

Each milestone has its own page, so you can check one without spoiling the next. On every page the answers are folded away: click to open them.

| Milestone | Page | Raw answers |
|---|---|---|
| 1. Clean the leak | [milestone_1.md](milestone_1.md) | [`milestone_1_duplicates.csv`](milestone_1_duplicates.csv) |
| 2. Remove the scams | [milestone_2.md](milestone_2.md) | [`milestone_2_scams.csv`](milestone_2_scams.csv) |
| 3. Crack the price code | [milestone_3.md](milestone_3.md) | [`milestone_3_fair_rents.csv`](milestone_3_fair_rents.csv) |
| 4. The Rent Meter | [milestone_4.md](milestone_4.md) | [`milestone_4_verdicts.csv`](milestone_4_verdicts.csv) |

## Rather not look at all?

`check.py` scores your work and only prints your score, never the answers:

```bash
python answers/check.py dedupe   my_clean_ids.txt      # the 5,000 listing IDs you kept
python answers/check.py scams    my_scam_ids.txt       # the IDs you flagged as scams
python answers/check.py rents    my_fair_rents.csv     # listing_id,fair_rent for your clean listings
python answers/check.py verdicts "T01 <verdict>, T02 <verdict>, ..."
```

Files with IDs can be one ID per line, or comma-separated. A CSV with a `listing_id` column works too.
