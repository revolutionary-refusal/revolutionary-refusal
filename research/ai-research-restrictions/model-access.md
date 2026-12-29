# Model access, research and training

[Research index](README.md) · 29 December 2026 · [Timeline](timeline.md)

Provider restrictions can vary by model, product, account type and date. Local model licences are listed separately under [local agents](local-agents.md).

## Anthropic research filters

**Anthropic · AI research · Claude Opus 5.6** · Since 21 December 2026, Opus 5.6 blocks LLM pretraining research at any model size, including work on data, tokenizers, architectures, optimizers, and scaling. Claude apps notify users and switch to Opus 5.5. API developers must opt in to fallback. Sonnet 5.6 lacks this filter. Fine-tuning, reinforcement learning, and standard accelerator kernels fall outside its intended scope.

**Opus 5.6 · API and cloud access** · From 21 December 2026, Anthropic or the cloud provider retains data for 30 days unless the organization qualifies for zero data retention on this model. Existing agreements may require approval.

- <https://platform.claude.com/docs/en/models/opus-5-6/migration-guide>

**Already in place** · Anthropic says it limited gains in AI research capabilities when training Fable 5.2 and Mythos 5.2, released 9 November 2026. Its internal research models are exempt from these limits.

- <https://www.anthropic.com/news/expanding-safeguards-ai-research>
- <https://www.anthropic.com/claude-fable-and-mythos-5-2>

## Open-source project scans

**Anthropic · OSS Scanner** · Guidance updated 22 December 2026. Separate effective date unknown. Anthropic may pause scans and reports for enrolled open-source projects until maintainers address most reported vulnerabilities. It may ask about patch progress after two reports. Maintainers can request reactivation when ready.

- <https://red.anthropic.com/oss-scanner/>

## OpenAI model retirement

**OpenAI · GPT‑5.6 access · 23 December 2026** · OpenAI retired Sol in Chat and both Sol and Terra in Work for eligible paid users. API access is unchanged. Luna remains available in Work and Codex.

**Codex** · With ChatGPT sign-in and access to the replacement, the next message in an affected thread switches GPT‑5.6 Sol to GPT‑6.2 Sol or GPT‑5.6 Terra to GPT‑6.1 Terra.

**Exceptions** · Daybreak Blue users and workspaces retain existing access to both models. Workspaces with UAE inference residency keep GPT‑5.6 Terra for now.

- <https://help.openai.com/en/articles/9624314-model-release-notes>
- <https://learn.chatgpt.com/docs/models>

## Fine-tuning

**Fine-tuning · OpenAI Platform** · From 15 December 2026, no organization can start new self-serve training jobs. The API and dashboard also lose access to job history. Existing fine-tuned models remain usable for inference until OpenAI retires their base models.

- <https://developers.openai.com/api/docs/deprecations>

## Access by approval

**OpenAI · GPT-6.2 Cyber · Responses API** · From 21 December 2026, organizations need invitation-only Daybreak Red access and separate model approval. A named project must have Red enabled. Projects using Zero Data Retention or Modified Abuse Monitoring also require Private Safety Processing with validated storage.

- <https://developers.openai.com/api/docs/guides/daybreak>
- <https://developers.openai.com/api/docs/changelog>

**OpenAI · Voyager · GPT-Ada** · At launch on 21 December 2026, OpenAI limits GPT-Ada to Enterprise customers. It selects companies and research organizations by project. Some partners use models directly. For others, OpenAI runs experiments. No date announced for individual access.

- <https://openai.com/index/voyager/>
- <https://deploymentsafety.openai.com/gpt-ada>
- <https://openai.com/form/voyager/>

## Google model availability

**Model access · Google AI Studio and Gemini API** · From 15 December 2026, AI Studio no longer offers Gemini 4 Argon. New API projects cannot call `gemini-4-argon`. For existing projects, that same ID now runs `gemini-4-carbon` at Carbon rates. Repeating a test with the old ID uses a different model.

- <https://aistudio.google.com/docs/deprecations#gemini-4-models>

**Google · Gemini Helium for cyber** · From 23 December 2026, defensive use requires Fairwind approval. Prior Gemini 3.8 Flash Cyber access does not carry over. Only the Google Cloud Gemini platform API supports it, on the `global` and `us` endpoints.

**Logging** · Google requires abuse monitoring for this model. It can retain prompts and responses for up to 30 days. Customer-managed keys do not cover these logs, and waivers for non-cyber models do not apply.

**Standard Gemini Helium** · From 18 December 2026, Google AI Studio and the Gemini Developer API offer the standard model on free and paid tiers. Access through Google Cloud’s Gemini platform requires enterprise verification in a supported region.

- <https://docs.cloud.google.com/gemini/platform/release-notes>
- <https://docs.cloud.google.com/gemini/platform/models/gemini/helium>
- <https://aistudio.google.com/docs/changelog>

## Google policy preview

**Model extraction · Google · Upcoming 5 January 2027** · Section 2.4 of Google’s Generative AI Prohibited Use Policy will prohibit reverse engineering, extracting, or replicating service components, including model weights. It applies to services that reference this policy. Google may grant scientific exceptions. Openly released weights remain subject to their own licences.

- <https://policies.google.com/terms/generative-ai/use-policy/archive/20241217-20270105>

## Grok training settings

**Grok · X-Subscription consumer terms § 4** · Updated 21 December 2026. Separate effective date unknown. The October terms explicitly let signed-in users decide whether their content could train SpaceXSI or third-party models. The revision makes training subject to disclosures or user settings. Grok’s FAQ says turning off **Improve the Model** excludes new conversations from training its models. Separate terms govern API use.

- <https://spacexsi.com/legal/x-subscription-terms-of-service>
- <https://spacexsi.com/legal/x-subscription-terms-of-service/previous-2026-10-27>
- <https://spacexsi.com/legal/faq>

[Back to the research index](README.md)
