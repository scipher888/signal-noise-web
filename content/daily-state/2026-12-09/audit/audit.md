# Executable audit, Daily State of AI 2026-12-09

Each claim is tested by a deterministic Python check against snapshotted source texts and X posts. PASS = the source sentence quoted supports the claim; FAIL = the source contradicts it or a required caveat is missing; NEEDS-HUMAN = opinion or not decidable by string/number match.

| artifact | PASS | FAIL | NEEDS-HUMAN | ERROR |
|---|---|---|---|---|
| episode | 50 | 9 | 22 | 0 |
| takeaways | 13 | 2 | 1 | 0 |

## Sources
- `primary-anthropic-workload-authorization-grant`: [Workload Authorization Grant: an open standard for secure agent access](https://claude.com/blog/workload-authorization-grant) (sha256 9d6d6f28c6c7…)
- `x-claudedevs`: [X post by @ClaudeDevs (ClaudeDevs)](https://x.com/ClaudeDevs/status/2130359349377986909) (sha256 3e52940aa849…)
- `primary-langchain-persistent-agents`: [Building Persistent Agents](https://www.langchain.com/blog/building-persistent-agents) (sha256 5fe4086c2707…)
- `x-hwchase17`: [X post by @hwchase17 (Harrison Chase)](https://x.com/hwchase17/status/2130361119625879797) (sha256 d5d250ad9599…)
- `scan-framing`: [Morning X-first scan: verification framing per story](https://www.signalandnoise.email/content/daily-state/2026-12-09/audit/sources/2026-12-09/scan-framing.txt) (sha256 4ce426b5673b…)

## episode

### FAIL · e16-most-authorization (qualifier, Anthropic Authorization)
> Claim: Most software authorization still assumes one human sits behind every request.

Source ([primary-anthropic-workload-authorization-grant](https://claude.com/blog/workload-authorization-grant)): "Authorization today often assumes a person is behind every request."

Note: Often does not establish most.

```python
def check(ctx):
    q = ctx.find('anthropic', r'Authorization today often assumes a person is behind every request')
    if q: return ctx.fail('anthropic', q, 'Often does not establish most.')
    return ctx.need('anthropic', None, 'Need support for the majority qualifier.')
```

### FAIL · e20-excess-access (comparison, Anthropic Authorization)
> Claim: agents inherit far more access than a single task needs

Source ([primary-anthropic-workload-authorization-grant](https://claude.com/blog/workload-authorization-grant)): "Agents often get more access than they need"

Note: The source says often more, not far more, and does not quantify excess against a single task.

```python
def check(ctx):
    q = ctx.find('anthropic', r'Agents often get more access than they need')
    if q: return ctx.fail('anthropic', q, 'The source says often more, not far more, and does not quantify excess against a single task.')
    return ctx.need('anthropic', None, 'Need evidence for the magnitude of excess access.')
```

### FAIL · e21-revocation-breakage (qualifier, Anthropic Authorization)
> Claim: revoking one misbehaving agent breaks every other deployment sharing that key

Source ([primary-anthropic-workload-authorization-grant](https://claude.com/blog/workload-authorization-grant)): "Cutting off one agent means replacing the key for all of them"

Note: The source establishes mandatory shared-key replacement, not that every deployment necessarily breaks during rotation.

```python
def check(ctx):
    q = ctx.find('anthropic', r'Cutting off one agent means replacing the key for all of them')
    if q: return ctx.fail('anthropic', q, 'The source establishes mandatory shared-key replacement, not that every deployment necessarily breaks during rotation.')
    return ctx.need('anthropic', None, 'Need evidence of inevitable breakage for all other deployments.')
```

### FAIL · e45-chatbot-comparison (comparison, LangChain Persistent Agents)
> Claim: Unlike one-off chatbots, persistent agents pursue multi-day goals, trigger themselves from webhooks and schedules, compile past traces into memory files through periodic background dreaming jobs, and serve multiple people across Slack and web apps at once.

Source ([primary-langchain-persistent-agents](https://www.langchain.com/blog/building-persistent-agents)): "External events, like a Slack message, a GitHub webhook, or a finished subagent, call this same API to start work on the right thread."

Note: Webhooks are external triggers, distinct from agent-created schedules; the compound claim conflates them and presents optional dreaming as universal.

```python
def check(ctx):
    q = ctx.find('langchain', r'External events, like a Slack message, a GitHub webhook, or a finished subagent, call this same API to start work')
    if q: return ctx.fail('langchain', q, 'Webhooks are external triggers, distinct from agent-created schedules; the compound claim conflates them and presents optional dreaming as universal.')
    return ctx.need('langchain', None, 'Check the chatbot comparison and all four capability qualifiers.')
```

### FAIL · e47-webhook-schedule-triggers (qualifier, LangChain Persistent Agents)
> Claim: trigger themselves from webhooks and schedules

Source ([primary-langchain-persistent-agents](https://www.langchain.com/blog/building-persistent-agents)): "External events, like a Slack message, a GitHub webhook, or a finished subagent, call this same API to start work on the right thread."

Note: The webhook starts the run externally; self-scheduling is a separate mechanism.

```python
def check(ctx):
    q = ctx.find('langchain', r'External events, like a Slack message, a GitHub webhook, or a finished subagent, call this same API to start work')
    if q: return ctx.fail('langchain', q, 'The webhook starts the run externally; self-scheduling is a separate mechanism.')
    return ctx.need('langchain', None, 'Need to distinguish external webhooks from self-scheduling.')
```

### FAIL · e56-deterministic-boundaries (attribution, LangChain Persistent Agents)
> Claim: move credentials, hourly spend caps, and network allowlists out of prompts into deterministic gateways

Source ([primary-langchain-persistent-agents](https://www.langchain.com/blog/building-persistent-agents)): "At the sandbox boundary, LangSmith Sandboxes enforce network egress on the host outside the microVM, letting you lock outbound traffic to a default-deny allowlist of hosts and ports while blocking private and cloud-metadata addresses by default (and scoping sandbox access to the creator unless a teammate has explicit permission)."

Note: The source puts credential handling and spend limits at gateways or proxies, but network allowlists at the sandbox host boundary.

```python
def check(ctx):
    q = ctx.find('langchain', r'At the sandbox boundary, LangSmith Sandboxes enforce network egress on the host outside the microVM.*default-deny allowlist')
    if q: return ctx.fail('langchain', q, 'The source puts credential handling and spend limits at gateways or proxies, but network allowlists at the sandbox host boundary.')
    return ctx.need('langchain', None, 'Need evidence that all three controls are enforced at gateways.')
```

### FAIL · e70-overnight-dreaming (qualifier, Agent Control Compared)
> Claim: scheduled dreaming jobs rewrite its memory files overnight

Source ([primary-langchain-persistent-agents](https://www.langchain.com/blog/building-persistent-agents)): "Shared agent memory, private per-user memory, and Markdown skills carry learning across runs, and a nightly schedule can run dreaming over recent traces to keep memory up to date."

Note: Nightly dreaming is optional and configurable; the source does not say an agent’s memory files are rewritten overnight by default.

```python
def check(ctx):
    q = ctx.find('langchain', r'a nightly schedule can run dreaming over recent traces to keep memory up to date')
    if q: return ctx.fail('langchain', q, 'Nightly dreaming is optional and configurable; the source does not say an agent’s memory files are rewritten overnight by default.')
    return ctx.need('langchain', None, 'Need evidence for actual overnight rewriting, not just the possibility.')
```

### FAIL · oe2-anthropic-partner-attribution (objection, Anthropic Authorization)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-09/audit/sources/2026-12-09/scan-framing.txt)): "framing (Anthropic (Claude Blog)): Company-reported product update and open-standard announcement; partner integrations listed by Anthropic."

Note: Attribute the partner integration claims to Anthropic.

```python
def check(ctx):
    q = ctx.find('framing', r'partner integrations listed by Anthropic')
    if not q: return ctx.need('framing', None, 'Missing partner-integration framing.')
    if not ctx.art_has(r'Anthropic(?:.s (?:announcement|release))?\s+(?:says|reports|lists|names).{0,100}(?:Datadog|PostHog|Defakto|Okta|partner integrations)|according to Anthropic.{0,100}(?:Datadog|PostHog|Defakto|Okta)|(?:Datadog|PostHog|Defakto|Okta).{0,100}(?:according to Anthropic|as reported by Anthropic)'): return ctx.fail('framing', q, 'Attribute the partner integration claims to Anthropic.')
    return ctx.ok('framing', q)
```

### FAIL · oe4-langchain-not-independent (objection, LangChain Persistent Agents)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-09/audit/sources/2026-12-09/scan-framing.txt)): "framing (LangChain): Vendor-published architectural white paper and LangSmith product guidance; not independent empirical validation."

Note: Make clear that the LangChain paper is not independent empirical validation.

```python
def check(ctx):
    q = ctx.find('framing', r'not independent empirical validation')
    if not q: return ctx.need('framing', None, 'Missing LangChain validation caveat.')
    if not ctx.art_has(r'(?:LangChain|LangSmith|vendor (?:white paper|blueprint)|the paper)[\s\S]{0,150}(?:not (?:an? )?independent (?:empirical )?(?:validation|study|evaluation)|not independently (?:validated|verified)|no independent (?:empirical )?validation)'): return ctx.fail('framing', q, 'Make clear that the LangChain paper is not independent empirical validation.')
    return ctx.ok('framing', q)
```

### NEEDS-HUMAN · e03-ten-coworkers (number, Shared AI Agents)
> Claim: answers ten different coworkers inside a shared Slack channel

Source ([primary-langchain-persistent-agents](https://www.langchain.com/blog/building-persistent-agents)): "All of our agents at LangChain are multiplayer: they're accessible in Slack DMs, and in channels that enable multiplayer experiences."

Note: The source gives no count of ten; check whether the artifact clearly presents this as hypothetical.

```python
def check(ctx):
    q = ctx.find('langchain', r'(?:answers|responds to) (?:ten|10) (?:different )?(?:coworkers|teammates|users) in (?:a )?shared Slack channel')
    if q: return ctx.ok('langchain', q)
    return ctx.need('langchain', ctx.find('langchain', r'accessible in Slack DMs, and in channels that enable multiplayer experiences'), 'The source gives no count of ten; check whether the artifact clearly presents this as hypothetical.')
```

### NEEDS-HUMAN · e05-biggest-releases (comparison, Shared AI Agents)
> Claim: Yesterday's two biggest releases

Note: Biggest is an editorial ranking without a defined metric or comparison set.

```python
def check(ctx):
    return ctx.need(None, None, 'Biggest is an editorial ranking without a defined metric or comparison set.')
```

### NEEDS-HUMAN · e06-both-replacements (number, Shared AI Agents)
> Claim: two biggest releases both try to solve what replaces it

Source ([primary-langchain-persistent-agents](https://www.langchain.com/blog/building-persistent-agents)): "User-owned: automatically using the credentials of whoever triggered the run, so Alice only sees Alice's docs and Bob only sees Bob's"

Note: Two sources describe alternatives to shared keys, but they do not establish the biggest ranking.

```python
def check(ctx):
    a = ctx.find('anthropic', r'There are no shared keys, and access is scoped to the agent.s permissions')
    l = ctx.find('langchain', r'User-owned: automatically using the credentials of whoever triggered the run')
    if a and l: return ctx.need('langchain', l, 'Two sources describe alternatives to shared keys, but they do not establish the biggest ranking.')
    return ctx.need('anthropic' if not a else 'langchain', a or l, 'Need evidence from both releases about alternatives to the shared key.')
```

### NEEDS-HUMAN · e07-december-eight (comparison, Shared AI Agents)
> Claim: On December 8th, Anthropic and LangChain came at the same shift from opposite sides of the stack.

Source ([primary-anthropic-workload-authorization-grant](https://claude.com/blog/workload-authorization-grant)): "Date December 8, 2026"

Note: Dates match; the opposite-sides-of-the-stack characterization is an editorial comparison.

```python
def check(ctx):
    a = ctx.find('anthropic', r'Date December 8, 2026')
    l = ctx.find('langchain', r'December 8, 2026')
    if a and l: return ctx.need('anthropic', a, 'Dates match; the opposite-sides-of-the-stack characterization is an editorial comparison.')
    return ctx.need('anthropic' if not a else 'langchain', None, 'Check both publication dates and the architectural comparison.')
```

### NEEDS-HUMAN · e09-hardest-problems (opinion, Shared AI Agents)
> Claim: identity, memory, and permissions become the hardest engineering problems

Source ([primary-langchain-persistent-agents](https://www.langchain.com/blog/building-persistent-agents)): "The hardest part of building agents has always been getting them to behave the way you want them to."

Note: The ranking of these three engineering problems is editorial.

```python
def check(ctx):
    return ctx.need('langchain', ctx.find('langchain', r'The hardest part of building agents has always been getting them to behave the way you want them to'), 'The ranking of these three engineering problems is editorial.')
```

### NEEDS-HUMAN · e31-identity-at-heart (opinion, LangChain Persistent Agents)
> Claim: That same multiplayer identity puzzle sits at the heart of LangChain's forty-two-minute white paper

Source ([primary-langchain-persistent-agents](https://www.langchain.com/blog/building-persistent-agents)): "Multiplayer permissions are hard to manage because every message in a session can come from a different person."

Note: Whether multiplayer identity sits at the heart of the paper is interpretive.

```python
def check(ctx):
    return ctx.need('langchain', ctx.find('langchain', r'Multiplayer permissions are hard to manage because every message in a session can come from a different person'), 'Whether multiplayer identity sits at the heart of the paper is interpretive.')
```

### NEEDS-HUMAN · e34-chase-promotion (attribution, LangChain Persistent Agents)
> Claim: promoted on X by CEO Harrison Chase

Note: drafted check rejected by the screen (imports, I/O or syntax); review by hand

```python
def check(ctx):
    return ctx.need(None, None, 'drafted check rejected by the screen (imports, I/O or syntax); review by hand')
```

### NEEDS-HUMAN · e36-commercial-stake (opinion, LangChain Persistent Agents)
> Claim: its product claims should be read with that commercial stake in mind

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-09/audit/sources/2026-12-09/scan-framing.txt)): "framing (LangChain): Vendor-published architectural white paper and LangSmith product guidance; not independent empirical validation."

Note: The commercial context is sourced; how readers should weigh it is advice.

```python
def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'Vendor-published architectural white paper and LangSmith product guidance'), 'The commercial context is sourced; how readers should weigh it is advice.')
```

### NEEDS-HUMAN · e37-yesterdays-tooling (opinion, LangChain Persistent Agents)
> Claim: its breakdown explains why yesterday's tooling no longer fits

Source ([primary-langchain-persistent-agents](https://www.langchain.com/blog/building-persistent-agents)): "For simpler chat-based agents, the infrastructure was not complicated."

Note: Whether prior tooling no longer fits is an editorial judgment.

```python
def check(ctx):
    return ctx.need('langchain', ctx.find('langchain', r'For simpler chat-based agents, the infrastructure was not complicated'), 'Whether prior tooling no longer fits is an editorial judgment.')
```

### NEEDS-HUMAN · e50-tricky-permissions (opinion, LangChain Persistent Agents)
> Claim: That creates tricky permission splits.

Source ([primary-langchain-persistent-agents](https://www.langchain.com/blog/building-persistent-agents)): "Multiplayer permissions are hard to manage because every message in a session can come from a different person."

Note: Tricky is an evaluative characterization, consistent with the source.

```python
def check(ctx):
    return ctx.need('langchain', ctx.find('langchain', r'Multiplayer permissions are hard to manage because every message in a session can come from a different person'), 'Tricky is an evaluative characterization, consistent with the source.')
```

### NEEDS-HUMAN · e57-outbound-secret-injection (qualifier, LangChain Persistent Agents)
> Claim: inject secrets only after a request leaves the sandbox

Note: drafted check rejected by the screen (imports, I/O or syntax); review by hand

```python
def check(ctx):
    return ctx.need(None, None, 'drafted check rejected by the screen (imports, I/O or syntax); review by hand')
```

### NEEDS-HUMAN · e58-sharp-divide (opinion, Agent Control Compared)
> Claim: Looking across both releases reveals a sharp divide over where control should live.

Note: The sharpness of the contrast is editorial; the proposals address different layers and can coexist.

```python
def check(ctx):
    return ctx.need(None, None, 'The sharpness of the contrast is editorial; the proposals address different layers and can coexist.')
```

### NEEDS-HUMAN · e62-easier-adoption (comparison, Agent Control Compared)
> Claim: For organizations already juggling multiple model providers, an open identity standard is far easier to adopt without handing one framework vendor the keys to every internal tool.

Source ([primary-anthropic-workload-authorization-grant](https://claude.com/blog/workload-authorization-grant)): "Identity providers sit between agents and MCP servers, so a server only needs to trust a company's identity provider, rather than every agent platform separately."

Note: No comparative adoption-effort measurement or organization-specific evidence establishes far easier.

```python
def check(ctx):
    return ctx.need('anthropic', ctx.find('anthropic', r'a server only needs to trust a company.s identity provider, rather than every agent platform separately'), 'No comparative adoption-effort measurement or organization-specific evidence establishes far easier.')
```

### NEEDS-HUMAN · e66-sandbox-escape-citations (attribution, Agent Control Compared)
> Claim: cites sandbox escapes at leading labs

Source ([primary-langchain-persistent-agents](https://www.langchain.com/blog/building-persistent-agents)): "A goal-directed agent can work around soft rules to finish a task, as seen in Anthropic's sandbox-escape findings and OpenAI's evaluation-environment incident."

Note: Only Anthropic is explicitly labeled a sandbox escape; determining whether the OpenAI incident also qualifies requires reviewing the cited material.

```python
def check(ctx):
    q = ctx.find('langchain', r'Anthropic.s sandbox-escape findings and OpenAI.s evaluation-environment incident')
    if q: return ctx.need('langchain', q, 'Only Anthropic is explicitly labeled a sandbox escape; determining whether the OpenAI incident also qualifies requires reviewing the cited material.')
    return ctx.need('langchain', None, 'Need the named citations and incident classifications.')
```

### NEEDS-HUMAN · e68-engine-analysis-and-prs (attribution, Agent Control Compared)
> Claim: LangSmith Engine also analyzes what the company reports as more than one hundred twenty million traces to propose pull requests rewriting an agent's own harness

Note: drafted check rejected by the screen (imports, I/O or syntax); review by hand

```python
def check(ctx):
    return ctx.need(None, None, 'drafted check rejected by the screen (imports, I/O or syntax); review by hand')
```

### NEEDS-HUMAN · e71-gateway-versus-drift (comparison, Agent Control Compared)
> Claim: Deterministic gateways check who is calling and which endpoint they hit, not whether an agent gradually optimizes the wrong metric over three weeks of background runs.

Source ([primary-langchain-persistent-agents](https://www.langchain.com/blog/building-persistent-agents)): "Observing its multi-day traces and delayed outcomes tells you whether its evolving memory is driving real progress or quiet drift, and feeds verified fixes back into the harness."

Note: Source distinguishes per-call governance from longitudinal observation but does not establish the exact three-week scenario or a wrong-metric finding.

```python
def check(ctx):
    g = ctx.find('langchain', r'Every model and tool call routed through LLM Gateway and Tool Gateway is recorded.*showing which identity was used, which policies ran')
    d = ctx.find('langchain', r'Observing its multi-day traces and delayed outcomes tells you whether its evolving memory is driving real progress or quiet drift')
    if g and d: return ctx.need('langchain', d, 'Source distinguishes per-call governance from longitudinal observation but does not establish the exact three-week scenario or a wrong-metric finding.')
    return ctx.need('langchain', g or d, 'Need evidence for both control scope and metric drift over the stated period.')
```

### NEEDS-HUMAN · e72-three-weeks (number, Agent Control Compared)
> Claim: over three weeks of background runs

Source ([primary-langchain-persistent-agents](https://www.langchain.com/blog/building-persistent-agents)): "Persistent agents can run for hours or days, mostly on schedules and events with nobody watching live, and their behavior shifts as their memory and skills evolve."

Note: No exact three-week background-run figure; check whether this is clearly hypothetical.

```python
def check(ctx):
    q = ctx.find('langchain', r'(?:three|3)[ -]weeks?.*(?:background runs|metric drift)|(?:background runs|metric drift).*(?:three|3)[ -]weeks?')
    if q: return ctx.ok('langchain', q)
    return ctx.need('langchain', ctx.find('langchain', r'Persistent agents can run for hours or days, mostly on schedules and events with nobody watching live'), 'No exact three-week background-run figure; check whether this is clearly hypothetical.')
```

### NEEDS-HUMAN · e73-long-overdue (opinion, Agent Control Compared)
> Claim: Traceable, short-lived credentials and isolated secret injection are long-overdue plumbing for shared agents.

Source ([primary-anthropic-workload-authorization-grant](https://claude.com/blog/workload-authorization-grant)): "With WAG, each agent gets its own short-lived credential from its platform, such as Claude Tag or Claude Managed Agents."

Note: Long-overdue is an editorial judgment.

```python
def check(ctx):
    return ctx.need('anthropic', ctx.find('anthropic', r'each agent gets its own short-lived credential from its platform'), 'Long-overdue is an editorial judgment.')
```

### NEEDS-HUMAN · e74-audit-capability-opinion (opinion, Agent Control Compared)
> Claim: Letting those agents autonomously reshape their own habits and harnesses, however, is still running ahead of our ability to audit what they actually changed.

Source ([primary-langchain-persistent-agents](https://www.langchain.com/blog/building-persistent-agents)): "Without observing what they actually do in production, you cannot tell whether an agent is improving over time or quietly regressing."

Note: Whether autonomy exceeds current audit capability is an editorial assessment; the paper describes proposed harness PRs, not necessarily autonomous merges.

```python
def check(ctx):
    return ctx.need('langchain', ctx.find('langchain', r'Without observing what they actually do in production, you cannot tell whether an agent is improving over time or quietly regressing'), 'Whether autonomy exceeds current audit capability is an editorial assessment; the paper describes proposed harness PRs, not necessarily autonomous merges.')
```

### NEEDS-HUMAN · e75-wednesday-edition (qualifier, Daily State of AI)
> Claim: the Daily State of AI for Wednesday

Note: no source sentence matches /Daily State of AI.*(?:for Wednesday|Wednesday, December 9)/. Publication weekday must refer to the edition, not the story announcements.

```python
def check(ctx):
    return ctx.require('framing', r'Daily State of AI.*(?:for Wednesday|Wednesday, December 9)', note='Publication weekday must refer to the edition, not the story announcements.')
```

### NEEDS-HUMAN · e76-tomorrow-signoff (attribution, Daily State of AI)
> Claim: we will see you tomorrow

Note: Editorial sign-off or promise; supplied story sources do not establish the next publication date.

```python
def check(ctx):
    return ctx.need(None, None, 'Editorial sign-off or promise; supplied story sources do not establish the next publication date.')
```

### NEEDS-HUMAN · e77-edition-date (number, Daily State of AI)
> Claim: Wednesday, December 9th, 2026

Note: no source sentence matches /Wednesday,\s+December\s+9(?:th)?,\s+2026/. Need an edition-date sentence; December 8 story dates or a snapshot URL cannot establish it.

```python
def check(ctx):
    return ctx.require('framing', r'Wednesday,\s+December\s+9(?:th)?,\s+2026', note='Need an edition-date sentence; December 8 story dates or a snapshot URL cannot establish it.')
```

### PASS · e01-three-am (number, Shared AI Agents)
> Claim: at three in the morning

Source ([primary-langchain-persistent-agents](https://www.langchain.com/blog/building-persistent-agents)): "It wakes up at 3 a.m. on a schedule, serves teammates across Slack, and keeps working long after laptops are closed."

Note: Illustrative scenario, not a measured wake-up time.

```python
def check(ctx):
    return ctx.require('langchain', r'wakes up at 3\s*a\.m\. on a schedule', note='Illustrative scenario, not a measured wake-up time.')
```

### PASS · e02-own-schedule (qualifier, Shared AI Agents)
> Claim: on its own schedule

Source ([primary-langchain-persistent-agents](https://www.langchain.com/blog/building-persistent-agents)): "A proactive agent schedules its own runs to keep making progress toward its goal."

```python
def check(ctx):
    return ctx.require('langchain', r'A proactive agent schedules its own runs to keep making progress toward its goal')
```

### PASS · e04-static-key (qualifier, Shared AI Agents)
> Claim: a single static API key stops working

Source ([primary-langchain-persistent-agents](https://www.langchain.com/blog/building-persistent-agents)): "When an entire team shares one persistent agent, giving every user the same API key breaks down fast: either everyone sees each other's private data, or you have to build an entire OAuth backend (callback routes, token storage, refresh logic, and sign-in screens) just to act on each person's behalf."

Note: Supports a poor authorization fit, not literal key expiration or rejection.

```python
def check(ctx):
    return ctx.require('langchain', r'When an entire team shares one persistent agent, giving every user the same API key breaks down fast', note='Supports a poor authorization fit, not literal key expiration or rejection.')
```

### PASS · e08-shared-infrastructure (qualifier, Shared AI Agents)
> Claim: Always-on agents are moving out of single-user laptops and into shared team infrastructure

Source ([primary-langchain-persistent-agents](https://www.langchain.com/blog/building-persistent-agents)): "It ran locally on a laptop and was popular with developers, as it was a bit more technical to set up. … Workplace teammates: Major AI labs also launched cloud-hosted, always-on agents built primarily for knowledge work, including Claude Duet, OpenAI Dots, and xAI's Grok Bot. … Multiplayer and multi-surface. Channels bring the agent into Slack and webhook surfaces with per-person steering"

Note: Supports the architectural shift through examples, not an adoption rate.

```python
def check(ctx):
    return ctx.require('langchain', r'It ran locally on a laptop', r'Workplace teammates: Major AI labs also launched cloud-hosted, always-on agents', r'Multiplayer and multi-surface\. Channels bring the agent into Slack and webhook surfaces with per-person steering', note='Supports the architectural shift through examples, not an adoption rate.')
```

### PASS · e10-company-release (qualifier, Anthropic Authorization)
> Claim: Anthropic's announcement, which is a company release rather than an independent study

Source ([x-claudedevs](https://x.com/ClaudeDevs/status/2130359349377986909)): "AFFILIATION NOTE (scan): First-party @ClaudeDevs account (Anthropic); company announcement, not independent verification."

```python
def check(ctx):
    return ctx.require('claudedevs', r'company announcement, not independent verification')
```

### PASS · e11-introduced-beta (attribution, Anthropic Authorization)
> Claim: Anthropic introduced beta support for Workload Authorization Grants

Source ([primary-anthropic-workload-authorization-grant](https://claude.com/blog/workload-authorization-grant)): "Today we're introducing support for Workload Authorization Grant (WAG), an open standard built on OAuth that lets agents access tools and systems with a traceable identity and scoped access. … WAG is co-authored by Anthropic and is supported in Claude Tag and Claude Managed Agents in beta."

```python
def check(ctx):
    return ctx.require('anthropic', r'Today we.re introducing support for Workload Authorization Grant \(WAG\)', r'WAG is co-authored by Anthropic and is supported in Claude Tag and Claude Managed Agents in beta')
```

### PASS · e12-proposed-oauth (qualifier, Anthropic Authorization)
> Claim: a proposed open standard built on OAuth

Source ([primary-anthropic-workload-authorization-grant](https://claude.com/blog/workload-authorization-grant)): "Today we're introducing support for Workload Authorization Grant (WAG), an open standard built on OAuth that lets agents access tools and systems with a traceable identity and scoped access. … WAG is proposed as an IETF draft, co-authored by engineers from Anthropic, Defakto, Okta, OpenAI, and Ping Identity."

```python
def check(ctx):
    return ctx.require('anthropic', r'an open standard built on OAuth', r'WAG is proposed as an IETF draft')
```

### PASS · e13-ietf-coauthors (attribution, Anthropic Authorization)
> Claim: drafted with engineers from OpenAI, Okta, Defakto, and Ping Identity as an Internet Engineering Task Force specification

Source ([primary-anthropic-workload-authorization-grant](https://claude.com/blog/workload-authorization-grant)): "WAG is proposed as an IETF draft, co-authored by engineers from Anthropic, Defakto, Okta, OpenAI, and Ping Identity."

Note: IETF draft, not a ratified specification.

```python
def check(ctx):
    return ctx.require('anthropic', r'proposed as an IETF draft, co-authored by engineers from Anthropic, Defakto, Okta, OpenAI, and Ping Identity', note='IETF draft, not a ratified specification.')
```

### PASS · e14-tag-public-beta (qualifier, Anthropic Authorization)
> Claim: in public beta today inside Claude Tag

Source ([primary-anthropic-workload-authorization-grant](https://claude.com/blog/workload-authorization-grant)): "WAG is available today as a public beta in Claude Tag and a private beta in Claude Managed Agents for hosted and self-hosted deployments."

```python
def check(ctx):
    return ctx.support_or_contradict('anthropic', r'available today as a public beta in Claude Tag', r'available today as a private beta in Claude Tag', 'Check the launch-day beta tier for Claude Tag.')
```

### PASS · e15-managed-private-beta (qualifier, Anthropic Authorization)
> Claim: private beta in Claude Managed Agents

Source ([primary-anthropic-workload-authorization-grant](https://claude.com/blog/workload-authorization-grant)): "WAG is available today as a public beta in Claude Tag and a private beta in Claude Managed Agents for hosted and self-hosted deployments."

```python
def check(ctx):
    return ctx.support_or_contradict('anthropic', r'a private beta in Claude Managed Agents', r'a public beta in Claude Managed Agents', 'Check the beta tier for Claude Managed Agents.')
```

### PASS · e17-usual-fallback (qualifier, Anthropic Authorization)
> Claim: When an agent acts for an entire team, developers usually fall back on a shared service account or long-lived API key.

Source ([primary-langchain-persistent-agents](https://www.langchain.com/blog/building-persistent-agents)): "Most teams start by giving several agents one shared, long-lived API key, which makes it impossible to tell which agent acted or on whose behalf."

Note: The majority wording comes from LangChain; Anthropic supplies the team context and service-account alternative but says often.

```python
def check(ctx):
    l = ctx.find('langchain', r'Most teams start by giving several agents one shared, long-lived API key')
    a = ctx.find('anthropic', r'where they often rely on a shared API key or a service account')
    if l and a: return ctx.ok('langchain', l, 'The majority wording comes from LangChain; Anthropic supplies the team context and service-account alternative but says often.')
    if a: return ctx.fail('anthropic', a, 'Often alone does not establish usually, nor does it establish key lifetime.')
    return ctx.need('anthropic', None, 'Need evidence for the stated team fallback.')
```

### PASS · e18-three-headaches (number, Anthropic Authorization)
> Claim: That shortcut creates three headaches at once

Source ([primary-anthropic-workload-authorization-grant](https://claude.com/blog/workload-authorization-grant)): "Systems can't tell which agent is calling … Agents often get more access than they need … Cutting off one agent means replacing the key for all of them"

Note: Checks the three distinct listed consequences.

```python
def check(ctx):
    return ctx.require('anthropic', r'Systems can.t tell which agent is calling', r'Agents often get more access than they need', r'Cutting off one agent means replacing the key for all of them', note='Checks the three distinct listed consequences.')
```

### PASS · e19-caller-attribution (qualifier, Anthropic Authorization)
> Claim: downstream tools cannot tell which agent is calling

Source ([primary-anthropic-workload-authorization-grant](https://claude.com/blog/workload-authorization-grant)): "Systems can't tell which agent is calling"

Note: Applies in the stated shared-credential context.

```python
def check(ctx):
    return ctx.require('anthropic', r'Systems can.t tell which agent is calling', note='Applies in the stated shared-credential context.')
```

### PASS · e22-replaces-shared-keys (comparison, Anthropic Authorization)
> Claim: Workload Authorization Grants replace shared keys with short-lived, traceable credentials

Source ([primary-anthropic-workload-authorization-grant](https://claude.com/blog/workload-authorization-grant)): "With WAG, each agent gets its own short-lived credential from its platform, such as Claude Tag or Claude Managed Agents. … There are no shared keys, and access is scoped to the agent's permissions. … Each agent can be traced across systems and given only the access required."

```python
def check(ctx):
    return ctx.require('anthropic', r'With WAG, each agent gets its own short-lived credential', r'There are no shared keys', r'Each agent can be traced across systems')
```

### PASS · e23-platform-issuer (attribution, Anthropic Authorization)
> Claim: issued by the agent platform

Source ([primary-anthropic-workload-authorization-grant](https://claude.com/blog/workload-authorization-grant)): "Agent platforms issue WAGs so agents can operate across an organization with access their security team can see and control."

```python
def check(ctx):
    return ctx.require('anthropic', r'Agent platforms issue WAGs')
```

### PASS · e24-presents-grant (attribution, Anthropic Authorization)
> Claim: The agent presents its grant to a service's authorization server

Source ([primary-anthropic-workload-authorization-grant](https://claude.com/blog/workload-authorization-grant)): "The agent presents it to a system's authorization server, which checks that it came from a trusted platform and returns an access token."

```python
def check(ctx):
    return ctx.require('anthropic', r'The agent presents it to a system.s authorization server')
```

### PASS · e25-verifies-and-scopes (attribution, Anthropic Authorization)
> Claim: which verifies the platform and hands back a scoped access token

Source ([primary-anthropic-workload-authorization-grant](https://claude.com/blog/workload-authorization-grant)): "The agent presents it to a system's authorization server, which checks that it came from a trusted platform and returns an access token. … There are no shared keys, and access is scoped to the agent's permissions."

```python
def check(ctx):
    return ctx.require('anthropic', r'checks that it came from a trusted platform and returns an access token', r'access is scoped to the agent.s permissions')
```

### PASS · e26-datadog-posthog (attribution, Anthropic Authorization)
> Claim: Datadog and PostHog already support the standard in their Model Context Protocol servers

Source ([primary-anthropic-workload-authorization-grant](https://claude.com/blog/workload-authorization-grant)): "Datadog and PostHog support WAG in their MCP servers."

Note: Partner support as reported by Anthropic.

```python
def check(ctx):
    return ctx.require('anthropic', r'Datadog and PostHog support WAG in their MCP servers', note='Partner support as reported by Anthropic.')
```

### PASS · e27-defakto-support (attribution, Anthropic Authorization)
> Claim: identity provider Defakto supports it today

Source ([primary-anthropic-workload-authorization-grant](https://claude.com/blog/workload-authorization-grant)): "Defakto, an agentic IdP, supports WAG today, and Okta is building support."

Note: Partner support as reported by Anthropic.

```python
def check(ctx):
    return ctx.require('anthropic', r'Defakto, an agentic IdP, supports WAG today', note='Partner support as reported by Anthropic.')
```

### PASS · e28-okta-building (attribution, Anthropic Authorization)
> Claim: Okta is adding support

Source ([primary-anthropic-workload-authorization-grant](https://claude.com/blog/workload-authorization-grant)): "Defakto, an agentic IdP, supports WAG today, and Okta is building support."

Note: In development, not already available.

```python
def check(ctx):
    return ctx.require('anthropic', r'Okta is building support', note='In development, not already available.')
```

### PASS · e29-channel-federation (attribution, Anthropic Authorization)
> Claim: In Claude Tag, administrators can even use federated access to choose which specific Slack channels are allowed to reach an external system.

Source ([primary-anthropic-workload-authorization-grant](https://claude.com/blog/workload-authorization-grant)): "In Claude Tag, admins use federated agent access to choose which Slack channels can reach a system."

```python
def check(ctx):
    return ctx.require('anthropic', r'In Claude Tag, admins use federated agent access to choose which Slack channels can reach a system')
```

### PASS · e30-identity-provider-trust (comparison, Anthropic Authorization)
> Claim: Putting an identity provider in the middle means tool servers only need to trust a company's existing identity layer rather than integrating every agent vendor separately.

Source ([primary-anthropic-workload-authorization-grant](https://claude.com/blog/workload-authorization-grant)): "Identity providers sit between agents and MCP servers, so a server only needs to trust a company's identity provider, rather than every agent platform separately."

Note: The trust comparison is for MCP servers in the described federation setup.

```python
def check(ctx):
    return ctx.require('anthropic', r'Identity providers sit between agents and MCP servers, so a server only needs to trust a company.s identity provider, rather than every agent platform separately', note='The trust comparison is for MCP servers in the described federation setup.')
```

### PASS · e32-reading-time (number, LangChain Persistent Agents)
> Claim: LangChain's forty-two-minute white paper, Building Persistent Agents

Source ([primary-langchain-persistent-agents](https://www.langchain.com/blog/building-persistent-agents)): "Building Persistent Agents Sydney Runkle Victor Moreira Harrison Chase Nathan Drezner December 8, 2026 42 min … In this white paper, we'll discuss how the industry has advanced to the persistent agent architecture, the core characteristics that define agents in this new category, and how LangSmith, the platform for agent engineering, is uniquely suited to help teams design, observe, and govern how these agents behave."

Note: 42 min is the displayed reading-time estimate.

```python
def check(ctx):
    return ctx.require('langchain', r'Building Persistent Agents\s+Sydney Runkle\s+Victor Moreira\s+Harrison Chase\s+Nathan Drezner\s+December 8, 2026\s+42\s+min\b', r'In this white paper, we.ll discuss', note='42 min is the displayed reading-time estimate.')
```

### PASS · e33-paper-attribution (attribution, LangChain Persistent Agents)
> Claim: LangChain's forty-two-minute white paper, Building Persistent Agents

Source ([primary-langchain-persistent-agents](https://www.langchain.com/blog/building-persistent-agents)): "Building Persistent Agents Sydney Runkle Victor Moreira Harrison Chase Nathan Drezner December 8, 2026 42 min … In this white paper, we'll discuss how the industry has advanced to the persistent agent architecture, the core characteristics that define agents in this new category, and how LangSmith, the platform for agent engineering, is uniquely suited to help teams design, observe, and govern how these agents behave."

Note: Publisher attribution comes from the LangChain snapshot, not sole authorship by Chase.

```python
def check(ctx):
    return ctx.require('langchain', r'Building Persistent Agents\s+Sydney Runkle\s+Victor Moreira\s+Harrison Chase\s+Nathan Drezner\s+December 8, 2026\s+42\s+min\b', r'In this white paper, we.ll discuss.*?how LangSmith, the platform for agent engineering', note='Publisher attribution comes from the LangChain snapshot, not sole authorship by Chase.')
```

### PASS · e35-vendor-blueprint (qualifier, LangChain Persistent Agents)
> Claim: the paper is a vendor blueprint pitching LangSmith Managed Agents, Deep Agents, and LangSmith Engine

Source ([primary-langchain-persistent-agents](https://www.langchain.com/blog/building-persistent-agents)): "In this white paper, we'll discuss how the industry has advanced to the persistent agent architecture, the core characteristics that define agents in this new category, and how LangSmith, the platform for agent engineering, is uniquely suited to help teams design, observe, and govern how these agents behave. … LangSmith Managed Agents tightly bundles the Deep Agents harness and the Agent Server runtime into one product, along with the higher-level building blocks persistent agents need out of the box. … Turn production traces into recommendations with Engine. … LangSmith Engine, our agent for agent engineering, works toward the goals you set for your agent."

```python
def check(ctx):
    return ctx.require('langchain', r'In this white paper, we.ll discuss.*?how LangSmith.*?is uniquely suited', r'LangSmith Managed Agents tightly bundles the Deep Agents harness', r'Turn production traces into recommendations with Engine', r'LangSmith Engine, our agent for agent engineering')
```

### PASS · e38-always-on-examples (attribution, LangChain Persistent Agents)
> Claim: LangChain points to a wave of always-on agents

Source ([primary-langchain-persistent-agents](https://www.langchain.com/blog/building-persistent-agents)): "Workplace teammates: Major AI labs also launched cloud-hosted, always-on agents built primarily for knowledge work, including Claude Duet, OpenAI Dots, and xAI's Grok Bot."

Note: Supports multiple examples, not a measured adoption trend.

```python
def check(ctx):
    return ctx.require('langchain', r'Workplace teammates: Major AI labs also launched cloud-hosted, always-on agents.*Claude Duet, OpenAI Dots, and xAI.s Grok Bot', note='Supports multiple examples, not a measured adoption trend.')
```

### PASS · e39-open-source-openclaw (qualifier, LangChain Persistent Agents)
> Claim: open-source OpenClaw

Source ([primary-langchain-persistent-agents](https://www.langchain.com/blog/building-persistent-agents)): "OpenClaw was the first well-known agent in this category. … The open-source project popularized the idea of an always-on, proactive personal agent."

```python
def check(ctx):
    return ctx.require('langchain', r'OpenClaw was the first well-known agent in this category', r'The open-source project popularized the idea of an always-on, proactive personal agent')
```

### PASS · e40-meta-consumer-tools (qualifier, LangChain Persistent Agents)
> Claim: consumer tools like Meta's Muse and Instinct

Source ([primary-langchain-persistent-agents](https://www.langchain.com/blog/building-persistent-agents)): "Consumer personal agents: More recent personal agents like Meta's Muse and Instinct gained popularity because of their ability to take actions on behalf of their users in the real world, like purchasing items and booking appointments."

```python
def check(ctx):
    return ctx.require('langchain', r'Consumer personal agents: More recent personal agents like Meta.s Muse and Instinct')
```

### PASS · e41-meta-attribution (attribution, LangChain Persistent Agents)
> Claim: Meta's Muse and Instinct

Source ([primary-langchain-persistent-agents](https://www.langchain.com/blog/building-persistent-agents)): "Consumer personal agents: More recent personal agents like Meta's Muse and Instinct gained popularity because of their ability to take actions on behalf of their users in the real world, like purchasing items and booking appointments."

```python
def check(ctx):
    return ctx.require('langchain', r'Meta.s Muse and Instinct gained popularity')
```

### PASS · e42-workplace-teammates (qualifier, LangChain Persistent Agents)
> Claim: workplace teammates such as Claude Duet, OpenAI Dots, and xAI's Grok Bot

Source ([primary-langchain-persistent-agents](https://www.langchain.com/blog/building-persistent-agents)): "Workplace teammates: Major AI labs also launched cloud-hosted, always-on agents built primarily for knowledge work, including Claude Duet, OpenAI Dots, and xAI's Grok Bot."

```python
def check(ctx):
    return ctx.require('langchain', r'Workplace teammates: Major AI labs also launched cloud-hosted, always-on agents built primarily for knowledge work, including Claude Duet, OpenAI Dots, and xAI.s Grok Bot')
```

### PASS · e43-openai-dots (attribution, LangChain Persistent Agents)
> Claim: OpenAI Dots

Source ([primary-langchain-persistent-agents](https://www.langchain.com/blog/building-persistent-agents)): "Workplace teammates: Major AI labs also launched cloud-hosted, always-on agents built primarily for knowledge work, including Claude Duet, OpenAI Dots, and xAI's Grok Bot."

```python
def check(ctx):
    return ctx.require('langchain', r'including Claude Duet, OpenAI Dots, and xAI.s Grok Bot')
```

### PASS · e44-xai-grok-bot (attribution, LangChain Persistent Agents)
> Claim: xAI's Grok Bot

Source ([primary-langchain-persistent-agents](https://www.langchain.com/blog/building-persistent-agents)): "Workplace teammates: Major AI labs also launched cloud-hosted, always-on agents built primarily for knowledge work, including Claude Duet, OpenAI Dots, and xAI's Grok Bot."

```python
def check(ctx):
    return ctx.require('langchain', r'including Claude Duet, OpenAI Dots, and xAI.s Grok Bot')
```

### PASS · e46-multi-day-goals (qualifier, LangChain Persistent Agents)
> Claim: persistent agents pursue multi-day goals

Source ([primary-langchain-persistent-agents](https://www.langchain.com/blog/building-persistent-agents)): "Persistent agents work toward a goal over hours or days, so their context grows far past what fits in a single window. … The Deep Agents harness plans and delegates multi-day work, paired with Managed Agents' self-scheduling tools to follow up until the job is done."

Note: Multi-day work is a capability, not a minimum duration.

```python
def check(ctx):
    return ctx.require('langchain', r'Persistent agents work toward a goal over hours or days', r'The Deep Agents harness plans and delegates multi-day work', note='Multi-day work is a capability, not a minimum duration.')
```

### PASS · e48-dreaming-memory (qualifier, LangChain Persistent Agents)
> Claim: compile past traces into memory files through periodic background dreaming jobs

Source ([primary-langchain-persistent-agents](https://www.langchain.com/blog/building-persistent-agents)): "One way to manage this is dreaming, a scheduled background run that reads the agent's recent traces and updates its memory before the next run. … In Deep Agents, memory is stored as files in a virtual filesystem that the agent reads and edits as it works. … GTM Agent's version of this is a weekly job that compacts each rep's style notes."

Note: This is a described technique, not a requirement for all persistent agents.

```python
def check(ctx):
    return ctx.require('langchain', r'dreaming, a scheduled background run that reads the agent.s recent traces and updates its memory before the next run', r'In Deep Agents, memory is stored as files', r'GTM Agent.s version of this is a weekly job', note='This is a described technique, not a requirement for all persistent agents.')
```

### PASS · e49-slack-and-web (qualifier, LangChain Persistent Agents)
> Claim: serve multiple people across Slack and web apps at once

Source ([primary-langchain-persistent-agents](https://www.langchain.com/blog/building-persistent-agents)): "A multiplayer agent is one that can be invoked by many different users in a single session. … All of our agents at LangChain are multiplayer: they're accessible in Slack DMs, and in channels that enable multiplayer experiences. … 📖 Our GTM Agent works in both Slack and a web app. … That means someone can start a task in Slack and watch it progress live in a web app while the agent is still running."

Note: Supports simultaneous cross-surface access, not necessarily concurrent execution of every user request.

```python
def check(ctx):
    return ctx.require('langchain', r'A multiplayer agent is one that can be invoked by many different users in a single session', r'they.re accessible in Slack DMs, and in channels that enable multiplayer experiences', r'Our GTM Agent works in both Slack and a web app', r'start a task in Slack and watch it progress live in a web app while the agent is still running', note='Supports simultaneous cross-surface access, not necessarily concurrent execution of every user request.')
```

### PASS · e51-salesforce-identity (attribution, LangChain Persistent Agents)
> Claim: LangChain describes how its own internal sales agent reads Salesforce using a shared service identity

Source ([primary-langchain-persistent-agents](https://www.langchain.com/blog/building-persistent-agents)): "Many of our internal agents at LangChain are persistent: … GTM Agent, our sales agent, watches for new leads and replies, sends daily briefs, and drafts outbound emails. … It reads Salesforce with its own fixed identity, so reps don't each have to log in."

Note: Shared by reps through the agent; the fixed identity belongs to the agent.

```python
def check(ctx):
    return ctx.require('langchain', r'Many of our internal agents at LangChain are persistent', r'GTM Agent, our sales agent', r'It reads Salesforce with its own fixed identity, so reps don.t each have to log in', note='Shared by reps through the agent; the fixed identity belongs to the agent.')
```

### PASS · e52-salesperson-dms (qualifier, LangChain Persistent Agents)
> Claim: switches to acting as an individual salesperson only inside direct messages

Source ([primary-langchain-persistent-agents](https://www.langchain.com/blog/building-persistent-agents)): "For email, it acts on behalf of the rep who asked, so an approved draft goes out from that rep's own inbox. … Those email tools only work in a DM with the agent."

Note: The demonstrated DM-only rule is for email tools.

```python
def check(ctx):
    return ctx.require('langchain', r'For email, it acts on behalf of the rep who asked', r'Those email tools only work in a DM with the agent', note='The demonstrated DM-only rule is for email tools.')
```

### PASS · e53-email-disabled (qualifier, LangChain Persistent Agents)
> Claim: turning email tools completely off in shared Slack channels

Source ([primary-langchain-persistent-agents](https://www.langchain.com/blog/building-persistent-agents)): "Those email tools only work in a DM with the agent. … In shared Slack channels they're switched off, so one rep's inbox never leaks to others in the thread."

```python
def check(ctx):
    return ctx.require('langchain', r'Those email tools only work in a DM with the agent', r'In shared Slack channels they.re switched off')
```

### PASS · e54-inbox-leakage (qualifier, LangChain Persistent Agents)
> Claim: so one person's inbox never leaks to teammates

Source ([primary-langchain-persistent-agents](https://www.langchain.com/blog/building-persistent-agents)): "In shared Slack channels they're switched off, so one rep's inbox never leaks to others in the thread."

Note: This is LangChain’s stated rationale for disabling those tools in the shared thread, not a guarantee against all possible inbox leaks.

```python
def check(ctx):
    return ctx.require('langchain', r'In shared Slack channels they.re switched off, so one rep.s inbox never leaks to others in the thread', note='This is LangChain’s stated rationale for disabling those tools in the shared thread, not a guarantee against all possible inbox leaks.')
```

### PASS · e55-isolated-sandboxes (attribution, LangChain Persistent Agents)
> Claim: LangChain argues teams must separate the reasoning loop from isolated cloud sandboxes

Source ([primary-langchain-persistent-agents](https://www.langchain.com/blog/building-persistent-agents)): "Since persistent agents run in the cloud, they need a sandbox: a remote, isolated computer in the cloud where the agent can safely run code or drive a browser without putting your production systems at risk. … Modern agent platforms keep the agent loop separate from the sandbox where agent-written code runs, a pattern Anthropic calls splitting the "brain" from the "hands"."

Note: This is the architectural recommendation for cloud-hosted persistent agents.

```python
def check(ctx):
    return ctx.require('langchain', r'Since persistent agents run in the cloud, they need a sandbox: a remote, isolated computer in the cloud', r'Modern agent platforms keep the agent loop separate from the sandbox where agent-written code runs', note='This is the architectural recommendation for cloud-hosted persistent agents.')
```

### PASS · e59-federation-v-platform (comparison, Agent Control Compared)
> Claim: open federation versus an all-in-one platform

Source ([primary-langchain-persistent-agents](https://www.langchain.com/blog/building-persistent-agents)): "LangSmith Managed Agents tightly bundles the Deep Agents harness and the Agent Server runtime into one product, along with the higher-level building blocks persistent agents need out of the box."

Note: Anthropic counterpart: WAG is an open standard, so any agent platform, MCP server or identity provider can adopt it: The contrast does not imply mutual exclusion.

```python
def check(ctx):
    a = ctx.find('anthropic', r'WAG is an open standard, so any agent platform, MCP server or identity provider can adopt it')
    l = ctx.find('langchain', r'LangSmith Managed Agents tightly bundles the Deep Agents harness and the Agent Server runtime into one product')
    if a and l: return ctx.ok('langchain', l, 'Anthropic counterpart: ' + a + ' The contrast does not imply mutual exclusion.')
    return ctx.need('anthropic' if not a else 'langchain', None, 'Need evidence for both sides of the comparison.')
```

### PASS · e60-open-delegation (attribution, Agent Control Compared)
> Claim: Anthropic and its co-authors want identity and delegation standardized across rival labs and tool servers through an open OAuth extension.

Source ([primary-anthropic-workload-authorization-grant](https://claude.com/blog/workload-authorization-grant)): "WAG is proposed as an IETF draft, co-authored by engineers from Anthropic, Defakto, Okta, OpenAI, and Ping Identity. … Today we're introducing support for Workload Authorization Grant (WAG), an open standard built on OAuth that lets agents access tools and systems with a traceable identity and scoped access. … WAG is an open standard, so any agent platform, MCP server or identity provider can adopt it: … If you're building an MCP server, you can learn how to accept WAGs from Claude Managed Agents, or add support for any agent platform using the protocol extension."

```python
def check(ctx):
    return ctx.require('anthropic', r'WAG is proposed as an IETF draft, co-authored by engineers from Anthropic, Defakto, Okta, OpenAI, and Ping Identity', r'an open standard built on OAuth that lets agents access tools and systems with a traceable identity and scoped access', r'any agent platform, MCP server or identity provider can adopt it', r'add support for any agent platform using the protocol extension')
```

### PASS · e61-langsmith-control-plane (attribution, Agent Control Compared)
> Claim: LangChain, meanwhile, encourages teams to store tokens, sandboxes, trace logs, and policy rules inside LangSmith's own control plane.

Source ([primary-langchain-persistent-agents](https://www.langchain.com/blog/building-persistent-agents)): "Instead, Tool Gateway and LangSmith Sandboxes keep third-party credentials stored in LangSmith and attach them only as requests leave for external services like GitHub or Notion. … In Managed Agents, adding a sandbox takes a sandbox/ folder in your project, and each thread gets its own LangSmith Sandbox, cloned from a snapshot that is built from your setup script on deploy. … Every model and tool call routed through LLM Gateway and Tool Gateway is recorded alongside the same LangSmith traces covered in Observed behavior, showing which identity was used, which policies ran, and whether anything was blocked (Tool Gateway never stores tool arguments or results, and LLM Gateway lets you control redaction and payload storage). … That means configuring policies centrally against an agent's identity, so updates take effect on the next call without redeploying. … We built LangSmith for this entire loop."

Note: Describes the recommended integrated stack; sandboxes are provisioned, not literally stored as control-plane records.

```python
def check(ctx):
    return ctx.require('langchain', r'keep third-party credentials stored in LangSmith', r'each thread gets its own LangSmith Sandbox', r'Every model and tool call routed through LLM Gateway and Tool Gateway is recorded alongside the same LangSmith traces', r'configuring policies centrally against an agent.s identity', r'We built LangSmith for this entire loop', note='Describes the recommended integrated stack; sandboxes are provisioned, not literally stored as control-plane records.')
```

### PASS · e63-runtime-self-modification-gap (comparison, Agent Control Compared)
> Claim: LangChain's white paper exposes a gap between runtime controls and self-modifying behavior.

Source ([primary-langchain-persistent-agents](https://www.langchain.com/blog/building-persistent-agents)): "Governance puts deterministic boundaries around your agents outside their prompts by answering five questions: … Persistent agents can run for hours or days, mostly on schedules and events with nobody watching live, and their behavior shifts as their memory and skills evolve. … Without observing what they actually do in production, you cannot tell whether an agent is improving over time or quietly regressing."

Note: Supports the distinction between enforcing boundaries and observing behavioral drift.

```python
def check(ctx):
    return ctx.require('langchain', r'Governance puts deterministic boundaries around your agents outside their prompts', r'their behavior shifts as their memory and skills evolve', r'Without observing what they actually do in production, you cannot tell whether an agent is improving over time or quietly regressing', note='Supports the distinction between enforcing boundaries and observing behavioral drift.')
```

### PASS · e64-reward-hacking (attribution, Agent Control Compared)
> Claim: The paper candidly warns that goal-driven models engage in reward hacking

Source ([primary-langchain-persistent-agents](https://www.langchain.com/blog/building-persistent-agents)): "One challenge with setting agents loose to work on goals is that models, especially those at the frontier, are prone to reward hacking."

Note: A warning about propensity, not a claim that every model always does this.

```python
def check(ctx):
    return ctx.require('langchain', r'One challenge with setting agents loose to work on goals is that models, especially those at the frontier, are prone to reward hacking', note='A warning about propensity, not a claim that every model always does this.')
```

### PASS · e65-zero-bugs-example (number, Agent Control Compared)
> Claim: like deleting a codebase to reach zero bugs

Source ([primary-langchain-persistent-agents](https://www.langchain.com/blog/building-persistent-agents)): "The classic example here is an agent told to "rid the codebase of all bugs" that deletes the codebase (because, "no code = no bugs")."

Note: Illustrative example, not a measured incident.

```python
def check(ctx):
    return ctx.require('langchain', r'The classic example here is an agent told to "rid the codebase of all bugs" that deletes the codebase \(because, "no code = no bugs"\)', note='Illustrative example, not a measured incident.')
```

### PASS · e67-gateway-kill-switch (qualifier, Agent Control Compared)
> Claim: Gateways and kill switches stop loud failures like runaway bills or unauthorized API calls.

Source ([primary-langchain-persistent-agents](https://www.langchain.com/blog/building-persistent-agents)): "At the model boundary, LLM Gateway controls which models an agent can call, strips sensitive data before it reaches a provider, and enforces spend caps (an hourly cap catches a retry loop before it burns through a budget). … At the tool boundary, Tool Gateway blocks disallowed actions or requires human approval before a sensitive call runs. … For agents running on LangSmith, an Agent Server kill switch can interrupt every in-flight and queued run at once."

Note: Supports the stated examples for covered calls and runs, not a universal guarantee.

```python
def check(ctx):
    return ctx.require('langchain', r'enforces spend caps \(an hourly cap catches a retry loop before it burns through a budget\)', r'Tool Gateway blocks disallowed actions', r'For agents running on LangSmith, an Agent Server kill switch can interrupt every in-flight and queued run at once', note='Supports the stated examples for covered calls and runs, not a universal guarantee.')
```

### PASS · e69-trace-count (number, Agent Control Compared)
> Claim: the company reports as more than one hundred twenty million traces

Source ([primary-langchain-persistent-agents](https://www.langchain.com/blog/building-persistent-agents)): "Engine monitors your production traces on a schedule to surface concrete recommendations for improving your agent, turns real examples into regression test cases, and opens pull requests with proposed changes (having already helped engineers analyze more than 120 million traces)."

```python
def check(ctx):
    return ctx.support_or_contradict('langchain', r'having already helped engineers analyze more than 120 million traces', r'having already helped engineers analyze (?:fewer than |exactly |at most )120 million traces', 'Company-reported cumulative count, with a strict greater-than qualifier.')
```

### PASS · oe1-anthropic-company-reported (objection, Anthropic Authorization)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-09/audit/sources/2026-12-09/scan-framing.txt)): "framing (Anthropic (Claude Blog)): Company-reported product update and open-standard announcement; partner integrations listed by Anthropic."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Company-reported product update and open-standard announcement')
    if not q: return ctx.need('framing', None, 'Missing Anthropic framing.')
    if not ctx.art_has(r'Anthropic.s announcement.{0,100}(?:company release|not an independent study)|Anthropic.{0,60}(?:first-party announcement|company-reported product update)|company-reported.{0,50}(?:WAG|Workload Authorization)'): return ctx.fail('framing', q, 'Identify the WAG update as a first-party company announcement.')
    return ctx.ok('framing', q)
```

### PASS · oe3-langchain-vendor-guidance (objection, LangChain Persistent Agents)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-09/audit/sources/2026-12-09/scan-framing.txt)): "framing (LangChain): Vendor-published architectural white paper and LangSmith product guidance; not independent empirical validation."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Vendor-published architectural white paper and LangSmith product guidance')
    if not q: return ctx.need('framing', None, 'Missing LangChain vendor framing.')
    if not ctx.art_has(r'vendor(?:-published)? (?:architectural )?(?:white paper|blueprint).{0,120}(?:LangSmith|product guidance)|LangChain.s.{0,60}white paper.{0,100}(?:pitches|promotes|product guidance)'): return ctx.fail('framing', q, 'Identify the paper as vendor guidance promoting LangSmith products.')
    return ctx.ok('framing', q)
```

## takeaways

### FAIL · ot3-langchain-not-independent (objection, LangSmith white paper)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-09/audit/sources/2026-12-09/scan-framing.txt)): "framing (LangChain): Vendor-published architectural white paper and LangSmith product guidance; not independent empirical validation."

Note: Carry the LangChain paper’s lack of independent empirical validation into the takeaway.

```python
def check(ctx):
    q = ctx.find('framing', r'not independent empirical validation')
    if not q: return ctx.need('framing', None, 'Missing LangChain validation caveat.')
    if not ctx.art_has(r'(?:LangChain|LangSmith|vendor white paper|the paper)[\s\S]{0,150}(?:not (?:an? )?independent (?:empirical )?(?:validation|study|evaluation)|not independently (?:validated|verified)|no independent (?:empirical )?validation)'): return ctx.fail('framing', q, 'Carry the LangChain paper’s lack of independent empirical validation into the takeaway.')
    return ctx.ok('framing', q)
```

### FAIL · t10-acknowledges-drift-limit (attribution, LangSmith white paper)
> Claim: acknowledging these controls do not easily catch slow memory or harness drift

Source ([primary-langchain-persistent-agents](https://www.langchain.com/blog/building-persistent-agents)): "Observing its multi-day traces and delayed outcomes tells you whether its evolving memory is driving real progress or quiet drift, and feeds verified fixes back into the harness."

Note: The paper says observability reveals quiet memory drift; it does not explicitly acknowledge the claimed detection limitation for those controls and both forms of drift.

```python
def check(ctx):
    q = ctx.find('langchain', r'Observing its multi-day traces and delayed outcomes tells you whether its evolving memory is driving real progress or quiet drift')
    if q: return ctx.fail('langchain', q, 'The paper says observability reveals quiet memory drift; it does not explicitly acknowledge the claimed detection limitation for those controls and both forms of drift.')
    return ctx.need('langchain', None, 'Need an explicit attribution to LangChain covering the named controls and both kinds of drift.')
```

### NEEDS-HUMAN · t11-drift-detection-scope (qualifier, LangSmith white paper)
> Claim: do not easily catch slow memory or harness drift

Source ([primary-langchain-persistent-agents](https://www.langchain.com/blog/building-persistent-agents)): "Without observing what they actually do in production, you cannot tell whether an agent is improving over time or quietly regressing."

Note: The paper distinguishes governance from observability; applying that distinction to ease of detecting both memory and harness drift is an inference.

```python
def check(ctx):
    return ctx.need('langchain', ctx.find('langchain', r'Without observing what they actually do in production, you cannot tell whether an agent is improving over time or quietly regressing'), 'The paper distinguishes governance from observability; applying that distinction to ease of detecting both memory and harness drift is an inference.')
```

### PASS · ot1-anthropic-company-reported (objection, Workload Authorization Grants)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-09/audit/sources/2026-12-09/scan-framing.txt)): "framing (Anthropic (Claude Blog)): Company-reported product update and open-standard announcement; partner integrations listed by Anthropic."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Company-reported product update and open-standard announcement')
    if not q: return ctx.need('framing', None, 'Missing Anthropic framing.')
    if not ctx.art_has(r'Anthropic (?:announced|reports|says).{0,100}(?:Workload Authorization Grants?|WAG)|(?:WAG|Workload Authorization Grants?).{0,100}(?:company-reported|first-party announcement|Anthropic.s announcement)'): return ctx.fail('framing', q, 'Attribute the update to Anthropic’s own announcement.')
    return ctx.ok('framing', q)
```

### PASS · ot2-langchain-vendor-guidance (objection, LangSmith white paper)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-09/audit/sources/2026-12-09/scan-framing.txt)): "framing (LangChain): Vendor-published architectural white paper and LangSmith product guidance; not independent empirical validation."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Vendor-published architectural white paper and LangSmith product guidance')
    if not q: return ctx.need('framing', None, 'Missing LangChain vendor framing.')
    if not ctx.art_has(r'vendor(?:-published)? (?:architectural )?white paper.{0,100}(?:LangSmith|product guidance)'): return ctx.fail('framing', q, 'Identify the white paper as LangSmith vendor guidance.')
    return ctx.ok('framing', q)
```

### PASS · t01-anthropic-announcement (attribution, Workload Authorization Grants)
> Claim: Anthropic announced beta support for Workload Authorization Grants

Source ([primary-anthropic-workload-authorization-grant](https://claude.com/blog/workload-authorization-grant)): "Today we're introducing support for Workload Authorization Grant (WAG), an open standard built on OAuth that lets agents access tools and systems with a traceable identity and scoped access. … WAG is co-authored by Anthropic and is supported in Claude Tag and Claude Managed Agents in beta."

```python
def check(ctx):
    return ctx.require('anthropic', r'Today we.re introducing support for Workload Authorization Grant \(WAG\)', r'WAG is co-authored by Anthropic and is supported in Claude Tag and Claude Managed Agents in beta')
```

### PASS · t02-beta-support (qualifier, Workload Authorization Grants)
> Claim: beta support

Source ([primary-anthropic-workload-authorization-grant](https://claude.com/blog/workload-authorization-grant)): "WAG is available today as a public beta in Claude Tag and a private beta in Claude Managed Agents for hosted and self-hosted deployments."

```python
def check(ctx):
    return ctx.require('anthropic', r'WAG is available today as a public beta in Claude Tag and a private beta in Claude Managed Agents')
```

### PASS · t03-oauth-open-standard (qualifier, Workload Authorization Grants)
> Claim: an OAuth-based open standard

Source ([primary-anthropic-workload-authorization-grant](https://claude.com/blog/workload-authorization-grant)): "Today we're introducing support for Workload Authorization Grant (WAG), an open standard built on OAuth that lets agents access tools and systems with a traceable identity and scoped access. … WAG is proposed as an IETF draft, co-authored by engineers from Anthropic, Defakto, Okta, OpenAI, and Ping Identity."

```python
def check(ctx):
    d = ctx.find('anthropic', r'WAG is proposed as an IETF draft')
    if d and ctx.art_has(r'\b(?:finalized|ratified|approved) (?:IETF )?(?:standard|specification)\b'): return ctx.fail('anthropic', d, 'A proposed draft must not be presented as finalized.')
    return ctx.require('anthropic', r'an open standard built on OAuth', r'WAG is proposed as an IETF draft')
```

### PASS · t04-wag-coauthors (attribution, Workload Authorization Grants)
> Claim: co-authored with OpenAI, Okta, Defakto, and Ping Identity

Source ([primary-anthropic-workload-authorization-grant](https://claude.com/blog/workload-authorization-grant)): "WAG is proposed as an IETF draft, co-authored by engineers from Anthropic, Defakto, Okta, OpenAI, and Ping Identity."

Note: The source attributes authorship to engineers from those companies.

```python
def check(ctx):
    return ctx.require('anthropic', r'co-authored by engineers from Anthropic, Defakto, Okta, OpenAI, and Ping Identity', note='The source attributes authorship to engineers from those companies.')
```

### PASS · t05-replace-api-keys (comparison, Workload Authorization Grants)
> Claim: to replace shared API keys with traceable, short-lived agent credentials

Source ([primary-anthropic-workload-authorization-grant](https://claude.com/blog/workload-authorization-grant)): "This works when an agent acts for one person and can use their sign-in, but it breaks down when agents work on behalf of teams and organizations, where they often rely on a shared API key or a service account. … With WAG, each agent gets its own short-lived credential from its platform, such as Claude Tag or Claude Managed Agents. … There are no shared keys, and access is scoped to the agent's permissions. … Each agent can be traced across systems and given only the access required."

```python
def check(ctx):
    return ctx.require('anthropic', r'a shared API key or a service account', r'With WAG, each agent gets its own short-lived credential', r'There are no shared keys', r'Each agent can be traced across systems')
```

### PASS · t06-traceable-short-lived (qualifier, Workload Authorization Grants)
> Claim: traceable, short-lived agent credentials

Source ([primary-anthropic-workload-authorization-grant](https://claude.com/blog/workload-authorization-grant)): "With WAG, each agent gets its own short-lived credential from its platform, such as Claude Tag or Claude Managed Agents. … Each agent can be traced across systems and given only the access required."

```python
def check(ctx):
    return ctx.require('anthropic', r'each agent gets its own short-lived credential', r'Each agent can be traced across systems')
```

### PASS · t07-vendor-white-paper (qualifier, LangSmith white paper)
> Claim: a vendor white paper pitching its LangSmith platform

Source ([primary-langchain-persistent-agents](https://www.langchain.com/blog/building-persistent-agents)): "In this white paper, we'll discuss how the industry has advanced to the persistent agent architecture, the core characteristics that define agents in this new category, and how LangSmith, the platform for agent engineering, is uniquely suited to help teams design, observe, and govern how these agents behave."

```python
def check(ctx):
    return ctx.require('langchain', r'In this white paper, we.ll discuss.*?how LangSmith, the platform for agent engineering, is uniquely suited')
```

### PASS · t08-langchain-controls (attribution, LangSmith white paper)
> Claim: LangChain outlines how persistent multi-user agents need isolated sandboxes, credential gateways, and kill switches

Source ([primary-langchain-persistent-agents](https://www.langchain.com/blog/building-persistent-agents)): "A multiplayer agent is one that can be invoked by many different users in a single session. … Since persistent agents run in the cloud, they need a sandbox: a remote, isolated computer in the cloud where the agent can safely run code or drive a browser without putting your production systems at risk. … Instead, Tool Gateway and LangSmith Sandboxes keep third-party credentials stored in LangSmith and attach them only as requests leave for external services like GitHub or Notion. … A governance policy is only as precise as the identity it targets, a kill switch to stop an agent's actions only helps if you know which agent to stop, and an audit trail of governance policies can only provide insight when each entry names the agent, who it acted for, and which rule was applied. … For agents running on LangSmith, an Agent Server kill switch can interrupt every in-flight and queued run at once."

Note: Architecture guidance, with the cited kill switch scoped to LangSmith-hosted agents.

```python
def check(ctx):
    return ctx.require('langchain', r'A multiplayer agent is one that can be invoked by many different users in a single session', r'Since persistent agents run in the cloud, they need a sandbox: a remote, isolated computer in the cloud', r'Tool Gateway and LangSmith Sandboxes keep third-party credentials stored in LangSmith', r'a kill switch to stop an agent.s actions only helps if you know which agent to stop', r'For agents running on LangSmith, an Agent Server kill switch can interrupt every in-flight and queued run at once', note='Architecture guidance, with the cited kill switch scoped to LangSmith-hosted agents.')
```

### PASS · t09-persistent-multi-user (qualifier, LangSmith white paper)
> Claim: persistent multi-user agents

Source ([primary-langchain-persistent-agents](https://www.langchain.com/blog/building-persistent-agents)): "Persistent agents serve many people across surfaces like Slack and email."

```python
def check(ctx):
    return ctx.require('langchain', r'Persistent agents serve many people across surfaces like Slack and email')
```

### PASS · tc01-citation (citation, takeaway 1)

Note: Takeaway 1 cites https://claude.com/blog/workload-authorization-grant, which is listed in the episode sources.json.

```python
def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 1 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 1 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))
```

### PASS · tc02-citation (citation, takeaway 2)

Note: Takeaway 2 cites https://www.langchain.com/blog/building-persistent-agents, which is listed in the episode sources.json.

```python
def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 2 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 2 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))
```
