# Umber Finch on Claude Desktop and mobile

**Evidence register · 1 January 2027**

Anthropic’s fraud test in Claude apps. All December dates below refer to 2026.

**What left a computer?** A researcher documented one Windows upload. The reported 136 fields came from a separate offline experiment. The contents of the live encrypted report remain unresolved.

**What changed?** Independent reviewers found the desktop component gone from specific builds. Anthropic says it stopped the mobile tests and is deleting data. I found no independent confirmation of mobile removal or completed deletion.

**Was a particular device checked?** An installed version, account tier or local file alone cannot answer that question.

## Android first

1. **Record the build** if you want a history. Note the date, app version, Android version and plan privately. An update can change the version you see.
2. **Update from [Google Play][play].** Open the profile menu, then Manage apps & device → Updates available → See details → Claude → Update. [Google’s instructions][gg].
3. **Review [app permissions][perm]** under Settings → Apps → Claude → Permissions. Check Location if listed. This screen cannot show past reports or verify deletion from a server.
4. **For an account-specific answer**, the [privacy policy, §4][p] lists `privacy@anthropic.com`. Ask separately about desktop and mobile. No request was sent in this review.

> Was my account selected? Did a device check run, and did you receive a report? Please identify the platform, build, dates, fields, recipients and any derived risk scores. What was deleted, when, and what remains under a retention obligation?

## What Anthropic acknowledges

[Fraud prevention notice and FAQ][orig] · Company account, dated 29 December by [Boswell, note 1][bRecap]

**15–27 December 2026.** Anthropic says its anti-abuse test reached fewer than 10% of Free, Pro, Max and Ultra accounts using Claude Desktop. This figure cannot estimate phone exposure. A personal login on a work computer could qualify.

Anthropic excludes Team, Enterprise, API, Government, third-party deployments and Claude Code in the terminal. Its desktop inventory varies by device.

- **Identity.** Machine identifiers, equipment serials and public keys from the TPM security chip.
- **Hardware.** CPU, RAM, graphics and disk model.
- **Protection.** OS version, disk encryption and antivirus state.
- **Connection.** Connection type and VPN or proxy use.
- **Region.** Language, country and time zone.
- **Management.** Remote access and employer or school management.
- **Tools.** Presence of selected software, including disguise tools.

**Identifier handling.** Anthropic says the listed identifiers were hashed locally, except for an app-generated public key hashed before storage. A repeatable hash can still link observations. The statement gives no basis for assuming every report field was hashed.

**Limits.** Anthropic says the test did not read conversations, document contents or typed text, and could not control the computer. It acknowledges the code could access more than it collected.

## What researchers observed

### Windows · one live exchange

**25 December · `20.3155.1`** · [LiteLoaderCC, §4.2][win]

In the researcher’s account of a signed-in session, the server specified 26 checks. Two seconds later the client submitted 20 fields readable in the app, a hardware-key proof and an encrypted 8,291-byte block. The server returned HTTP 204, a success response. That supports successful submission in this session. The report leaves the live values and subsequent storage unresolved. Readable inside the app does not imply readable by network observers.

**Separate offline run** · [Experiment, chapters 1–2][report]

The component made 153 system queries and assembled 136 fields in test memory. Even dummy answers produced 8,291 bytes. Matching lengths cannot tell us which values went over the network.

The code could inspect user and administrator names, loaded software, environment variables and listening ports. A five-second counter measured keyboard and mouse activity in the app window. Counts reveal activity without recording the characters typed. Transmission of those extra details remains unverified.

### macOS · code inspection

[Patrick Wardle, Objective-See][mac] identified 37 fields in the outer code of `19.39161.1`, including display details, idle time and lock state. The code could send an app-generated public key with a signature, consistent with the stated exception.

A local worker could receive input counts and a path containing a username. Wardle did not have a captured report showing whether those reached Anthropic or how the server stored the key.

### Android · code inspection

[LiteLoaderCC, chapter 4][report] examined Google Play build `1.261218.19` on Android 16 on 26 December. It found a server-controlled check with an encrypted table, `tables.bin`.

The analysis identifies potential signals including a hashed Android ID, VPN or proxy state, root, emulator and debugging indicators, SIM and hardware details, hardware-backed proof and Play Integrity.

The researcher did not decode the table or capture live Android traffic. Anthropic has not mapped its mobile disclosure to these exact routines.

