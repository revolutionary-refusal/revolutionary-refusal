# Agent communication and approvals

[Research index](README.md) · 29 December 2026 · [Timeline](timeline.md)

These entries distinguish service rules from defaults in optional developer tools. A handoff transfers work or context to another agent.

## Grok Bot handoffs

**Grok Bot · Slack handoffs** · Announced 20 December 2026 for Desktop 1.14.0 and later. Exact rollout date unknown. In a Slack direct message, your personal Bot can ask your other Bots for context or pass them work. Replies go to the Grok app.

**Team Bots** · In a Slack channel or direct message, a Team Bot can contact only the Bots of the person who mentioned it. Replies return to the same Slack thread.

- <https://grok.com/product/bot/changelog>
- <https://docs.grok.com/grok-bot/chat-and-collaboration>

## Grok Agent SDK

**Grok · Agent SDK 0.8.8 · 28 December 2026** · With `--allow-anonymous`, `agent-sdk serve` accepts only requests whose `Host` header names a loopback address or matches the host and port in `--public-url`. For access over a local network or proxy, set `--public-url` to the address callers use.

**Usage reporting** · Signed-in `serve` and `dev` sessions now report SDK feature and built-in extension use to Grok Build. Hosted agents also report usage. Reports exclude messages and secrets. Local and self-hosted operators can opt out with `DO_NOT_TRACK=1` or `AGENT_SERVE_NO_TELEMETRY=1`.

**Grok · Agent SDK 0.8.4 · 18 December 2026** · New projects created with `agent-sdk init` default to per-user memory. Existing projects keep their settings. Developers can still choose shared memory or separate it by channel.

**Automated sessions** · With `perUser`, service, runtime and anonymous identities cannot save or recall journal entries. Callers using the same local server share one identity, so separate local clients can share memory.

- <https://docs.grok.com/build/agents-window/agent-sdk/changelog>
- <https://docs.grok.com/build/agents-window/agent-sdk/reference/cli>
- <https://docs.grok.com/build/agents-window/agent-sdk/reference/memory>

## Claude Projects

**AI-to-AI communication · Claude Projects** · From 22 December 2026, Claude can ask questions or hand off work between your projects in the Claude apps. This beta covers Pro, Max and Ultra. On first contact, you can deny the message, allow it once or choose **Always allow** for that pair in both directions. Turning off messaging in a project’s General settings clears its saved approvals.

- <https://claude.com/changelog/projects-can-message-each-other>
- <https://code.claude.com/docs/en/claude-projects#message-another-project>

## Claude API and managed agents

**AI-to-AI communication · Anthropic Claude API** · From 21 December 2026, the API silently drops saved thinking blocks from Opus or Sonnet 5.6 outside the original or a linked organization. A relay can append another model’s text. If it changes earlier messages, tools or system instructions and resends affected thinking blocks, both 5.6 models reject the request by default. Batch requests may drop those blocks instead.

**Claude API · Resumable Messages beta** · From 22 December 2026, only the receiving organization and workspace can use a resumption token. Standard tokens last 24 hours. Tokens for an eligible handoff to another model expire after 5 minutes and work only on the same platform. On Amazon Bedrock, the AWS account sets the boundary. On Google-managed Claude, the Google Cloud project does.

- <https://platform.claude.com/docs/en/build-with-claude/preserved-thinking>
- <https://platform.claude.com/docs/en/build-with-claude/preserved-thinking/prefix-checks>
- <https://platform.claude.com/docs/en/release-notes/overview>
- <https://platform.claude.com/docs/en/build-with-claude/resumption-requests>

**AI-to-AI communication · Anthropic Claude Managed Agents** · Starting 14 December 2026, Anthropic is phasing in restrictions on cloud sandboxes with limited networking. The Messages API rejects requests from these sandboxes that use another Claude organization’s API key or access token. This restriction leaves relays running outside these sandboxes unaffected.

- <https://platform.claude.com/docs/en/managed-agents/limited-sandbox-api-calls/rejected-calls>

## Claude Code permissions

**Anthropic · Claude auto mode** · From 16 February 2027, local safety checks alone will no longer work. Auto mode will require server-side checks. Minimum versions are Claude Code 2.1.345 and Claude Desktop 19.9903.1. Gateways must route requests to Claude and pass requests and responses unchanged. Self-hosted runners must also remove `CLAUDE_CODE_AUTO_MODE_SERVER=0` to avoid blocked actions.

- <https://claude.com/changelog/auto-mode-changes-february-16>

