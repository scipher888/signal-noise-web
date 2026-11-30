# Executable audit, Daily State of AI 2026-11-30

Each claim is tested by a deterministic Python check against snapshotted source texts and X posts. PASS = the source sentence quoted supports the claim; FAIL = the source contradicts it or a required caveat is missing; NEEDS-HUMAN = opinion or not decidable by string/number match.

| artifact | PASS | FAIL | NEEDS-HUMAN | ERROR |
|---|---|---|---|---|
| episode | 58 | 10 | 19 | 0 |
| takeaways | 20 | 7 | 1 | 0 |

## Sources
- `primary-qwen-audio-3-1-live-duplex`: [Qwen-Audio-3.1-Live - QwenCloud](https://qwencloud.com/models/qwen-audio-3.1-live?region=ap-southeast-1) (sha256 630ecd8e6495…)
- `x-alibaba_qwen`: [X post by @Alibaba_Qwen (Qwen)](https://x.com/Alibaba_Qwen/status/2127335657353969688) (sha256 90f8c40cbf31…)
- `primary-bottega-app-state-agent-runtime`: [GitHub - botiverse/bottega](https://github.com/botiverse/bottega) (sha256 67d95bffca64…)
- `x-istdrc`: [X post by @istdrc (stdrc)](https://x.com/istdrc/status/2127073104988156288) (sha256 ca6b70e07ed8…)
- `primary-selune-v0-2-dreamscape-memory`: [Release Selûne v0.2.0 — Morning Reverie](https://github.com/CharlesHoskinson/selune/releases/tag/v0.2.0) (sha256 be330b0fe789…)
- `x-iohk_charles`: [X post by @IOHK_Charles (Charles Hoskinson)](https://x.com/IOHK_Charles/status/2127289975658172827) (sha256 cf65f3179dc1…)
- `scan-framing`: [Morning X-first scan: verification framing per story](https://www.signalandnoise.email/content/daily-state/2026-11-30/audit/sources/2026-11-30/scan-framing.txt) (sha256 a2184df5254f…)

## episode

### FAIL · e04-most-builders (qualifier, Agent memory)
> Claim: most AI builders have treated the conversation window as the place where an agent lives and remembers

Source ([primary-bottega-app-state-agent-runtime](https://github.com/botiverse/bottega)): "Most agents make that context the agent's memory"

Note: Most agents is not a count of most AI builders.

```python
def check(ctx):
    s = ctx.find('bottega', r'Most agents\s+make that context the agent.s memory')
    return ctx.fail('bottega', s, 'Most agents is not a count of most AI builders.') if s else ctx.need('bottega', None, 'Builder prevalence unverified.')
```

### FAIL · e28-flash-cost (comparison, Bottega benchmarks)
> Claim: DeepSeek V4.1 Flash at under three dollars versus four dollars and fifty cents

Source ([primary-bottega-app-state-agent-runtime](https://github.com/botiverse/bottega)): "$2.79 against $4.52"

Note: The DeepSeek row meets the under-$3 bound but lists $4.52, not $4.50.

```python
def check(ctx):
    return ctx.support_or_contradict('bottega', r'\$2\.79 against \$4\.50\b', r'\$2\.79 against \$4\.52\b', 'The DeepSeek row meets the under-$3 bound but lists $4.52, not $4.50.')
```

### FAIL · e42-never-compact (qualifier, Bottega benchmarks)
> Claim: because short runs never hit compaction

Source ([primary-bottega-app-state-agent-runtime](https://github.com/botiverse/bottega)): "Short coding tasks are where it trails;"

Note: The result reports a deficit, not zero compactions or a cause.

```python
def check(ctx):
    s = ctx.find('bottega', r'Short coding tasks are where it trails')
    return ctx.fail('bottega', s, 'The result reports a deficit, not zero compactions or a cause.') if s and ctx.absent('bottega', r'short (?:runs|coding tasks).*never.*compact') else ctx.require('bottega', r'(?:because|since) short (?:runs|coding tasks).*never.*compact')
```

### FAIL · e50-prefix-size (attribution, Selune)
> Claim: On wake, Dreamscape deterministically builds an eight-thousand-token prefix from SSD

Source ([primary-selune-v0-2-dreamscape-memory](https://github.com/CharlesHoskinson/selune/releases/tag/v0.2.0)): "Tiered Anti-Rot Context Recall & Freshness Leases: Deterministic 8,192-token canonical prefix assembly from SSD (never from tmpfs), protecting owner-pinned Tier 0 rules (up to 4,096 tokens) and issuing HMAC-SHA-256 freshness leases bounded by 30 turns, 64,000 tokens, or 30 minutes of CLOCK_BOOTTIME."

Note: The unqualified size is 8,192, not 8,000.

```python
def check(ctx):
    return ctx.support_or_contradict('selune', r'Deterministic 8,?000-token canonical prefix assembly from SSD', r'Deterministic 8,192-token canonical prefix assembly from SSD', 'The unqualified size is 8,192, not 8,000.')
```

### FAIL · e51-rule-limit (number, Selune)
> Claim: up to four thousand tokens of owner-pinned rules

Source ([primary-selune-v0-2-dreamscape-memory](https://github.com/CharlesHoskinson/selune/releases/tag/v0.2.0)): "Tiered Anti-Rot Context Recall & Freshness Leases: Deterministic 8,192-token canonical prefix assembly from SSD (never from tmpfs), protecting owner-pinned Tier 0 rules (up to 4,096 tokens) and issuing HMAC-SHA-256 freshness leases bounded by 30 turns, 64,000 tokens, or 30 minutes of CLOCK_BOOTTIME."

Note: An exact upper bound of 4,000 is not 4,096.

```python
def check(ctx):
    return ctx.support_or_contradict('selune', r'owner-pinned Tier 0 rules \(up to 4,?000 tokens\)', r'owner-pinned Tier 0 rules \(up to 4,096 tokens\)', 'An exact upper bound of 4,000 is not 4,096.')
```

### FAIL · e60-reclaim (number, Selune)
> Claim: reclaim finished cells in a quarter of a second

Source ([x-iohk_charles](https://x.com/IOHK_Charles/status/2127289975658172827)): "When the work is done, the collector reclaims each cell in about a quarter of a second and leaves no orphans behind."

Note: The creator gives an approximate, not fixed, time per cell.

```python
def check(ctx):
    return ctx.support_or_contradict('iohk_charles', r'collector reclaims each cell in a quarter of a second', r'collector reclaims each cell in about a quarter of a second', 'The creator gives an approximate, not fixed, time per cell.')
```

### FAIL · oe1-qwen-vendor (objection, Qwen Audio)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-11-30/audit/sources/2026-11-30/scan-framing.txt)): "framing (QwenCloud): Vendor product documentation on QwenCloud describing architecture, Client and Responses modes, and WebSocket API; latency and barge-in quality are company-reported and not independently benchmarked."

Note: Attribute voice performance claims to the vendor.

```python
def check(ctx):
    s = ctx.find('framing', r'latency and barge-in quality are company-reported')
    p = r'(?:company|vendor)[- ]reported|(?:Alibaba|Qwen(?:Cloud)?)(?:.s (?:team|docs))? (?:reports?|claims?|says?|describes?)\b'
    return ctx.ok('framing', s) if ctx.art_has(p) else ctx.fail('framing', s, 'Attribute voice performance claims to the vendor.')
```

### FAIL · oe2-qwen-independent (objection, Qwen Audio)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-11-30/audit/sources/2026-11-30/scan-framing.txt)): "framing (QwenCloud): Vendor product documentation on QwenCloud describing architecture, Client and Responses modes, and WebSocket API; latency and barge-in quality are company-reported and not independently benchmarked."

Note: Disclose the lack of independent voice-quality benchmarks.

```python
def check(ctx):
    s = ctx.find('framing', r'barge-in quality.*not independently benchmarked')
    p = r'(?is)(?:latency|barge.in|interruptions?|Qwen).{0,180}(?:not (?:yet )?independently (?:benchmarked|tested|verified)|no independent (?:benchmark|test))'
    return ctx.ok('framing', s) if ctx.art_has(p) else ctx.fail('framing', s, 'Disclose the lack of independent voice-quality benchmarks.')
```

### FAIL · oe4-bottega-security (objection, Bottega)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-11-30/audit/sources/2026-11-30/scan-framing.txt)): "framing (GitHub (botiverse)): Author-written GitHub README describing Bottega's app-window state architecture and security warning; benchmark claims against pi are author-reported."

Note: Carry the README warning about executing commands and editing files as the user.

```python
def check(ctx):
    s = ctx.find('framing', r'Bottega.s app-window state architecture and security warning')
    p = r'(?is)(?:shell commands|edits files).{0,100}(?:without asking|as you|without confirmation)|(?:run|use) (?:it |Bottega )?in a (?:container|disposable checkout)'
    return ctx.ok('framing', s) if ctx.art_has(p) else ctx.fail('framing', s, 'Carry the README warning about executing commands and editing files as the user.')
```

### FAIL · oe6-selune-audit (objection, Selune)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-11-30/audit/sources/2026-11-30/scan-framing.txt)): "framing (GitHub (CharlesHoskinson)): Author-published GitHub release notes for Selûne v0.2.0; retrieval latency numbers, proof goals, and test counts are creator-reported and not independently audited."

Note: Disclose the lack of independent audit for the reported measurement.

```python
def check(ctx):
    s = ctx.find('framing', r'creator-reported and not independently audited')
    p = r'(?is)(?:Sel[uû]ne|Dreamscape|retrieval|microseconds?).{0,180}(?:not independently (?:audited|verified)|no independent (?:audit|verification)|unaudited)'
    return ctx.ok('framing', s) if ctx.art_has(p) else ctx.fail('framing', s, 'Disclose the lack of independent audit for the reported measurement.')
```

### NEEDS-HUMAN · e01-show-name (qualifier, Daily State of AI)
> Claim: Welcome back to the Daily State of AI.

Note: Show identification and returning-show status are not established by the product sources.

```python
def check(ctx):
    return ctx.need(None, None, 'Show identification and returning-show status are not established by the product sources.')
```

### NEEDS-HUMAN · e02-episode-date (number, Daily State of AI)
> Claim: Monday, November 30th, 2026

Note: no source sentence matches /Monday,?\s+(?:November 30(?:th)?,? 2026|30 November 2026)/. A date embedded in a URL is not a dated episode statement.

```python
def check(ctx):
    return ctx.require('framing', r'Monday,?\s+(?:November 30(?:th)?,? 2026|30 November 2026)', note='A date embedded in a URL is not a dated episode statement.')
```

### NEEDS-HUMAN · e03-past-year (number, Agent memory)
> Claim: For the past year

Note: no source sentence matches /(?:past year|last (?:year|12 months)).{0,120}(?:agents|context|memory)/. Look for a time span, not just a description of agent design.

```python
def check(ctx):
    return ctx.require('bottega', r'(?:past year|last (?:year|12 months)).{0,120}(?:agents|context|memory)', note='Look for a time span, not just a description of agent design.')
```

### NEEDS-HUMAN · e05-three-today (number, Agent memory)
> Claim: Three launches today

Note: no source sentence matches /(?:all three|three launches).*(?:today|30 Nov)/. Three scan entries do not by themselves date three launches.

```python
def check(ctx):
    return ctx.require('framing', r'STORY: Alibaba Qwen releases', r'STORY: Bottega open-sources', r'STORY: Selûne v0\.2\.0 ships', r'(?:all three|three launches).*(?:today|30 Nov)', note='Three scan entries do not by themselves date three launches.')
```

### NEEDS-HUMAN · e06-opposite-bet (comparison, Agent memory)
> Claim: make the opposite bet

Source ([primary-qwen-audio-3-1-live-duplex](https://qwencloud.com/models/qwen-audio-3.1-live?region=ap-southeast-1)): "It combines a foreground voice model with a configurable background reasoning model, bringing advanced reasoning to a natural, full-duplex conversational experience."

Note: Cross-story analogy; separating models need not imply moving memory out of chat.

```python
def check(ctx):
    return ctx.need('qwen', ctx.find('qwen', r'combines a foreground voice model'), 'Cross-story analogy; separating models need not imply moving memory out of chat.')
```

### NEEDS-HUMAN · e07-choking (opinion, Agent memory)
> Claim: Pulling working memory out of the chat transcript stops agents from choking on compaction and live speech

Source ([primary-bottega-app-state-agent-runtime](https://github.com/botiverse/bottega)): "pi spent 569 minutes summarizing; bottega spent none."

Note: Interpretation across different systems, not a shared causal test.

```python
def check(ctx):
    return ctx.need('bottega', ctx.find('bottega', r'pi spent 569 minutes summarizing'), 'Interpretation across different systems, not a shared causal test.')
```

### NEEDS-HUMAN · e08-harder (comparison, Agent memory)
> Claim: a harder engineering problem around keeping foreground interaction and background state in sync

Source ([x-alibaba_qwen](https://x.com/Alibaba_Qwen/status/2127335657353969688)): "@keepplugged (0 likes): @Alibaba_Qwen Splitting a fast foreground voice from a slower background agent makes the hard part the gap: what does the voice say while a tool call runs for 5 seconds?"

Note: A commenter identifies a difficulty but does not measure relative engineering difficulty.

```python
def check(ctx):
    return ctx.need('alibaba_qwen', ctx.find('alibaba_qwen', r'makes the hard part the gap'), 'A commenter identifies a difficulty but does not measure relative engineering difficulty.')
```

### NEEDS-HUMAN · e10-published-today (attribution, Bottega)
> Claim: published today by the botiverse project

Note: no source sentence matches /(?:published|released)\s+(?:today|(?:on )?30 Nov(?:ember)? 2026)/. Repository ownership alone does not date publication.

```python
def check(ctx):
    return ctx.require('bottega', r'botiverse/bottega', r'(?:published|released)\s+(?:today|(?:on )?30 Nov(?:ember)? 2026)', note='Repository ownership alone does not date publication.')
```

### NEEDS-HUMAN · e47-stricter (comparison, Selune)
> Claim: tackles that same failure with stricter guarantees

Source ([x-iohk_charles](https://x.com/IOHK_Charles/status/2127289975658172827)): "An agent working from stale context cannot flush, commit or purge."

Note: Freshness enforcement does not itself demonstrate less retrying of dead ends than Bottega.

```python
def check(ctx):
    return ctx.need('iohk_charles', ctx.find('iohk_charles', r'stale context cannot flush'), 'Freshness enforcement does not itself demonstrate less retrying of dead ends than Bottega.')
```

### NEEDS-HUMAN · e62-companions (attribution, Selune)
> Claim: Hoskinson also shipped Jenevelle, a pure MoonBit browser runtime, and SeluneCraft

Note: no source sentence matches /Jenevelle v1 \+ v2 — Pure-MoonBit Web Runtime/. 

```python
def check(ctx):
    return ctx.require('selune', r'CharlesHoskinson/selune', r'Jenevelle v1 \+ v2 — Pure-MoonBit Web Runtime', r'SelûneCraft v2 on Jenevelle')
```

### NEEDS-HUMAN · e63-web-runtime (qualifier, Selune)
> Claim: Jenevelle, a pure MoonBit browser runtime

Note: no source sentence matches /Jenevelle v1 \+ v2 — Pure-MoonBit Web Runtime/. 

```python
def check(ctx):
    return ctx.require('selune', r'Jenevelle v1 \+ v2 — Pure-MoonBit Web Runtime')
```

### NEEDS-HUMAN · e67-launch-date (attribution, Qwen Audio)
> Claim: Qwen Audio 3.1 Live launched today as a managed QwenCloud service

Note: no source sentence matches /(?:launched|released|available) (?:today|(?:on )?30 Nov)/. Announcement and hosting are documented; verify the calendar day separately.

```python
def check(ctx):
    return ctx.require('alibaba_qwen', r'Meet Qwen-Audio-3\.1-Live', r'announcing its own managed service', r'Try it on QwenCloud', r'(?:launched|released|available) (?:today|(?:on )?30 Nov)', note='Announcement and hosting are documented; verify the calendar day separately.')
```

### NEEDS-HUMAN · e74-early-reactions (qualifier, Qwen Audio)
> Claim: Early reactions immediately probed the sync gap

Source ([x-alibaba_qwen](https://x.com/Alibaba_Qwen/status/2127335657353969688)): "Does the task update along with the conversation?"

Note: The reply raises the issue, but its elapsed time after launch is not shown.

```python
def check(ctx):
    return ctx.need('alibaba_qwen', ctx.find('alibaba_qwen', r'Does the task update along with the conversation'), 'The reply raises the issue, but its elapsed time after launch is not shown.')
```

### NEEDS-HUMAN · e76-date-question (attribution, Qwen Audio)
> Claim: another asked the decisive live test: if a caller interrupts and says, actually, make that tomorrow, does the background task update and repeat the new date before booking?

Source ([x-alibaba_qwen](https://x.com/Alibaba_Qwen/status/2127335657353969688)): "@Nikola_HQ (0 likes): @Alibaba_Qwen "Actually, make that tomorrow." A small correction is a good test of live voice."

Note: Question and desired confirmation supported; calling it decisive is editorial.

```python
def check(ctx):
    s = ctx.find('alibaba_qwen', r'@Nikola_HQ.*Actually, make that tomorrow')
    if s and ctx.find('alibaba_qwen', r'Does the task update along with the conversation') and ctx.find('alibaba_qwen', r'confirmation to repeat the new date before anything is booked'): return ctx.need('alibaba_qwen', s, 'Question and desired confirmation supported; calling it decisive is editorial.')
    return ctx.need('alibaba_qwen', s, 'Verify the full attributed question.')
```

### NEEDS-HUMAN · e77-decisive (opinion, Qwen Audio)
> Claim: the decisive live test

Source ([x-alibaba_qwen](https://x.com/Alibaba_Qwen/status/2127335657353969688)): "@Nikola_HQ (0 likes): @Alibaba_Qwen "Actually, make that tomorrow." A small correction is a good test of live voice."

Note: Decisiveness is an editorial judgment.

```python
def check(ctx):
    return ctx.need('alibaba_qwen', ctx.find('alibaba_qwen', r'A small correction is a good test of live voice'), 'Decisiveness is an editorial judgment.')
```

### NEEDS-HUMAN · e78-tomorrow (quote, Qwen Audio)
> Claim: actually, make that tomorrow

Note: no source sentence matches /@Nikola_HQ.*“Actually, make that tomorrow\.”/. 

```python
def check(ctx):
    return ctx.require('alibaba_qwen', r'@Nikola_HQ.*“Actually, make that tomorrow\.”')
```

### NEEDS-HUMAN · e79-history (opinion, Agent memory)
> Claim: Moving state out of the prompt stops models from choking on their own history

Source ([primary-bottega-app-state-agent-runtime](https://github.com/botiverse/bottega)): "pi spent 569 minutes summarizing; bottega spent none."

Note: One workload is not a general causal demonstration.

```python
def check(ctx):
    return ctx.need('bottega', ctx.find('bottega', r'pi spent 569 minutes summarizing'), 'One workload is not a general causal demonstration.')
```

### NEEDS-HUMAN · e80-next-test (opinion, Agent memory)
> Claim: Keeping the foreground loop and the background truth aligned is the next test

Source ([x-alibaba_qwen](https://x.com/Alibaba_Qwen/status/2127335657353969688)): "Does the task update along with the conversation?"

Note: Prioritizing the next test is editorial.

```python
def check(ctx):
    return ctx.need('alibaba_qwen', ctx.find('alibaba_qwen', r'Does the task update along with the conversation'), 'Prioritizing the next test is editorial.')
```

### NEEDS-HUMAN · e81-return (attribution, Daily State of AI)
> Claim: we will be back tomorrow

Note: A production schedule needs confirmation from the show, not a product announcement.

```python
def check(ctx):
    return ctx.need(None, None, 'A production schedule needs confirmation from the show, not a product announcement.')
```

### PASS · e09-license (qualifier, Bottega)
> Claim: an open-source Apache-2.0 agent runtime

Source ([x-istdrc](https://x.com/istdrc/status/2127073104988156288)): "@istdrc: just open-sourced yet another agent runtime: https://t.co/tqVcIu30Zg … AFFILIATION NOTE (scan): Project creator announcing their own Apache-2.0 repository; Raft performance and 569-minute pi comparison are author-reported."

```python
def check(ctx):
    return ctx.require('istdrc', r'just open-sourced yet another agent runtime', r'creator announcing their own Apache-2\.0 repository')
```

### PASS · e11-growing-log (qualifier, Bottega)
> Claim: Ordinarily, coding agents dump every file read and shell result into one growing log

Source ([primary-bottega-app-state-agent-runtime](https://github.com/botiverse/bottega)): "Most agents make that context the agent's memory … Everything the agent did and saw piles up in one conversation"

Note: README characterization of the usual design, not a survey.

```python
def check(ctx):
    return ctx.require('bottega', r'Most agents\s+make that context the agent.s memory', r'Everything the agent did and saw piles\s+up in one conversation', note='README characterization of the usual design, not a survey.')
```

### PASS · e12-summary (qualifier, Bottega)
> Claim: then pause to ask a model to summarize it when space runs out

Source ([primary-bottega-app-state-agent-runtime](https://github.com/botiverse/bottega)): "when it no longer fits, a model compresses it: a long call"

```python
def check(ctx):
    return ctx.require('bottega', r'when it no longer fits, a model compresses it:\s*a\s+long call')
```

### PASS · e13-no-compaction (attribution, Bottega)
> Claim: Bottega removes compaction altogether

Source ([primary-bottega-app-state-agent-runtime](https://github.com/botiverse/bottega)): "apps at any moment, nothing ever needs compressing; bottega only chooses when"

```python
def check(ctx):
    return ctx.require('bottega', r'nothing ever needs compressing; bottega')
```

### PASS · e14-apps (qualifier, Bottega)
> Claim: State lives inside apps like files, an editor, a terminal, chat, notes, tasks, and a journal

Source ([primary-bottega-app-state-agent-runtime](https://github.com/botiverse/bottega)): "GitHub - botiverse/bottega: An AI agent whose state lives in apps, not in its context: the context is a screen of app windows, rebuilt from them at will, so it never needs compressing. · GitHub … Apps ship as code (files, editor, terminal, chat, notes, tasks, journal"

```python
def check(ctx):
    return ctx.require('bottega', r'State lives in apps', r'Apps ship\s+as code \(files, editor, terminal, chat, notes, tasks, journal')
```

### PASS · e15-painted-screen (attribution, Bottega)
> Claim: the model sees a freshly painted screen of those windows

Source ([primary-bottega-app-state-agent-runtime](https://github.com/botiverse/bottega)): "What the model sees is a screen of those apps' windows … The first request carries the screen, every window painted into one block of"

```python
def check(ctx):
    return ctx.require('bottega', r'What the model\s+sees is a screen of those apps. windows', r'first request carries the screen, every window painted')
```

### PASS · e16-changed-windows (attribution, Bottega)
> Claim: Between rebuilds, it appends changed windows and short receipts so prompt caches still hit

Source ([primary-bottega-app-state-agent-runtime](https://github.com/botiverse/bottega)): "between rebuilds, each step adds only the windows that changed and a one-line note of what was done, so the provider's cache reads the rest"

```python
def check(ctx):
    return ctx.require('bottega', r'between rebuilds, each step adds only the windows that changed and a\s+one-line note of what was done, so the provider.s cache reads the rest')
```

### PASS · e17-rebuild-triggers (qualifier, Bottega)
> Claim: When the cache cools or context nears ninety percent

Source ([primary-bottega-app-state-agent-runtime](https://github.com/botiverse/bottega)): "when the request would pass 90% of the context, or when the cache has expired"

```python
def check(ctx):
    return ctx.require('bottega', r'when the request would pass 90% of the context, or when the cache has\s+expired')
```

### PASS · e18-context-percent (number, Bottega)
> Claim: context nears ninety percent

Source ([primary-bottega-app-state-agent-runtime](https://github.com/botiverse/bottega)): "when the request would pass 90% of the context, or when the cache has"

```python
def check(ctx):
    return ctx.require('bottega', r'request would pass 90% of the context')
```

### PASS · e19-redraw (attribution, Bottega)
> Claim: it discards the transcript and redraws the screen straight from app state

Source ([primary-bottega-app-state-agent-runtime](https://github.com/botiverse/bottega)): "screen is rebuilt and the record dropped … The context is a screen, each app's window drawn from that state, the"

```python
def check(ctx):
    return ctx.require('bottega', r'screen is rebuilt and the record\s+dropped', r'each app.s window drawn from that state')
```

### PASS · e20-milliseconds (qualifier, Bottega)
> Claim: in milliseconds with no model call

Source ([primary-bottega-app-state-agent-runtime](https://github.com/botiverse/bottega)): "Rebuilding takes milliseconds and no model call"

```python
def check(ctx):
    return ctx.require('bottega', r'Rebuilding\s+takes milliseconds and no model call')
```

### PASS · e21-pinned (qualifier, Bottega)
> Claim: pinning notes, plans, and the journal so they cannot be closed

Source ([primary-bottega-app-state-agent-runtime](https://github.com/botiverse/bottega)): "agent cannot close its notes, plan or journal"

```python
def check(ctx):
    return ctx.require('bottega', r'agent cannot close\s+its notes, plan or journal')
```

### PASS · e22-author-tests (attribution, Bottega benchmarks)
> Claim: author-reported tests

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-11-30/audit/sources/2026-11-30/scan-framing.txt)): "framing (GitHub (botiverse)): Author-written GitHub README describing Bottega's app-window state architecture and security warning; benchmark claims against pi are author-reported."

```python
def check(ctx):
    return ctx.require('framing', r'benchmark claims against pi are author-reported')
```

### PASS · e23-workdays (number, Bottega benchmarks)
> Claim: twenty simulated workdays

Source ([primary-bottega-app-state-agent-runtime](https://github.com/botiverse/bottega)): "A month of scripted team work: 338 tasks over 20 working days, sent"

```python
def check(ctx):
    return ctx.require('bottega', r'scripted team work: 338 tasks over 20 working days')
```

### PASS · e24-task-count (number, Bottega benchmarks)
> Claim: three hundred thirty-eight tasks

Source ([primary-bottega-app-state-agent-runtime](https://github.com/botiverse/bottega)): "A month of scripted team work: 338 tasks over 20 working days, sent"

```python
def check(ctx):
    return ctx.require('bottega', r'scripted team work: 338 tasks over')
```

### PASS · e25-edges-pi (comparison, Bottega benchmarks)
> Claim: Bottega edged past the pi harness

Source ([primary-bottega-app-state-agent-runtime](https://github.com/botiverse/bottega)): "decisions, against pi with a reply guard and pinned instructions. … Tasks passed … 333 against 332 … 329 against 323"

```python
def check(ctx):
    return ctx.require('bottega', r'against pi with a reply guard', r'Tasks passed', r'333 against 332\b', r'329 against 323\b')
```

### PASS · e26-opus (qualifier, Bottega benchmarks)
> Claim: using Claude Opus 5.5

Source ([primary-bottega-app-state-agent-runtime](https://github.com/botiverse/bottega)): "Claude Opus 5.5 … 333 against 332"

```python
def check(ctx):
    return ctx.require('bottega', r'Claude Opus 5\.5\b', r'333 against 332')
```

### PASS · e27-opus-cost (comparison, Bottega benchmarks)
> Claim: sixty-one dollars versus seventy-nine dollars

Source ([primary-bottega-app-state-agent-runtime](https://github.com/botiverse/bottega)): "Claude Opus 5.5 … $60.88 against $78.84"

Note: Opus row rounds to $61 and $79 at whole-dollar precision.

```python
def check(ctx):
    return ctx.require('bottega', r'Claude Opus 5\.5', r'\$60\.88 against \$78\.84', note='Opus row rounds to $61 and $79 at whole-dollar precision.')
```

### PASS · e29-qwen-model (qualifier, Bottega benchmarks)
> Claim: With Qwen 3.8 27B

Source ([primary-bottega-app-state-agent-runtime](https://github.com/botiverse/bottega)): "qwen3.8-27b at 32k, one week (89 tasks)"

```python
def check(ctx):
    return ctx.require('bottega', r'qwen3\.8-27b at 32k, one week')
```

### PASS · e30-context-size (number, Bottega benchmarks)
> Claim: thirty-two thousand tokens

Source ([primary-bottega-app-state-agent-runtime](https://github.com/botiverse/bottega)): "qwen3.8-27b at 32k, one week (89 tasks)"

```python
def check(ctx):
    return ctx.require('bottega', r'qwen3\.8-27b at 32k, one week')
```

### PASS · e31-week-count (number, Bottega benchmarks)
> Claim: an eighty-nine-task week

Source ([primary-bottega-app-state-agent-runtime](https://github.com/botiverse/bottega)): "qwen3.8-27b at 32k, one week (89 tasks)"

```python
def check(ctx):
    return ctx.require('bottega', r'one week \(89 tasks\)')
```

### PASS · e32-week-passes (number, Bottega benchmarks)
> Claim: Bottega passed all eighty-nine

Source ([primary-bottega-app-state-agent-runtime](https://github.com/botiverse/bottega)): "qwen3.8-27b at 32k, one week (89 tasks) … 89 against 89 … Tasks passed"

```python
def check(ctx):
    return ctx.require('bottega', r'one week \(89 tasks\)', r'\b89 against 89\b', r'Tasks passed')
```

### PASS · e33-week-minutes (number, Bottega benchmarks)
> Claim: in two hundred forty-three minutes

Source ([primary-bottega-app-state-agent-runtime](https://github.com/botiverse/bottega)): "qwen3.8-27b at 32k, one week (89 tasks) … 243 minutes against 1,116"

```python
def check(ctx):
    return ctx.require('bottega', r'one week \(89 tasks\)', r'\b243 minutes against 1,116\b')
```

### PASS · e34-pi-controls (qualifier, Bottega benchmarks)
> Claim: A tuned pi baseline with pinned instructions and a reply guard

Source ([primary-bottega-app-state-agent-runtime](https://github.com/botiverse/bottega)): "decisions, against pi with a reply guard and pinned instructions."

```python
def check(ctx):
    return ctx.require('bottega', r'against pi with a reply guard and pinned instructions')
```

### PASS · e35-pi-minutes (number, Bottega benchmarks)
> Claim: took one thousand one hundred sixteen minutes

Source ([primary-bottega-app-state-agent-runtime](https://github.com/botiverse/bottega)): "243 minutes against 1,116 … Stock pi passed 61 and 75 of that qwen week."

```python
def check(ctx):
    return ctx.require('bottega', r'243 minutes against 1,116\b', r'Stock pi passed 61 and 75 of that qwen week')
```

### PASS · e36-summary-minutes (number, Bottega benchmarks)
> Claim: spending five hundred sixty-nine minutes summarizing

Source ([primary-bottega-app-state-agent-runtime](https://github.com/botiverse/bottega)): "pi spent 569 minutes summarizing; bottega spent none."

```python
def check(ctx):
    return ctx.require('bottega', r'pi spent 569 minutes summarizing')
```

### PASS · e37-stock-passes (comparison, Bottega benchmarks)
> Claim: stock pi dropped to sixty-one and seventy-five passes

Source ([primary-bottega-app-state-agent-runtime](https://github.com/botiverse/bottega)): "Stock pi passed 61 and 75 of that qwen week. … 89 against 89"

```python
def check(ctx):
    return ctx.require('bottega', r'Stock pi passed 61 and 75 of that qwen week', r'89 against 89')
```

### PASS · e38-short-tasks (qualifier, Bottega benchmarks)
> Claim: on Terminal-Bench 2.1's short coding tasks with DeepSeek V4.1 Flash

Source ([primary-bottega-app-state-agent-runtime](https://github.com/botiverse/bottega)): "Terminal-Bench 2.1, coding tasks with DeepSeek V4.1 Flash, measured … Short coding tasks are where it trails;"

```python
def check(ctx):
    return ctx.require('bottega', r'Terminal-Bench 2\.1, coding tasks with DeepSeek V4\.1 Flash', r'Short coding tasks are where it trails')
```

### PASS · e39-solved (number, Bottega benchmarks)
> Claim: Bottega solved forty-six of eighty-four

Source ([primary-bottega-app-state-agent-runtime](https://github.com/botiverse/bottega)): "of the 84 tasks every harness finished cleanly, bottega solved 46"

```python
def check(ctx):
    return ctx.require('bottega', r'of the 84 tasks every harness finished\s+cleanly, bottega solved 46\b')
```

### PASS · e40-trails (comparison, Bottega benchmarks)
> Claim: trailing Claude Code at fifty-three and pi at sixty

Source ([primary-bottega-app-state-agent-runtime](https://github.com/botiverse/bottega)): "cleanly, bottega solved 46, Claude Code 53 and pi 60, at $13.8 against $9.7"

```python
def check(ctx):
    return ctx.require('bottega', r'bottega solved 46, Claude Code 53 and pi 60')
```

### PASS · e41-bench-cost (comparison, Bottega benchmarks)
> Claim: costing thirteen dollars and eighty cents against pi's three dollars and forty cents

Source ([primary-bottega-app-state-agent-runtime](https://github.com/botiverse/bottega)): "bottega solved 46, Claude Code 53 and pi 60, at $13.8 against $9.7 and $3.4"

```python
def check(ctx):
    return ctx.require('bottega', r'bottega solved 46, Claude Code 53 and pi 60, at \$13\.8 against \$9\.7\s+and \$3\.4\b')
```

### PASS · e43-journal-question (attribution, Bottega)
> Claim: Developers on X also asked whether wiping the transcript causes small models to retry dead-end fixes unless failed attempts and their reasons are explicitly pinned in the journal

Source ([x-istdrc](https://x.com/istdrc/status/2127073104988156288)): "@DanielLenton1 (1 likes): @istdrc After a screen rebuild, does Qwen ever retry an approach it already ruled out? … Rebuild the screen, then see whether it retries the same dead end. … If it does, pin one line in the journal: what failed and why."

Note: Replies pose a test and suggest a remedy; they do not report a reproduced failure.

```python
def check(ctx):
    return ctx.require('istdrc', r'After a screen rebuild, does Qwen ever retry an approach it already ruled out', r'whether it retries the same dead end', r'pin one line in the journal: what failed and why', note='Replies pose a test and suggest a remedy; they do not report a reproduced failure.')
```

### PASS · e44-selune-release (attribution, Selune)
> Claim: Charles Hoskinson's version 0.2.0 release of Selune

Source ([x-iohk_charles](https://x.com/IOHK_Charles/status/2127289975658172827)): "AFFILIATION NOTE (scan): Project creator (Charles Hoskinson) announcing Selûne v0.2.0; retrieval latencies, proof goals, and test counts are self-reported in the release notes."

```python
def check(ctx):
    return ctx.require('iohk_charles', r'Project creator \(Charles Hoskinson\) announcing Selûne v0\.2\.0')
```

### PASS · e45-zero-python (qualifier, Selune)
> Claim: a zero-Python engineering platform

Source ([primary-selune-v0-2-dreamscape-memory](https://github.com/CharlesHoskinson/selune/releases/tag/v0.2.0)): "Selûne is a MoonBit 1.0 RC1 (1.0.0-rc1+3c0520448, zero Python) agentic engineering platform for concurrent coding agents with sandboxed Git worktree cells, typed edits, formal proof gates, and MARS 1.0 obligations."

```python
def check(ctx):
    return ctx.require('selune', r'zero Python\) agentic engineering platform')
```

### PASS · e46-moonbit (qualifier, Selune)
> Claim: written in MoonBit 1.0 RC1

Source ([primary-selune-v0-2-dreamscape-memory](https://github.com/CharlesHoskinson/selune/releases/tag/v0.2.0)): "Selûne is a MoonBit 1.0 RC1 (1.0.0-rc1+3c0520448, zero Python) agentic engineering platform for concurrent coding agents with sandboxed Git worktree cells, typed edits, formal proof gates, and MARS 1.0 obligations."

```python
def check(ctx):
    return ctx.require('selune', r'Selûne is a MoonBit 1\.0 RC1\b')
```

### PASS · e48-ssd (attribution, Selune)
> Claim: Its Dreamscape engine stores each workspace's authoritative SQLite database on solid-state storage

Source ([primary-selune-v0-2-dreamscape-memory](https://github.com/CharlesHoskinson/selune/releases/tag/v0.2.0)): "SSD-Authoritative + Verified Read-Only tmpfs Projection: Keeps every workspace's authoritative SQLite database (WAL, synchronous=FULL) on SSD and projects read-only 0444 snapshots into tmpfs (sqlite3_deserialize into :memory: with FREEONCLOSE | READONLY), verifying mount registration, dev_id, capacity headroom (<80%), generation, and snapshot digest with automatic SSD fallback."

```python
def check(ctx):
    return ctx.require('selune', r'every workspace.s authoritative SQLite database \(WAL, synchronous=FULL\) on SSD')
```

### PASS · e49-ram (qualifier, Selune)
> Claim: serves read-only snapshots from a RAM disk

Source ([primary-selune-v0-2-dreamscape-memory](https://github.com/CharlesHoskinson/selune/releases/tag/v0.2.0)): "SSD-Authoritative + Verified Read-Only tmpfs Projection: Keeps every workspace's authoritative SQLite database (WAL, synchronous=FULL) on SSD and projects read-only 0444 snapshots into tmpfs (sqlite3_deserialize into :memory: with FREEONCLOSE | READONLY), verifying mount registration, dev_id, capacity headroom (<80%), generation, and snapshot digest with automatic SSD fallback."

```python
def check(ctx):
    return ctx.require('selune', r'projects read-only 0444 snapshots into tmpfs')
```

### PASS · e52-untrimmed (qualifier, Selune)
> Claim: untrimmed at the top for cache reuse

Source ([x-iohk_charles](https://x.com/IOHK_Charles/status/2127289975658172827)): "Your pinned rules come first and are never trimmed. … The same state always produces the same bytes, so the model's cache reuses them."

```python
def check(ctx):
    return ctx.require('iohk_charles', r'pinned rules come first and are never trimmed', r'same state always produces the same bytes, so the model.s cache reuses them')
```

### PASS · e53-signed (attribution, Selune)
> Claim: It also issues signed freshness leases

Source ([primary-selune-v0-2-dreamscape-memory](https://github.com/CharlesHoskinson/selune/releases/tag/v0.2.0)): "Tiered Anti-Rot Context Recall & Freshness Leases: Deterministic 8,192-token canonical prefix assembly from SSD (never from tmpfs), protecting owner-pinned Tier 0 rules (up to 4,096 tokens) and issuing HMAC-SHA-256 freshness leases bounded by 30 turns, 64,000 tokens, or 30 minutes of CLOCK_BOOTTIME."

```python
def check(ctx):
    return ctx.require('selune', r'issuing HMAC-SHA-256 freshness leases')
```

### PASS · e54-lease-limits (number, Selune)
> Claim: capped at thirty turns, sixty-four thousand tokens, or thirty minutes

Source ([primary-selune-v0-2-dreamscape-memory](https://github.com/CharlesHoskinson/selune/releases/tag/v0.2.0)): "Tiered Anti-Rot Context Recall & Freshness Leases: Deterministic 8,192-token canonical prefix assembly from SSD (never from tmpfs), protecting owner-pinned Tier 0 rules (up to 4,096 tokens) and issuing HMAC-SHA-256 freshness leases bounded by 30 turns, 64,000 tokens, or 30 minutes of CLOCK_BOOTTIME."

```python
def check(ctx):
    return ctx.require('selune', r'leases bounded by 30 turns, 64,000 tokens, or 30 minutes')
```

### PASS · e55-stale (qualifier, Selune)
> Claim: blocking any agent with stale context from committing or purging work

Source ([x-iohk_charles](https://x.com/IOHK_Charles/status/2127289975658172827)): "An agent working from stale context cannot flush, commit or purge."

```python
def check(ctx):
    return ctx.require('iohk_charles', r'An agent working from stale context cannot flush, commit or purge')
```

### PASS · e56-graph (attribution, Selune)
> Claim: Dreamscape adds a hybrid retriever and closed-world knowledge graph

Source ([primary-selune-v0-2-dreamscape-memory](https://github.com/CharlesHoskinson/selune/releases/tag/v0.2.0)): "Hybrid RAG + Closed-World Knowledge Graph & K15 Handoffs: Fuses SQLite FTS5 BM25, 64-dim int8 Hamming embeddings, and 1-hop graph expansion via RRF (k=60), with cycle-free ontology ingestion, bounded graph traversal, and owner-MAC-authenticated durable K15 event handoffs (strict space-free v2 codes with domain-separated v1/v2 MACs)."

```python
def check(ctx):
    return ctx.require('selune', r'Hybrid RAG \+ Closed-World Knowledge Graph')
```

### PASS · e57-retrieval (attribution, Selune)
> Claim: self-reported at roughly one hundred thirty microseconds per lookup

Source ([x-iohk_charles](https://x.com/IOHK_Charles/status/2127289975658172827)): "Full-text search, compact embeddings and graph hops are fused into one ranking that answers in about 130 microseconds. … AFFILIATION NOTE (scan): Project creator (Charles Hoskinson) announcing Selûne v0.2.0; retrieval latencies, proof goals, and test counts are self-reported in the release notes."

Note: The creator rounds hybrid retrieval latency; this is not graph-only latency or a worst-case bound.

```python
def check(ctx):
    return ctx.require('iohk_charles', r'one ranking that answers in about 130 microseconds', r'retrieval latencies, proof goals, and test counts are self-reported', note='The creator rounds hybrid retrieval latency; this is not graph-only latency or a worst-case bound.')
```

### PASS · e58-cell-network (qualifier, Selune)
> Claim: locked Git worktree cells with no network

Source ([x-iohk_charles](https://x.com/IOHK_Charles/status/2127289975658172827)): "Each agent gets a cell: a locked Git worktree with no branch and its own object store, sealed in a sandbox with no network."

```python
def check(ctx):
    return ctx.require('iohk_charles', r'a cell: a locked Git worktree.*sealed in a sandbox with no network')
```

### PASS · e59-bisect (qualifier, Selune)
> Claim: bisect batch merges to quarantine broken edits

Source ([x-iohk_charles](https://x.com/IOHK_Charles/status/2127289975658172827)): "Cells merges every member and validates the combined tree in a fresh sandbox. … If the tree fails, it splits the batch and tries again until the bad cell is isolated, and the good work lands."

```python
def check(ctx):
    return ctx.require('iohk_charles', r'Cells merges every member and validates the combined tree', r'it splits the batch and tries again until the bad cell is isolated')
```

### PASS · e61-load (qualifier, Selune)
> Claim: To put the stack under load

Source ([x-iohk_charles](https://x.com/IOHK_Charles/status/2127289975658172827)): "Put the whole stack under load."

```python
def check(ctx):
    return ctx.require('iohk_charles', r'Put the whole stack under load')
```

### PASS · e64-voxel (qualifier, Selune)
> Claim: SeluneCraft, a playable voxel game

Source ([x-iohk_charles](https://x.com/IOHK_Charles/status/2127289975658172827)): "SelûneCraft is a playable Survival and Creative voxel game written in MoonBit, compiled from one source to JavaScript, Wasm-GC and native, and running live on Jenevelle and WebGL2."

```python
def check(ctx):
    return ctx.require('iohk_charles', r'SelûneCraft is a playable Survival and Creative voxel game')
```

### PASS · e65-targets (number, Selune)
> Claim: compiled from one codebase to native, JavaScript, and WebAssembly

Source ([x-iohk_charles](https://x.com/IOHK_Charles/status/2127289975658172827)): "SelûneCraft is a playable Survival and Creative voxel game written in MoonBit, compiled from one source to JavaScript, Wasm-GC and native, and running live on Jenevelle and WebGL2."

```python
def check(ctx):
    return ctx.require('iohk_charles', r'compiled from one source to JavaScript, Wasm-GC and native')
```

### PASS · e66-qwen-team (attribution, Qwen Audio)
> Claim: Alibaba's Qwen team applied a parallel split to live speech

Source ([x-alibaba_qwen](https://x.com/Alibaba_Qwen/status/2127335657353969688)): "AFFILIATION NOTE (scan): Official Alibaba Qwen account announcing its own managed service; not an independent benchmark or open-weight release. … @Alibaba_Qwen: 🎙️ Meet Qwen-Audio-3.1-Live, a full-duplex real-time speech model for live conversations and task collaboration. … - Real-time task harness: The harness integrates speech, a backend model or custom agent, tools, context, and task management to enable parallel conversation and task execution."

```python
def check(ctx):
    return ctx.require('alibaba_qwen', r'Official Alibaba Qwen account announcing its own managed service', r'full-duplex real-time speech model', r'parallel conversation and task execution')
```

### PASS · e68-price (number, Qwen Audio)
> Claim: roughly four cents per minute

Source ([primary-qwen-audio-3-1-live-duplex](https://qwencloud.com/models/qwen-audio-3.1-live?region=ap-southeast-1)): "$0.00071Per second"

Note: Rounded to the nearest cent per minute.

```python
def check(ctx):
    s = ctx.find('qwen', r'\$[\d.]+\s*Per second')
    if not s: return ctx.need('qwen', None, 'No per-second rate.')
    cents = float(re.search(r'\$([\d.]+)\s*Per second', s, re.I)[1]) * 6000
    return ctx.ok('qwen', s, 'Rounded to the nearest cent per minute.') if round(cents) == 4 else ctx.fail('qwen', s, 'Converted rate does not round to four cents per minute.')
```

### PASS · e69-weights (comparison, Qwen Audio)
> Claim: rather than an open-weight release

Source ([x-alibaba_qwen](https://x.com/Alibaba_Qwen/status/2127335657353969688)): "AFFILIATION NOTE (scan): Official Alibaba Qwen account announcing its own managed service; not an independent benchmark or open-weight release."

```python
def check(ctx):
    return ctx.require('alibaba_qwen', r'own managed service; not an independent benchmark or open-weight release')
```

### PASS · e70-foreground (attribution, Qwen Audio)
> Claim: Its dual-stream design runs a foreground voice model for turn-taking and interruptions

Source ([x-alibaba_qwen](https://x.com/Alibaba_Qwen/status/2127335657353969688)): "- Interleaved dual-stream architecture: User audio and assistant states align on a shared timeline. … - Smarter turn-taking: The model corrects barge-ins and false stops as new audio arrives."

Note: The foreground model interprets user intent, responds naturally, and manages turn-taking, while the background model handles complex reasoning, task planning, and tool invocation.

```python
def check(ctx):
    s = ctx.find('qwen', r'foreground model interprets user intent, responds naturally, and manages turn-taking')
    if not s: return ctx.need('qwen', None, 'Foreground role not confirmed.')
    return ctx.require('alibaba_qwen', r'Interleaved dual-stream architecture', r'model corrects barge-ins and false stops', note=s)
```

### PASS · e71-backend (qualifier, Qwen Audio)
> Claim: delegating reasoning and tool calls to a separate backend model without pausing the call

Source ([primary-qwen-audio-3-1-live-duplex](https://qwencloud.com/models/qwen-audio-3.1-live?region=ap-southeast-1)): "The foreground model interprets user intent, responds naturally, and manages turn-taking, while the background model handles complex reasoning, task planning, and tool invocation. … As tasks run in the background, the assistant can continue the conversation and smoothly incorporate progress updates and results-so it can listen, reason, speak, and act concurrently."

```python
def check(ctx):
    return ctx.require('qwen', r'background model handles complex reasoning, task planning, and tool invocation', r'As tasks run in the background, the assistant can continue the conversation')
```

### PASS · e72-client (attribution, Qwen Audio)
> Claim: In Client mode, your own application runs workflows and returns results

Source ([primary-qwen-audio-3-1-live-duplex](https://qwencloud.com/models/qwen-audio-3.1-live?region=ap-southeast-1)): "In Client mode, the client application manages conversation context, invokes its own agents or business workflows, and returns their results to the foreground model."

```python
def check(ctx):
    return ctx.require('qwen', r'In Client mode, the client application.*invokes its own agents or business workflows, and returns their results')
```

### PASS · e73-responses (attribution, Qwen Audio)
> Claim: Responses mode invokes your configured backend model inside QwenCloud

Source ([primary-qwen-audio-3-1-live-duplex](https://qwencloud.com/models/qwen-audio-3.1-live?region=ap-southeast-1)): "In Responses mode, the service invokes the background reasoning model based on the specified configuration, provides relevant conversation context, and integrates the results into the ongoing voice interaction. … Qwen-Audio-3.1-Live - QwenCloud"

```python
def check(ctx):
    return ctx.require('qwen', r'In Responses mode, the service invokes the background reasoning model based on the specified configuration', r'Qwen-Audio-3\.1-Live - QwenCloud')
```

### PASS · e75-music (attribution, Qwen Audio)
> Claim: One user noticed it misheard a prompt and offered to play music

Source ([x-alibaba_qwen](https://x.com/Alibaba_Qwen/status/2127335657353969688)): "@TheAlFind (0 likes): @Alibaba_Qwen misheard it once and already offered to put on music lol, companion instincts are strong"

```python
def check(ctx):
    return ctx.require('alibaba_qwen', r'@TheAlFind.*misheard it once and already offered to put on music')
```

### PASS · oe3-bottega-benchmarks (objection, Bottega)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-11-30/audit/sources/2026-11-30/scan-framing.txt)): "framing (GitHub (botiverse)): Author-written GitHub README describing Bottega's app-window state architecture and security warning; benchmark claims against pi are author-reported."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    s = ctx.find('framing', r'benchmark claims against pi are author-reported')
    p = r'(?:author|creator|project)[- ]reported (?:tests|benchmarks|results|comparisons)|Bottega.s own (?:tests|benchmarks)'
    return ctx.ok('framing', s) if ctx.art_has(p) else ctx.fail('framing', s, 'Label the pi comparisons as project-reported.')
```

### PASS · oe5-selune-creator (objection, Selune)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-11-30/audit/sources/2026-11-30/scan-framing.txt)): "framing (GitHub (CharlesHoskinson)): Author-published GitHub release notes for Selûne v0.2.0; retrieval latency numbers, proof goals, and test counts are creator-reported and not independently audited."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    s = ctx.find('framing', r'retrieval latency numbers.*creator-reported')
    p = r'(?is)(?:self|creator|author)[- ]reported.{0,80}(?:microseconds?|retrieval|µs)|(?:retrieval|microseconds?).{0,60}(?:self|creator)[- ]reported'
    return ctx.ok('framing', s) if ctx.art_has(p) else ctx.fail('framing', s, 'Attribute retrieval performance to the creator.')
```

## takeaways

### FAIL · ot2-bottega-security (objection, Bottega)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-11-30/audit/sources/2026-11-30/scan-framing.txt)): "framing (GitHub (botiverse)): Author-written GitHub README describing Bottega's app-window state architecture and security warning; benchmark claims against pi are author-reported."

Note: Carry the README execution warning.

```python
def check(ctx):
    s = ctx.find('framing', r'Bottega.s app-window state architecture and security warning')
    p = r'(?is)(?:shell commands|edits files).{0,100}(?:without asking|as you|without confirmation)|(?:run|use) (?:it |Bottega )?in a (?:container|disposable checkout)'
    return ctx.ok('framing', s) if ctx.art_has(p) else ctx.fail('framing', s, 'Carry the README execution warning.')
```

### FAIL · ot4-selune-audit (objection, Selune)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-11-30/audit/sources/2026-11-30/scan-framing.txt)): "framing (GitHub (CharlesHoskinson)): Author-published GitHub release notes for Selûne v0.2.0; retrieval latency numbers, proof goals, and test counts are creator-reported and not independently audited."

Note: Disclose the lack of independent audit for the reported measurement.

```python
def check(ctx):
    s = ctx.find('framing', r'creator-reported and not independently audited')
    p = r'(?is)(?:Sel[uû]ne|Dreamscape|retrieval|microseconds?).{0,180}(?:not independently (?:audited|verified)|no independent (?:audit|verification)|unaudited)'
    return ctx.ok('framing', s) if ctx.art_has(p) else ctx.fail('framing', s, 'Disclose the lack of independent audit for the reported measurement.')
```

### FAIL · t08-rebuild-state (comparison, Bottega)
> Claim: by rebuilding state from app windows instead of compacting chat

Source ([primary-bottega-app-state-agent-runtime](https://github.com/botiverse/bottega)): "The context is a screen, each app's window drawn from that state, the"

Note: Direction reversed: app state persists; the screen is rebuilt from it, not state from windows.

```python
def check(ctx):
    s = ctx.find('bottega', r'each app.s window drawn from that state')
    return ctx.fail('bottega', s, 'Direction reversed: app state persists; the screen is rebuilt from it, not state from windows.') if s else ctx.require('bottega', r'state (?:is )?rebuilt from (?:app )?windows')
```

### FAIL · t13-replaces-compaction (attribution, Selune)
> Claim: Selune v0.2.0 replaces chat compaction with SSD-authoritative memory, RAM-disk snapshots, and signed freshness leases

Source ([x-iohk_charles](https://x.com/IOHK_Charles/status/2127289975658172827)): "Every compaction and every restart wipes the rules they were given, the receipts they collected and the blockers they hit."

Note: Durable recall addresses loss after compaction; eliminating compaction is not claimed.

```python
def check(ctx):
    s = ctx.find('iohk_charles', r'Every compaction and every restart wipes the rules')
    if s and ctx.absent('selune', r'(?:replaces|eliminates) (?:chat |context )?compaction') and ctx.absent('iohk_charles', r'(?:replaces|eliminates) (?:chat |context )?compaction'): return ctx.fail('iohk_charles', s, 'Durable recall addresses loss after compaction; eliminating compaction is not claimed.')
    return ctx.require('selune', r'Selûne v0\.2\.0', r'(?:replaces|eliminates) (?:chat |context )?compaction', r'authoritative SQLite database.*on SSD', r'read-only 0444 snapshots into tmpfs', r'issuing HMAC-SHA-256 freshness leases')
```

### FAIL · t18-reported-latency (attribution, Selune)
> Claim: self-reported 130-microsecond retrieval

Source ([x-iohk_charles](https://x.com/IOHK_Charles/status/2127289975658172827)): "Full-text search, compact embeddings and graph hops are fused into one ranking that answers in about 130 microseconds."

Note: The creator says about 130, not an unqualified 130.

```python
def check(ctx):
    s = ctx.find('iohk_charles', r'ranking that answers in about 130 microseconds')
    if s and ctx.absent('iohk_charles', r'ranking that answers in 130 microseconds'): return ctx.fail('iohk_charles', s, 'The creator says about 130, not an unqualified 130.')
    return ctx.require('iohk_charles', r'ranking that answers in 130 microseconds', r'retrieval latencies.*self-reported')
```

### FAIL · t20-retrieval-number (number, Selune)
> Claim: 130-microsecond retrieval

Source ([primary-selune-v0-2-dreamscape-memory](https://github.com/CharlesHoskinson/selune/releases/tag/v0.2.0)): "Verified Performance & Proofs: Release benchmark on tmpfs + btrfs SSD: hybrid retrieval 129 µs p50 / 479 µs p95 (500 queries over 10,000 chunks, 4.67 MiB cache), knowledge graph 268 µs p50 / 508 µs p95 (10,000 queries over 10,000 nodes and 40,000 edges, 0 errors), 304/304 debug and release tests, 17/17 default and 47/47 machine-int moon prove goals, MARS 83 rows (70/70 EARS requirements covered, 0 diagnostics)."

Note: 130 is an approximation of the hybrid median, not the reported exact latency.

```python
def check(ctx):
    return ctx.support_or_contradict('selune', r'hybrid retrieval 130 µs p50', r'hybrid retrieval 129 µs p50 / 479 µs p95', '130 is an approximation of the hybrid median, not the reported exact latency.')
```

### FAIL · t21-retrieval-cells (attribution, Selune)
> Claim: paired with self-reported 130-microsecond retrieval and isolated Git worktree cells

Source ([x-iohk_charles](https://x.com/IOHK_Charles/status/2127289975658172827)): "Full-text search, compact embeddings and graph hops are fused into one ranking that answers in about 130 microseconds."

Note: The cells are documented but the retrieval number loses its approximation qualifier.

```python
def check(ctx):
    s = ctx.find('iohk_charles', r'ranking that answers in about 130 microseconds')
    if s and ctx.absent('iohk_charles', r'ranking that answers in 130 microseconds'): return ctx.fail('iohk_charles', s, 'The cells are documented but the retrieval number loses its approximation qualifier.')
    return ctx.require('iohk_charles', r'ranking that answers in 130 microseconds', r'retrieval latencies.*self-reported', r'locked Git worktree.*sealed in a sandbox')
```

### NEEDS-HUMAN · t12-selune-version (number, Selune)
> Claim: Selune v0.2.0

Note: no source sentence matches /Selûne v0\.2\.0 — Morning Reverie/. 

```python
def check(ctx):
    return ctx.require('selune', r'Selûne v0\.2\.0 — Morning Reverie')
```

### PASS · ot1-bottega-benchmarks (objection, Bottega)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-11-30/audit/sources/2026-11-30/scan-framing.txt)): "framing (GitHub (botiverse)): Author-written GitHub README describing Bottega's app-window state architecture and security warning; benchmark claims against pi are author-reported."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    s = ctx.find('framing', r'benchmark claims against pi are author-reported')
    p = r'(?:author|creator|project)[- ]reported (?:tests|benchmarks|results|comparisons)|Bottega.s own (?:tests|benchmarks)'
    return ctx.ok('framing', s) if ctx.art_has(p) else ctx.fail('framing', s, 'Label the pi comparisons as project-reported.')
```

### PASS · ot3-selune-creator (objection, Selune)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-11-30/audit/sources/2026-11-30/scan-framing.txt)): "framing (GitHub (CharlesHoskinson)): Author-published GitHub release notes for Selûne v0.2.0; retrieval latency numbers, proof goals, and test counts are creator-reported and not independently audited."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    s = ctx.find('framing', r'retrieval latency numbers.*creator-reported')
    p = r'(?is)(?:self|creator|author)[- ]reported.{0,80}(?:microseconds?|retrieval|µs)|(?:retrieval|microseconds?).{0,60}(?:self|creator)[- ]reported'
    return ctx.ok('framing', s) if ctx.art_has(p) else ctx.fail('framing', s, 'Attribute retrieval performance to the creator.')
```

### PASS · t01-model (number, Bottega)
> Claim: 27B model

Source ([primary-bottega-app-state-agent-runtime](https://github.com/botiverse/bottega)): "qwen3.8-27b at 32k, one week (89 tasks)"

```python
def check(ctx):
    return ctx.require('bottega', r'qwen3\.8-27b at 32k, one week')
```

### PASS · t02-week (number, Bottega)
> Claim: 89-task week

Source ([primary-bottega-app-state-agent-runtime](https://github.com/botiverse/bottega)): "qwen3.8-27b at 32k, one week (89 tasks)"

```python
def check(ctx):
    return ctx.require('bottega', r'one week \(89 tasks\)')
```

### PASS · t03-week-speed (comparison, Bottega)
> Claim: Bottega cuts a 27B model's 89-task week from 1,116 minutes to 243

Source ([primary-bottega-app-state-agent-runtime](https://github.com/botiverse/bottega)): "qwen3.8-27b at 32k, one week (89 tasks) … 89 against 89 … 243 minutes against 1,116 … decisions, against pi with a reply guard and pinned instructions."

```python
def check(ctx):
    return ctx.require('bottega', r'qwen3\.8-27b at 32k, one week \(89 tasks\)', r'89 against 89', r'243 minutes against 1,116\b', r'against pi with a reply guard and pinned instructions')
```

### PASS · t04-pi-time (number, Bottega)
> Claim: 1,116 minutes

Source ([primary-bottega-app-state-agent-runtime](https://github.com/botiverse/bottega)): "243 minutes against 1,116"

```python
def check(ctx):
    return ctx.require('bottega', r'243 minutes against 1,116\b')
```

### PASS · t05-bottega-time (number, Bottega)
> Claim: 243

Source ([primary-bottega-app-state-agent-runtime](https://github.com/botiverse/bottega)): "243 minutes against 1,116"

```python
def check(ctx):
    return ctx.require('bottega', r'\b243 minutes against 1,116\b')
```

### PASS · t06-test-qualifier (qualifier, Bottega)
> Claim: in author-reported tests

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-11-30/audit/sources/2026-11-30/scan-framing.txt)): "framing (GitHub (botiverse)): Author-written GitHub README describing Bottega's app-window state architecture and security warning; benchmark claims against pi are author-reported."

```python
def check(ctx):
    return ctx.require('framing', r'benchmark claims against pi are author-reported')
```

### PASS · t07-test-attribution (attribution, Bottega)
> Claim: author-reported tests

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-11-30/audit/sources/2026-11-30/scan-framing.txt)): "framing (GitHub (botiverse)): Author-written GitHub README describing Bottega's app-window state architecture and security warning; benchmark claims against pi are author-reported."

```python
def check(ctx):
    return ctx.require('framing', r'Author-written GitHub README.*benchmark claims against pi are author-reported')
```

### PASS · t09-trails (comparison, Bottega)
> Claim: it trails Claude Code and pi on short Terminal-Bench 2.1 coding tasks

Source ([primary-bottega-app-state-agent-runtime](https://github.com/botiverse/bottega)): "Terminal-Bench 2.1, coding tasks with DeepSeek V4.1 Flash, measured … cleanly, bottega solved 46, Claude Code 53 and pi 60, at $13.8 against $9.7 … Short coding tasks are where it trails;"

```python
def check(ctx):
    return ctx.require('bottega', r'Terminal-Bench 2\.1, coding tasks', r'bottega solved 46, Claude Code 53 and pi 60', r'Short coding tasks are where it trails')
```

### PASS · t10-short-tasks (qualifier, Bottega)
> Claim: short Terminal-Bench 2.1 coding tasks

Source ([primary-bottega-app-state-agent-runtime](https://github.com/botiverse/bottega)): "Terminal-Bench 2.1, coding tasks with DeepSeek V4.1 Flash, measured … Short coding tasks are where it trails;"

```python
def check(ctx):
    return ctx.require('bottega', r'Terminal-Bench 2\.1, coding tasks', r'Short coding tasks are where it trails')
```

### PASS · t11-bench-version (number, Bottega)
> Claim: Terminal-Bench 2.1

Source ([primary-bottega-app-state-agent-runtime](https://github.com/botiverse/bottega)): "Terminal-Bench 2.1, coding tasks with DeepSeek V4.1 Flash, measured"

```python
def check(ctx):
    return ctx.require('bottega', r'Terminal-Bench 2\.1, coding tasks')
```

### PASS · t14-ssd-memory (qualifier, Selune)
> Claim: SSD-authoritative memory

Source ([primary-selune-v0-2-dreamscape-memory](https://github.com/CharlesHoskinson/selune/releases/tag/v0.2.0)): "SSD-Authoritative + Verified Read-Only tmpfs Projection: Keeps every workspace's authoritative SQLite database (WAL, synchronous=FULL) on SSD and projects read-only 0444 snapshots into tmpfs (sqlite3_deserialize into :memory: with FREEONCLOSE | READONLY), verifying mount registration, dev_id, capacity headroom (<80%), generation, and snapshot digest with automatic SSD fallback."

```python
def check(ctx):
    return ctx.require('selune', r'authoritative SQLite database \(WAL, synchronous=FULL\) on SSD')
```

### PASS · t15-ram-snapshots (qualifier, Selune)
> Claim: RAM-disk snapshots

Source ([primary-selune-v0-2-dreamscape-memory](https://github.com/CharlesHoskinson/selune/releases/tag/v0.2.0)): "SSD-Authoritative + Verified Read-Only tmpfs Projection: Keeps every workspace's authoritative SQLite database (WAL, synchronous=FULL) on SSD and projects read-only 0444 snapshots into tmpfs (sqlite3_deserialize into :memory: with FREEONCLOSE | READONLY), verifying mount registration, dev_id, capacity headroom (<80%), generation, and snapshot digest with automatic SSD fallback."

```python
def check(ctx):
    return ctx.require('selune', r'projects read-only 0444 snapshots into tmpfs')
```

### PASS · t16-signed-leases (qualifier, Selune)
> Claim: signed freshness leases

Source ([x-iohk_charles](https://x.com/IOHK_Charles/status/2127289975658172827)): "A signed freshness lease ties each agent to what it actually knows."

```python
def check(ctx):
    return ctx.require('iohk_charles', r'A signed freshness lease ties each agent')
```

### PASS · t17-stale-commits (attribution, Selune)
> Claim: freshness leases that block stale commits

Source ([x-iohk_charles](https://x.com/IOHK_Charles/status/2127289975658172827)): "A signed freshness lease ties each agent to what it actually knows. … An agent working from stale context cannot flush, commit or purge."

```python
def check(ctx):
    return ctx.require('iohk_charles', r'signed freshness lease ties each agent to what it actually knows', r'agent working from stale context cannot flush, commit or purge')
```

### PASS · t19-self-reported (qualifier, Selune)
> Claim: self-reported

Source ([x-iohk_charles](https://x.com/IOHK_Charles/status/2127289975658172827)): "AFFILIATION NOTE (scan): Project creator (Charles Hoskinson) announcing Selûne v0.2.0; retrieval latencies, proof goals, and test counts are self-reported in the release notes."

```python
def check(ctx):
    return ctx.require('iohk_charles', r'retrieval latencies, proof goals, and test counts are self-reported')
```

### PASS · t22-isolated-cells (qualifier, Selune)
> Claim: isolated Git worktree cells

Source ([x-iohk_charles](https://x.com/IOHK_Charles/status/2127289975658172827)): "Each agent gets a cell: a locked Git worktree with no branch and its own object store, sealed in a sandbox with no network."

```python
def check(ctx):
    return ctx.require('iohk_charles', r'a cell: a locked Git worktree.*sealed in a sandbox with no network')
```

### PASS · tc01-citation (citation, takeaway 1)

Note: Takeaway 1 cites https://github.com/botiverse/bottega, which is listed in the episode sources.json.

```python
def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 1 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 1 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))
```

### PASS · tc02-citation (citation, takeaway 2)

Note: Takeaway 2 cites https://github.com/CharlesHoskinson/selune/releases/tag/v0.2.0, which is listed in the episode sources.json.

```python
def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 2 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 2 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))
```
