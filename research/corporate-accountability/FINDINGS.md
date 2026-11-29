# Findings register

Curated, reviewed entries. The collector never writes to this file. Every entry is dated, cites primary documents by clean URL, and carries exactly one status:

| Status | Meaning |
|---|---|
| **PROVEN** | Established by the cited primary document's own words, or by a court ruling or final order. Scope is limited to what the document states. A company's filing proves what the company disclosed, not that the disclosure is complete. |
| **ALLEGATION** | Asserted by a party, regulator or complainant and not adjudicated or admitted. |
| **HYPOTHESIS** | The investigator's inference. Stated so it can be tested; it lists what evidence would confirm or refute it. |
| **OPEN QUESTION** | Something the record does not answer. |

Corrections are appended with a date, never silently overwritten. Entries are ordered by record number, not importance.

Investigator for entries F-001 to F-018: Claude (Anthropic model), working in this repository at the owner's direction. **Conflict of interest, disclosed:** Claude is made by Anthropic, which is a subject of this investigation (F-001 to F-003, F-009, F-010, F-012, F-013, F-015). Anthropic entries were written to the same evidentiary standard as the others, and readers should check them against the cited filing.

---

### F-001 · PROVEN · D1 D2 D4 · Anthropic, Amazon, Google
**Recorded 2026-11-24 (Asia/Jerusalem).** Anthropic's final IPO prospectus says that after the offering, Amazon and Google will hold 1,936,452,353 and 1,774,959,745 shares of non-voting Class N stock: **14.6% and 13.4% of Anthropic's outstanding capital stock.** If Amazon's convertible notes converted in full without the ownership cap (a cap Amazon "has elected not to waive in connection with this offering"), Amazon would hold **23.6%** of outstanding capital stock. The same filing says notes under an Amazon note purchase agreement can be repaid, at Amazon's election, "by set-off against amounts Amazon owes the Company under certain commercial agreements." On an IPO or listing, the notes convert at the lower of $2.0928 (2023 agreement) or $5.0478 (2024 agreement) per share and the offering price. The offering price was $83.00.
- Source: Anthropic, PBC, Form 424B4, filed 2026-11-19, accession 0001628280-26-074944. https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm
- Verify: open the filing and search for "14.6%", "23.6%" and "set-off".
- Does not show: the dollar value of Anthropic's commercial payments to Amazon or Google. That needs the related-person transactions section and the financial statement notes (next step).
- *Update 2026-11-29 (08:55 UTC · 10:55 Asia/Jerusalem):* the planned next step does not work as written. The related-person section covers only holders of more than 5% of a class of *voting* securities and lists no Amazon or Google transaction. The financial statement notes give CSP-channel percentages but not amounts paid to named providers. See F-012 and F-013. The dollar value remains undisclosed in the filings reviewed.

### F-002 · PROVEN · D1 D2 · Anthropic, Google, NVIDIA, AMD, Broadcom, Micron, Microsoft, TSMC
**Recorded 2026-11-24.** In a private placement that closes immediately after the IPO, seven companies agreed to buy **$26.0 billion** of Anthropic's non-voting Class N stock at the $83.00 IPO price, with no underwriting fees: Google about $10.0B (funding part of a previously committed obligation under its 2026 note purchase agreement), **NVIDIA about $10.0B**, AMD about $2.5B, Broadcom about $1.0B, Micron about $1.0B, Microsoft about $1.0B and TSMC Partners about $500M. The same prospectus reports that after 31 December 2025 Anthropic entered into new or amended compute and infrastructure agreements with **aggregate future minimum payment obligations of about $417 billion**, "primarily" leases for compute equipment and data centres and purchase commitments with cloud providers, plus an estimated **$125–150 billion** more for capacity delivered 2028–2031.
- Source: as F-001. Search "aggregate of $26.0 billion" and "$417 billion".
- Does not show: which counterparties hold the $417B of obligations, or how much flows back to the placement investors.

