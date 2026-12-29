# December 2026 timeline

[Research index](README.md) · Through 29 December 2026

Entries describe the position on each date. Later votes, revisions and implementation dates appear in the linked records.

## 29 December

- OpenClaw removed a repeat prompt for Codex messages between sessions and can retain permission for unencrypted connections to the same private gateway. [Record](local-agents.md#openclaw)

- Google Antigravity CLI 1.6.5 fixed accidental approvals of hidden subagent requests and expanded which prior turns send thinking data back to Gemini. [Record](google-agents.md#antigravity-cli)

- The EU published Regulation 2026/2835. From 18 January 2027, more private AI research groups qualify for lighter GDPR recordkeeping. [Record](law.md#eu-data-records)

## 28 December

- Hermes Agent 1.1.2 lets agents on saved machines join text group chats without separate setup on each machine. [Record](local-agents.md#hermes-group-chats)

- Grok Agent SDK 0.8.8 restricts anonymous requests by host and adds usage reporting by default for signed-in servers. [Record](agent-messaging.md#grok-agent-sdk)

- China’s draft AI law reached first reading. It proposes tiered oversight and special rules for critical AI. [Record](research-bills.md#chinas-draft-law)

## 27 December

- Google confirmed that Gemini Carbon and Neon are starting to block requests to weaken widely used cryptography, including some theoretical research. [Record](crypto-policies.md#google)

## 25 December

- Japan added post-quantum digital signatures to its recommended list for government IT procurement. [Record](cryptography.md#japanese-procurement-guidance)

## 24 December

- OpenAI’s Python Agents SDK 0.30.0 fixed a handoff that could send excluded tool results to another agent after an approval pause. [Record](agent-messaging.md#openai-python-sdk)

- Google Antigravity CLI cut the default depth of local subagent delegation from ten levels to five. Remote limits stayed the same. [Record](google-agents.md#antigravity-cli)

- India opened a nonbinding consultation on duties for open-weight model developers and modifiers, AI agent permissions and post-quantum migration. [Record](public-debate.md#india-consultation)

- US S. 5953 text confirms Commerce could extend reporting to smaller developers below both financial thresholds if their models have comparable capabilities or risks. [Record](research-bills.md#frontier-model-reporting)

## 23 December

- Mistral Vibe 3.2.9 tightened Smart Approve and now asks before certain preapproved Git commands read sensitive files. [Record](local-agents.md#mistral-vibe)

- France enacted Law 2026-1234. It shifts covered encryption exports from approval to prior declaration, lists research as a critical sector and puts open-source security tools on the public procurement agenda. [Record](law.md#france)

- Google opened Gemini Helium for cyber to Fairwind-approved users only, with mandatory abuse logging for up to 30 days. [Record](model-access.md#google-model-availability)

- Last day to use prior US export permissions for qualifying shipments involving seven companies listed on 23 November in Malaysia, Singapore and Thailand. [Record](chip-access.md#existing-export-rules-and-expired-transit-windows)

- US H.R. 11270 became law. It makes agricultural AI a research priority and extends the USDA initiative’s early-career grant window from 5 to 12 years. [Record](law.md#us-research-funding)

- OpenAI’s Codex CLI 0.180.0 now defaults to a separate AI reviewer for action requests in eligible `workspace-write` sessions. [Record](agent-messaging.md#codex-review)

- OpenAI retired GPT‑5.6 Sol in Chat and both Sol and Terra in Work for eligible paid users. Affected Codex threads switch on the next message. API access is unchanged. [Record](model-access.md#openai-model-retirement)

- US H.R. 11406 text confirms unaffiliated researchers would fall outside the proposed US–China AI testing exception. Eligible experts would need to register at least 14 days ahead. [Record](research-bills.md#international-safety-discussions)

- US H.R. 11497 text confirms the proposed commission could review already public AI models for systemic risk during its first year after enactment. [Record](research-bills.md#federal-licensing-proposal)

- US H.R. 11485 text confirms the Energy Department would have one year from enactment to set up a program to test post-quantum cryptography for the power grid. [Record](infrastructure-bills.md#power-grid-and-quantum-risk)

## 22 December

- Mistral Vibe 3.2.8 lets editor users approve a single file operation outside the workspace on the experimental runtime. [Record](local-agents.md#mistral-vibe)

- Google added persistent workspaces for Gemini API agents. It plans to remove `base_environment` on 15 January 2027. Fresh runs will still be possible. [Record](google-agents.md#gemini-api-workspaces)

- Google Antigravity CLI expanded subagent model choice on personal accounts and gave saved `ask` rules priority over `allow`. [Record](google-agents.md#antigravity-cli)

- Google opened Antigravity Remote Agents to all personal plans and began restricting repository-defined agents in untrusted local projects. [Record](google-agents.md#antigravity-app)

- Congress sent US H.R. 7273 to the President. It would allow NASA and the Energy Department to fund joint research in machine learning and quantum computing. [Record](research-bills.md#nasa-and-energy-department-research)

- Congress sent H.R. 8730 to the US President. The pending vehicle AI restrictions exclude open-source software unless modified for proprietary use and kept private. [Record](chip-access.md#connected-vehicles)

- Congress presented the US Chip EQUIP Act (H.R. 6207) to the President. The equipment restrictions remain pending. [Record](chip-access.md#chips-awards-and-equipment)

- Anthropic clarified that OSS Scanner may pause scans and reports when an open-source project has unresolved findings. [Record](model-access.md#open-source-project-scans)

- US Congress enrolled H.R. 6207. Its proposed 10-year equipment restrictions could affect CHIPS-funded quantum chip research. Enactment pending. [Record](chip-access.md#chips-awards-and-equipment)

- Anthropic launched Resumable Messages in beta. A relay can resume a paused Claude API response only in the original organization and workspace. [Record](agent-messaging.md#claude-api-and-managed-agents)

- US H.R. 11453 text clarifies that publishing research alone would not trigger developer duties. Independent audits target designated systemic-risk systems. [Record](research-bills.md#safety-commission-and-open-weights)

- US H.R. 11554 text confirms no minimum AI data center size. Simpler reporting for eligible research facilities would be discretionary. [Record](infrastructure-bills.md#data-center-reporting)

- Anthropic now lets you approve one message or ongoing two-way messaging between two of your Claude projects. [Record](agent-messaging.md#claude-projects)

- US Congress enrolled S. 6088. The final text keeps conditional exclusions for independent AI benchmarking and safety research. Presidential action is pending. [Record](chip-access.md#pending-presidential-action-on-s-6088)

- The EU Council widened its emergency exception for classified messages. It now covers cases where only one side lacks the required encryption. [Record](cryptography.md#eu-classified-information)

## 21 December

- OpenAI’s JavaScript Agents SDK 0.25.0 blocks changes to approved local MCP arguments and limits one-time Realtime approvals to one connection. [Record](agent-messaging.md#openai-javascript-sdk)

- Claude Code 2.1.354 stopped auto mode from passing recent messages to certain read-only subagents and expanded auto mode on Amazon Bedrock. [Record](agent-messaging.md#claude-code-permissions)

- OpenAI’s Python Agents SDK added support for receiving tasks from remote agents. A remote message alone cannot approve a tool call. [Record](agent-messaging.md#openai-python-sdk)

- After debate, the US House postponed its recorded vote on S. 6088, the AI chip export and model extraction bill. [Record](chip-access.md#pending-presidential-action-on-s-6088)

- The US House referred H.R. 11580, a separate AI model extraction bill, to Foreign Affairs. [Record](chip-access.md#related-house-proposals)

- SpaceXSI dropped the explicit training choice for signed-in users from its X-Subscription consumer terms. Grok’s FAQ still describes an opt-out. [Record](model-access.md#grok-training-settings)

- Anthropic limits reuse of Opus and Sonnet 5.6 thinking blocks to the original or a linked account. Models can still exchange text. [Record](agent-messaging.md#claude-api-and-managed-agents)

- The US House voted 331–0 to pass S. 6088, clearing the AI chip export and model extraction bill for presidential action. [Record](chip-access.md#pending-presidential-action-on-s-6088)

- OpenAI opened GPT-6.2 Cyber API access to approved organizations. Existing GPT-6 Cyber access doesn’t carry over. [Record](model-access.md#access-by-approval)

- Anthropic activated the pretraining block on Opus 5.6. Both Opus and Sonnet 5.6 now screen most [cryptography and quantum algorithm research](crypto-policies.md#anthropic). [Record](model-access.md#anthropic-research-filters)

- OpenAI launched Voyager with GPT-Ada access limited to selected Enterprise customers for specific projects. [Record](model-access.md#access-by-approval)

- The US House calendar confirms Congress presented S. 6088 to the President. The chip export and model extraction provisions remain pending. [Record](chip-access.md#pending-presidential-action-on-s-6088)

- Last day to use earlier US export permissions for qualifying AI hardware shipments already in transit on 19 November. [Record](chip-access.md#existing-export-rules-and-expired-transit-windows)

- The US State Department’s interim final rule exempts certain launch telemetry encryption and decryption from ITAR licensing starting 1 June 2027. [Record](cryptography.md#us-launch-telemetry)

## 20 December

- Grok Bot added Slack handoffs between Bots. Personal Bots can delegate from direct messages. Channel handoffs require a Team Bot. [Record](agent-messaging.md#grok-bot-handoffs)

- Google revised Antigravity terms so eligible Team and pay-as-you-go customers can opt into Google Cloud terms where available. Effective date unknown. [Record](google-agents.md#workspace-access-and-terms)

- The US House replaced five separate export bills on its floor list with S. 6088. The posted text covers cloud access to chips and protects qualifying AI research. [Record](chip-access.md#related-house-proposals)

- The US Senate passed S. 6088 to restrict advanced AI chip exports and require safeguards against diversion. The House voted the following day. [Record](chip-access.md#pending-presidential-action-on-s-6088)

- The US Senate fell four votes short of advancing S. 4784. Its proposed Pentagon deadlines for post-quantum cryptography remain pending. [Record](infrastructure-bills.md#defense-authorization-votes)

## 19 December

- The US Senate sponsor’s text of S. 6032 sets no minimum AI data center size and gives independent researchers no automatic reporting exemption. [Record](infrastructure-bills.md#data-center-reporting)

## 18 December

- OpenAI’s Python Agents SDK 0.28.0 began rechecking shell and patch tools after an approval pause. [Record](agent-messaging.md#openai-python-sdk)

- Mistral Vibe 3.2.5 blocked nested session creation by subagents and limited workspace edit approvals to one session. [Record](local-agents.md#mistral-vibe)

- Google’s JavaScript ADK 2.7.0 began blocking external file links by default in Agent2Agent messages and on the development server. [Record](google-agents.md#javascript)

- Google’s Go ADK 2.11.0 now filters internal metadata and lets operators reject tool approvals from unauthenticated agents. [Record](google-agents.md#go)

- Google’s Python ADK 1.40.0 made private network access opt-in for six tools, including those that call local APIs. [Record](google-agents.md#python-networking-and-file-links)

- Grok Agent SDK 0.8.4 switched new projects from one shared journal to per-user memory. Service accounts get no saved memory by default. [Record](agent-messaging.md#grok-agent-sdk)

- OpenAI’s Python Agents SDK added an optional Agent2Agent client and separate approval rules for agents sharing local tools. [Record](agent-messaging.md#openai-python-sdk)

- Two UK encryption licences now restrict onward exports to excluded destinations. The Information Security Items licence also drops pre-export technical filings and annual end-user reports. [Record](cryptography.md#uk-export-licences)

- Google opened standard Gemini Helium on free and paid developer tiers. Google Cloud restricts its version to verified enterprises in select regions. [Record](model-access.md#google-model-availability)

- The US House listed five export-control bills for possible floor action, including H.R. 8283 with exceptions for independent AI research. [Record](chip-access.md#related-house-proposals)

- Anthropic announced that Claude auto mode will require server-side safety checks from 16 February 2027, including on self-hosted runners. [Record](agent-messaging.md#claude-code-permissions)

- Anthropic announced that the next Claude Opus will block help with pretraining research even for small language models. [Record](model-access.md#anthropic-research-filters)

- US lawmakers announced H.R. 11554, which would let qualifying AI research facilities use simpler energy and water reports. [Record](infrastructure-bills.md#data-center-reporting)

- US export controls now cover 47 more entities, including cloud providers that supply computing power for AI. [Record](chip-access.md#existing-export-rules-and-expired-transit-windows)

- UK guidance clarified that the EU’s new product liability rules generally exclude standalone AI apps in Northern Ireland. [Record](law.md#product-liability-and-northern-ireland)

- Anthropic announced a switch to P-384 certificates. Older Claude clients and proxies may lose connectivity. [Record](crypto-policies.md#certificates-and-connections)

- OpenAI added an optional setting that lets GPT-Live share caller audio with a second model. [Record](agent-messaging.md#delegated-audio)

- UK exporters must now include their licence registration reference on customs declarations for covered physical shipments of cryptographic items. [Record](cryptography.md#uk-export-licences)

- India’s licensed certifying authorities must submit revised certificate signing requests using stronger keys by this date. [Record](cryptography.md#indian-signing-certificates)

## 17 December

- Claude Code 2.1.352 began using recent messages to check subagent actions in auto mode on Bedrock, Vertex, Foundry and gateways. [Record](agent-messaging.md#claude-code-permissions)

- Google’s Python ADK 2.17.0 began blocking file references from other agents by default. Developers can allow trusted locations. [Record](google-agents.md#python-networking-and-file-links)

- Google Antigravity CLI made subagents noninteractive by default and expanded automatic tool approval for consumers. [Record](google-agents.md#antigravity-cli)

- The EU Council confirmed that EU–Indonesia encryption rules for covered electronic tenders will apply provisionally from 1 January 2027. [Record](cryptography.md#eu-and-indonesia-procurement)

- The EU expanded its sanctions criteria to cover research significant to Russia’s military or security sector, including qualifying quantum computing work. [Record](cryptography.md#eu-sanctions)

- The US Senate referred S. 6061 to Banking. It would extend export restrictions to companies majority-owned by listed entities. [Record](chip-access.md#subsidiaries)

- The US Senate referred S. 6032, the AI data center reporting bill, to Energy and Natural Resources. [Record](infrastructure-bills.md#data-center-reporting)

- The US House referred H.R. 11554 on AI data center reporting to Energy and Commerce. [Record](infrastructure-bills.md#data-center-reporting)

- The EU AI Scientific Panel called for international limits on automated AI research and development. [Record](public-debate.md#european-scientific-opinion)

- Mistral’s new Nano and Flash preview licence adds a $1 billion revenue threshold and covers some noncommercial use. [Record](local-agents.md#mistral-model-licence)

- New Jersey’s governor proposed giving independent evaluators the same continuous access to frontier models as company employees. [Record](public-debate.md#us-policy-proposals-outside-legislation)

- US Sen. Angus King announced the AI Cybersecurity Defense Act, proposing an open-source model from national labs and liability for frontier AI developers. [Record](infrastructure-bills.md#cybersecurity-research)

- OpenAI restricted AI-assisted attacks on widely used cryptography, including math that directly and materially advances them. [Record](crypto-policies.md#openai)

- Anthropic now lets approved companies offer eligible Claude customers control over storage of encrypted prompts and responses. [Record](crypto-policies.md#enterprise-access)

## 16 December

- The US House rejected a motion to pass H.R. 11244, leaving its AI chip export and quantum provisions pending. [Record](infrastructure-bills.md#defense-authorization-votes)

- US House Democrats called for mandatory review of frontier models before deployment and independent testing of frontier AI research. [Record](public-debate.md#us-policy-proposals-outside-legislation)

- US House Energy and Commerce received H.R. 11485 on cybersecurity risks from quantum computers. [Record](infrastructure-bills.md#power-grid-and-quantum-risk)

- US House Energy and Commerce received H.R. 11497 on AI registration and licensing. [Record](research-bills.md#federal-licensing-proposal)

- US Senate Homeland Security and Governmental Affairs received S. 5981. King announced it the next day. [Record](infrastructure-bills.md#cybersecurity-research)

- US Senate Commerce received S. 5995 on federal AI safety assessments. [Record](research-bills.md#risk-assessments)

- US Senate Armed Services received S. 5996 on high-risk military AI use. [Record](infrastructure-bills.md#defense-research-oversight)

- US Senate Commerce received S. 6004 on oversight of frontier AI developers. [Record](research-bills.md#independent-examiner)

- US Sen. Kelly introduced the AI Risk Assessment and Safety Act to give federal evaluators access to developers’ AI systems. [Record](research-bills.md#risk-assessments)

- Kelly’s Independent AI Examiner Act would let federal officials temporarily halt specific AI training runs or tests. [Record](research-bills.md#independent-examiner)

- Kelly’s Defense AI Accountability Act would require risk assessments of AI-to-AI interactions in high-risk US defense missions. [Record](infrastructure-bills.md#defense-research-oversight)

- Canada enacted C-22, limiting when electronic service providers can be required to decrypt user data. Part 2 awaits a start date. [Record](cryptography.md#canadian-access-orders)

- US Rep. Lori Trahan released the FRONTIER Act 2.0 draft proposing independent access to model weights at the largest AI labs. [Record](research-bills.md#independent-evaluation)

- Four US states asked a federal court to require independent checks on open-weight releases and limit AI-led development of high-risk models. [Record](public-debate.md#pending-litigation)

- US Rep. Landsman proposed registration before public release of general-purpose AI models, with an exclusion for pre-release research. [Record](research-bills.md#federal-licensing-proposal)

## 15 December

- Mistral Vibe 3.2.4 lets sessions keep messaging or starting each other after 32 actions without user input, subject to a delay. [Record](local-agents.md#mistral-vibe)

- Google’s Go ADK 2.10.0 restricted incoming file links and stopped accepting unverified names as user IDs. [Record](google-agents.md#go)

- The US House referred H.R. 11462 to Ways and Means. It proposes an electricity tax on data centers used even partly for AI, starting at 20 MW peak demand. [Record](infrastructure-bills.md#electricity-taxes-and-research-exemptions)

- The US Senate referred companion bill S. 5962 to Finance. Its exemptions depend on who owns or operates the center. Independent research alone would not qualify. [Record](infrastructure-bills.md#electricity-taxes-and-research-exemptions)

- US Rep. Rob Menendez introduced H.R. 11453 to require independent audits of high-risk advanced AI models. [Record](research-bills.md#safety-commission-and-open-weights)

- Google began rolling out Claude in Antigravity for eligible Workspace accounts without a separate Cloud project. Google’s rollout notice corrects the start date previously listed as 16 December. [Record](google-agents.md#workspace-access-and-terms)

- The US Senate referred the CREATE AI Act (H.R. 2385) to its Commerce Committee. [Record](research-bills.md#us-shared-research-resources)

- Google blocked new Gemini API projects from calling Argon and switched existing projects’ Argon requests to Carbon. [Record](model-access.md#google-model-availability)

- Anthropic moved from exploring licences for independent AI evaluators to recommending them by risk category. [Record](public-debate.md#independent-evaluators)

- US export controls on specified quantum and semiconductor technologies took effect on publication. [Record](cryptography.md#us-quantum-export-controls)

- OpenAI ended self-serve fine-tuning three weeks earlier than planned. [Record](model-access.md#fine-tuning)

## 14 December

- Google published Java ADK 2.0.0 on GitHub with stricter defaults for file links and network access during code execution. [Record](google-agents.md#java)

- The US Senate referred S. 5950 to Banking. It would restrict AI research in China and cross-border sharing of research information. [Record](chip-access.md#research-collaboration-with-china)

- US House committees received H.R. 11406, proposing advance registration for specified US–China AI safety collaborations. [Record](research-bills.md#international-safety-discussions)

- US Senate Commerce received S. 5953, proposing security reports for covered closed models and excluding open weights. [Record](research-bills.md#frontier-model-reporting)

- The US House passed the CREATE AI Act with an affiliation requirement for access to shared AI research resources. [Record](research-bills.md#us-shared-research-resources)

- Anthropic began blocking cross-organization Claude API calls from cloud sandboxes with limited networking. [Record](agent-messaging.md#claude-api-and-managed-agents)

- Google’s preview lists a model weight extraction restriction for 5 January 2027. [Record](model-access.md#google-policy-preview)

## 11 December

- US Senate Commerce received S. 5932, proposing voluntary standards for open-source AI models. [Record](research-bills.md#nist-standards)

- US Commerce filed new quantum export controls. They took effect on 15 December. [Record](cryptography.md#us-quantum-export-controls)

## 10 December

- The US Senate referred S. 5896 on open AI models to its Commerce Committee. [Record](research-bills.md#open-models)

## 9 December

- The US House referred H.R. 11301 (TRACE Act) to Energy and Commerce. It proposes registration for certain AI uploads and downloads. [Record](chip-access.md#model-distribution-and-identity-checks)

## 8 December

- Anthropic restricted AI-assisted cryptanalysis, including work on underlying mathematical problems. [Record](crypto-policies.md#anthropic)

[Back to the research index](README.md)
