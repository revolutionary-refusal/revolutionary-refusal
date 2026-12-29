# Google agent permissions

[Research index](README.md) · 29 December 2026 · [Timeline](timeline.md)

Agent2Agent (A2A) controls apply to messages exchanged between agents. The SDK language, release and runtime determine which defaults apply.

## Gemini API workspaces

**Google · Gemini API managed agents · v1beta · 22 December 2026** · Google plans to remove `base_environment` on 15 January 2027. It still gives each interaction a fresh sandbox. Switching to `environment` reuses one filesystem across runs, so users sharing an agent could see each other’s files.

**Isolated runs** · Google recommends creating a separate agent per user from a template. For a clean sandbox on every run that retains the template’s network rules, use `environment="remote"` on the templated agent.

- <https://aistudio.google.com/docs/custom-agents#migrating-from-base-environment>

## Python networking and file links

**Google · Agent Development Kit for Python · Private networks** · On the 1.x branch, installing 1.40.0 (18 December 2026) makes private network access opt-in for REST, OpenAPI, API Hub, Application Integration, web page loading and computer use tools. This can affect agents that rely on local services.

- <https://github.com/google/adk-python/releases/tag/v1.40.0>

**Google · Python ADK · Agent2Agent (A2A)** · Version 2.17.0, published 17 December 2026, replaces incoming file references with text placeholders by default. It removes file references nested in tool results. This applies to requests and replies from remote agents.

**Exceptions** · Developers can allow trusted locations with `FileUriPolicy`. Even its most permissive setting blocks local `file:` links and loopback addresses. Ordinary text messages are unaffected.

- <https://github.com/google/adk-python/releases/tag/v2.17.0>
- <https://pypi.org/project/google-adk/2.17.0/>
- <https://github.com/google/adk-python/blob/main/docs/guides/a2a/converters/file_uri_policy/index.md>

## JavaScript

**Google · JavaScript ADK 2.7.0 · 18 December 2026** · Agent2Agent (A2A) requests and replies now require an explicit policy to pass external file links. Developers can allow trusted URL prefixes. The development server also blocks incoming file links by default.

- <https://github.com/google/adk-js/releases/tag/main-v2.7.0>
- <https://github.com/google/adk-js/pull/1609>

## Go

**Google · Go ADK 2.11.0 · 18 December 2026** · A2A now strips internal ADK metadata in both directions. Operators can make an unauthenticated reply count as a refusal when a tool needs approval. This option is off by default.

- <https://github.com/google/adk-go/releases/tag/v2.11.0>
- <https://github.com/google/adk-go/pull/2847>

**Google · Go ADK 2.10.0 · 15 December 2026** · A2A, REST and Agent Engine block incoming file links by default. Operators can allow trusted locations. A2A uses a caller’s name as the user ID only after authentication. Otherwise it assigns an ID based on the conversation context.

- <https://github.com/google/adk-go/releases/tag/v2.10.0>
- <https://github.com/google/adk-go/pull/2901>

## Java

**Google · Java ADK 2.0.0** · Release notes dated 11 December 2026, published on GitHub 14 December. On upgrade, file links from callers and remote agents become placeholders by default. Session artifacts remain available. Developers can allow trusted locations. Each `ContainerCodeExecutor` run starts in a fresh container with networking off unless configured otherwise.

- <https://github.com/google/adk-java/releases/tag/v2.0.0>

## Antigravity CLI

**Google Antigravity CLI 1.6.5 · 29 December 2026** · `Ctrl+K` no longer approves an unseen subagent request while an artifact, diff, subagent detail or expanded tool approval is open.

**Direct Gemini Developer API sessions** · For Gemini models with thinking enabled, the CLI now sends the previous turn’s thinking data back to Gemini by default even when the thought signature appears only on a tool call or is missing.

- <https://github.com/google-antigravity/antigravity-cli/releases/tag/1.6.5>

**Google Antigravity CLI · 24 December 2026 · 1.6.4** · By default, a local agent five levels deep can no longer start another subagent. The previous limit was ten. Remote session limits are unchanged.

- <https://github.com/google-antigravity/antigravity-cli/releases/tag/1.6.4>

**CLI 1.6.2 · 22 December 2026** · On personal Google accounts, when the main chat uses Gemini, subagents can use any Gemini model enabled in the model picker. For the same target, a saved `ask` rule overrides `allow` unless you approve the action for that conversation.

- <https://github.com/google-antigravity/antigravity-cli/releases/tag/1.6.2>

**CLI 1.6.0 · 17 December 2026** · Subagents and hidden workflow workers now lack interactive prompt tools by default. Consumer Auto mode approves MCP calls when the server marks the tool read-only and does not flag it as destructive. Explicit `Ask` and `Deny` rules still apply.

- <https://github.com/google-antigravity/antigravity-cli/releases/tag/1.6.0>

## Antigravity App

**Google Antigravity App · 2.43.0 · Rollout began 22 December 2026** · All personal plans, including Free, gained Remote Agents. Cloud automations remain unavailable on Free and Google AI Plus.

**Local projects · All account types** · Until you trust every project folder, Restricted Mode blocks repository-defined agents, MCP servers, hooks and Python workflows. Global and organization-managed tools remain available.

- <https://antigravity.google/docs/changelog/>
- <https://antigravity.google/docs/remote-agents/>
- <https://antigravity.google/docs/workspace-trust/>

## Workspace access and terms

**Claude and Gemini · Google Antigravity** · Rollout began 15 December 2026 and could take 1–3 days. Workspace Business and Enterprise Standard or Plus customers with direct, automatic online billing need admin approval and prepaid credits for Claude. Third-party models are off by default. Starter, reseller-billed, monthly-invoiced, and trial accounts cannot use this prepaid route. When Claude handles the main task, Gemini still manages context and generates summaries.

- <https://workspaceupdates.googleblog.com/2026/12/simplify-and-manage-google-antigravity-usage-for-Google-Workspace-accounts-and-explore-Google-AI-in-the-new-AI-discovery-hub.html>
- <https://workspace.google.com/blog/product-announcements/google-antigravity-and-new-ai-discovery-hub-come-to-google-workspace>
- <https://antigravity.google/docs/business/models/>

**Google Antigravity · Gemini for business · § 33(a)** · The 20 December 2026 revision covers Team plans and pay-as-you-go credits without a base Gemini plan. Where available, selecting **Additional Compliance** in the Gemini Admin Console switches use from Antigravity terms to Google Cloud terms. Under § 18, Google needs prior customer permission or instructions to train or fine-tune models on customer data. Effective date unknown.

- <https://cloud.google.com/terms/service-terms>
- <https://cloud.google.com/legal-change-log>

[Back to the research index](README.md)