### F-003 · PROVEN · D6 D1 · Anthropic
**Recorded 2026-11-24.** Anthropic is a Nasdaq "controlled company". One Class F share, held by a Founder LLC whose initial members are the seven co-founders, carries **50.1% of total voting power** on matters put to stockholders generally. One Class T share, held by the Long-Term Benefit Trust, elects and removes the directors who make up a majority of the board. Class N shares (held mainly by strategic partners, including Amazon and Google) have no vote except where the law requires one, and convert to voting Class A shares when sold to an unaffiliated party.
- Source: as F-001. Search "50.1%", "Founder LLC", "Class T".
- OPEN QUESTION: as a controlled company, which Nasdaq governance requirements does Anthropic say it will rely on exemptions from? (Not yet extracted.)
- *Answered 2026-11-29 (08:55 UTC · 10:55 Asia/Jerusalem):* the 424B4 says Anthropic does "not expect to rely on this exemption except with respect to our nominating and corporate governance committee," which "will not consist entirely of independent directors." It attributes controlled-company status to the Long-Term Benefit Trust's power to elect a board majority. Verify: search the 424B4 for "except with respect to our nominating".

### F-004 · PROVEN · D1 D2 D4 · Microsoft, OpenAI
**Recorded 2026-11-24.** Microsoft's quarterly report says it holds an equity-method investment in OpenAI representing **about a 24% interest on an as-converted basis**, and treats OpenAI as a related party under ASC 850. For the quarter ended 30 September 2026, Microsoft recorded **$10.0 billion of revenue from commercial arrangements with OpenAI**, including revenue-sharing payments. Accounts receivable from OpenAI were $7.2B at 30 September 2026, up from $6.0B at 30 June 2026. Microsoft's total funding commitments for the investment are $13.0B, of which $12.0B had been funded. Microsoft also reports that it holds rights to OpenAI's intellectual property, including models and infrastructure.
- Source: Microsoft Corp., Form 10-Q for the quarter ended 2026-09-30, filed 2026-10-28, accession 0001193125-26-436133. https://www.sec.gov/Archives/edgar/data/789019/000119312526436133/msft-20260930.htm
- Verify: search the filing for "approximate 24".
- Does not show: OpenAI's own figures. OpenAI is not an SEC registrant; the ledger tracks Form D filings by vehicles that raise money to invest in OpenAI (lead).

### F-005 · PROVEN + OPEN QUESTION · D2 D6 · NVIDIA
**Recorded 2026-11-24.** On 11 November 2026 NVIDIA's board accepted Jensen Huang's resignation as President, CEO and director, named CFO Colette Kress interim CEO, and appointed Harvey C. Jones the first board chair. On 17 November the board created a standing National Security and Export Control Oversight Committee; NVIDIA's national security and trade compliance teams now report to it. On 22 November the board reinstated Mr. Huang. In its 23 November announcement the board said it was "satisfied with respect to Mr. Huang's candor and ability to lead NVIDIA", and that it "received input from senior levels of the United States government, and based on that input, the Board is confident that Mr. Huang's reinstatement poses no national security risk." Neither 8-K gives a reason for the resignation.
- Sources: NVIDIA Form 8-K filed 2026-11-12 (accession 0001045810-26-000082) https://www.sec.gov/Archives/edgar/data/1045810/000104581026000082/nvda-20261111.htm and its exhibit https://www.sec.gov/Archives/edgar/data/1045810/000104581026000082/nvidiaannouncesceotransiti.htm · Form 8-K filed 2026-11-23 (accession 0001045810-26-000090) https://www.sec.gov/Archives/edgar/data/1045810/000104581026000090/nvda-20261122.htm · NVIDIA press releases https://nvidianews.nvidia.com/news/nvidia-board-reinstates-jensen-huang-as-president-ceo-and-board-director and https://nvidianews.nvidia.com/news/nvidia-board-of-directors-establishes-national-security-and-export-control-oversight-committee
- OPEN QUESTIONS: Why did Mr. Huang resign? What candor concern did the board examine? Who in the U.S. government gave input to a private company's board about its CEO, through what channel, and on what record?
- HYPOTHESIS (unverified, not a finding): the resignation was connected to national-security or export-control compliance. Basis: the board's own wording and the committee's timing. It would be confirmed or refuted by a later 10-Q/10-K, a proxy statement, litigation, or a regulator's statement.

