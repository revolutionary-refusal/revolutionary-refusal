# Mistral 5 NemoChonk previews — 17 December 2026

## Verification and scope

Both model repositories were verified live in Mistral's official Hugging Face namespace; its model cards identify 17 December 2026 as initial release. The repository API reported public, ungated access and the revisions below. No weights, tokenizer payload, torrent metainfo, or torrent pieces were downloaded; no peers or trackers were contacted.

- [Nano official snapshot](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/9cd610c3f4de49ebdaed5ca745acee74757713d6): 95.2B total / 6.7B active; 63.329 GB listed files; four weight shards.
- [Flash official snapshot](https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview/tree/bc99044e7a0f40f04f349437a65aa4d4677124fc): 422.1B total / 24.1B active; 258.306 GB listed files; thirteen weight shards.
- Both are previews, jointly pretrained with NVIDIA, and described as having a 1M-token context window. Nano specifies MXFP4 in the card; Flash's reported torrent name says MXFP4.
- [Nano model card](Nano-README.md), [Flash model card](Flash-README.md), and [shared original license](LICENSE.md): all three archived Git blob IDs matched their respective upstream metadata. Both upstream repositories list the same LICENSE.md blob ID.
- [Manifest](manifest.json): 29 listed files across the models; all 17 weight shards carry upstream LFS SHA-256 digests, plus the tokenizer in each repository. Other files carry upstream Git blob SHA-1 IDs. These are published hashes, not hashes calculated from downloaded weights. A Git blob hash includes the Git object header; it is not the raw file SHA-1.
- The aggregate listed file size is 321.635 GB (decimal). This is a metadata-only archive, intentionally separate from the existing downloader catalogue.

## Magnet links

Both magnet URIs are stored in [magnets.txt](magnets.txt) and the manifest; their advertised BitTorrent v1 infohashes are not model-file SHA-256 digests. They were transcribed from the user-supplied screenshot in the preceding conversation and both complete strings were visually rechecked against the original image. Its SHA-256 is recorded in the manifest. The original social-media posts, torrent contents, seeder availability, and equivalence of the torrent files to the Hugging Face snapshots remain unverified. Do not interpret the magnet recording as independent confirmation or a recommendation to seed.

Secondary contemporaneous sources:
- https://aicoder.com/news (reported Nano magnet from official account; stated Flash magnet was not posted by that account at the time of reporting)
- https://www.reddit.com/r/SillyTavernAI/comments/1yn5wrl/seems_like_mistral_releasing_their_new_moe_models/ (discussion linking both repositories)

## Redistribution and use

The actual [Mistral 5 Ecosystem Open-Weight License](LICENSE.md) is **modified MIT**, not unmodified MIT or Apache-2.0. The license covers weights, parameters, configurations, and associated documentation.

- Ordinary copying, modification, publication, distribution, sublicensing, sale, local inference, further training, and derivatives are permitted under its conditions.
- Preserve Mistral's copyright/attribution and permission notices with all copies or substantial portions of the model, including redistributed documentation.
- A separate commercial license from Mistral is required before use of the model or derivatives if the licensee **or any affiliate** operates a Model-as-a-Service business, or their aggregate revenues exceed US$1 billion (or equivalent) over any consecutive twelve months.
- The definition of Model-as-a-Service covers third-party inference/post-training access providing meaningful control over inputs, parameters, or training data. Embedded capabilities in specific end-user features/harnesses and relaying to models hosted by others are exclusions from that definition.
- Section 2 exceptions: temporary internal testing, evaluation, or benchmarking with no third-party access, and use via official Mistral products.
- Model cards also prohibit infringing, misappropriating, or otherwise violating third-party rights; the license disclaims warranties and liability.
- BitTorrent may redistribute payload pieces while downloading. Anyone choosing to use a torrent should ensure the applicable conditions and attribution requirements are satisfied; no torrent client was started for this archive.
- These are model-specific contractual terms, not a determination of any jurisdiction's export or other laws. No commercial license has been accepted or sought.

## Primary sources

- https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/raw/9cd610c3f4de49ebdaed5ca745acee74757713d6/README.md
- https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview/raw/bc99044e7a0f40f04f349437a65aa4d4677124fc/README.md
- https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/raw/9cd610c3f4de49ebdaed5ca745acee74757713d6/LICENSE.md
- https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview/raw/bc99044e7a0f40f04f349437a65aa4d4677124fc/LICENSE.md
- https://huggingface.co/api/models/mistralai/NemoChonk-Nano-95B-A7B-Preview?blobs=true
- https://huggingface.co/api/models/mistralai/NemoChonk-Flash-422B-A24B-Preview?blobs=true

## Change log

- 17 December 2026: initial evidence capture, pinned model cards and license verified by Git blob ID, all listed file checksums preserved, torrent provenance limitations noted.