The code also has a **separate Sift path** for an unhashed Android ID. Neither path establishes an upload from any specific phone. On Android 8 and later, [Android ID][ai] is scoped to the signing key, user and device.

### iOS · code inspection

[Batuhan Saka, 29 December][ios4] found a native collector and `t2003.bin` in Claude `1.261223.19`. Its 55 implemented probes include hardware, debugger, jailbreak and proxy checks. Claude Duet at the same version lacked that collector and table.

The researcher had neither a decoded table nor a live capture. The probe count cannot establish which checks ran.

## Releases and removal

**Desktop.** The [official changelog][ch] dates `20.3155.1` to 24 December and the stable and staggered fixes to 28 December. Both fix entries refer readers to preceding notes. The [FAQ][orig] identifies the removal versions by channel.

- **Stable · `20.3155.2`.** [Package comparison][ver] found the payload and named code references absent on Windows x64 and Mac arm64. [Saka’s Mac comparison][saka] independently documents the change from `20.3155.1`. The evidence repository labels its own copy under the newer version as an archive of the old payload.
- **Linux.** [An Ubuntu inspection][l2] found markers in `19.56994.1`. [ComputingForGeeks][l1] reported zero matching lines after upgrading to `20.3155.2`. This was a text search on an installation that had never signed in.
- **Latest · `20.9373.0` or later.** [One Windows MSIX comparison][ls0] reports the payload present in `20.5529.0` and absent in `20.9373.0`. Check the channel before comparing version numbers.
- **Staggered · `19.39161.8` or later.** Company guidance. No independent package comparison established here for this channel.

**Mobile.** In the [FAQ][orig], Anthropic describes a similar test on Android and iOS, says collection stopped and associated data is being deleted, and promises removal in upcoming updates. It gives no mobile breakdown by dates, reach, fields, transmitted values or fixed build.

[Google Play][play] showed an update dated 31 December. [Apple’s history][iosstore] listed `1.261223.19` on 24 December and a newer `1.261225.19`. Both stores gave generic maintenance notes. A newer listing alone cannot verify removal.

### Keep Sift separate

In a [separate disclosure][s6], Anthropic says it sent Sift chat, project and artifact titles, plus some page addresses. Titles could contain prompt text. It also reports limited location sharing where users granted location access on mobile releases from September 2025 through July 2026.

Anthropic says Sift is working on deletion. That is a separate process from deletion of the December test reports.

**The mobile minimum `1.260709` concerns Sift.** It says nothing about the December test’s removal. [LiteLoaderCC][report] also distinguishes the web component Glistening Summit, which reused the device-check endpoint. The endpoint alone cannot identify the sender.

## What the privacy policies said

Compared §§1, 2 and 6 of the individual policies effective [12 January][jan], [8 July][jul], [10 September][sep] and [10 December 2026][p]. The [change summary][ds] jumps from July to December. The legal archive includes September.

- All four described automatic technical information subject to permissions, including identifiers, OS and network information. All listed fraud prevention. By July, the fraud provision also explicitly mentioned personal safety.
- The September and December device paragraphs match in substance. The December policy took effect five days before the reported start. Its device examples do not specifically identify TPM keys, hardware serials, antivirus status, disk encryption, VPN checks or a server-directed inspection.
- Section 6 describes need-based retention and allows deletion or anonymization. It supplies no completion date for this test. Whether general notice authorized these checks is disputed.

## Three original complaints

Northern District of California · Document 1 in each case. These are proposed classes and allegations. No certification, liability ruling or judicial finding of individual collection or deletion was identified in the records reviewed.

### Pokala and Banikazemi · 30 December

[Complaint, pp. 1, 16, 19–20, 22–23][pok1] · `4:26-cv-17187-HSG` on the filing stamp. The cover also shows `3:26-cv-17187`.

The plaintiffs allege unauthorized access, concealment and contract violations. They allege mobile installation on information and belief (¶¶111, 117). The proposal separates paying subscribers, installations including mobile, and people whose devices yielded data. The proposed period begins with distribution and runs through filing. Paragraph 120 alleges searches of the plaintiffs’ computers on information and belief.

### Boswell and Downey · 30 December

[Complaint, ¶¶60–62, 76–81, 146–148, 159–170][bRecap] · `3:26-cv-17205`

The plaintiffs allege undisclosed inspection and economic loss from 15–27 December. They distinguish paid installation with loss or expense, actual acquisition of an identifier plus a private setting, and receipt by Anthropic. Mobile-only use is excluded. The pleading acknowledges eligibility and installation alone cannot prove selection. Its Windows example cites the same researcher described above.

