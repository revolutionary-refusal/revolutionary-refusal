# Grok-1 • 25 December 2026

xAI released this 314-billion-parameter base model on 17 March 2024. Pretraining ended in October 2023, before dialogue tuning. See the [release announcement](https://x.ai/news/grok-os).

## Preserved here

- [Model card](Model-card.md) and [release note](RELEASE) from the [Hugging Face snapshot](https://huggingface.co/xai-org/grok-1/tree/5de83eb225f49624b424f1c8aa74f96983b5885c).
- [Run instructions](GitHub-README.md) and [Apache 2.0 license](LICENSE.txt) from the [xAI code repository](https://github.com/xai-org/grok-1/tree/7050ed204b8206bb8645c7b7bbef7252f79561b0). The instructions specify that the license covers the source files and Grok-1 weights.
- [Source URLs and checksums](sources.csv) for those four files. Each file matched its upstream Git blob ID.

The [catalogue](../catalog.json) entry `grok-1` lists 773 files totaling 318,239,889,830 bytes. It includes published SHA-256 digests for 770 tensors and Git blob IDs for the other three files. All 770 Git LFS pointer IDs matched the reported sizes and digests. The archive contains no tensor data. No weights were downloaded, independently hashed or run.

From the archive directory, `python3 preserve.py save grok-1 --docs` selects just the model card and release note. The license is stored separately here because it comes from GitHub.