### F-006 · PROVEN + OPEN QUESTION · D5 D1 · NextEra Energy, Dominion Energy
**Recorded 2026-11-24.** On 19 November 2026 DOJ's Antitrust Division closed its investigation of NextEra's $66.8B acquisition of Dominion **without a consent decree**. DOJ says it "remained concerned" about the deal's effect on ISO New England's capacity market (the incentive to retire still-economic plants to raise capacity payments). It closed the matter after the companies told FERC they would "commit, without qualification, to comply" with the ISO-NE Internal Market Monitor's proposal. Under that proposal, the monitor may review any plant the merged firm wants to deactivate for five years from the May 2028 capacity auction, and deactivation is barred if the plant still has economic value. The commitment applies whether or not FERC makes it a condition of approval.
- Source: https://www.justice.gov/opa/pr/justice-departments-statement-closing-its-investigation-nexteras-acquisition-dominion
- OPEN QUESTIONS: Who can enforce a commitment made in a FERC filing if FERC does not adopt it as a condition? Did DOJ examine PJM, where the portfolios also overlap?
- Lead (unreviewed): the same DOJ page links statements closing reviews of FOX/Roku (6 Nov 2026) and Vistra/Cogentrix (30 Oct 2026). Whether DOJ now closes merger reviews on commitments rather than decrees is a D6 question to test.

### F-007 · ALLEGATION · D4 D6 · Amazon
**Recorded 2026-11-24.** The FTC and 22 states filed an updated, less-redacted complaint alleging that Amazon used deceptive and unfair practices to secretly inflate prices in its online search-advertising auction to meet corporate financial targets. These are allegations in a pending case; nothing here is adjudicated.
- Source: FTC press release, 5 November 2026. https://www.ftc.gov/news-events/news/press-releases/2026/11/new-details-emerge-amazon-ads-auction-rigging-case
- Next: link the docket once it appears in the CourtListener feed; record Amazon's response.

### F-008 · PROVEN (procedural) · D4 D1 · Alphabet / Google
**Recorded 2026-11-24.** The UK CMA designated Google with strategic market status in general search and search advertising in October 2025. It consulted on conduct requirements on 28 January 2026, then on an updated "user choice" conduct requirement (open 23 September to 9 October 2026). The outcome page was updated on 23 November 2026. This records procedural steps only; the requirement's final terms and Google's compliance are not yet recorded.
- Source: https://www.gov.uk/government/consultations/googles-general-search-services-proposed-user-choice-conduct-requirement

### F-009 · PROVEN · D6 · OpenAI, Anthropic, NVIDIA
**Recorded 2026-11-24.** Federal lobbying reported for the third quarter of 2026 (July–September) under the Lobbying Disclosure Act:

| Client | In-house filing (company's own report) | Outside firms (sum of firms' reported income) | Filings |
|---|---|---|---|
| Anthropic | $2,110,000 | $930,000 | 10 |
| NVIDIA | $2,150,000 | $460,000 | 6 |
| OpenAI | $1,530,000 | $310,000 | 4 |

Do not add the columns: LDA rules can count payments to outside firms inside a company's own expense figure. Method (reproducible): `https://lda.gov/api/v1/filings/?client_name=<name>&filing_year=2026&filing_period=third_quarter`, keeping filings whose client name contains the company name. Each filing's URL is in the ledger (`source: lda-lobbying`).
- Does not show: what was lobbied for. Issue codes are in each filing's `meta.issues`; the specific bills and agencies are in the filing text.

### F-010 · PROVEN (with limits) · D2 · Anthropic, OpenAI, NVIDIA, xAI
**Recorded 2026-11-24.** USAspending shows three Department of Health and Human Services contracts to Anthropic, PBC, all starting 26 October 2026, with obligated amounts of $4,842,000, $3,573,000 and $585,000 ($9.0M in total), plus a Smithsonian contract for $114,000. In the same 60-day window, no contract matched OpenAI, NVIDIA or xAI by recipient name. That shows only an absence within this window: awards made through resellers or under other legal names would not appear.
- Sources: https://www.usaspending.gov/award/CONT_AWD_7571TE27C00002_7571_-NONE-_-NONE- · https://www.usaspending.gov/award/CONT_AWD_7571TE27C00003_7571_-NONE-_-NONE- · https://www.usaspending.gov/award/CONT_AWD_7571TE27C00004_7571_-NONE-_-NONE- · https://www.usaspending.gov/award/CONT_AWD_33330227CF0010440_3300_-NONE-_-NONE-
- Obligated amounts are not money paid.

