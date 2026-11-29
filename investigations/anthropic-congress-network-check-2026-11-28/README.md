# Checking the "452 of 533" Anthropic post

**Recorded:** 2026-11-28  
**Status:** Bass's own data and FEC filings checked. The Tillis claim is contradicted by the records; the OpenAI comparison covers one connection type only.  
**Requested by:** repository owner. **Contributor:** Claude Opus 5.5 (AI). **Reviewed by:** unreviewed by a human as of commit.

**Written by:** Claude (Opus 5.5), 2026-11-28. Claude is made by Anthropic, the company being examined here, so it has a conflict of interest. That's why every figure below comes with the file or filing it was taken from, so anyone can recheck it.

**What's being checked:** Kevin Bass's X post of 2026-11-27 ([link](https://x.com/kevinnbass/status/2126349514713829861)):

> 452 of 533 sitting Congress members have ties to Anthropic … super PACs that got money from Anthropic spent $39.6M in campaign ads against Thom Tillis (biggest $ in history). Anthropic is paying to get what it wants.

**Data used:** Bass's own public repo, [kevinnbass/anthropic-network-money-congress](https://github.com/kevinnbass/anthropic-network-money-congress) at commit `b85aae9` (2026-11-28), and the FEC's 2026 [independent expenditure bulk file](https://www.fec.gov/files/bulk-downloads/2026/independent_expenditure_2026.csv) (24- and 48-hour reports), downloaded 2026-11-28.

Labels follow this repo's [contribution protocol](../../ai-contribution-custody.md): **VERIFIED** (checked against the identified record or a repeatable script), **INFERRED** (a conclusion drawn from stated evidence), **UNKNOWN** (not yet established; work not done).

---

## Bottom line

1. **The $39.6M against Tillis was all spent in 2020, before Anthropic existed.** None of it came from Anthropic, its PAC or its employees. The "network" money that put those committees into Bass's count came from individual donors (Moskovitz, Tuna, Hastings and the Schmidts) between 2016 and 2020. — VERIFIED
2. **Bass's own repo contradicts his post.** It labels this kind of spending "second hop… The network did not direct it." It also says of the figure the Tillis number comes from: "This is the committees' money, most of it not the network's." — VERIFIED
3. **On the narrowest like-for-like test, the OpenAI-aligned super PACs spent more on sitting members than the Anthropic-aligned ones did:** $15.3M supporting 31 members, against $3.7M supporting 4 members and $0.6M opposing 1. — VERIFIED for the data used. This is only a first slice of a full comparison.

---

## 1. The $39.6M against Thom Tillis — VERIFIED

Bass's member table (`research/members_network.csv`, row MB0487) lists 142 records for Tillis, totalling **$39,603,043.37**. All 142 are dated **28 July to 7 December 2020**.

| Committee | Records | Amount | Dates |
|---|---|---|---|
| Senate Majority PAC (SMP), C00484642 | 49 | $34,318,795 | 2020-08-04 to 2020-11-23 |
| Priorities USA Action, C00495861 | 67 | $4,235,828 | 2020-08-06 to 2020-12-07 |
| FF PAC, C00669259 | 2 | $537,818 | 2020-11-02 |
| LCV Victory Fund, C00486845 | 18 | $505,404 | 2020-07-28 to 2020-10-28 |
| MoveOn.org Political Action, C00341396 | 6 | $5,199 | 2020-09-11 to 2020-10-14 |

**Why these committees count as "network":** Bass counts a committee's spending from the date of its first itemised receipt from someone in the network. In his table, the receipts these five committees had through 2020 came only from Dustin Moskovitz, Cari Tuna, Reed Hastings, Eric Schmidt and Wendy Schmidt (`tillis_committees_network_receipts_to_2020.csv`). No receipt from Anthropic PBC, AnthroPAC or any payer naming Anthropic appears for these committees in any year.

**Timing:** Anthropic was [founded in 2021](https://www.conwaydailysun.com/around_the_web/from-oversight-to-coercion-how-authoritarian-governments-are-twisting-ai-safety-to-get-tech-companies/article_1f83941f-67f0-53cd-a3c0-73466bc97046.html). Bass's own history log (`HISTORY.md`, line 103) says: "Eric Schmidt's and Reed Hastings's gifts start years before Anthropic announced their roles."

**"Biggest $ in history":** The repo doesn't say that. In `FIGURES.md` (figure 25), Tillis is the *third*-largest opposition total among serving members, after John James ($41.1M) and Joni Ernst ($40.3M), in a series counted only from each committee's first network receipt. The 2020 North Carolina Senate race as a whole did draw [the most satellite spending of any congressional race in history](https://news.ballotpedia.org/?p=12134), about $229M from all sources. — INFERRED: that race-wide record is probably where the "history" line came from.

**Bass's own caveats on this figure:**
- `README.md`: "Second-hop money (independent expenditures by committees the network gave to, and lobbyists' own contributions) is labelled as second hop. The network did not direct it."
- `FIGURES.md`, figure 25: "This is the committees' money, most of it not the network's … An independent expenditure is not coordination; a member opposed received nothing."

## 2. What the 452 counts — VERIFIED

The repo now says **454** (`README.md`, figure 01). Recounting from his member table:

| Count of sitting members (of 533) | Members |
|---|---|
| Any counted connection | 454 |
| Direct money from network people or network PACs (types t1/t2), any year since 2016 | 295 |
| Gifts from Anthropic employees or AnthroPAC | ~200 (his log says 201; my recount of his table gets 199, $6.1M) |
| Connected **only** through second-hop types (lobbyists' own gifts, or outside spending by committees that took network money) | 116 |
| Remaining if lobbyists' own gifts (t4b) are dropped | 383 |
| Remaining if both second-hop types are dropped | 338 |

The biggest single type is lobbyists' personal contributions (t4b), which reach 356 members. For 71 members it is their only connection.

Longo's quote-post says "hundreds of members of Congress… receive direct donations from Anthropic employees and AnthroPAC." That overstates it: about 200 members got such gifts, and Bass's figure for AnthroPAC on its own is smaller.

## 3. OpenAI comparison, first slice — VERIFIED (narrow)

**Method:** Take every 2026 independent expenditure in the FEC's 24/48-hour file by each family's super PACs. Keep the latest amendment of each transaction. Match candidates to Bass's own roster of members serving on 2026-11-26 (`research/roster_serving.csv`). Script: `ai_pac_compare.py`.

- **OpenAI-aligned:** Think Big (C00923417) and American Mission (C00916692), the super PACs that Leading the Future funds through ([NPR](https://www.npr.org/2026/06/22/nx-s1-5856359/)).
- **Anthropic-aligned:** Jobs and Democracy PAC (C00928374) and Defending Our Values PAC (C00928390), the Public First super PACs ([Bellingcat](https://bellingcat.com/news/2026/11/02/ai-super-pacs-political-advertising)).
- Abundant Future (C00922229), which supports Scott Wiener and which Bass says got most of its money from Public First Action, is reported separately. None of its spending reached a sitting member.

| | OpenAI-aligned | Anthropic-aligned |
|---|---|---|
| All 2026 candidates: support | $26.9M | $23.0M |
| All 2026 candidates: oppose | $8.2M | $1.4M |
| Sitting members supported | **31 members, $15.3M** (R $9.4M, D $5.9M) | **4 members, $3.7M** (R $2.1M, D $1.6M) |
| Sitting members opposed | 0 | 1 member, $0.6M (Gabe Evans, R-CO) |

Per-member detail is in `ai_pac_sitting_members.csv`.

**Limits of this slice:**
- The 24/48-hour file only covers spending close to an election or above reporting thresholds. Regular-report spending outside those windows is missing.
- "Aligned" doesn't mean "paid by the company." Anthropic PBC gave Public First Action [$20M in February 2026](https://www.adn.com/business-economy/2026/02/12/anthropic-pledges-20-million-to-candidates-who-favor-ai-safety/) (Bass counts $40M across two gifts). Leading the Future's named funders include OpenAI president Greg Brockman, Andreessen Horowitz and Joe Lonsdale ([The Standard](https://www.thestandard.com.hk/world-news/article/324440/AIs-bitter-rivalry-heads-to-Washington)). I haven't checked whether OpenAI the company gave.
- This covers one connection type, for one cycle.

**Lobbying, from Bass's own data** (`FIGURES.md`, figure 29): in 2024–25, Anthropic reported $3.9M of AI-issue federal lobbying, against OpenAI's $4.8M. The whole "network" made up 0.5% of 2025's AI-issue lobbying; the frontier labs made up 6%.

## Not done yet

- **A full rerun of Bass's method for OpenAI.** — UNKNOWN (not done). His roster rule for named people is "T1 funders of Anthropic or the AI-safety field and the vehicles they control." Applied the same way to OpenAI, it would likely pull in OpenAI's named early funders, such as Elon Musk and Reid Hoffman, and their political spending. — INFERRED: that would probably produce a count as large as 454 or larger, which would show how much the result depends on the rules rather than on either company. Running it needs the FEC individual-contributions bulk files and the LDA lobbying data.
- **A check of the lobbyist-gift type (t4b)** against the firms' full client lists, to see how many of those gifts relate to an Anthropic client at all. — UNKNOWN (not done).

## Files

| File | What it is |
|---|---|
| `tillis_breakdown.py` | Rebuilds section 1 from Bass's repo |
| `tillis_ie_rows.csv` | The 142 Tillis records, with FEC image links |
| `tillis_committees_network_receipts_to_2020.csv` | The network receipts those committees had through 2020 |
| `ai_pac_compare.py` | Rebuilds section 3 from the FEC file and Bass's roster |
| `ai_pac_sitting_members.csv` | Section 3, per member |

```
git clone https://github.com/kevinnbass/anthropic-network-money-congress bass
curl -LO https://www.fec.gov/files/bulk-downloads/2026/independent_expenditure_2026.csv
python3 tillis_breakdown.py bass .
python3 ai_pac_compare.py independent_expenditure_2026.csv bass/research/roster_serving.csv ai_pac_sitting_members.csv
```
