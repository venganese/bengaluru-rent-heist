# 🧹 Milestone 1 answers: Clean the leak

[← All answers](README.md)

<details>
<summary><b>Click to reveal</b></summary>

### The numbers
- 5,100 rows in the leak
- **100 duplicates** (reposts of a flat already in the list), 8 of which are reposts of scam listings
- **5,000 unique listings** after removing them

### How to spot a repost
A repost is the same flat as an earlier listing:
- identical `photo_hashes`
- the same phone number, written in a different format
- the same area and landlord
- posted 3 to 24 days after the original

What changes between them: the locality spelling, the rent format and the description wording. Keep the earlier listing and drop the repost.

### The trap
Scammers reuse photos too (Milestone 2). If you remove duplicates by photos alone, you'll also delete scams that share photos with each other, and you won't land on 5,000. Match on photos **and** phone **and** area.

### Full list
[`milestone_1_duplicates.csv`](milestone_1_duplicates.csv) has all 100 pairs: `listing_id` is the repost, `duplicate_of` is the original you keep.

</details>