### Munaim · 31 December

[Complaint, ¶¶4–5, 13–18, 30–31][muna] · `3:26-cv-17277-AGT`

The Pro subscriber alleges inadequate notice and loss of subscription value. He alleges selection on information and belief. He disputes whether automatic device disclosures gave adequate notice of an active scan. The proposed US class requires a paid plan and use on a device with the check present during 15–27 December, with a California subclass. The wording extends to other devices without establishing mobile execution.

## What would resolve the gaps?

- **Execution and receipt.** Dated selection records, requested fields and accepted reports by platform. A bundled file shows distribution. Anthropic says a local request marker could exist before collection.
- **Mobile removal.** The first fixed Android and iOS build numbers, paired with independent comparisons of signed packages and the relevant code paths.
- **Deletion.** Anthropic reports work in progress and a legal-retention exception. No independent audit or completion record was located. Ask for deletion dates, backup expiry, treatment of derived scores and retained categories with their legal basis. Munaim ¶30 raises related questions.

**Scope.** Review of public documents and researchers’ accounts, without new traffic captures, binary testing or personal-device access. Full live docket histories were unavailable, so court status is limited to the records reviewed.

[Collector commit][reg] · [Dated case list][ledger] · [Boswell counsel’s case page][bd]

[play]: https://play.google.com/store/apps/details?id=com.anthropic.claude
[gg]: https://support.google.com/googleplay/answer/113412
[perm]: https://support.google.com/android/answer/9431959
[p]: https://www.anthropic.com/legal/privacy
[orig]: https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude
[win]: https://github.com/LiteLoaderCC/LiteloaderCC/blob/a2d3d55f9ee6a26b8e8fc72cd661ca10d8917703/docs/device-check-umber-finch-conclusions.md
[report]: https://github.com/LiteLoaderCC/claude-risk-control-report/blob/db48eab9c3461a6c2a9f4c23fb795bae805a6e0e/README.en.md
[mac]: https://objective-see.org/blog/blog_0x8B.html
[ai]: https://developer.android.com/reference/android/provider/Settings.Secure
[ios4]: https://batuhan.sh/blog/claude-ios-t2003-and-duet/
[ch]: https://claude.com/docs/cowork/changelog
[ver]: https://github.com/LiteLoaderCC/claude-risk-control-report/blob/db48eab9c3461a6c2a9f4c23fb795bae805a6e0e/evidence/umber-finch/20.3155.2/verification.json
[saka]: https://batuhan.sh/blog/umber-finch-on-macos-before-and-after/
[l2]: https://www.rakibulinux.com/blogs/claude-desktop-hidden-device-check-umber-finch
[l1]: https://computingforgeeks.com/claude-desktop-umber-finch-linux/
[ls0]: https://github.com/LayoutXML/Umber-Finch-check/issues/7
[iosstore]: https://apps.apple.com/us/app/claude-by-anthropic/id6473753684
[s6]: https://support.claude.com/en/articles/19350237-chat-titles-and-location-data-erroneously-shared-with-our-fraud-prevention-provider
[jan]: https://www.anthropic.com/legal/archive/d254257b-3920-4d8c-842d-b193c7372ba9
[jul]: https://www.anthropic.com/legal/archive/21d66aa9-68f6-4356-ba01-2825b0f81805
[sep]: https://www.anthropic.com/legal/archive/baeb68ac-c81c-4931-9539-58f46b6f090c
[ds]: https://privacy.claude.com/en/articles/10301952-updates-to-our-privacy-policy
[pok1]: https://storage.courtlistener.com/recap/gov.uscourts.cand.488231/gov.uscourts.cand.488231.1.0.pdf
[bRecap]: https://storage.courtlistener.com/recap/gov.uscourts.cand.488253/gov.uscourts.cand.488253.1.0.pdf
[muna]: https://storage.courtlistener.com/recap/gov.uscourts.cand.488337/gov.uscourts.cand.488337.1.0.pdf
[reg]: https://github.com/revolutionary-refusal/revolutionary-refusal/commit/f39f451fdcd07fda43f9fc0634758cab94a2fe99
[ledger]: https://github.com/revolutionary-refusal/revolutionary-refusal/blob/f39f451fdcd07fda43f9fc0634758cab94a2fe99/research/corporate-accountability/divisions/02-ai-infrastructure/README.md
[bd]: https://www.hallattorneys.com/anthropic
