# Open weights and local agents

[Research index](README.md) · 29 December 2026 · [Timeline](timeline.md)

Permissions depend on the licence and the installed version. Running a model locally does not guarantee every connected service works offline.

## OpenClaw

**OpenClaw · v2026.12.23 · Software release published 29 December 2026** · From the next turn, explicitly choosing Full access in the current Codex session satisfies the Ask prompt for sending messages to another session. Stricter rules and other sessions’ approval requirements still apply.

**Automation and privacy** · Users allowed to schedule personal tasks can now use supported plugins to collect subagent replies automatically. Plugins need conversation access to receive messages before a summary or reset.

**Encryption** · Reinstalling or updating a node can preserve an existing opt-in to unencrypted connections to the same private gateway. Check manually saved settings when switching gateways.

- <https://github.com/openclaw/openclaw/releases/tag/v2026.12.23>
- <https://raw.githubusercontent.com/openclaw/openclaw/main/CHANGELOG/2026.12.23.md>
- <https://github.com/openclaw/openclaw/pull/232667>
- <https://github.com/openclaw/openclaw/pull/233329>

## Hermes group chats

**Nous Research · Hermes Agent 1.1.2** · Release notes dated 27 December 2026, published on GitHub on 28 December. New group chats can include agents on saved machines without setting up a separate relay. One gateway must reach all participants and keeps the chat log.

**Offline agents** · Each agent runs on its own machine. Only text crosses machines in the group chat. Messages wait for an offline agent to reconnect while other agents can continue.

- <https://github.com/NousResearch/hermes-agent/releases/tag/v1.1.2>
- <https://github.com/NousResearch/hermes-agent/blob/main/apps/docs/content/en/user-guide/bot-mode.md>

## Mistral model licence

**Mistral 5 · Nano and Flash previews (NemoChonk)** · Released 17 December 2026 under the Ecosystem Open-Weight License. You can run the models offline, fine-tune them, and redistribute copies with the copyright and permission notices. A separate licence is required before any use of the models or derivatives if you or an affiliate run a model-as-a-service business or combined revenue exceeds US$1 billion in any consecutive 12 months. Simply forwarding requests to models hosted by others falls outside that business definition. Exceptions cover temporary internal testing, evaluation, or benchmarking without third-party access, and use through official Mistral products. See the [preserved release documents](../../open-weight-preservation/nemochonk-2026-12-17/README.md).

- <https://mistral.ai/news/mistral-5/>
- <https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md>
- <https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview/blob/main/LICENSE.md>

## Mistral Vibe

**Mistral Vibe · Local and offline agents** · These software permissions apply when you run the listed CLI versions, including with a local model.

- <https://docs.mistral.ai/vibe/code/cli/offline-models>

**3.2.4 · 15 December 2026** · After 32 messages or session starts without user input, sessions can continue. Each further send or start must wait until 30 seconds have passed since the message that triggered the turn arrived.

- <https://github.com/mistralai/mistral-vibe/releases/tag/v3.2.4>

**3.2.5 · 18 December 2026** · Subagents can no longer use `start_session` to create a session beneath them. “Always allow” for workspace edits now lasts only for that session. Vibe treats Git worktrees it creates for the same repository as inside the workspace.

- <https://github.com/mistralai/mistral-vibe/releases/tag/v3.2.5>

**3.2.8 · 22 December 2026** · On the experimental runtime, `vibe-acp` accepts one-time approval to read, write or edit a file outside the workspace. Auto-approve and matching file tool allowlists can skip that prompt.

- <https://github.com/mistralai/mistral-vibe/releases/tag/v3.2.8>

**3.2.9 · 23 December 2026** · On the experimental runtime, Smart Approve asks every time it flags access to protected files, writes outside permitted folders or disclosure of secrets. Even preapproved `git diff`, `git log` and `git show` require confirmation to read sensitive files or files outside the working directory.

- <https://github.com/mistralai/mistral-vibe/releases/tag/v3.2.9>

[Back to the research index](README.md)
