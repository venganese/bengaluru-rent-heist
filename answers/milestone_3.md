# 🔐 Milestone 3 answers: Crack the price code

[← All answers](README.md)

<details>
<summary><b>Click to reveal</b></summary>

### The formula

**Fair rent = (locality rate × sq ft + ₹2,500 × BHK) × multipliers**

Real listings then vary by about ±4% at random, so no model can be perfect.

### The 8 rules

| # | Rule | Effect | How hidden |
|---|---|---|---|
| 1 | BHK | +₹2,500 per bedroom (and more bedrooms means more sq ft) | Obvious |
| 2 | Locality | Rate per sq ft, table below | Easy once spellings are fixed |
| 3 | Area | Rent scales with sq ft | Easy, but sq m needs converting and missing areas handling |
| 4 | Metro | **+12%** within 500 m of a metro. A sudden jump, not a smooth slope. | Hidden: a straight-line fit on distance blurs it |
| 5 | Furnishing | Semi-furnished **+10%**, fully furnished **+25%** | Medium |
| 6 | No lift | **−12%** on floor 3 and above when the description says there's no lift | Very hidden: only in the description text, and only from the 3rd floor up |
| 7 | Restrictions | **−8%** if veg-only **or** family-only (applied once, even if both) | Hidden |
| 8 | Season | **+7%** for listings from May, June or July | Hidden: dates come in 4 formats |

### Decoys (no effect at all)
Facing, pets allowed, deposit, number of photos, landlord name, phone, listing ID.

### Locality rates

| Locality | ₹ per sq ft |
|---|---|
| Indiranagar | 46 |
| Koramangala | 44 |
| HSR Layout | 36 |
| Jayanagar | 34 |
| Bellandur | 33 |
| Hebbal | 31 |
| Whitefield | 30 |
| BTM Layout | 29 |
| Marathahalli | 27 |
| Banashankari | 25 |
| Yelahanka | 21 |
| Electronic City | 20 |

### Check your model
[`milestone_3_fair_rents.csv`](milestone_3_fair_rents.csv) has the true fair rent of all 4,920 genuine listings. Or score your predictions without looking:

```bash
python answers/check.py rents my_fair_rents.csv
```

</details>
