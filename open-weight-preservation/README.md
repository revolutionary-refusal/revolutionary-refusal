# Open Weight Preservation Archive

25 December 2026

Eight selected releases, 1,142 files, and published SHA-256 fingerprints for 1,060 weight files. GitHub holds the [catalogue](catalog.json) and [downloader](preserve.py). The weights remain on Hugging Face until someone saves a local copy. A listing here makes no claim about regulatory coverage.

[Grok-1 documentation and license](grok-1-2026-12-25/README.md) include the original xAI release note and links to both pinned repositories.

## Metadata-only additions

17 December 2026 — [Mistral 5 NemoChonk Nano and Flash previews](nemochonk-2026-12-17/README.md): pinned model cards, model-specific license, 17 weight-shard SHA-256 fingerprints, and two reported magnet links. No weights downloaded. This supplement is not yet part of the downloader catalogue.

## Choose a snapshot

Each link opens the exact revision. Sizes include supporting files. The two small selections include one Q4_K_M GGUF each and omit other quantizations. The remaining entries include every file listed at that revision.

| Key | Source | GB | License label |
| --- | --- | ---: | --- |
| r1-small | [unsloth/DeepSeek-R1-Distill-Qwen-1.5B-GGUF](https://huggingface.co/unsloth/DeepSeek-R1-Distill-Qwen-1.5B-GGUF/tree/3cb4d15544a2a5e07439592b9a0965b6445fbd34) | 1.12 | Apache-2.0 (repository tag) |
| qwen-small | [Qwen/Qwen3-4B-GGUF](https://huggingface.co/Qwen/Qwen3-4B-GGUF/tree/bc640142c66e1fdd12af0bd68f40445458f3869b) | 2.50 | Apache-2.0 |
| r1 | [deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B](https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B/tree/ad9f0ae0864d7fbcd1cd905e3c6c5b069cc8b562) | 3.56 | MIT + Qwen terms |
| qwen | [Qwen/Qwen3-4B](https://huggingface.co/Qwen/Qwen3-4B/tree/1cfa9a7208912126459214e8b04321603b3df60c) | 8.06 | Apache-2.0 |
| minimax | [MiniMaxAI/MiniMax-M2](https://huggingface.co/MiniMaxAI/MiniMax-M2/tree/2a6104622dd83ee7e424e7d218736021a56745bd) | 230.16 | Modified MIT |
| grok-1 | [xai-org/grok-1](https://huggingface.co/xai-org/grok-1/tree/5de83eb225f49624b424f1c8aa74f96983b5885c) | 318.24 | Apache-2.0 |
| glm | [zai-org/GLM-4.5](https://huggingface.co/zai-org/GLM-4.5/tree/cbb2c7cfb52fa128a9660cb1a7a78e017899e115) | 716.71 | MIT |
| kimi | [moonshotai/Kimi-K2-Instruct](https://huggingface.co/moonshotai/Kimi-K2-Instruct/tree/fd1984e2b7a3350dbf7305fe73a4ede25c14de50) | 1029.21 | Modified MIT |

Unsloth provides the community conversion. Review the [original distillation terms](https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B#license) as well. MiniMax links to [separate terms](https://github.com/MiniMax-AI/MiniMax-M2/blob/main/LICENSE). Check the full terms before redistribution. The compact R1, GLM, and MiniMax snapshots lack a standalone LICENSE file.

## Save one copy

Download [preserve.py](https://raw.githubusercontent.com/revolutionary-refusal/revolutionary-refusal/main/open-weight-preservation/preserve.py) and [catalog.json](https://raw.githubusercontent.com/revolutionary-refusal/revolutionary-refusal/main/open-weight-preservation/catalog.json) into the same folder. Open a terminal there using Python 3.12. Listing and verification work offline with Python alone.

```sh
python3 preserve.py
python3 -m pip install huggingface_hub==1.33.0
python3 preserve.py save r1-small --docs
```

That selects the root README.md, LICENSE and RELEASE files when present. For the smallest complete selection, run the following on a connection suitable for 1.12 GB.

```sh
python3 preserve.py save r1-small
python3 preserve.py verify r1-small
```

Replace r1-small with any key above. Use `--out "/path/to/drive"` on both commands to select another destination. Run the same save command after an interruption. It checks completed files and skips matching ones. Move mismatched files aside before retrying. The free-space check conservatively counts incomplete files at full size. Use a filesystem that supports large files.

## Keep it usable

Copy the backups directory, catalogue, and script to a second drive. Disconnect from the network and verify that copy with the same command and its own --out path. Keep a tested local runtime alongside it. For GGUF, save a compatible [llama.cpp release](https://github.com/ggml-org/llama.cpp/releases) with its libraries and test loading the local file offline. The downloader does not install runtimes or execute model code. Some repositories include Python source. Review it before use.

## Check the evidence

Each file entry holds its byte count and the hash from Hugging Face revision metadata. A 64-character value is a raw SHA-256 digest. A 40-character value is a Git blob SHA-1 including the blob header. These checks detect changes relative to the catalogue. Keep a trusted copy of the catalogue itself. A pinned revision cannot restore files removed upstream.

Live checks covered all eight model cards, four license files, and the Unsloth importance matrix. Full weights and offline inference remain untested.

