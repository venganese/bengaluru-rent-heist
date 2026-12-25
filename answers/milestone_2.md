# 🚨 Milestone 2 answers: Remove the scams

[← All answers](README.md)

<details>
<summary><b>Click to reveal</b></summary>

### The number
**80 scam listings**, in 5 groups of 20, 20, 20, 10 and 10. After removing them you have **4,920 genuine listings**.

### What every scam has (all three)
1. **Reused photos:** the same photo set shows up on other listings in *different* localities. Same photos, different "flats".
2. **No real visit:** site visit is No, Not allowed or Video call only.
3. **Unverified account.**

40 of the 80 are also priced far too low for their area (50–70% of fair rent). The other 40 are priced normally, so price alone won't find them.

### The photo fingerprints
`photo_hashes` are 64-bit perceptual hashes (16 hex characters).
- **60 scams** reuse their group's photos unchanged, so the fingerprints match exactly.
- **20 scams** use slightly edited photos. Their fingerprints are 2 to 6 bits away from the originals, so you only find them by comparing **Hamming distance** (the number of bits that differ). Any cutoff from 6 to 8 bits works: the closest two genuine photos of different flats are 9 bits apart, and no genuine photo is within 13 bits of a scam photo.

### The traps (honest landlords who look suspicious)
- **606** genuine listings have unverified accounts
- **201** genuine listings are priced 15–30% under fair rent (real steals!)

But every genuine listing allows visits and has its own photos. Flag on price or verification alone and you'll accuse honest landlords.

### How to score yourself
Scams found (out of 80) minus honest listings you wrongly removed. Or run:

```bash
python answers/check.py scams my_scam_ids.txt
```

### Full list
[`milestone_2_scams.csv`](milestone_2_scams.csv) has all 80 IDs, with their group and whether their photos were edited.

</details>
