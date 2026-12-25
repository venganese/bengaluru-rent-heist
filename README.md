# 🏠 The Bengaluru Rent Heist

**A data science challenge. No AI allowed.**

5,100 rental listings from across Bengaluru have leaked. Some are reposts, some are scams, and almost nobody knows what a fair rent actually is.

Your job: clean the leak, catch the scammers, crack the hidden pricing code, and build a **Rent Meter** that tells any tenant whether a flat is a **Steal**, a **Fair** deal, or a **Ripoff**.

> ⚠️ **Fictional dataset**, inspired by Bengaluru. Every listing, landlord, phone number and price is made up.

---

## 📏 The rules

1. **No AI.** No ChatGPT, Claude, Gemini, Copilot or any other AI assistant. Search engines, official docs and Stack Overflow are fine.
2. **Any tool you like:** Python, R, Excel, SQL, whatever you're comfortable with.
3. **Track your time.** Assume **4 hours of work a day**.

| Time to finish | What it means |
|---|---|
| 1 day | You're a perfect fit for AI/ML 🔥 |
| 2 days | Better than average 💪 |
| 3 days | You're alright! Put in some extra work to beat the competition |
| More than 3 days | You may want to choose another route |

---

## 📂 The files

| File | What's in it |
|---|---|
| [`data/bengaluru_rent_listings.csv`](data/bengaluru_rent_listings.csv) | The leak: 5,100 listings |
| [`data/test_listings.csv`](data/test_listings.csv) | 10 new listings for the final verdicts |

Columns in the leak:

`listing_id, locality, bhk, area, rent, deposit, furnishing, floor, distance_to_metro, facing, pets_allowed, tenant_preference, food_preference, landlord_name, phone, account_verified, site_visit, photo_hashes, num_photos, listed_on, description`

We won't tell you which columns matter. Some do. Some don't. Figuring that out is part of the challenge.

---

## 🧹 Milestone 1: Clean the leak

The data is messy. Rent, area, distance, floor, furnishing, dates and locality names are written in many different ways.

- Normalize every column into a clean, usable format.
- **Remove the duplicates.** Some flats were reposted with small changes. When you remove them, you should be left with **5,000 unique listings**.

✅ **Checkpoint:** exactly 5,000 rows.

---

## 🚨 Milestone 2: Remove the scams

Somewhere between **50 and 100** of those listings are scams: flats that don't exist, posted to steal deposits. They'll mess up your pricing if you leave them in.

Find them and remove them. `photo_hashes` holds a fingerprint (perceptual hash) of each listing photo. Similar-looking photos get similar fingerprints. Scammers sometimes edit photos slightly before reusing them.

Be careful: a listing that looks a bit suspicious isn't automatically a scam, so don't throw out honest landlords.

✅ **Checkpoint:** write down how many scam listings you found, and save their IDs.

---

## 🔐 Milestone 3: Crack the price code

Rent in this dataset follows a set of **hidden pricing rules**. Some are obvious. Some are very well hidden. Some columns look important and do nothing at all.

- Find every factor that actually changes the rent, and **how much** it changes it.
- Build a model that predicts the **fair rent** of any listing.

✅ **Checkpoint:** write down each pricing rule you found and its effect, for example "X adds about Y%".

---

## ⚖️ Milestone 4: The Rent Meter

Use your model on the 10 new listings below (also in [`data/test_listings.csv`](data/test_listings.csv)). For each one, give a verdict:

- **Steal:** asking rent is more than **10% below** fair rent
- **Fair:** within **±10%** of fair rent
- **Ripoff:** asking rent is more than **10% above** fair rent

| ID | Locality | BHK | Area (sq ft) | Rent | Furnishing | Floor | Metro | Facing | Pets | Tenants | Food | Listed on | Description |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T01 | Koramangala | 2 | 1100 | ₹77,500 | Semi-furnished | 2 of 6 | 350 m | South | No | Anyone | No restrictions | 2027-01-10 | Corner 2BHK in Koramangala, Cauvery water, modular kitchen, quiet street, 24x7 lift and power backup! |
| T02 | Whitefield | 3 | 1600 | ₹49,000 | Unfurnished | 4 of 4 | 2200 m | West | No | Bachelors allowed | No restrictions | 2027-02-03 | Newly painted 3BHK in Whitefield, no elevator, gated society. Immediate possession. |
| T03 | HSR Layout | 1 | 600 | ₹23,500 | Fully furnished | 1 of 5 | 1800 m | West | No | Anyone | Veg only | 2027-06-14 | Premium 1BHK in HSR Layout, with lift, park nearby, good water supply. Immediate possession. |
| T04 | Electronic City | 2 | 1050 | ₹43,500 | Fully furnished | 0 of 8 | 400 m | North | No | Anyone | No restrictions | 2027-03-21 | Cozy 2BHK in Electronic City, near tech parks. Contact for details. |
| T05 | Indiranagar | 3 | 1500 | ₹81,000 | Semi-furnished | 3 of 10 | 900 m | North | Yes | Family only | No restrictions | 2027-07-02 | Corner 3BHK in Indiranagar, park nearby, close to hospital, good water supply, with lift. Contact for details. |
| T06 | Marathahalli | 2 | 1200 | ₹37,000 | Unfurnished | 5 of 5 | 3000 m | West | No | Family only | Veg only | 2027-01-25 | Bright and airy 2BHK in Marathahalli, quiet street, walk-up building, no lift, close to hospital, Cauvery water. |
| T07 | Jayanagar | 4 | 2400 | ₹1,07,000 | Fully furnished | 6 of 12 | 450 m | West | No | Anyone | No restrictions | 2027-05-09 | Premium 4BHK in Jayanagar, gated society, lift + covered parking, park nearby! |
| T08 | Yelahanka | 1 | 550 | ₹14,500 | Unfurnished | 1 of 3 | 2600 m | North | No | Bachelors allowed | No restrictions | 2027-02-17 | Peaceful 1BHK in Yelahanka, quiet street, two-wheeler parking, no elevator. |
| T09 | Bellandur | 2 | 1150 | ₹46,500 | Semi-furnished | 3 of 3 | 480 m | South | Yes | Anyone | No restrictions | 2027-04-04 | Premium 2BHK in Bellandur, borewell + Cauvery, no lift, close to hospital. Immediate possession. |
| T10 | BTM Layout | 3 | 1450 | ₹44,000 | Semi-furnished | 2 of 4 | 1400 m | East | Yes | Anyone | Veg only | 2027-06-28 | Vastu compliant 3BHK in BTM Layout, no elevator, park nearby, near schools, near tech parks. Immediate possession. |

✅ **Final checkpoint:** write down your 10 verdicts.

---

## 🏁 Done? Check yourself

Note how many days it took you and see where you land on the scale above.

The answers are in the [`answers/`](answers/) folder. **Don't open it until you've finished**, because everything is in there: the duplicates, every scam, all the pricing rules and the 10 verdicts. Each milestone has its own file, so you can check one at a time.

There's also a small checker that scores your work without showing you the answers:

```bash
python answers/check.py verdicts "T01 <verdict>, T02 <verdict>, ..."  # Milestone 4
python answers/check.py scams my_scam_ids.txt                              # Milestone 2
python answers/check.py dedupe my_clean_ids.txt                            # Milestone 1
python answers/check.py rents my_fair_rents.csv                            # Milestone 3
```

It needs only Python 3, nothing to install. Run `python answers/check.py` to see what each file should look like.

---

Made by [@venganese](https://instagram.com/venganese). If you finish it, tell me how many days it took! 🏠🔍