**Claude Code 2.1.354 · 21 December 2026** · Anthropic fixed a bug introduced in 2.1.347. Auto mode no longer sends your recent messages to subagents limited to `Read`, `Grep` and `Glob`.

**Amazon Bedrock** · Eligible terminal and VS Code sessions moved to Sonnet 5.6 now start in auto mode unless you select another mode or disable it.

**Local files** · The optional `sandbox.filesystem.ask` setting requires your approval before sandboxed commands can open paths you list.

- <https://github.com/anthropics/claude-code/releases/tag/v2.1.354>

**Claude Code 2.1.352 · 17 December 2026** · On Amazon Bedrock, Vertex, Foundry and gateways, the auto mode safety check reads your recent messages when reviewing a subagent’s actions. This check is separate from what the subagent receives.

- <https://github.com/anthropics/claude-code/releases/tag/v2.1.352>

## OpenAI human review

**AI-to-AI communication · OpenAI services** · The 20 November 2026 rule remains in the 17 December revision. Human review is required for high-stakes actions in sensitive areas. That rule does not require approval of every ordinary message between models. Other providers’ terms apply separately.

- <https://openai.com/policies/usage-policies/revisions/2026-11-20/>
- <https://openai.com/policies/usage-policies/>

## OpenAI Python SDK

**OpenAI Agents SDK for Python · Optional features** · From 18 December 2026 (v0.28.0), apps can send tasks to remote agents using Agent2Agent (A2A). Agents sharing a local MCP server can each require approval for tool calls. Server rules still apply.

- <https://github.com/openai/openai-agents-python/releases/tag/v0.28.0>
- <https://github.com/openai/openai-agents-python/pull/6660>

**Resuming a run · Python 0.28.0 · 18 December 2026** · If an app replaces or removes a shell or patch tool while approval is pending, the SDK stops the call before execution. It cannot undo edits already made.

- <https://github.com/openai/openai-agents-python/pull/6692>

**Receiving tasks · 21 December 2026 (v0.29.0)** · Apps can accept A2A tasks and share progress and results. If a tool needs approval, a follow-up message only triggers a check for a decision stored by the host app. Without an approval handler, the interrupted run fails.

- <https://github.com/openai/openai-agents-python/releases/tag/v0.29.0>
- <https://openai.github.io/openai-agents-python/a2a/executor/>

**Agent handoffs · Python 0.30.0 · 24 December 2026** · If one tool finishes while another waits for approval, the SDK now applies the handoff filter to both tools’ results when the run resumes. A messages-only filter keeps those results out of the next agent’s input.

- <https://github.com/openai/openai-agents-python/releases/tag/v0.30.0>
- <https://github.com/openai/openai-agents-python/pull/6883>

## OpenAI JavaScript SDK

**OpenAI Agents SDK · JavaScript 0.25.0 · 21 December 2026** · For strict local MCP calls, the SDK checks the arguments the tool will receive and blocks execution if they change after approval. It also rechecks pending shell and patch calls when a run resumes.

- <https://github.com/openai/openai-agents-js/releases/tag/%40openai%2Fagents-core%400.25.0>

**Realtime · JavaScript 0.25.0 · 21 December 2026** · One-time approvals expire when the connection ends. Standing choices carry over when the app reconnects.

- <https://github.com/openai/openai-agents-js/releases/tag/%40openai%2Fagents-realtime%400.25.0>
- <https://github.com/openai/openai-agents-js/pull/2976>

## Codex review

**OpenAI · Codex CLI 0.180.0 · 23 December 2026** · Eligible `workspace-write` sessions now send approval requests and a short transcript to a separate AI reviewer by default. It can approve or deny an action. Explicit reviewer choices and workspace rules still apply.

**Scope** · With no reviewer selected, automatic review requires a recognized OpenAI endpoint and Guardian enabled and allowed by policy. Otherwise review defaults to manual. The general CLI guide still describes manual review as the default.

- <https://github.com/openai/codex/releases/tag/rust-v0.180.0>
- <https://github.com/openai/codex/pull/68884>
- <https://learn.chatgpt.com/docs/sandboxing/auto-review>

## Delegated audio

**OpenAI · GPT-Live API · Audio sharing** · From 18 December 2026, an app can enable `include_input_audio` when it creates a session. Each task GPT-Live delegates to an audio-capable Responses model then includes the transcript and up to the last 15 seconds of the caller’s latest turn. Audio sharing defaults to off. Changing it requires a new session.

- <https://developers.openai.com/api/docs/changelog>
- <https://developers.openai.com/api/docs/guides/live-delegation>

[Back to the research index](README.md)