### F-011 · PROVEN (count) / ALLEGATION (content) · D3 D4 · Experian, TransUnion, Equifax
**Recorded 2026-11-24.** The CFPB Consumer Complaint Database lists 768,147 complaints received in October 2026, as retrieved on 23 November 2026. The three national credit bureaus account for 696,314 of them (**90.6%**): Experian 271,119; TransUnion 224,377; Equifax 200,818. The next largest are LexisNexis at 4,192 and Capital One at 3,333. The count of complaints is a fact; each complaint is an unverified allegation, and later publication raises the counts.
- Source: https://www.consumerfinance.gov/data-research/consumer-complaints/search/?date_received_min=2026-10-01&date_received_max=2026-10-31&tab=Trends
- HYPOTHESIS: concentrated complaint volume against three firms reflects a structural chokepoint (consumers cannot switch bureaus) more than ordinary service failure. Test: compare bureau complaint shares with the response categories ("closed with explanation" vs relief) and with CFPB and FTC enforcement history.

### F-012 · PROVEN · D2 D1 D3 · Anthropic, Amazon, Google, Broadcom, AMD
**Recorded 2026-11-29 08:55 UTC · 10:55 Asia/Jerusalem.** Anthropic's final prospectus describes financing from suppliers and cloud partners whose availability is tied to Anthropic's purchases from them or to its commercial agreements with them. As of 30 September 2026, **$77.0 billion** was available and undrawn under three note purchase agreements (NPAs): Google $20.0B (cut to $10.0B when Google's $10.0B private-placement purchase closed), Amazon $15.0B, Broadcom $42.0B. Separately, AMD committed up to $5.0B in equity.
- **Amazon (2026 NPA):** amounts "become available to us in $5.0 billion increments following the achievement of the relevant compute capacity milestones pursuant to certain commercial agreements between us and Amazon." Draws are settled in Class N stock at the 30-day trailing VWAP, subject to Amazon's ownership cap. Anything above the cap becomes a non-interest-bearing 10-year rollover note, repayable in cash or, at Amazon's election, by set-off against amounts Amazon owes Anthropic. Draws are possible until 30 months after the IPO, or earlier if certain commercial agreements with Amazon terminate.
- **Broadcom ("Infrastructure Partner 2026 NPA"):** up to $42.0B of notes, issued "solely to finance quarterly rent payments under the 2026 Lease Arrangement". Interest is 9.00% a year, paid in kind, or 13.00% for notes issued while certain revenue conditions are unmet. The holder may convert at 90% (or 85%) of the 30-day VWAP, and after a change of control may elect cash equal to 150% of principal plus interest. The prospectus says Broadcom "or a designated financial partner" may demand a stipulated loss payment under the 2026 Lease Arrangement. The S-1/A exhibit index lists a "Master Equipment Lease Agreement between AI Infrastructure OpCo II, LLC, a wholly owned subsidiary of the registrant, and Broadcom Inc., dated as of March 31, 2026" (exhibit 10.11, redacted).
- **AMD:** under a July 2026 hardware supply agreement for MI450-based Helios systems, AMD committed to buy up to $5.0B of Class N stock, which "becomes available for us to draw on in increments following the achievement of specified AMD GPU delivery and deployment milestones." AMD's $2.5B purchase in the concurrent placement (F-002) reduces that commitment dollar for dollar. Anthropic expects the first milestone in 2027.
- **Google (2026 NPA):** draw requests "are driven by the achievement of certain conditions under certain third-party compute agreements and specified TTM revenue targets." Issuance is capped where it would take Google above 14.99% of Anthropic's capitalization; any excess becomes a rollover note.
- Sources: Anthropic, PBC Form 424B4, accession 0001628280-26-074944, https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm · Form S-1/A (Amendment No. 3), accession 0001628280-26-074338, exhibit index, https://www.sec.gov/Archives/edgar/data/2130357/000162828026074338/anthropicpbc-sx1ax3.htm · closing 8-K filed 2026-11-25 (accession 0001628280-26-075973) confirming the $26.0B placement closed on 20 November 2026, https://www.sec.gov/Archives/edgar/data/2130357/000162828026075973/ant-20261119.htm
- Verify: in the 424B4, search "compute capacity milestones", "solely to finance quarterly rent", "AMD Equity Commitment" and "third-party compute agreements".
- Does not show: how much Anthropic pays Amazon, Google, Broadcom or AMD; how much of any draw comes back to the lender as payments; or the redacted terms of the filed agreements. The investor-supplier circularity is suggested by the structure; this entry claims only what the filing says.

### F-013 · PROVEN · D4 D2 · Anthropic (cloud service providers not named)
**Recorded 2026-11-29 08:55 UTC · 10:55 Asia/Jerusalem.** Anthropic's prospectus reports that sales through cloud service provider (CSP) marketplaces, "with CSPs acting as collection agents", made up about **11%, 32% and 47%** of total revenue in 2023, 2024 and 2025, and **48% and 44%** in the first nine months of 2025 and 2026. Receivables from those sales were 42%, 60% and 52% of net accounts receivable at 31 December 2024, 31 December 2025 and 30 September 2026. The filing adds: "Certain of the CSPs also hold the Company's non-voting redeemable convertible preferred stock and convertible notes." Before 2026, Anthropic got "substantially all of its compute infrastructure from three cloud service providers". The filing's "Certain Relationships and Related Person Transactions" section covers holders of more than 5% "of any class of our outstanding voting securities". It lists no transaction with Amazon or Google, whose stakes are non-voting Class N stock (F-001, F-003). The S-1/A exhibit index lists the Amazon, Google and Broadcom NPAs and the Broadcom equipment lease, but no cloud-services or compute purchase agreement with any CSP.
- Source: as F-012 (424B4, notes to the consolidated financial statements, "Other Concentrations"; S-1/A exhibit index).
- Verify: search the 424B4 for "CSP marketplaces" and "holders of more than 5% of any class of our outstanding voting securities"; read the exhibit index at the end of the S-1/A.
- Does not show: which CSPs are meant, what Anthropic pays each, or that any disclosure rule was broken. Leaving non-voting holders out of the related-person section matches the definition the filing states.

### F-014 · PROVEN · D2 D3 · NVIDIA, OpenAI, SB Energy
**Recorded 2026-11-29 08:55 UTC · 10:55 Asia/Jerusalem.** NVIDIA's CFO commentary for the quarter ended 25 October 2026 (furnished, not filed, as exhibit 99.2 to an 8-K) says that in August 2026 NVIDIA guaranteed credit support for the land, power and shell buildout of about **4.25 GW across nine buildings at SB Energy's PORTS-Pike Technology Campus in Ohio**. The campus "will exclusively host NVIDIA infrastructure under 20-year leases to OpenAI, subject to limited exceptions." Each guarantee takes effect only when its building is ready for service, the first expected in fiscal 2029. NVIDIA's exposure rises to **a maximum of $105 billion**, then falls "as OpenAI makes lease payments." NVIDIA also holds an option to support about 3.8 GW more. Total maximum gross guarantee exposure is **$118.0B**: SB Energy $105.0B, power and systems credit support $9.5B, neocloud land/power/shell $3.5B. NVIDIA says it has made no guarantee payments to date. The commentary also reports **$20B** of equity-investment commitments, "focused on frontier labs, infrastructure financiers, and other private companies," and **$32B** of contingent "neocloud agreements." Exhibit 99.3 shows non-marketable (private-company) equity securities rising from **$22,251M to $61,650M** over the nine months, including $46,436M of net additions, and a Q3 impairment of $1.8B on those holdings.
- Sources: NVIDIA Form 8-K filed 2026-11-17, accession 0001045810-26-000088: https://www.sec.gov/Archives/edgar/data/1045810/000104581026000088/nvda-20261117.htm · exhibit 99.2 https://www.sec.gov/Archives/edgar/data/1045810/000104581026000088/q3fy27cfocommentary.htm · exhibit 99.3 https://www.sec.gov/Archives/edgar/data/1045810/000104581026000088/supplementalfinancialinfor.htm
- Verify: in exhibit 99.2, search "PORTS-Pike" and "$105 billion"; in exhibit 99.3, search "Balance at end of period".
- Does not show: which private companies NVIDIA holds or how much it holds in OpenAI. NVIDIA's $10.0B Anthropic purchase (F-002) closed on 20 November 2026, after this quarter ended, so it is not in these figures. NVIDIA's 10-Q for the quarter was not on EDGAR as of this review. The commentary is furnished, so the Section 18 liability that applies to filed documents does not attach.

### F-015 · PROVEN (count) · D3 D2 · OpenAI, Anthropic, xAI
**Recorded 2026-11-29 08:55 UTC · 10:55 Asia/Jerusalem.** EDGAR full-text search finds these Form D notices (private offerings under Regulation D) filed between 1 January and 29 November 2026 that contain each developer's name:

| Name searched | Form D/D-A filings | Distinct issuers | Sum of "total amount sold" (latest filing per issuer) | Largest issuer by amount sold |
|---|---|---|---|---|
| "Anthropic" | 43 | 37 | $104,826,945 | HII Anthropic-01, a Series of HII Anthropic, LLC: $16,726,593, 35 investors |
| "xAI" | 22 | 20 | $208,759,445 | NB Ventures XAI II, LP: $154,851,802, 4 investors |
| "OpenAI" | 14 | 14 | $423,894,293 | OpenAI Startup Fund II, L.P.: $400,000,000, 1 investor |

Most issuers are special-purpose vehicles; 25 of the 71 issuers are series of the same master LLC, CGF2021 LLC (16 Anthropic, 5 OpenAI, 4 xAI). Without the single $400M OpenAI Startup Fund II filing, the OpenAI total is $23,894,293.
- Method (reproducible): `https://efts.sec.gov/LATEST/search-index?q=%22<name>%22&forms=D&dateRange=custom&startdt=2026-01-01&enddt=2026-11-29`, then each filing's `primary_doc.xml` (fields `totalAmountSold`, `totalNumberAlreadyInvested`). Largest three: https://www.sec.gov/Archives/edgar/data/2133720/000213372026000001/primary_doc.xml · https://www.sec.gov/Archives/edgar/data/2117080/000211708026000001/primary_doc.xml · https://www.sec.gov/Archives/edgar/data/2118444/000211844426000001/primary_doc.xml
- Verify: run the three queries and compare the hit counts (`hits.total.value`).
- Does not show: that any vehicle holds the named company's shares, its relationship to that company (a Form D name is not an affiliation), or offerings that never filed a Form D. Text search can also match unrelated uses of a name. "Amount sold" is self-reported and can include sales made before 2026.

### F-016 · PROVEN · D6 D1 D5 · Vistra, Cogentrix, FOX, Roku, NextEra, Dominion
**Recorded 2026-11-29 08:55 UTC · 10:55 Asia/Jerusalem.** Between 30 October and 19 November 2026, DOJ's Antitrust Division published three statements closing merger investigations. In each, the parties' own undertakings, not a court order, addressed the concern DOJ described:
- **Vistra / Cogentrix (30 Oct):** after FERC approved the deal without conditions, DOJ "remained concerned" that the combined ISO-NE portfolio "may result in a substantial lessening of competition, even with the sale of the Casco Bay facility." Vistra and Cogentrix "then unilaterally decided to sell" the Rumford, Maine plant. DOJ "will continue to monitor" that sale and says the outcome "is limited to its facts."
- **FOX / Roku (6 Nov, about $22 billion):** DOJ concluded harm was unlikely. FOX "has committed" for at least three years to keep carrying non-FOX content on Roku, not to discriminate in search, and to keep its existing data firewalls.
- **NextEra / Dominion (19 Nov):** see F-006. DOJ "remained concerned" and closed after the companies committed in a FERC filing to the ISO-NE market monitor's proposal.
None of the three statements mentions a consent decree, a court filing, or who can enforce the commitments (searched for "consent", "decree", "court", "enforce", "Tunney").
- Sources: https://www.justice.gov/opa/pr/justice-departments-statement-its-investigation-vistras-acquisition-cogentrix · https://www.justice.gov/opa/pr/statement-department-justice-antitrust-division-closing-its-investigation-merger-fox-and · https://www.justice.gov/opa/pr/justice-departments-statement-closing-its-investigation-nexteras-acquisition-dominion
- Verify: open each statement and search "unilaterally", "committed" and "remained concerned".
- Does not show: whether DOJ obtained private letter agreements, or how these closures compare with earlier years.

### F-017 · HYPOTHESIS · D6 · U.S. Department of Justice, Antitrust Division
**Recorded 2026-11-29 08:55 UTC · 10:55 Asia/Jerusalem.** The investigator's inference from F-006 and F-016: DOJ is now resolving merger concerns it has identified through unilateral party commitments or divestitures announced in press statements, rather than consent decrees subject to Tunney Act court review and public comment. This would weaken public enforceability and transparency. Two of the three statements say DOJ "remained concerned" after its investigation. The Vistra statement cites the 2025 Constellation/Calpine matter, which DOJ resolved with a settlement complaint and competitive impact statement, as its analytical framework.
- Would confirm: a falling count of Antitrust Division Tunney Act filings (proposed final judgments in the Federal Register) set against rising "closing statements" naming commitments; a DOJ policy statement; or a commitment that goes unenforced after a breach.
- Would refute: proposed final judgments filed for these deals, or written agreements giving DOJ an enforcement right, published later.
- Test: count Federal Register notices titled "Proposed Final Judgment and Competitive Impact Statement" (DOJ Antitrust) for 2024–2026 against DOJ closing statements in the same windows.

### F-018 · PROVEN · D2 D6 · Bureau of Industry and Security (no chip supplier named)
**Recorded 2026-11-29 08:55 UTC · 10:55 Asia/Jerusalem.** A BIS final rule effective 23 November 2026 (published 25 November, 91 FR 76148) adds seven entities to the Entity List: MSFusion Sdn. Bhd., PT Megaspeed International and Speedmatrix Sdn Bhd (Malaysia); Apex Enterprise Solutions (Singapore) Private Limited, Megaspeed International Pte. Ltd and Swiftdata Pte. Ltd. (Singapore); and Megaspeed (Thailand) Co., Ltd. BIS gives as the reason "the significant risk of these entities being or becoming involved in the diversion of advanced computing commodities to unauthorized end uses or end users." The rule imposes a license requirement for all items subject to the EAR, reviewed under a presumption of denial. Shipments already en route on 23 November may proceed if completed by 23 December 2026.
- Sources: https://www.govinfo.gov/content/pkg/FR-2026-11-25/pdf/2026-23999.pdf · metadata https://www.federalregister.gov/api/v1/documents/2026-23999.json
- Verify: open the PDF and search "diversion of advanced computing".
- Does not show: whose chips were involved, any finding against a U.S. chipmaker, or any adjudicated violation. An Entity List addition is a risk determination, not a penalty finding. Any link to NVIDIA's November board events (F-005) is unsupported by this document.

---

## Leads queued for review
*Updated 2026-11-29 08:55 UTC · 10:55 Asia/Jerusalem.*
- Who holds the ~$417B of Anthropic compute obligations (F-002)? The prospectus does not name them, and the S-1/A exhibit index files no CSP or compute purchase agreement (F-013); only the Broadcom equipment lease is filed. Next: Anthropic's first 10-Q, and the Amazon, Alphabet and Microsoft 10-Q/10-K remaining-performance-obligation disclosures that mention Anthropic.
- NVIDIA's investments in AI developers (F-014): the Q3 FY2027 10-Q was not on EDGAR as of 2026-11-29. When it appears, extract named investees, the $20B equity commitments and the SB Energy guarantee terms. NVIDIA's 13F filed 2026-11-16 is still unreviewed.
- Form D vehicles (F-015): map sponsors (CGF2021 LLC series, HII, Augurey) and their related-person filings. *Correction to the earlier wording of this lead:* it said the ledger held "dozens" of OpenAI Form D filings. It held none, because of an adapter fault fixed this run (forms `D,D/A` returned zero hits). The 2026 count for "OpenAI" is 14.
- DOJ closures (F-016/F-017): run the Tunney Act count test in F-017. Watch FERC's docket on NextEra/Dominion and Vistra's Rumford sale.
- Amazon ads auction case (F-007): link the docket and Amazon's answer.
- BIS Entity List (F-018): check later BIS or DOJ actions naming the seven entities, and any company filing that cites them.
- CFPB complaints (F-011): run the response-category test.
- UK CMA "Tell us your views on personal AI agents" (2026-11-24, D4): read the document and record what it asks.
