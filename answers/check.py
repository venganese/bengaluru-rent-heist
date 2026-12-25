"""Score your Bengaluru Rent Heist work without looking at the answers.

    python answers/check.py dedupe   my_clean_ids.txt      Milestone 1: the listing IDs you kept
    python answers/check.py scams    my_scam_ids.txt       Milestone 2: the listing IDs you flagged as scams
    python answers/check.py rents    my_fair_rents.csv     Milestone 3: listing_id,fair_rent for your clean listings
    python answers/check.py verdicts "T01 Fair, T02 Steal, ..."   Milestone 4 (or a file with the same text)

ID files: one ID per line, comma-separated, or a CSV with a listing_id column.
Only your score is printed, never the answers themselves. Needs Python 3, nothing to install.
"""
import csv
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "data", "bengaluru_rent_listings.csv")


def read_csv(name):
    with open(os.path.join(HERE, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def read_ids(path):
    """IDs from a plain list or from a CSV's listing_id column."""
    with open(path, newline="", encoding="utf-8-sig") as f:
        text = f.read()
    first = text.splitlines()[0] if text.strip() else ""
    if "listing_id" in first:
        rows = csv.DictReader(text.splitlines())
        return {r["listing_id"].strip().upper() for r in rows if r.get("listing_id")}
    return {m.upper() for m in re.findall(r"BLR\d+", text, re.I)}


def all_ids():
    with open(DATA, newline="", encoding="utf-8") as f:
        return {r["listing_id"] for r in csv.DictReader(f)}


def dupes():
    return {r["listing_id"] for r in read_csv("milestone_1_duplicates.csv")}


def check_dedupe(path):
    kept = read_ids(path)
    unique = all_ids() - dupes()
    right = len(kept & unique)
    still_dupes = len(kept & dupes())
    lost = len(unique - kept)
    print(f"You kept {len(kept):,} listings (the target is 5,000).")
    print(f"  Duplicates still in:          {still_dupes}")
    print(f"  Unique listings you dropped:  {lost}")
    if still_dupes == 0 and lost == 0:
        print("✅ Perfect. Exactly the 5,000 unique listings.")
    else:
        print(f"Score: {right:,} / 5,000 kept correctly, {still_dupes} duplicates left in.")


def check_scams(path):
    flagged = read_ids(path) - dupes()          # reposts of scams were already removed in Milestone 1
    scams = {r["listing_id"] for r in read_csv("milestone_2_scams.csv")}
    found = len(flagged & scams)
    wrong = len(flagged - scams)
    print(f"You flagged {len(flagged)} listings.")
    print(f"  Real scams caught:               {found} / 80")
    print(f"  Honest landlords wrongly flagged: {wrong}")
    print(f"Score (caught minus wrongly flagged): {found - wrong}")
    if found == 80 and wrong == 0:
        print("✅ Perfect. Every scam, and not one honest landlord.")
    elif found < 80 and wrong == 0:
        print("Close! Some scams edited their photos slightly. Think about how similar two fingerprints can be.")
    elif wrong:
        print("Some of your flags are honest landlords. Suspicious isn't the same as scam.")


def check_rents(path):
    truth = {r["listing_id"]: float(r["fair_rent"]) for r in read_csv("milestone_3_fair_rents.csv")}
    preds = {}
    with open(path, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.reader(f))
    for row in rows:
        if len(row) < 2:
            continue
        lid = row[0].strip().upper()
        num = re.sub(r"[^\d.]", "", row[1])
        if lid in truth and num:
            preds[lid] = float(num)
    if not preds:
        sys.exit("No predictions matched. Use two columns: listing_id,fair_rent (one row per genuine listing).")
    errs = [abs(p - truth[k]) / truth[k] for k, p in preds.items()]
    errs.sort()
    mean = sum(errs) / len(errs) * 100
    within5 = sum(e <= 0.05 for e in errs) / len(errs) * 100
    within10 = sum(e <= 0.10 for e in errs) / len(errs) * 100
    print(f"Predictions matched: {len(preds):,} of 4,920 genuine listings.")
    print(f"  Average error:        {mean:.1f}%")
    print(f"  Within 5% of fair:    {within5:.0f}%")
    print(f"  Within 10% of fair:   {within10:.0f}%")
    if mean <= 3.5:
        print("✅ Excellent. Real listings vary by about ±4% at random, so this is about as good as it gets.")
    elif mean <= 6:
        print("Good, but you're probably missing one of the well-hidden rules.")
    else:
        print("Several rules are still hiding from you. Look at the columns you haven't used yet, including the text.")


def check_verdicts(arg):
    text = open(arg, encoding="utf-8").read() if os.path.isfile(arg) else arg
    mine = {f"T{int(n):02d}": v.capitalize() for n, v in re.findall(r"T\s*0?(\d{1,2})\W*(steal|fair|ripoff)", text, re.I)}
    truth = {r["test_id"]: r["verdict"] for r in read_csv("milestone_4_verdicts.csv")}
    if not mine:
        sys.exit('Couldn\'t read any verdicts. Write them like: "T01 Fair, T02 Steal, T03 Ripoff, ..."')
    right = [t for t in truth if mine.get(t) == truth[t]]
    wrong = [t for t in truth if t in mine and mine[t] != truth[t]]
    missing = [t for t in truth if t not in mine]
    print(f"Score: {len(right)} / 10")
    if wrong:
        print("Not quite: " + ", ".join(wrong))
    if missing:
        print("No verdict given: " + ", ".join(missing))
    if len(right) == 10:
        print("✅ You cracked every rule. Rent Meter certified. 🏠")


def main():
    if len(sys.argv) != 3 or sys.argv[1] not in ("dedupe", "scams", "rents", "verdicts"):
        print(__doc__)
        sys.exit(1)
    cmd, arg = sys.argv[1], sys.argv[2]
    if cmd != "verdicts" and not os.path.isfile(arg):
        sys.exit(f"Can't find {arg}")
    {"dedupe": check_dedupe, "scams": check_scams, "rents": check_rents, "verdicts": check_verdicts}[cmd](arg)


if __name__ == "__main__":
    main()
