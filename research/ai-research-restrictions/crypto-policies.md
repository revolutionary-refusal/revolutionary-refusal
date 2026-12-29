# Provider rules for cryptography research

[Research index](README.md) · 29 December 2026 · [Timeline](timeline.md)

This page records service policies, screening and connection requirements. A model flag alone does not establish a policy violation.

## Google

**AI cryptanalysis · Google Gemini Carbon and Neon** · By 27 December 2026, Google had begun rolling out safeguards against breaking widely used encryption and other cryptographic protections. They also cover research that weakens underlying mathematical assumptions or narrows gaps between complexity classes in ways that affect cryptography.

**Research scope** · Google says textbook study, proof checking and migration to post-quantum cryptography remain supported. It acknowledges possible false refusals. The effective date for explicit wording in its Generative AI Prohibited Use Policy is pending.

- <https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/>

## Anthropic

**AI cryptanalysis · Anthropic services** · Effective 8 December 2026 for all users. Anthropic prohibits developing new or improved methods to break widely deployed cryptography or solve the mathematical problems it relies on. Teaching published work, implementing encryption, designing new schemes, and unrelated math remain allowed outside those prohibited purposes.

**Claude Opus and Sonnet 5.6 · Automated screening** · Since 21 December 2026, both models flag most research in cryptography, number theory, complexity theory, and quantum algorithms. Claude apps redirect flagged requests to the corresponding 5.5 model. API fallback is optional. These filters can flag permitted research. Anthropic expects routine encryption engineering to work as usual.

- <https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6>
- <https://www.anthropic.com/legal/aup>

## Enterprise access

**Encryption · Anthropic Claude · Enterprise Frontier Safeguards** · From 17 December 2026, approved companies can offer this beta to eligible customers. Either the company or the customer stores encrypted copies of prompts and responses and reviews cases flagged by Anthropic. If a customer resells Claude, its own customers cannot get coverage through that arrangement.

- <https://platform.claude.com/docs/en/release-notes/overview>
- <https://platform.claude.com/docs/en/manage-claude/enterprise-frontier-safeguards/platforms>

## Certificates and connections

**Anthropic · Claude connection requirements** · On 18 December 2026, Anthropic announced a move to P-384 certificates for the Claude API, Console, and claude.ai. Exact switch date unknown. Most clients need no changes. TLS 1.2 clients and proxies without P-384 support need to enable P-384 or TLS 1.3. The Claude API will require TLS 1.3 at a later date, still pending.

- <https://platform.claude.com/docs/en/api/errors#tls-handshake-errors>

## OpenAI

**AI cryptanalysis · OpenAI services** · Effective 17 December 2026. OpenAI prohibits developing or improving attacks on widely used real-world cryptography. This includes math that directly and materially advances an attack, even without a breach. The rule allows explaining published work, using cryptography, designing new schemes, and pursuing unrelated math.

- <https://openai.com/policies/usage-policies/>

[Back to the research index](README.md)
