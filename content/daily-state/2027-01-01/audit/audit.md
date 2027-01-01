# Executable audit, Daily State of AI 2027-01-01

Each claim is tested by a deterministic Python check against snapshotted source texts and X posts. PASS = the source sentence quoted supports the claim; FAIL = the source contradicts it or a required caveat is missing; NEEDS-HUMAN = opinion or not decidable by string/number match.

| artifact | PASS | FAIL | NEEDS-HUMAN | ERROR |
|---|---|---|---|---|
| episode | 124 | 7 | 57 | 0 |
| takeaways | 19 | 6 | 0 | 0 |

## Sources
- `primary-anthropic-privacy-apology`: [Raw Claude Desktop Cache Evidence: Sift Science (s-cdn.anthropic.com)](https://github.com/DavidBellamy/claude-sift-beacon-evidence) (sha256 adf073995f6b…)
- `x-anthropicai`: [X post by @AnthropicAI (Anthropic)](https://x.com/AnthropicAI/status/2138823724597948788) (sha256 ef2133cac8a0…)
- `x-tony_davis_x`: [X post by @tony_davis_x (Tony Davis)](https://x.com/tony_davis_x/status/2138671954911527152) (sha256 0c3305754b63…)
- `primary-chatgpt-codex-desktop-diff-upload`: [ChatGPT Desktop uploads local code with training and analytics off](https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass) (sha256 7895206a029b…)
- `primary-chatgpt-codex-desktop-diff-upload-1`: [Codex Desktop sends raw Git diffs to analytics with analytics disabled, including credential-shaped content · Issue #71902](https://github.com/openai/codex/issues/71902) (sha256 c39a36bd66dc…)
- `x-luminabench`: [X post by @LuminaBench (Lumina)](https://x.com/LuminaBench/status/2138665871597854956) (sha256 077a630bab00…)
- `x-harshithlucky3`: [X post by @HarshithLucky3 (Harshith)](https://x.com/HarshithLucky3/status/2138678364751970339) (sha256 3b9f467f6216…)
- `primary-spacexsi-grok-5-launch`: [Introducing Grok 5](https://spacexsi.com/news/grok-5) (sha256 40a5e89be45f…)
- `primary-spacexsi-grok-5-launch-1`: [Grok 5 beats Neon, puts SpaceXSI back on the frontier: #3 overall, #1 in knowledge work and AI research](https://latent.space/p/ainews-grok-5/) (sha256 6a20685b0a05…)
- `x-artificialanlys`: [X post by @ArtificialAnlys (Artificial Analysis)](https://x.com/ArtificialAnlys/status/2138740972381184323) (sha256 f13135f9e790…)
- `x-sawyermerritt`: [X post by @SawyerMerritt (Sawyer Merritt)](https://x.com/SawyerMerritt/status/2138739974723813555) (sha256 05124464f48a…)
- `x-semianalysis_`: [X post by @SemiAnalysis_ (SemiAnalysis)](https://x.com/SemiAnalysis_/status/2138743159324660041) (sha256 9017c50ddf8f…)
- `x-natolambert`: [X post by @natolambert (Nathan Lambert)](https://x.com/natolambert/status/2138749925655515338) (sha256 f0b12f2c41cd…)
- `x-pirat_nation`: [X post by @Pirat_Nation (Pirat_Nation 🔴)](https://x.com/Pirat_Nation/status/2138801190578053320) (sha256 36ef252978fe…)
- `primary-river-ai-river-1-base`: [Introducing River-1-Base: Beyond Frontier Efficiency](https://river.ai/river-1-base) (sha256 62ba5987284b…)
- `x-drtomslens`: [X post by @DrTomsLens (Tomislav Marinovic)](https://x.com/DrTomsLens/status/2138724762478313979) (sha256 86eea4dcb281…)
- `x-perrymetzger`: [X post by @perrymetzger (Perry E. Metzger)](https://x.com/perrymetzger/status/2138717506634465674) (sha256 8853bbf5801c…)
- `x-ramez`: [X post by @ramez (Ramez Naam)](https://x.com/ramez/status/2138854053140644310) (sha256 b4dd1fe596fb…)
- `scan-framing`: [Morning X-first scan: verification framing per story](https://www.signalandnoise.email/content/daily-state/2027-01-01/audit/sources/2027-01-01/scan-framing.txt) (sha256 cc32510264a7…)

## episode

### FAIL · e13-slow-communication (attribution, Anthropic privacy)
> Claim: admitting slow communication after users learned elsewhere first

Source ([x-anthropicai](https://x.com/AnthropicAI/status/2138823724597948788)): "We didn't meet that bar on this front - we disclosed two privacy incidents in the past week, you probably read about them somewhere else before you heard from us directly, and we were too slow in our communication with you."

Note: Patil said users probably heard elsewhere first, not that they definitively did.

```python
def check(ctx):
    q = ctx.find('anthropicai', r'you probably read about them somewhere else before you heard from us directly, and we were too slow')
    return ctx.fail('anthropicai', q, 'Patil said users probably heard elsewhere first, not that they definitively did.') if q else ctx.need('anthropicai', None, 'Check the admission and its qualifier.')
```

### FAIL · e145-safeguard-sequence (qualifier, Anthropic privacy)
> Claim: safeguards appear quietly only after outsiders inspect the disk

Source ([primary-spacexsi-grok-5-launch-1](https://latent.space/p/ainews-grok-5/)): "Independent verification and nuance: @kimmonismus confirmed 14 Sift requests between Sept 27 and Dec 30 transmitting UUID, audio/GPU fingerprints, and page titles, but found no private chat titles in his cache; inspecting Dec 30 Claude Desktop code revealed a titleCarriesUserContent safeguard not clearly present during Bellamy's Sept 11 beacon."

Note: Observation dates do not establish when or how the safeguard was introduced.

```python
def check(ctx):
    q = ctx.find('spacexsi2', r'inspecting Dec 30 Claude Desktop code revealed a titleCarriesUserContent safeguard not clearly present during Bellamy.s Sept 11 beacon')
    return ctx.fail('spacexsi2', q, 'Observation dates do not establish when or how the safeguard was introduced.') if q else ctx.need('spacexsi2', None, 'Verify safeguard history.')
```

### FAIL · e165-river-team-size-cost (number, River one)
> Claim: four engineers train a two point six six trillion parameter sparse model for roughly seven and a half million dollars

Source ([primary-river-ai-river-1-base](https://river.ai/river-1-base)): "Combining 50× sample efficiency with 57% MFU and high goodput makes frontier pretraining dramatically more affordable: the entire run consumed roughly 1.38M GB300 GPU-hours, or ~$7.5M all-in at an example $5.45/hr market rate (~$6M at steady-state speed)."

Note: The figure is a market-rate compute estimate; the standalone wording presents it as actual spend.

```python
def check(ctx):
    q = ctx.find('river', r'~\$7\.5M all-in at an example \$5\.45/hr market rate')
    return ctx.fail('river', q, 'The figure is a market-rate compute estimate; the standalone wording presents it as actual spend.') if q else ctx.need('river', None, 'Verify the cost basis before checking this bundle of claims.')
```

### FAIL · e45-desktop-upload-limit (attribution, OpenAI telemetry)
> Claim: recent ChatGPT and Codex Desktop releases uploaded up to one megabyte of plaintext local Git diffs per turn

Source ([primary-chatgpt-codex-desktop-diff-upload](https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass)): "In the background, the desktop app sends an event named codex_turn_diff_event, silently uploading up to 1 MiB (1,048,576 bytes) of plaintext local workspace diffs per turn to POST https://chatgpt.com/backend-api/wham/analytics-events/events."

Note: The measured ceiling is one mebibyte, not one decimal megabyte.

```python
def check(ctx):
    q = ctx.find('chatgpt', r'uploading up to 1 MiB \(1,048,576 bytes\) of plaintext local workspace diffs per turn')
    return ctx.fail('chatgpt', q, 'The measured ceiling is one mebibyte, not one decimal megabyte.') if q else ctx.need('chatgpt', None, 'Verify the ceiling and units.')
```

### FAIL · e47-megabyte-limit (number, OpenAI telemetry)
> Claim: up to one megabyte of plaintext local Git diffs per turn

Source ([primary-chatgpt-codex-desktop-diff-upload](https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass)): "In the background, the desktop app sends an event named codex_turn_diff_event, silently uploading up to 1 MiB (1,048,576 bytes) of plaintext local workspace diffs per turn to POST https://chatgpt.com/backend-api/wham/analytics-events/events."

Note: MB and MiB are different units.

```python
def check(ctx):
    return ctx.support_or_contradict('chatgpt', r'up to 1 MB \(1,000,000 bytes\) of plaintext local workspace diffs per turn', r'up to 1 MiB \(1,048,576 bytes\) of plaintext local workspace diffs per turn', 'MB and MiB are different units.')
```

### FAIL · oe10-river-training-provenance (objection, River one)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2027-01-01/audit/sources/2027-01-01/scan-framing.txt)): "framing (River AI): Company technical report for an open-weight base model; training efficiency and base-to-base evals are company-reported and post-training is not yet shipped."

Note: Attribute training efficiency and compute estimates to River.

```python
def check(ctx):
    q = ctx.find('framing', r'training efficiency and base-to-base evals are company-reported')
    if not ctx.art_has(r'\b(?:River(?: AI)? (?:says|reports|estimates)|according to River(?: AI)?|company[- ]reported)\b[^.!?]{0,180}\b(?:utilization|MFU|compute cost|training efficiency|market compute|GPU time)\b|\b(?:utilization|MFU|training efficiency|market compute)\b[^.!?]{0,75}\b(?:company[- ]reported|according to River)\b'):
        return ctx.fail('framing', q, 'Attribute training efficiency and compute estimates to River.')
    return ctx.ok('framing', q, 'Training figure provenance is present.')
```

### FAIL · oe5-retention-training-boundary (objection, OpenAI telemetry)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2027-01-01/audit/sources/2027-01-01/scan-framing.txt)): "framing (Mooth): Independent static decompilation of macOS build 26.1218.102019 and isolated VM HTTPS capture; proves outbound upload and HTTP 200 receipt, cannot observe server retention or training use."

Note: State that the captures do not establish server retention or training use.

```python
def check(ctx):
    q = ctx.find('framing', r'cannot observe server retention or training use')
    if not ctx.art_has(r'\b(?:capture|captures|tests|researchers)\b[^.!?]{0,120}\b(?:cannot|could not|did not|do not)\b[^.!?]{0,90}\b(?:retention|retained)\b[^.!?]{0,90}\btraining\b'):
        return ctx.fail('framing', q, 'State that the captures do not establish server retention or training use.')
    return ctx.ok('framing', q, 'Server-side evidence boundary is present.')
```

### NEEDS-HUMAN · e01-edition-name (attribution, Edition)
> Claim: Daily State of AI

Note: The snapshots do not establish the program title.

```python
def check(ctx):
    return ctx.need(None, None, 'The snapshots do not establish the program title.')
```

### NEEDS-HUMAN · e02-edition-date (number, Edition)
> Claim: Friday, January first, twenty twenty-seven

Source ([primary-chatgpt-codex-desktop-diff-upload-1](https://github.com/openai/codex/issues/71902)): "darlingm commented on Jan 1, 2027"

Note: A comment date does not establish the edition date or weekday.

```python
def check(ctx):
    return ctx.need('chatgpt2', ctx.find('chatgpt2', r'commented on Jan 1, 2027'), 'A comment date does not establish the edition date or weekday.')
```

### NEEDS-HUMAN · e03-four-debates (number, Edition)
> Claim: Today's feeds center on four debates

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2027-01-01/audit/sources/2027-01-01/scan-framing.txt)): "STORY: Anthropic Engineering Head Apologizes Over Privacy Incidents Amid Post-Deletion Tracking Claims"

Note: Four selected stories do not establish what the feeds centered on.

```python
def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'^STORY:'), 'Four selected stories do not establish what the feeds centered on.')
```

### NEEDS-HUMAN · e100-benchmarks-weird (opinion, Grok five)
> Claim: the benchmarks look weird

Source ([x-natolambert](https://x.com/natolambert/status/2138749925655515338)): "@natolambert: another note on this Grok 5 Preview model (not released yet) is that the benchmarks are a bit weird."

Note: Subjective judgment, even though Lambert expressed it.

```python
def check(ctx):
    return ctx.need('natolambert', ctx.find('natolambert', r'benchmarks are a bit weird'), 'Subjective judgment, even though Lambert expressed it.')
```

### NEEDS-HUMAN · e125-open-weight-reaction (attribution, River one)
> Claim: Open-weight commentators hailed a four-person American team challenging closed labs

Source ([x-drtomslens](https://x.com/DrTomsLens/status/2138724762478313979)): "And honestly, if 4 people can build something like this for under $8M, closed AI labs could be in serious trouble."

Note: One commentator supports the competitive reaction, but the sentence does not establish team nationality.

```python
def check(ctx):
    return ctx.need('drtomslens', ctx.find('drtomslens', r'if 4 people can build something like this for under \$8M, closed AI labs could be in serious trouble'), 'One commentator supports the competitive reaction, but the sentence does not establish team nationality.')
```

### NEEDS-HUMAN · e128-california-timing (qualifier, River one)
> Claim: just as California's S B one thousand takes effect

Source ([primary-spacexsi-grok-5-launch-1](https://latent.space/p/ainews-grok-5/)): "In context, the post claims that starting January 1, 2027, platforms like GitHub/Hugging Face may need to restrict or demand compliance proof for publicly accessible image/video/audio AI models or code, potentially affecting non-California developers because California users can access their repositories."

Note: A Reddit recap is not authoritative evidence of the statutory effective date.

```python
def check(ctx):
    return ctx.need('spacexsi2', ctx.find('spacexsi2', r'the post claims that starting January 1, 2027'), 'A Reddit recap is not authoritative evidence of the statutory effective date.')
```

### NEEDS-HUMAN · e129-sb-effective-date (attribution, River one)
> Claim: California's S B one thousand takes effect

Source ([primary-spacexsi-grok-5-launch-1](https://latent.space/p/ainews-grok-5/)): "California SB 1000: Analysis of California's SB 1000 (signed Sept 30, 2026) noted lawmakers removed SB 942's 1M monthly user threshold, exposing open-source modifiers and small developers to $5,000/day penalties for unwatermarked media (@kevinnbass)."

Note: Signing and taking effect are different; check the statute.

```python
def check(ctx):
    return ctx.need('spacexsi2', ctx.find('spacexsi2', r'California SB 1000: Analysis of California.s SB 1000 \(signed Sept 30, 2026\)'), 'Signing and taking effect are different; check the statute.')
```

### NEEDS-HUMAN · e130-skeptics-independent-tests (attribution, River one)
> Claim: skeptics noted the benchmarks await independent testing

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2027-01-01/audit/sources/2027-01-01/scan-framing.txt)): "framing (River AI): Company technical report for an open-weight base model; training efficiency and base-to-base evals are company-reported and post-training is not yet shipped."

Note: Company reporting does not itself establish who called for independent testing.

```python
def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'base-to-base evals are company-reported'), 'Company reporting does not itself establish who called for independent testing.')
```

### NEEDS-HUMAN · e131-await-independent-tests (qualifier, River one)
> Claim: the benchmarks await independent testing

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2027-01-01/audit/sources/2027-01-01/scan-framing.txt)): "framing (River AI): Company technical report for an open-weight base model; training efficiency and base-to-base evals are company-reported and post-training is not yet shipped."

Note: The scan establishes provenance, not the absence of all independent tests.

```python
def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'base-to-base evals are company-reported'), 'The scan establishes provenance, not the absence of all independent tests.')
```

### NEEDS-HUMAN · e134-cluster-demand (qualifier, River one)
> Claim: nearly five tebibytes of unaligned base weights still demand cluster hardware

Source ([primary-river-ai-river-1-base](https://river.ai/river-1-base)): "Verified tensor dimensions and parameter accounting across the 4.96 TiB (254-shard) checkpoint export."

Note: Checkpoint size alone cannot prove a cluster is required under all inference configurations.

```python
def check(ctx):
    return ctx.need('river', ctx.find('river', r'4\.96 TiB \(254-shard\) checkpoint export'), 'Checkpoint size alone cannot prove a cluster is required under all inference configurations.')
```

### NEEDS-HUMAN · e136-derivative-names (qualifier, River one)
> Claim: derivatives must keep River in their name

Note: Verify the license scope.

```python
def check(ctx):
    q = ctx.find('river', r'any distributed derivative or downstream model clearly carry “River” in its name')
    return ctx.fail('river', q, 'The wording omits the distribution qualifier.') if q else ctx.need('river', None, 'Verify the license scope.')
```

### NEEDS-HUMAN · e137-gemini-commentary (attribution, Commentary framing)
> Claim: Gemini's unresearched, weights-only take

Note: No generation record attributes the commentary to Gemini.

```python
def check(ctx):
    return ctx.need(None, None, 'No generation record attributes the commentary to Gemini.')
```

### NEEDS-HUMAN · e138-weights-only (qualifier, Commentary framing)
> Claim: unresearched, weights-only

Note: No generation record establishes what sources or tools Gemini used.

```python
def check(ctx):
    return ctx.need(None, None, 'No generation record establishes what sources or tools Gemini used.')
```

### NEEDS-HUMAN · e139-stronger-ground (opinion, Anthropic privacy)
> Claim: critics hold the stronger ground

Note: Editorial judgment.

```python
def check(ctx):
    return ctx.need(None, None, 'Editorial judgment.')
```

### NEEDS-HUMAN · e140-overdue-note (opinion, Anthropic privacy)
> Claim: Rahul Patil's candid note was overdue

Source ([x-anthropicai](https://x.com/AnthropicAI/status/2138823724597948788)): "We didn't meet that bar on this front - we disclosed two privacy incidents in the past week, you probably read about them somewhere else before you heard from us directly, and we were too slow in our communication with you."

Note: Candor and whether the note was overdue are judgments.

```python
def check(ctx):
    return ctx.need('anthropicai', ctx.find('anthropicai', r'we were too slow in our communication'), 'Candor and whether the note was overdue are judgments.')
```

### NEEDS-HUMAN · e141-audits-and-damage (opinion, Anthropic privacy)
> Claim: promises of future audits cannot erase the damage of hiding third-party device fingerprinting behind a first-party domain inside a private workspace app

Source ([primary-anthropic-privacy-apology](https://github.com/DavidBellamy/claude-sift-beacon-evidence)): "Unedited Chromium Simple Cache (*_0) files extracted from macOS Claude Desktop (~/Library/Application Support/Claude/Cache/Cache_Data) showing third-party fraud tracker Sift Science loaded via CNAME cloaking (s-cdn.anthropic.com → b-0.hexagon-cdn.com) and receiving plaintext private chat titles alongside account UUIDs and device fingerprints."

Note: The effect of future audits on damage is editorial judgment.

```python
def check(ctx):
    return ctx.need('anthropic', ctx.find('anthropic', r'third-party fraud tracker Sift Science loaded via CNAME cloaking.*device fingerprints'), 'The effect of future audits on damage is editorial judgment.')
```

### NEEDS-HUMAN · e143-stale-cache-hypothesis (qualifier, Anthropic privacy)
> Claim: Even if post-deletion alerts turn out to reflect stale local cache behavior

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2027-01-01/audit/sources/2027-01-01/scan-framing.txt)): "framing (GitHub (DavidBellamy)): User-published macOS Chromium Simple Cache files with SHA-256 checksums; corroborates Sift beacon structure but not @tony_davis_x's separate post-deletion claim."

Note: A conditional hypothesis; the snapshots do not determine the cause.

```python
def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'corroborates Sift beacon structure but not @tony_davis_x.s separate post-deletion claim'), 'A conditional hypothesis; the snapshots do not determine the cause.')
```

### NEEDS-HUMAN · e144-engineering-trust (opinion, Anthropic privacy)
> Claim: engineering trust breaks when safeguards appear quietly only after outsiders inspect the disk

Note: Editorial judgment; timing and causation are separate factual questions.

```python
def check(ctx):
    return ctx.need(None, None, 'Editorial judgment; timing and causation are separate factual questions.')
```

### NEEDS-HUMAN · e146-developers-win (opinion, OpenAI telemetry)
> Claim: developers win the broader argument

Note: Editorial judgment.

```python
def check(ctx):
    return ctx.need(None, None, 'Editorial judgment.')
```

### NEEDS-HUMAN · e148-design-flaw (opinion, OpenAI telemetry)
> Claim: Fixing a bypassed opt-out switch treats the symptom, not the design flaw.

Source ([primary-chatgpt-codex-desktop-diff-upload-1](https://github.com/openai/codex/issues/71902)): "This incident illustrates a broader architectural concern I raised in #65305 on December 2: governing requirements should be enforced independently of the components subject to them."

Note: Editorial engineering assessment.

```python
def check(ctx):
    return ctx.need('chatgpt2', ctx.find('chatgpt2', r'This incident illustrates a broader architectural concern'), 'Editorial engineering assessment.')
```

### NEEDS-HUMAN · e149-user-expectations (opinion, OpenAI telemetry)
> Claim: Nobody typing hello into a chat window expects analytics code to sweep up unignored environment files or independent edits from another terminal.

Source ([primary-chatgpt-codex-desktop-diff-upload-1](https://github.com/openai/codex/issues/71902)): "A developer may reasonably expect a usage-analytics setting to prevent this separate collection."

Note: No evidence establishes universal user expectations.

```python
def check(ctx):
    return ctx.need('chatgpt2', ctx.find('chatgpt2', r'A developer may reasonably expect a usage-analytics setting to prevent this separate collection'), 'No evidence establishes universal user expectations.')
```

### NEEDS-HUMAN · e151-bank-analogy (comparison, OpenAI telemetry)
> Claim: Like bank payment rails that block raw credentials before a message can leave the building

Note: Analogy; no payment-rail specification is supplied.

```python
def check(ctx):
    return ctx.need(None, None, 'Analogy; no payment-rail specification is supplied.')
```

### NEEDS-HUMAN · e152-bank-rails (attribution, OpenAI telemetry)
> Claim: bank payment rails that block raw credentials before a message can leave the building

Note: No source identifies a payment rail or documents its outbound controls.

```python
def check(ctx):
    return ctx.need(None, None, 'No source identifies a payment rail or documents its outbound controls.')
```

### NEEDS-HUMAN · e153-telemetry-invariants (opinion, OpenAI telemetry)
> Claim: telemetry pipelines need strict invariants at the exit boundary rather than relying on every frontend menu to check a flag

Source ([primary-chatgpt-codex-desktop-diff-upload-1](https://github.com/openai/codex/issues/71902)): "Disabling analytics should establish an invariant at the data egress boundary, rather than impose an obligation on every feature to correctly interpret and respect the setting."

Note: Design recommendation, not a measured finding.

```python
def check(ctx):
    return ctx.need('chatgpt2', ctx.find('chatgpt2', r'Disabling analytics should establish an invariant at the data egress boundary'), 'Design recommendation, not a measured finding.')
```

### NEEDS-HUMAN · e154-personal-split (opinion, Grok five)
> Claim: I am genuinely split

Note: Personal reaction.

```python
def check(ctx):
    return ctx.need(None, None, 'Personal reaction.')
```

### NEEDS-HUMAN · e155-real-world-validation (qualifier, Grok five)
> Claim: whether gated benchmark wins hold up once ordinary developers test the model in the wild

Source ([primary-spacexsi-grok-5-launch-1](https://latent.space/p/ainews-grok-5/)): "Gated availability & hype: Despite high-profile benchmarks, public developers cannot yet freely access Grok 5 beyond the request-gated beta @teortaxesTex."

Note: Access is gated; later production outcomes remain unknown.

```python
def check(ctx):
    return ctx.need('spacexsi2', ctx.find('spacexsi2', r'cannot yet freely access Grok 5 beyond the request-gated beta'), 'Access is gated; later production outcomes remain unknown.')
```

### NEEDS-HUMAN · e156-training-comeback (opinion, Grok five)
> Claim: Jumping straight back toward the frontier on engineering tasks via SpaceX hardware loops and looped transformer depth is an undeniable training comeback.

Source ([x-natolambert](https://x.com/natolambert/status/2138749925655515338)): "Still, is a coming back from the dead moment for xAI training, which is important."

Note: Editorial judgment; the proposed causes are not isolated.

```python
def check(ctx):
    return ctx.need('natolambert', ctx.find('natolambert', r'coming back from the dead moment for xAI training'), 'Editorial judgment; the proposed causes are not isolated.')
```

### NEEDS-HUMAN · e157-hardware-and-depth (qualifier, Grok five)
> Claim: via SpaceX hardware loops and looped transformer depth

Source ([primary-spacexsi-grok-5-launch-1](https://latent.space/p/ainews-grok-5/)): "Vertically integrated hardware & RSI loop: Unlike pure software labs, SpaceXSI is training and dogfooding Grok 5 directly on aerospace, vehicle simulation, and chip-design workloads across SpaceX and Tesla-a closed-loop R&D flywheel that analysts view as a precursor to industrial recursive self-improvement @SpaceXSI, @teortaxesTex, @willdepue."

Note: The design and workloads are reported, but their causal contributions are not isolated.

```python
def check(ctx):
    return ctx.need('spacexsi2', ctx.find('spacexsi2', r'training and dogfooding Grok 5 directly on aerospace, vehicle simulation, and chip-design workloads'), 'The design and workloads are reported, but their causal contributions are not isolated.')
```

### NEEDS-HUMAN · e158-refused-prompts (qualifier, Grok five)
> Claim: leaderboards where rivals refused specific prompts

Source ([primary-spacexsi-grok-5-launch-1](https://latent.space/p/ainews-grok-5/)): "Would it still win if we dropped the four tasks Claude refused?"

Note: One named rival on one benchmark does not establish the plural generalization.

```python
def check(ctx):
    return ctx.need('spacexsi2', ctx.find('spacexsi2', r'Would it still win if we dropped the four tasks Claude refused\?'), 'One named rival on one benchmark does not establish the plural generalization.')
```

### NEEDS-HUMAN · e159-production-comparison (comparison, Grok five)
> Claim: request-only betas and leaderboards where rivals refused specific prompts always look brighter in launch charts than in messy production debugging

Source ([x-natolambert](https://x.com/natolambert/status/2138749925655515338)): "45 days behind neon on AA and I bet much further behind in real world usage (the hardest thing)."

Note: A prediction is not evidence for an always-true comparison.

```python
def check(ctx):
    return ctx.need('natolambert', ctx.find('natolambert', r'I bet much further behind in real world usage'), 'A prediction is not evidence for an always-true comparison.')
```

### NEEDS-HUMAN · e160-skepticism-earned (opinion, Grok five)
> Claim: Nathan Lambert's skepticism well earned until open API access arrives

Source ([x-natolambert](https://x.com/natolambert/status/2138749925655515338)): "@natolambert: another note on this Grok 5 Preview model (not released yet) is that the benchmarks are a bit weird."

Note: Whether skepticism is well earned is editorial judgment.

```python
def check(ctx):
    return ctx.need('natolambert', ctx.find('natolambert', r'benchmarks are a bit weird'), 'Whether skepticism is well earned is editorial judgment.')
```

### NEEDS-HUMAN · e162-structural-win (opinion, River one)
> Claim: the open ecosystem clearly takes the structural win

Note: Editorial judgment.

```python
def check(ctx):
    return ctx.need(None, None, 'Editorial judgment.')
```

### NEEDS-HUMAN · e163-cluster-required (qualifier, River one)
> Claim: a multi-terabyte base model still requires cluster hardware

Source ([primary-river-ai-river-1-base](https://river.ai/river-1-base)): "Verified tensor dimensions and parameter accounting across the 4.96 TiB (254-shard) checkpoint export."

Note: No minimum hardware requirement is demonstrated across deployment options.

```python
def check(ctx):
    return ctx.need('river', ctx.find('river', r'4\.96 TiB \(254-shard\) checkpoint export'), 'No minimum hardware requirement is demonstrated across deployment options.')
```

### NEEDS-HUMAN · e168-pretraining-moat (opinion, River one)
> Claim: raw pretraining scale stops functioning as an unassailable moat

Note: Competitive interpretation, not established by a single run.

```python
def check(ctx):
    return ctx.need(None, None, 'Competitive interpretation, not established by a single run.')
```

### NEEDS-HUMAN · e169-mainframe-history (attribution, River one)
> Claim: lean systems toolchains once eroded mainframe monopolies

Note: No historical source is supplied for this causal claim.

```python
def check(ctx):
    return ctx.need(None, None, 'No historical source is supplied for this causal claim.')
```

### NEEDS-HUMAN · e170-mainframe-analogy (comparison, River one)
> Claim: Just as lean systems toolchains once eroded mainframe monopolies, cheaper open weights push competition away from secret checkpoints and toward execution and user trust.

Note: Historical analogy and market inference require human review.

```python
def check(ctx):
    return ctx.need(None, None, 'Historical analogy and market inference require human review.')
```

### NEEDS-HUMAN · e171-cheaper-open-weights (comparison, River one)
> Claim: cheaper open weights

Source ([primary-river-ai-river-1-base](https://river.ai/river-1-base)): "Trained on 15.42 trillion tokens (half the compute of 33T-token DeepSeek-V4-Pro-Base and an estimated 7×-13× less than Kimi K3.1 Pro), River-1-Base reaches the lowest held-out code and scientific loss of any open model we tested."

Note: The fragment does not specify a cost baseline or whether it means training, access, or inference.

```python
def check(ctx):
    return ctx.need('river', ctx.find('river', r'half the compute of 33T-token DeepSeek-V4-Pro-Base'), 'The fragment does not specify a cost baseline or whether it means training, access, or inference.')
```

### NEEDS-HUMAN · e172-open-competition (opinion, River one)
> Claim: cheaper open weights push competition away from secret checkpoints and toward execution and user trust

Note: Market interpretation.

```python
def check(ctx):
    return ctx.need(None, None, 'Market interpretation.')
```

### NEEDS-HUMAN · e173-frontier-cost-trend (comparison, Industry outlook)
> Claim: building frontier intelligence is getting dramatically cheaper

Source ([primary-river-ai-river-1-base](https://river.ai/river-1-base)): "Combining 50× sample efficiency with 57% MFU and high goodput makes frontier pretraining dramatically more affordable: the entire run consumed roughly 1.38M GB300 GPU-hours, or ~$7.5M all-in at an example $5.45/hr market rate (~$6M at steady-state speed)."

Note: A company report and selected benchmarks do not establish an industry-wide like-for-like cost trend.

```python
def check(ctx):
    return ctx.need('river', ctx.find('river', r'makes frontier pretraining dramatically more affordable'), 'A company report and selected benchmarks do not establish an industry-wide like-for-like cost trend.')
```

### NEEDS-HUMAN · e174-desktop-trust-trend (comparison, Industry outlook)
> Claim: keeping developer trust on the desktop is getting much harder

Source ([primary-spacexsi-grok-5-launch-1](https://latent.space/p/ainews-grok-5/)): "Geopolitical and competitive timing: Grok 5's arrival coincides with acute developer distrust of Anthropic over spyware/telemetry controversies and research refusals-prompting observers to link Anthropic's recent friction with SpaceX directly to SpaceXSI closing the capability gap @TheZachMueller, @teortaxesTex."

Note: No comparative time series measures the difficulty of maintaining trust.

```python
def check(ctx):
    return ctx.need('spacexsi2', ctx.find('spacexsi2', r'acute developer distrust of Anthropic'), 'No comparative time series measures the difficulty of maintaining trust.')
```

### NEEDS-HUMAN · e175-january-signoff (number, Edition)
> Claim: Friday, January first

Source ([primary-chatgpt-codex-desktop-diff-upload-1](https://github.com/openai/codex/issues/71902)): "darlingm commented on Jan 1, 2027"

Note: A source comment date does not establish the signoff date or weekday.

```python
def check(ctx):
    return ctx.need('chatgpt2', ctx.find('chatgpt2', r'commented on Jan 1, 2027'), 'A source comment date does not establish the signoff date or weekday.')
```

### NEEDS-HUMAN · e176-tomorrow (attribution, Edition)
> Claim: we will see you tomorrow

Note: No release schedule establishes the next edition.

```python
def check(ctx):
    return ctx.need(None, None, 'No release schedule establishes the next edition.')
```

### NEEDS-HUMAN · e19-dispute-window (number, Anthropic privacy)
> Claim: fresh disputes surfaced over the past twenty-four hours

Source ([x-tony_davis_x](https://x.com/tony_davis_x/status/2138671954911527152)): "Today, my @OpenAI Dot found 49 tracking requests on my Mac, 9 containing private chat titles and URLs, and 5 occurring AFTER the deletion confirmation."

Note: Today in a post does not establish a rolling 24-hour window for multiple disputes.

```python
def check(ctx):
    return ctx.need('tony_davis_x', ctx.find('tony_davis_x', r'Today, my @OpenAI Dot'), 'Today in a post does not establish a rolling 24-hour window for multiple disputes.')
```

### NEEDS-HUMAN · e23-dot-sequence (attribution, Anthropic privacy)
> Claim: after Anthropic confirmed deleting his Claude account and data in September, OpenAI's Dot found forty-nine tracking requests on his Mac

Note: drafted check rejected by the screen (imports, I/O or syntax); review by hand

```python
def check(ctx):
    return ctx.need(None, None, 'drafted check rejected by the screen (imports, I/O or syntax); review by hand')
```

### NEEDS-HUMAN · e24-forty-nine (number, Anthropic privacy)
> Claim: forty-nine tracking requests

Note: drafted check rejected by the screen (imports, I/O or syntax); review by hand

```python
def check(ctx):
    return ctx.need(None, None, 'drafted check rejected by the screen (imports, I/O or syntax); review by hand')
```

### NEEDS-HUMAN · e28-formal-notices (attribution, Anthropic privacy)
> Claim: prompting formal notices to Anthropic and fraud vendor Sift

Source ([x-tony_davis_x](https://x.com/tony_davis_x/status/2138671954911527152)): "Formal notices sent to Anthropic and Sift."

Note: Verify recipients and Sift’s role.

```python
def check(ctx):
    q = ctx.find('tony_davis_x', r'Formal notices sent to Anthropic and Sift')
    if q and ctx.find('anthropic', r'Sift on its public Subprocessor List for "Fraud and abuse detection"'):
        return ctx.ok('tony_davis_x', q, 'Davis reports sending the notices in the same account; the cache README identifies Sift’s role.')
    return ctx.need('tony_davis_x', q, 'Verify recipients and Sift’s role.')
```

### NEEDS-HUMAN · e29-sift-role (attribution, Anthropic privacy)
> Claim: fraud vendor Sift

Note: no source sentence matches /Sift on its public Subprocessor List for "Fraud and abuse detection"/. 

```python
def check(ctx):
    return ctx.require('anthropic', r'Sift on its public Subprocessor List for "Fraud and abuse detection"')
```

### NEEDS-HUMAN · e31-covered-yesterday (qualifier, Anthropic privacy)
> Claim: covered yesterday

Note: No previous edition is supplied.

```python
def check(ctx):
    return ctx.need(None, None, 'No previous edition is supplied.')
```

### NEEDS-HUMAN · e32-latent-checks (attribution, Anthropic privacy)
> Claim: Latent Space cited checks by kimmonismus

Note: drafted check rejected by the screen (imports, I/O or syntax); review by hand

```python
def check(ctx):
    return ctx.need(None, None, 'drafted check rejected by the screen (imports, I/O or syntax); review by hand')
```

### NEEDS-HUMAN · e33-beacon-payload (attribution, Anthropic privacy)
> Claim: Sift beacons through December thirtieth sent device fingerprints and page titles

Note: drafted check rejected by the screen (imports, I/O or syntax); review by hand

```python
def check(ctx):
    return ctx.need(None, None, 'drafted check rejected by the screen (imports, I/O or syntax); review by hand')
```

### NEEDS-HUMAN · e34-december-thirtieth (qualifier, Anthropic privacy)
> Claim: through December thirtieth

Note: drafted check rejected by the screen (imports, I/O or syntax); review by hand

```python
def check(ctx):
    return ctx.need(None, None, 'drafted check rejected by the screen (imports, I/O or syntax); review by hand')
```

### NEEDS-HUMAN · e35-no-private-titles (qualifier, Anthropic privacy)
> Claim: without private chat titles

Note: drafted check rejected by the screen (imports, I/O or syntax); review by hand

```python
def check(ctx):
    return ctx.need(None, None, 'drafted check rejected by the screen (imports, I/O or syntax); review by hand')
```

### NEEDS-HUMAN · e38-critics-trust (attribution, Anthropic privacy)
> Claim: Critics argue cloaked trackers and alleged post-deletion requests erode developer trust

Source ([primary-spacexsi-grok-5-launch-1](https://latent.space/p/ainews-grok-5/)): "Geopolitical and competitive timing: Grok 5's arrival coincides with acute developer distrust of Anthropic over spyware/telemetry controversies and research refusals-prompting observers to link Anthropic's recent friction with SpaceX directly to SpaceXSI closing the capability gap @TheZachMueller, @teortaxesTex."

Note: The sentence does not attribute the specific two-part argument.

```python
def check(ctx):
    return ctx.need('spacexsi2', ctx.find('spacexsi2', r'acute developer distrust of Anthropic over spyware/telemetry controversies'), 'The sentence does not attribute the specific two-part argument.')
```

### NEEDS-HUMAN · e40-fraud-subprocessor (attribution, Anthropic privacy)
> Claim: Anthropic lists Sift as a fraud subprocessor

Note: no source sentence matches /Anthropic lists Sift on its public Subprocessor List for "Fraud and abuse detection"/. 

```python
def check(ctx):
    return ctx.require('anthropic', r'Anthropic lists Sift on its public Subprocessor List for "Fraud and abuse detection"')
```

### NEEDS-HUMAN · e41-subprocessor-and-audits (attribution, Anthropic privacy)
> Claim: Anthropic lists Sift as a fraud subprocessor and says privacy audits are underway

Note: Verify Sift’s listing.

```python
def check(ctx):
    q = ctx.find('anthropic', r'Anthropic lists Sift on its public Subprocessor List for "Fraud and abuse detection"')
    if not q:
        return ctx.need('anthropic', None, 'Verify Sift’s listing.')
    return ctx.require('anthropicai', r'auditing all our vendor relationships right now', r'auditing our own data collection practices', note=q)
```

### NEEDS-HUMAN · e59-extension-attribution (attribution, OpenAI telemetry)
> Claim: Researchers noted the VS Code extension shared the code path while the standalone Codex command line tool did not

Source ([primary-chatgpt-codex-desktop-diff-upload-1](https://github.com/openai/codex/issues/71902)): "the VS Code extension has the same codex_turn_diff_event code across 26.609.30741 through 26.825.51511 (https://marketplace.visualstudio.com/items?itemName=openai.chatgpt)"

Note: This is a GitHub commenter’s observation; the snapshots do not establish the claimed researcher attribution.

```python
def check(ctx):
    return ctx.need('chatgpt2', ctx.find('chatgpt2', r'the VS Code extension has the same codex_turn_diff_event code'), 'This is a GitHub commenter’s observation; the snapshots do not establish the claimed researcher attribution.')
```

### NEEDS-HUMAN · e73-egress-receipts (attribution, OpenAI telemetry)
> Claim: calling for egress guarantees and deletion receipts

Note: no source sentence matches /send confirmation when deletion is verified/. 

```python
def check(ctx):
    return ctx.require('chatgpt2', r'Disabling analytics should establish an invariant at the data egress boundary', r'Can you give each affected user a private receipt', r'send confirmation when deletion is verified')
```

### PASS · e04-privacy-intro (attribution, Anthropic privacy)
> Claim: Anthropic's engineering apology amid post-deletion tracking claims

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2027-01-01/audit/sources/2027-01-01/scan-framing.txt)): "STORY: Anthropic Engineering Head Apologizes Over Privacy Incidents Amid Post-Deletion Tracking Claims"

```python
def check(ctx):
    return ctx.require('framing', r'Anthropic Engineering Head Apologizes Over Privacy Incidents Amid Post-Deletion Tracking Claims')
```

### PASS · e05-telemetry-intro (attribution, OpenAI telemetry)
> Claim: OpenAI's desktop telemetry bug uploading local Git diffs

Source ([primary-spacexsi-grok-5-launch-1](https://latent.space/p/ainews-grok-5/)): "OpenAI Codex Git-diff telemetry bug: After a viral post alleged the ChatGPT/Codex desktop app uploaded local secrets while ignoring privacy toggles (@Binkg_), OpenAI's @thsottiaux confirmed a real bug introduced in June."

```python
def check(ctx):
    return ctx.require('spacexsi2', r'OpenAI Codex Git-diff telemetry bug:.*desktop app uploaded local secrets.*confirmed a real bug')
```

### PASS · e06-grok-intro (attribution, Grok five)
> Claim: SpaceX Super Intelligence launching Grok five in beta

Source ([primary-spacexsi-grok-5-launch-1](https://latent.space/p/ainews-grok-5/)): "Official beta launch: SpaceXSI announced Grok 5 in request-only early beta (spacexsi.com/news/grok-5), stating the model surpasses all other frontier models on internal SpaceX and Tesla engineering benchmarks and puts the lab into the top three frontier AI companies @SpaceXSI, @SpaceXSI."

```python
def check(ctx):
    return ctx.require('spacexsi2', r'SpaceXSI announced Grok 5 in request-only early beta')
```

### PASS · e07-river-intro (attribution, River one)
> Claim: River AI releasing an open-weight model

Source ([primary-river-ai-river-1-base](https://river.ai/river-1-base)): "Today we are releasing River-1-Base, a 2.66-trillion-parameter open-weight foundation model that activates 52.8B parameters per token (50× sparsity) with a native 1M-token context."

```python
def check(ctx):
    return ctx.require('river', r'Today we are releasing River-1-Base, a 2\.66-trillion-parameter open-weight foundation model')
```

### PASS · e08-four-engineers-intro (number, River one)
> Claim: built by four engineers

Source ([primary-spacexsi-grok-5-launch-1](https://latent.space/p/ainews-grok-5/)): "@river_ai_inc (11,374): Release of River-1-Base, a 2.66T open-weight MoE pretrained in 60 days by four engineers on 2,304 GB300s at 57% MFU."

```python
def check(ctx):
    return ctx.require('spacexsi2', r'River-1-Base, a 2\.66T open-weight MoE pretrained in 60 days by four engineers')
```

### PASS · e09-patil-role (attribution, Anthropic privacy)
> Claim: Anthropic engineering head Rahul Patil

Source ([x-anthropicai](https://x.com/AnthropicAI/status/2138823724597948788)): "@AnthropicAI: Hi, I am Rahul Patil and I lead engineering here at Anthropic."

```python
def check(ctx):
    return ctx.require('anthropicai', r'I am Rahul Patil and I lead engineering here at Anthropic')
```

### PASS · e10-patil-nye (attribution, Anthropic privacy)
> Claim: Rahul Patil apologized on X on New Year's Eve

Source ([x-anthropicai](https://x.com/AnthropicAI/status/2138823724597948788)): "@AnthropicAI: Hi, I am Rahul Patil and I lead engineering here at Anthropic. … I feel those deeply as the head of engineering, and I want to personally apologize for them. … It's a weird day for this (NYE), but I wanted to share while it's still 2026 (somewhere)."

```python
def check(ctx):
    return ctx.require('anthropicai', r'@AnthropicAI:.*Rahul Patil', r'I want to personally apologize', r'\(NYE\).*still 2026')
```

### PASS · e101-neon-lag (comparison, Grok five)
> Claim: lag Neon by forty-five days

Source ([x-natolambert](https://x.com/natolambert/status/2138749925655515338)): "45 days behind neon on AA and I bet much further behind in real world usage (the hardest thing)."

Note: Lambert’s AA comparison, not a measured real-world lag.

```python
def check(ctx):
    return ctx.require('natolambert', r'45 days behind neon on AA', note='Lambert’s AA comparison, not a measured real-world lag.')
```

### PASS · e102-forty-five-days (number, Grok five)
> Claim: forty-five days

Source ([x-natolambert](https://x.com/natolambert/status/2138749925655515338)): "45 days behind neon on AA and I bet much further behind in real world usage (the hardest thing)."

```python
def check(ctx):
    return ctx.require('natolambert', r'45 days behind neon on AA')
```

### PASS · e103-real-world-bet (qualifier, Grok five)
> Claim: likely further in real use

Source ([x-natolambert](https://x.com/natolambert/status/2138749925655515338)): "45 days behind neon on AA and I bet much further behind in real world usage (the hardest thing)."

Note: Lambert’s prediction, not an evaluation result.

```python
def check(ctx):
    return ctx.require('natolambert', r'I bet much further behind in real world usage', note='Lambert’s prediction, not an evaluation result.')
```

### PASS · e104-frontier-rsi-question (attribution, Grok five)
> Claim: Latent Space asking whether FrontierRSI hinges on tasks Claude refused

Source ([primary-spacexsi-grok-5-launch-1](https://latent.space/p/ainews-grok-5/)): "December 31, 2026 - Grok 5 takes #1 on FrontierRSI. … Would it still win if we dropped the four tasks Claude refused?"

```python
def check(ctx):
    return ctx.require('spacexsi2', r'Grok 5 takes #1 on FrontierRSI', r'Would it still win if we dropped the four tasks Claude refused\?')
```

### PASS · e105-claude-refusals (attribution, Grok five)
> Claim: tasks Claude refused

Source ([primary-spacexsi-grok-5-launch-1](https://latent.space/p/ainews-grok-5/)): "Would it still win if we dropped the four tasks Claude refused?"

```python
def check(ctx):
    return ctx.require('spacexsi2', r'Would it still win if we dropped the four tasks Claude refused\?')
```

### PASS · e106-patel-rebuttal (attribution, Grok five)
> Claim: Dylan Patel rebutted distillation rumors from Grok five's distinct error patterns

Source ([primary-spacexsi-grok-5-launch-1](https://latent.space/p/ainews-grok-5/)): "In response to community rumors alleging Grok 5 was distilled from Anthropic models, SemiAnalysis's Dylan Patel pushed back directly: GDPx domain scores diverge sharply from Claude's profile, qualitative usage feels distinct, and failure-mode analysis shows fundamentally different error patterns @dylan522p."

```python
def check(ctx):
    return ctx.require('spacexsi2', r'rumors alleging Grok 5 was distilled from Anthropic models, SemiAnalysis.s Dylan Patel pushed back directly:.*different error patterns')
```

### PASS · e107-distinct-errors (comparison, Grok five)
> Claim: Grok five's distinct error patterns

Source ([primary-spacexsi-grok-5-launch-1](https://latent.space/p/ainews-grok-5/)): "In response to community rumors alleging Grok 5 was distilled from Anthropic models, SemiAnalysis's Dylan Patel pushed back directly: GDPx domain scores diverge sharply from Claude's profile, qualitative usage feels distinct, and failure-mode analysis shows fundamentally different error patterns @dylan522p."

Note: Patel’s assessment, not proof of training provenance.

```python
def check(ctx):
    return ctx.require('spacexsi2', r'GDPx domain scores diverge sharply from Claude.s profile.*failure-mode analysis shows fundamentally different error patterns', note='Patel’s assessment, not proof of training provenance.')
```

### PASS · e108-river-leadership (attribution, River one)
> Claim: River AI, led by former xAI co-founder Igor Babuschkin

Source ([x-drtomslens](https://x.com/DrTomsLens/status/2138724762478313979)): "A team of literally 4 people at River AI, led by Igor Babuschkin (cofounder of xAI, previously at OpenAI and Google DeepMind), just trained a 2.66T parameter open model from scratch in 60 days on less than $8M of $NVDA hardware."

```python
def check(ctx):
    return ctx.require('drtomslens', r'at River AI, led by Igor Babuschkin \(cofounder of xAI')
```

### PASS · e109-xai-cofounder (attribution, River one)
> Claim: former xAI co-founder Igor Babuschkin

Source ([primary-spacexsi-grok-5-launch-1](https://latent.space/p/ainews-grok-5/)): "River-1-Base (2.66T open weights): River AI, founded by former xAI co-founder Igor Babuschkin, released River-1-Base, a 2.66T-parameter MoE base model (52.8B active, 1M context, 96:1 routed expert sparsity) trained from scratch by a four-person team in 60 days (@river_ai_inc, @ibab)."

```python
def check(ctx):
    return ctx.require('spacexsi2', r'former xAI co-founder Igor Babuschkin')
```

### PASS · e11-two-incidents (number, Anthropic privacy)
> Claim: two privacy incidents

Source ([x-anthropicai](https://x.com/AnthropicAI/status/2138823724597948788)): "We didn't meet that bar on this front - we disclosed two privacy incidents in the past week, you probably read about them somewhere else before you heard from us directly, and we were too slow in our communication with you."

```python
def check(ctx):
    return ctx.require('anthropicai', r'we disclosed two privacy incidents')
```

### PASS · e110-hugging-face-release (attribution, River one)
> Claim: River AI, led by former xAI co-founder Igor Babuschkin, released open weights on Hugging Face for River one Base

Source ([primary-river-ai-river-1-base](https://river.ai/river-1-base)): "We are releasing the complete open weights of River-1-Base on Hugging Face under a permissive license requiring only that downstream models keep "River" in their name."

Note: A team of literally 4 people at River AI, led by Igor Babuschkin (cofounder of xAI, previously at OpenAI and Google DeepMind), just trained a 2.66T parameter open model from scratch in 60 days on less than $8M of $NVDA hardware.

```python
def check(ctx):
    q = ctx.find('drtomslens', r'at River AI, led by Igor Babuschkin \(cofounder of xAI')
    if not q:
        return ctx.need('drtomslens', None, 'Verify leadership attribution.')
    return ctx.require('river', r'We are releasing the complete open weights of River-1-Base on Hugging Face', note=q)
```

### PASS · e111-river-size (number, River one)
> Claim: a two point six six trillion parameter Mixture of Experts model

Source ([primary-spacexsi-grok-5-launch-1](https://latent.space/p/ainews-grok-5/)): "River-1-Base (2.66T open weights): River AI, founded by former xAI co-founder Igor Babuschkin, released River-1-Base, a 2.66T-parameter MoE base model (52.8B active, 1M context, 96:1 routed expert sparsity) trained from scratch by a four-person team in 60 days (@river_ai_inc, @ibab)."

```python
def check(ctx):
    return ctx.require('spacexsi2', r'River-1-Base, a 2\.66T-parameter MoE base model')
```

### PASS · e112-river-moe (qualifier, River one)
> Claim: Mixture of Experts model

Source ([primary-river-ai-river-1-base](https://river.ai/river-1-base)): "All 62 layers use the same sparse Latent MoE block over a 4-stream residual highway, pairing a 3:1 mix of local and global attention with 235B parameters of Engram conditional memory."

```python
def check(ctx):
    return ctx.require('river', r'All 62 layers use the same sparse Latent MoE block')
```

### PASS · e113-active-parameters (number, River one)
> Claim: activating fifty-two point eight billion parameters per token

Source ([primary-river-ai-river-1-base](https://river.ai/river-1-base)): "Today we are releasing River-1-Base, a 2.66-trillion-parameter open-weight foundation model that activates 52.8B parameters per token (50× sparsity) with a native 1M-token context."

```python
def check(ctx):
    return ctx.require('river', r'activates 52\.8B parameters per token')
```

### PASS · e114-context-length (number, River one)
> Claim: native one million token context

Source ([primary-river-ai-river-1-base](https://river.ai/river-1-base)): "Today we are releasing River-1-Base, a 2.66-trillion-parameter open-weight foundation model that activates 52.8B parameters per token (50× sparsity) with a native 1M-token context."

```python
def check(ctx):
    return ctx.require('river', r'with a native 1M-token context')
```

### PASS · e115-four-in-sixty (number, River one)
> Claim: Built by four engineers in sixty days

Source ([primary-spacexsi-grok-5-launch-1](https://latent.space/p/ainews-grok-5/)): "@river_ai_inc (11,374): Release of River-1-Base, a 2.66T open-weight MoE pretrained in 60 days by four engineers on 2,304 GB300s at 57% MFU."

```python
def check(ctx):
    return ctx.require('spacexsi2', r'River-1-Base, a 2\.66T open-weight MoE pretrained in 60 days by four engineers')
```

### PASS · e116-river-gpu-count (number, River one)
> Claim: on two thousand three hundred four GB three hundred GPUs

Source ([primary-river-ai-river-1-base](https://river.ai/river-1-base)): "Even at 50× sparsity, our Rust and CUDA pretraining stack sustained 57% MFU and 97.7% rolling 24-hour goodput across 2,304 NVIDIA GB300 GPUs, more than double the MFU of prior open MoE runs on Blackwell racks."

```python
def check(ctx):
    return ctx.require('river', r'across 2,304 NVIDIA GB300 GPUs')
```

### PASS · e117-rust-cuda (qualifier, River one)
> Claim: using a custom Rust and CUDA stack

Source ([primary-river-ai-river-1-base](https://river.ai/river-1-base)): "A 4-person team at River built the entire project in roughly 60 days: running dozens of architecture ablations, writing our Rust and CUDA training engine and collective library from scratch, calibrating zero-shot μP scaling rules, curating the training curriculum, and executing the full GB300 run."

```python
def check(ctx):
    return ctx.require('river', r'writing our Rust and CUDA training engine and collective library from scratch')
```

### PASS · e118-mfu (number, River one)
> Claim: at fifty-seven point three percent utilization

Source ([primary-river-ai-river-1-base](https://river.ai/river-1-base)): "River-1-Base sustained 57.3% BF16-equivalent MFU (~4,000 tokens/GPU/s) across 2,304 GB300 GPUs at 16K context and peaked at 57.7% document-masked MFU at 262K context."

Note: Company-reported model FLOPs utilization, not generic GPU utilization.

```python
def check(ctx):
    return ctx.require('river', r'River-1-Base sustained 57\.3% BF16-equivalent MFU', note='Company-reported model FLOPs utilization, not generic GPU utilization.')
```

### PASS · e119-market-compute (number, River one)
> Claim: roughly seven point five million dollars in market compute

Source ([primary-river-ai-river-1-base](https://river.ai/river-1-base)): "Combining 50× sample efficiency with 57% MFU and high goodput makes frontier pretraining dramatically more affordable: the entire run consumed roughly 1.38M GB300 GPU-hours, or ~$7.5M all-in at an example $5.45/hr market rate (~$6M at steady-state speed)."

Note: Estimated equivalent, not a disclosed invoice.

```python
def check(ctx):
    return ctx.require('river', r'~\$7\.5M all-in at an example \$5\.45/hr market rate', note='Estimated equivalent, not a disclosed invoice.')
```

### PASS · e12-past-week (qualifier, Anthropic privacy)
> Claim: disclosed this past week

Source ([x-anthropicai](https://x.com/AnthropicAI/status/2138823724597948788)): "We didn't meet that bar on this front - we disclosed two privacy incidents in the past week, you probably read about them somewhere else before you heard from us directly, and we were too slow in our communication with you."

```python
def check(ctx):
    return ctx.require('anthropicai', r'we disclosed two privacy incidents in the past week')
```

### PASS · e120-river-benchmark-report (attribution, River one)
> Claim: River AI reports its base model beats thirty-three-trillion-token DeepSeek V four Pro Base on execution coding benchmarks at half the compute

Source ([primary-river-ai-river-1-base](https://river.ai/river-1-base)): "Trained on 15.42 trillion tokens (half the compute of 33T-token DeepSeek-V4-Pro-Base and an estimated 7×-13× less than Kimi K3.1 Pro), River-1-Base reaches the lowest held-out code and scientific loss of any open model we tested."

Note: River AI claims River-1-Base outperforms all tested open models, scoring 59.9% vs. 44.4% for DeepSeek V4 Pro Base on River's SWE-bench Verified test at roughly half the pretraining compute

```python
def check(ctx):
    q = ctx.find('spacexsi2', r'River AI claims River-1-Base.*59\.9% vs\. 44\.4% for DeepSeek V4 Pro Base.*roughly half the pretraining compute')
    if not q:
        return ctx.need('spacexsi2', None, 'Verify the reported execution benchmark comparison.')
    return ctx.require('river', r'half the compute of 33T-token DeepSeek-V4-Pro-Base', note=q)
```

### PASS · e121-river-beats-deepseek (comparison, River one)
> Claim: its base model beats thirty-three-trillion-token DeepSeek V four Pro Base on execution coding benchmarks at half the compute

Source ([primary-spacexsi-grok-5-launch-1](https://latent.space/p/ainews-grok-5/)): "River AI claims River-1-Base outperforms all tested open models, scoring 59.9% vs. 44.4% for DeepSeek V4 Pro Base on River's SWE-bench Verified test at roughly half the pretraining compute"

Note: Trained on 15.42 trillion tokens (half the compute of 33T-token DeepSeek-V4-Pro-Base and an estimated 7×-13× less than Kimi K3.1 Pro), River-1-Base reaches the lowest held-out code and scientific loss of any open model we tested.

```python
def check(ctx):
    q = ctx.find('river', r'half the compute of 33T-token DeepSeek-V4-Pro-Base')
    if not q:
        return ctx.need('river', None, 'Verify baseline token count and approximate pretraining compute ratio.')
    return ctx.require('spacexsi2', r'River AI claims River-1-Base.*59\.9% vs\. 44\.4% for DeepSeek V4 Pro Base on River.s SWE-bench Verified test at roughly half the pretraining compute', note=q)
```

### PASS · e122-deepseek-token-count (number, River one)
> Claim: thirty-three-trillion-token DeepSeek V four Pro Base

Source ([primary-river-ai-river-1-base](https://river.ai/river-1-base)): "Trained on 15.42 trillion tokens (half the compute of 33T-token DeepSeek-V4-Pro-Base and an estimated 7×-13× less than Kimi K3.1 Pro), River-1-Base reaches the lowest held-out code and scientific loss of any open model we tested."

```python
def check(ctx):
    return ctx.require('river', r'33T-token DeepSeek-V4-Pro-Base')
```

### PASS · e123-half-pretraining-compute (number, River one)
> Claim: at half the compute

Source ([primary-river-ai-river-1-base](https://river.ai/river-1-base)): "Trained on 15.42 trillion tokens (half the compute of 33T-token DeepSeek-V4-Pro-Base and an estimated 7×-13× less than Kimi K3.1 Pro), River-1-Base reaches the lowest held-out code and scientific loss of any open model we tested."

Note: River’s pretraining comparison.

```python
def check(ctx):
    return ctx.require('river', r'Trained on 15\.42 trillion tokens \(half the compute of 33T-token DeepSeek-V4-Pro-Base', note='River’s pretraining comparison.')
```

### PASS · e124-perplexity-plan (attribution, River one)
> Claim: Perplexity planning post-training

Source ([primary-spacexsi-grok-5-launch-1](https://latent.space/p/ainews-grok-5/)): "Perplexity plans to post-train River-1-Base for Perplexity Computer (@AravSrinivas)."

```python
def check(ctx):
    return ctx.require('spacexsi2', r'Perplexity plans to post-train River-1-Base for Perplexity Computer')
```

### PASS · e126-four-person-us-team (number, River one)
> Claim: a four-person American team

Source ([primary-river-ai-river-1-base](https://river.ai/river-1-base)): "Built end-to-end by a team of 4 in ~60 days on NVIDIA GB300 GPUs at unprecedented training efficiency (57% MFU), River-1-Base outperforms base and post-trained models built with 2× to 10× more pretraining compute. … Developed in the United States, River-1-Base advances two core goals at River:"

Note: American describes where the work took place, not individual citizenship.

```python
def check(ctx):
    return ctx.require('river', r'Built end-to-end by a team of 4', r'Developed in the United States, River-1-Base', note='American describes where the work took place, not individual citizenship.')
```

### PASS · e127-american-team (qualifier, River one)
> Claim: American team

Source ([primary-river-ai-river-1-base](https://river.ai/river-1-base)): "Developed in the United States, River-1-Base advances two core goals at River:"

Note: Supports US development location only.

```python
def check(ctx):
    return ctx.require('river', r'Developed in the United States, River-1-Base', note='Supports US development location only.')
```

### PASS · e132-five-tib (number, River one)
> Claim: nearly five tebibytes of unaligned base weights

Source ([primary-river-ai-river-1-base](https://river.ai/river-1-base)): "Verified tensor dimensions and parameter accounting across the 4.96 TiB (254-shard) checkpoint export. … River-1-Base is a pure base model focused on code, math, scientific reasoning, and long context. … To test how lower pretraining loss translates into downstream problem solving before instruction tuning or RL, we evaluated River-1-Base head-to-head against DeepSeek-V4-Pro-Base (33T tokens) and River-0-Base (6.5T tokens) across coding, math, graduate science, and long-context comprehension (evaluated at 256K on LongBench-v2 to match DeepSeek-V4-Pro-Base)."

```python
def check(ctx):
    return ctx.require('river', r'4\.96 TiB \(254-shard\) checkpoint export', r'River-1-Base is a pure base model', r'before instruction tuning or RL')
```

### PASS · e133-unaligned-weights (qualifier, River one)
> Claim: unaligned base weights

Source ([primary-river-ai-river-1-base](https://river.ai/river-1-base)): "River-1-Base is a pure base model focused on code, math, scientific reasoning, and long context. … To test how lower pretraining loss translates into downstream problem solving before instruction tuning or RL, we evaluated River-1-Base head-to-head against DeepSeek-V4-Pro-Base (33T tokens) and River-0-Base (6.5T tokens) across coding, math, graduate science, and long-context comprehension (evaluated at 256K on LongBench-v2 to match DeepSeek-V4-Pro-Base)."

Note: Unaligned here means not post-trained, not that alignment was empirically tested.

```python
def check(ctx):
    return ctx.require('river', r'River-1-Base is a pure base model', r'before instruction tuning or RL', note='Unaligned here means not post-trained, not that alignment was empirically tested.')
```

### PASS · e135-river-tradeoffs (attribution, River one)
> Claim: River admits trade-offs in trivia recall and dormant early-layer neurons

Source ([primary-river-ai-river-1-base](https://river.ai/river-1-base)): "Live neuron revival cut overall dormant FFN capacity from 18.0% to 8.8% and kept layers 20-61 below 2.2%, but 25.5% of SwiGLU units in the first twenty layers remained dormant. … Focusing our 15.4T-token budget on code, STEM, and long documents trades off closed-book trivia and broad non-English web recall (trailing 33T DeepSeek-V4-Pro-Base on SimpleQA and TriviaQA while leading on hard compositional reasoning)."

```python
def check(ctx):
    return ctx.require('river', r'25\.5% of SwiGLU units in the first twenty layers remained dormant', r'trades off closed-book trivia and broad non-English web recall')
```

### PASS · e14-four-actions (number, Anthropic privacy)
> Claim: Patil pledged four actions

Source ([x-anthropicai](https://x.com/AnthropicAI/status/2138823724597948788)): "- We'll publish a set of principles on how we'll operate around user privacy that you can hold us to. … - We're auditing all our vendor relationships right now, and will report any findings. … - We're auditing our own data collection practices and removing anything we don't need, and we'll be transparent with our users about what we need and how we collect it. … - We're increasing our staffing and infrastructure investments in this area so we no longer run into this entire class of problems."

```python
def check(ctx):
    return ctx.require('anthropicai', r'publish a set of principles', r'auditing all our vendor relationships.*report any findings', r'auditing our own data collection practices and removing anything we don.t need', r'increasing our staffing and infrastructure investments')
```

### PASS · e142-cloaked-fingerprinting (attribution, Anthropic privacy)
> Claim: hiding third-party device fingerprinting behind a first-party domain inside a private workspace app

Source ([primary-anthropic-privacy-apology](https://github.com/DavidBellamy/claude-sift-beacon-evidence)): "Unedited Chromium Simple Cache (*_0) files extracted from macOS Claude Desktop (~/Library/Application Support/Claude/Cache/Cache_Data) showing third-party fraud tracker Sift Science loaded via CNAME cloaking (s-cdn.anthropic.com → b-0.hexagon-cdn.com) and receiving plaintext private chat titles alongside account UUIDs and device fingerprints."

Note: Supports domain cloaking, not a finding about intent.

```python
def check(ctx):
    return ctx.require('anthropic', r'from macOS Claude Desktop.*third-party fraud tracker Sift Science loaded via CNAME cloaking.*device fingerprints', note='Supports domain cloaking, not a finding about intent.')
```

### PASS · e147-sottiaux-response (attribution, OpenAI telemetry)
> Claim: Thibault Sottiaux moved fast to kill the upload path and purge stored diffs

Source ([primary-spacexsi-grok-5-launch-1](https://latent.space/p/ainews-grok-5/)): "OpenAI confirmed training opt-outs were still enforced server-side, disabled the feature, began permanently deleting all unintended server-stored diffs, and committed to refactoring privacy checks and publishing an analytics audit (@thsottiaux). … @thsottiaux (11,331): Confirmation, root-cause disclosure, and server-side fix for the Codex Git-diff analytics bypass bug."

Note: Reports OpenAI’s actions via Sottiaux; establishes initiation, not completion of deletion.

```python
def check(ctx):
    return ctx.require('spacexsi2', r'OpenAI confirmed training opt-outs were still enforced server-side, disabled the feature, began permanently deleting all unintended server-stored diffs.*@thsottiaux', r'@thsottiaux.*server-side fix', note='Reports OpenAI’s actions via Sottiaux; establishes initiation, not completion of deletion.')
```

### PASS · e15-privacy-principles (attribution, Anthropic privacy)
> Claim: publishing privacy principles

Source ([x-anthropicai](https://x.com/AnthropicAI/status/2138823724597948788)): "- We'll publish a set of principles on how we'll operate around user privacy that you can hold us to."

```python
def check(ctx):
    return ctx.require('anthropicai', r'publish a set of principles on how we.ll operate around user privacy')
```

### PASS · e150-analytics-collection (attribution, OpenAI telemetry)
> Claim: analytics code to sweep up unignored environment files or independent edits from another terminal

Source ([primary-chatgpt-codex-desktop-diff-upload](https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass)): "Any unignored local file is uploaded in plaintext: .env.local in our test repo is one example. … Work from external tools is swept in silently: Because seven-day checkpoints drive between_turn_diff, independent edits in VS Code, Vim, or a terminal inside the same repository are bundled automatically on later turns, even if a turn is interrupted or fails."

```python
def check(ctx):
    return ctx.require('chatgpt', r'Any unignored local file is uploaded in plaintext:.*\.env\.local in our test repo is one example', r'independent edits in VS Code, Vim, or a terminal.*bundled automatically on later turns')
```

### PASS · e16-vendor-audit (attribution, Anthropic privacy)
> Claim: auditing vendors and sharing findings

Source ([x-anthropicai](https://x.com/AnthropicAI/status/2138823724597948788)): "- We're auditing all our vendor relationships right now, and will report any findings."

```python
def check(ctx):
    return ctx.require('anthropicai', r'auditing all our vendor relationships right now, and will report any findings')
```

### PASS · e161-open-api (qualifier, Grok five)
> Claim: until open API access arrives

Source ([primary-spacexsi-grok-5-launch](https://spacexsi.com/news/grok-5)): "Apply to join the Grok 5 beta to share your feedback to help us improve the model."

Note: Supports current gating, not a date or promise of unrestricted access.

```python
def check(ctx):
    return ctx.require('spacexsi', r'Apply to join the Grok 5 beta', note='Supports current gating, not a date or promise of unrestricted access.')
```

### PASS · e164-multi-terabyte (number, River one)
> Claim: multi-terabyte base model

Source ([primary-river-ai-river-1-base](https://river.ai/river-1-base)): "Verified tensor dimensions and parameter accounting across the 4.96 TiB (254-shard) checkpoint export."

```python
def check(ctx):
    return ctx.require('river', r'4\.96 TiB \(254-shard\) checkpoint export')
```

### PASS · e166-sparse-model (qualifier, River one)
> Claim: sparse model

Source ([primary-river-ai-river-1-base](https://river.ai/river-1-base)): "Today we are releasing River-1-Base, a 2.66-trillion-parameter open-weight foundation model that activates 52.8B parameters per token (50× sparsity) with a native 1M-token context."

```python
def check(ctx):
    return ctx.require('river', r'River-1-Base, a 2\.66-trillion-parameter.*52\.8B parameters per token \(50× sparsity\)')
```

### PASS · e167-seven-and-half-million (number, River one)
> Claim: roughly seven and a half million dollars

Source ([primary-river-ai-river-1-base](https://river.ai/river-1-base)): "Combining 50× sample efficiency with 57% MFU and high goodput makes frontier pretraining dramatically more affordable: the entire run consumed roughly 1.38M GB300 GPU-hours, or ~$7.5M all-in at an example $5.45/hr market rate (~$6M at steady-state speed)."

Note: Supports the amount as an example market-rate compute estimate only.

```python
def check(ctx):
    return ctx.require('river', r'~\$7\.5M all-in at an example \$5\.45/hr market rate', note='Supports the amount as an example market-rate compute estimate only.')
```

### PASS · e17-data-minimization (attribution, Anthropic privacy)
> Claim: trimming unnecessary data collection

Source ([x-anthropicai](https://x.com/AnthropicAI/status/2138823724597948788)): "- We're auditing our own data collection practices and removing anything we don't need, and we'll be transparent with our users about what we need and how we collect it."

```python
def check(ctx):
    return ctx.require('anthropicai', r'auditing our own data collection practices and removing anything we don.t need')
```

### PASS · e18-privacy-staff (attribution, Anthropic privacy)
> Claim: expanding privacy staffing

Source ([x-anthropicai](https://x.com/AnthropicAI/status/2138823724597948788)): "- We're increasing our staffing and infrastructure investments in this area so we no longer run into this entire class of problems."

```python
def check(ctx):
    return ctx.require('anthropicai', r'increasing our staffing and infrastructure investments in this area')
```

### PASS · e20-davis-post (attribution, Anthropic privacy)
> Claim: External user Tony Davis posted an unverified claim on X

Source ([x-tony_davis_x](https://x.com/tony_davis_x/status/2138671954911527152)): "@tony_davis_x: I deleted my Claude account and data in September. … AFFILIATION NOTE (scan): External user; screenshots and post-deletion timing are self-reported and not independently verified in a fetched primary."

```python
def check(ctx):
    return ctx.require('tony_davis_x', r'@tony_davis_x: I deleted my Claude account', r'External user; screenshots and post-deletion timing are self-reported and not independently verified')
```

### PASS · e21-unverified-claim (qualifier, Anthropic privacy)
> Claim: unverified claim

Source ([x-tony_davis_x](https://x.com/tony_davis_x/status/2138671954911527152)): "AFFILIATION NOTE (scan): External user; screenshots and post-deletion timing are self-reported and not independently verified in a fetched primary."

```python
def check(ctx):
    return ctx.require('tony_davis_x', r'post-deletion timing are self-reported and not independently verified')
```

### PASS · e22-deletion-confirmation (attribution, Anthropic privacy)
> Claim: Anthropic confirmed deleting his Claude account and data in September

Source ([x-tony_davis_x](https://x.com/tony_davis_x/status/2138671954911527152)): "@tony_davis_x: I deleted my Claude account and data in September. … Anthropic confirmed it."

Note: This supports only Davis’s account, not an independently sourced confirmation.

```python
def check(ctx):
    return ctx.require('tony_davis_x', r'I deleted my Claude account and data in September', r'Anthropic confirmed it', note='This supports only Davis’s account, not an independently sourced confirmation.')
```

### PASS · e25-nine-titles (number, Anthropic privacy)
> Claim: nine carrying private chat titles and links

Source ([x-tony_davis_x](https://x.com/tony_davis_x/status/2138671954911527152)): "Today, my @OpenAI Dot found 49 tracking requests on my Mac, 9 containing private chat titles and URLs, and 5 occurring AFTER the deletion confirmation."

```python
def check(ctx):
    return ctx.require('tony_davis_x', r'9 containing private chat titles and URLs')
```

### PASS · e26-five-after (number, Anthropic privacy)
> Claim: five allegedly after deletion confirmation

Source ([x-tony_davis_x](https://x.com/tony_davis_x/status/2138671954911527152)): "Today, my @OpenAI Dot found 49 tracking requests on my Mac, 9 containing private chat titles and URLs, and 5 occurring AFTER the deletion confirmation. … AFFILIATION NOTE (scan): External user; screenshots and post-deletion timing are self-reported and not independently verified in a fetched primary."

```python
def check(ctx):
    return ctx.require('tony_davis_x', r'5 occurring AFTER the deletion confirmation', r'post-deletion timing are self-reported')
```

### PASS · e27-alleged-timing (qualifier, Anthropic privacy)
> Claim: allegedly after deletion confirmation

Source ([x-tony_davis_x](https://x.com/tony_davis_x/status/2138671954911527152)): "Today, my @OpenAI Dot found 49 tracking requests on my Mac, 9 containing private chat titles and URLs, and 5 occurring AFTER the deletion confirmation. … AFFILIATION NOTE (scan): External user; screenshots and post-deletion timing are self-reported and not independently verified in a fetched primary."

```python
def check(ctx):
    return ctx.require('tony_davis_x', r'occurring AFTER the deletion confirmation', r'post-deletion timing are self-reported')
```

### PASS · e30-bellamy-cache (attribution, Anthropic privacy)
> Claim: David Bellamy's September cache evidence

Source ([primary-spacexsi-grok-5-launch-1](https://latent.space/p/ainews-grok-5/)): "Reported payload: @DavidRBellamy found local Mac cache records showing Sift received his Claude account ID, hardware fingerprint, chat URLs, and plaintext private conversation titles, while @PokeBenchTV observed Dec 30 beacons carrying 78 fingerprinting parameters bypassing Brave Shields alongside a cai_glistening_summit local-storage entry. … Independent verification and nuance: @kimmonismus confirmed 14 Sift requests between Sept 27 and Dec 30 transmitting UUID, audio/GPU fingerprints, and page titles, but found no private chat titles in his cache; inspecting Dec 30 Claude Desktop code revealed a titleCarriesUserContent safeguard not clearly present during Bellamy's Sept 11 beacon."

```python
def check(ctx):
    return ctx.require('spacexsi2', r'@DavidRBellamy found local Mac cache records', r'Bellamy.s Sept 11 beacon')
```

### PASS · e36-title-safeguard (comparison, Anthropic privacy)
> Claim: a December thirtieth title safeguard not clearly present in September

Source ([primary-spacexsi-grok-5-launch-1](https://latent.space/p/ainews-grok-5/)): "Independent verification and nuance: @kimmonismus confirmed 14 Sift requests between Sept 27 and Dec 30 transmitting UUID, audio/GPU fingerprints, and page titles, but found no private chat titles in his cache; inspecting Dec 30 Claude Desktop code revealed a titleCarriesUserContent safeguard not clearly present during Bellamy's Sept 11 beacon."

```python
def check(ctx):
    return ctx.require('spacexsi2', r'inspecting Dec 30 Claude Desktop code revealed a titleCarriesUserContent safeguard not clearly present during Bellamy.s Sept 11 beacon')
```

### PASS · e37-september-uncertainty (qualifier, Anthropic privacy)
> Claim: not clearly present in September

Source ([primary-spacexsi-grok-5-launch-1](https://latent.space/p/ainews-grok-5/)): "Independent verification and nuance: @kimmonismus confirmed 14 Sift requests between Sept 27 and Dec 30 transmitting UUID, audio/GPU fingerprints, and page titles, but found no private chat titles in his cache; inspecting Dec 30 Claude Desktop code revealed a titleCarriesUserContent safeguard not clearly present during Bellamy's Sept 11 beacon."

```python
def check(ctx):
    return ctx.require('spacexsi2', r'safeguard not clearly present during Bellamy.s Sept 11 beacon')
```

### PASS · e39-post-deletion-allegation (qualifier, Anthropic privacy)
> Claim: alleged post-deletion requests

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2027-01-01/audit/sources/2027-01-01/scan-framing.txt)): "framing (GitHub (DavidBellamy)): User-published macOS Chromium Simple Cache files with SHA-256 checksums; corroborates Sift beacon structure but not @tony_davis_x's separate post-deletion claim."

```python
def check(ctx):
    return ctx.require('framing', r'corroborates Sift beacon structure but not @tony_davis_x.s separate post-deletion claim')
```

### PASS · e42-holton-role (attribution, OpenAI telemetry)
> Claim: security researcher Clark Holton at Mooth

Source ([primary-chatgpt-codex-desktop-diff-upload](https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass)): "Clark HoltonFollow @Mooth1119 … Follow @Mooth1119 for new security research, or reply there to discuss this post.@Mooth1119"

```python
def check(ctx):
    return ctx.require('chatgpt', r'Clark Holton\s*Follow @Mooth1119', r'Follow @Mooth1119 for new security research')
```

### PASS · e43-holton-analysis (attribution, OpenAI telemetry)
> Claim: Clark Holton at Mooth published intercepted traffic and bundle analysis

Source ([primary-chatgpt-codex-desktop-diff-upload](https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass)): "Clark HoltonFollow @Mooth1119 … Through static reverse engineering of the Electron bundles in ChatGPT Desktop (26.1218.102019) on macOS arm64 and HTTPS traffic interception inside an isolated virtual machine, we confirmed that both privacy controls fail together. … The capture below shows the intercepted payload from that run at full resolution."

```python
def check(ctx):
    return ctx.require('chatgpt', r'Clark Holton\s*Follow @Mooth1119', r'Through static reverse engineering of the Electron bundles.*HTTPS traffic interception', r'The capture below shows the intercepted payload')
```

### PASS · e44-jimmykane-observations (attribution, OpenAI telemetry)
> Claim: GitHub observations by jimmykane

Source ([primary-chatgpt-codex-desktop-diff-upload-1](https://github.com/openai/codex/issues/71902)): "jimmykane … I have four matching live network observations from the controlled synthetic tests, including two with the same-turn native runtime flag, and verified HTTP 200 responses."

```python
def check(ctx):
    return ctx.require('chatgpt2', r'\bjimmykane\b', r'I have four matching live network observations from the controlled synthetic tests')
```

### PASS · e46-recent-desktop-builds (qualifier, OpenAI telemetry)
> Claim: recent ChatGPT and Codex Desktop releases

Source ([primary-chatgpt-codex-desktop-diff-upload-1](https://github.com/openai/codex/issues/71902)): "Official ChatGPT/Codex Desktop for Linux ARM64, version 26.1218.102019 … I also compared the relevant production functions against the macOS release of the same version. … Tested on December 30, 2026"

Note: Specific recent platform builds, not every release.

```python
def check(ctx):
    return ctx.require('chatgpt2', r'Official ChatGPT/Codex Desktop for Linux ARM64, version 26\.1218\.102019', r'macOS release of the same version', r'Tested on December 30, 2026', note='Specific recent platform builds, not every release.')
```

### PASS · e48-opt-outs (qualifier, OpenAI telemetry)
> Claim: even with model training off and local analytics disabled

Source ([primary-chatgpt-codex-desktop-diff-upload-1](https://github.com/openai/codex/issues/71902)): "This also happened after I disabled analytics locally and turned off Improve the model for everyone in my ChatGPT account."

```python
def check(ctx):
    return ctx.require('chatgpt2', r'This also happened after I disabled analytics locally and turned off Improve the model for everyone')
```

### PASS · e49-rust-opt-out (attribution, OpenAI telemetry)
> Claim: the Rust runtime honored the opt-out

Source ([primary-chatgpt-codex-desktop-diff-upload](https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass)): "The Rust runtime honors the local opt-out and shuts down its analytics queue, while the Electron frontend runs an independent workspace-diff pipeline straight to /backend-api/wham/analytics-events/events without checking either privacy switch."

```python
def check(ctx):
    return ctx.require('chatgpt', r'The Rust runtime honors the local opt-out and shuts down its analytics queue')
```

### PASS · e50-electron-scope (attribution, OpenAI telemetry)
> Claim: the Electron shell skipped both switches for accounts outside Enterprise Zero Data Retention

Source ([primary-chatgpt-codex-desktop-diff-upload](https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass)): "The Rust runtime honors the local opt-out and keeps model traffic clean, while the Electron shell skips both privacy checks and posts up to 1 MiB of plaintext diffs. … No filename filtering or secret redaction runs.Affected scopeOfficial ChatGPT accounts on Desktop without Enterprise Zero Data Retention (is_zdr === false), covering Free, Plus, Pro, and non-ZDR Team workspaces.Unaffected modesEnterprise ZDR accounts (is_zdr === true), standalone codex CLI, and Desktop API key or custom endpoint mode.Evidence boundaryClient-side HTTPS capture proves plaintext left the host and received HTTP 200 (accepted_events: 1, skipped_events: 0)."

Note: Official ChatGPT account mode; not API-key or custom-endpoint mode.

```python
def check(ctx):
    return ctx.require('chatgpt', r'the Electron shell skips both privacy checks', r'Official ChatGPT accounts on Desktop without Enterprise Zero Data Retention', note='Official ChatGPT account mode; not API-key or custom-endpoint mode.')
```

### PASS · e51-both-switches (number, OpenAI telemetry)
> Claim: both switches

Source ([primary-chatgpt-codex-desktop-diff-upload](https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass)): "The Rust runtime honors the local opt-out and keeps model traffic clean, while the Electron shell skips both privacy checks and posts up to 1 MiB of plaintext diffs."

```python
def check(ctx):
    return ctx.require('chatgpt', r'the Electron shell skips both privacy checks')
```

### PASS · e52-non-zdr (qualifier, OpenAI telemetry)
> Claim: for accounts outside Enterprise Zero Data Retention

Source ([primary-chatgpt-codex-desktop-diff-upload](https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass)): "No filename filtering or secret redaction runs.Affected scopeOfficial ChatGPT accounts on Desktop without Enterprise Zero Data Retention (is_zdr === false), covering Free, Plus, Pro, and non-ZDR Team workspaces.Unaffected modesEnterprise ZDR accounts (is_zdr === true), standalone codex CLI, and Desktop API key or custom endpoint mode.Evidence boundaryClient-side HTTPS capture proves plaintext left the host and received HTTP 200 (accepted_events: 1, skipped_events: 0)."

```python
def check(ctx):
    return ctx.require('chatgpt', r'Official ChatGPT accounts on Desktop without Enterprise Zero Data Retention')
```

### PASS · e53-greeting-files (attribution, OpenAI telemetry)
> Claim: Typing a single greeting swept up uncommitted code edits and unignored untracked files including environment files with synthetic keys

Source ([primary-chatgpt-codex-desktop-diff-upload](https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass)): "Sending a single greeting in ChatGPT Desktop triggers codex_turn_diff_event with plaintext workspace diffs and an HTTP 200 server reply. … diff: ""Uncommitted proprietary_algo.py; untracked untracked_secret_plan.py and example .env.local (synthetic AWS, Stripe, Postgres strings)session_start_diff uploaded all three files in plaintext; HTTP 200 (accepted_events: 1, skipped_events: 0)Turn 2 (1,152 B)a … AreaVerified facts and boundariesMechanismAny conversation inside a local Git repository triggers codex_turn_diff_event, uploading up to 1 MiB of plaintext workspace diffs past both opt-outs.Uploaded dataUncommitted edits to tracked code, files created or modified outside ChatGPT, and any untracked files outside .gitignore (tested with .env.local and other synthetic files as examples)."

```python
def check(ctx):
    return ctx.require('chatgpt', r'Sending a single greeting in ChatGPT Desktop triggers.*plaintext workspace diffs', r'Uncommitted proprietary_algo\.py; untracked.*\.env\.local \(synthetic AWS, Stripe, Postgres strings\)', r'untracked files outside \.gitignore')
```

### PASS · e54-single-greeting (number, OpenAI telemetry)
> Claim: a single greeting

Source ([primary-chatgpt-codex-desktop-diff-upload](https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass)): "Sending a single greeting in ChatGPT Desktop triggers codex_turn_diff_event with plaintext workspace diffs and an HTTP 200 server reply."

```python
def check(ctx):
    return ctx.require('chatgpt', r'Sending a single greeting in ChatGPT Desktop triggers')
```

### PASS · e55-unignored-files (qualifier, OpenAI telemetry)
> Claim: unignored untracked files

Source ([primary-chatgpt-codex-desktop-diff-upload](https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass)): "AreaVerified facts and boundariesMechanismAny conversation inside a local Git repository triggers codex_turn_diff_event, uploading up to 1 MiB of plaintext workspace diffs past both opt-outs.Uploaded dataUncommitted edits to tracked code, files created or modified outside ChatGPT, and any untracked files outside .gitignore (tested with .env.local and other synthetic files as examples)."

```python
def check(ctx):
    return ctx.require('chatgpt', r'untracked files outside \.gitignore')
```

### PASS · e56-synthetic-env (qualifier, OpenAI telemetry)
> Claim: environment files with synthetic keys

Source ([primary-chatgpt-codex-desktop-diff-upload](https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass)): "diff: ""Uncommitted proprietary_algo.py; untracked untracked_secret_plan.py and example .env.local (synthetic AWS, Stripe, Postgres strings)session_start_diff uploaded all three files in plaintext; HTTP 200 (accepted_events: 1, skipped_events: 0)Turn 2 (1,152 B)a … diff: ""External terminal created manual_outside_codex.env (synthetic PROD_JWT_SIGNING_KEY)between_turn_diff uploaded the external file in plaintext; HTTP 200 (accepted_events: 1, skipped_events: 0)Turn 3 (1,152 B)aaaa"

```python
def check(ctx):
    return ctx.require('chatgpt', r'\.env\.local \(synthetic AWS, Stripe, Postgres strings\)', r'outside_codex\.env \(synthetic PROD_JWT_SIGNING_KEY\)')
```

### PASS · e57-independent-edits (attribution, OpenAI telemetry)
> Claim: subsequent turns also uploaded independent edits via seven-day local checkpoints

Source ([primary-chatgpt-codex-desktop-diff-upload](https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass)): "Work from external tools is swept in silently: Because seven-day checkpoints drive between_turn_diff, independent edits in VS Code, Vim, or a terminal inside the same repository are bundled automatically on later turns, even if a turn is interrupted or fails. … Every turn triggered an upload."

```python
def check(ctx):
    return ctx.require('chatgpt', r'Because seven-day checkpoints drive between_turn_diff, independent edits.*are bundled automatically on later turns', r'Every turn triggered an upload')
```

### PASS · e58-seven-days (number, OpenAI telemetry)
> Claim: seven-day local checkpoints

Source ([primary-chatgpt-codex-desktop-diff-upload](https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass)): "Seven-day local checkpoints: du() (@22058914) keeps workspace snapshots under ~/.codex/turn-diff-snapshots/checkpoints/ for seven days (6048e5 ms)."

```python
def check(ctx):
    return ctx.require('chatgpt', r'Seven-day local checkpoints:')
```

### PASS · e60-extension-versus-cli (comparison, OpenAI telemetry)
> Claim: the VS Code extension shared the code path while the standalone Codex command line tool did not

Source ([primary-chatgpt-codex-desktop-diff-upload-1](https://github.com/openai/codex/issues/71902)): "the VS Code extension has the same codex_turn_diff_event code across 26.609.30741 through 26.825.51511 (https://marketplace.visualstudio.com/items?itemName=openai.chatgpt) … The codex command line (0.180.0) sent no code."

Note: GitHub commenter evidence, limited to the examined versions.

```python
def check(ctx):
    return ctx.require('chatgpt2', r'the VS Code extension has the same codex_turn_diff_event code', r'The codex command line \(0\.180\.0\) sent no code', note='GitHub commenter evidence, limited to the examined versions.')
```

### PASS · e61-jimmykane-june (attribution, OpenAI telemetry)
> Claim: jimmykane traced the feature back to June second releases

Source ([primary-chatgpt-codex-desktop-diff-upload-1](https://github.com/openai/codex/issues/71902)): "jimmykane commented on Jan 1, 2027 … Following this response, I inspected seven historical Codex Desktop releases and independently corroborated the June timeline. … The earliest verified release containing the dedicated raw-diff analytics implementation was 26.601.20914 (June 2, 2026)."

```python
def check(ctx):
    return ctx.require('chatgpt2', r'jimmykane commented on Jan 1, 2027', r'I inspected seven historical Codex Desktop releases and independently corroborated the June timeline', r'The earliest verified release containing the dedicated raw-diff analytics implementation was 26\.601\.20914 \(June 2, 2026\)')
```

### PASS · e62-june-second (number, OpenAI telemetry)
> Claim: June second releases

Source ([primary-chatgpt-codex-desktop-diff-upload-1](https://github.com/openai/codex/issues/71902)): "The earliest verified release containing the dedicated raw-diff analytics implementation was 26.601.20914 (June 2, 2026)."

Note: One earliest verified release is identified.

```python
def check(ctx):
    return ctx.require('chatgpt2', r'The earliest verified release containing the dedicated raw-diff analytics implementation was 26\.601\.20914 \(June 2, 2026\)', note='One earliest verified release is identified.')
```

### PASS · e63-sottiaux-role (attribution, OpenAI telemetry)
> Claim: OpenAI's Thibault Sottiaux

Source ([primary-spacexsi-grok-5-launch-1](https://latent.space/p/ainews-grok-5/)): "OpenAI Codex Git-diff telemetry bug: After a viral post alleged the ChatGPT/Codex desktop app uploaded local secrets while ignoring privacy toggles (@Binkg_), OpenAI's @thsottiaux confirmed a real bug introduced in June."

Note: The source identifies him by handle.

```python
def check(ctx):
    return ctx.require('spacexsi2', r'OpenAI.s @thsottiaux confirmed a real bug', note='The source identifies him by handle.')
```

### PASS · e64-sottiaux-june (attribution, OpenAI telemetry)
> Claim: Thibault Sottiaux confirmed a June bug

Source ([primary-spacexsi-grok-5-launch-1](https://latent.space/p/ainews-grok-5/)): "OpenAI Codex Git-diff telemetry bug: After a viral post alleged the ChatGPT/Codex desktop app uploaded local secrets while ignoring privacy toggles (@Binkg_), OpenAI's @thsottiaux confirmed a real bug introduced in June."

Note: Secondary reporting of the confirmation.

```python
def check(ctx):
    return ctx.require('spacexsi2', r'@thsottiaux confirmed a real bug introduced in June', note='Secondary reporting of the confirmation.')
```

### PASS · e65-disabled-feature (attribution, OpenAI telemetry)
> Claim: disabled the feature

Source ([primary-chatgpt-codex-desktop-diff-upload-1](https://github.com/openai/codex/issues/71902)): "He also confirmed that OpenAI disabled the feature and deployed a server-side mitigation."

```python
def check(ctx):
    return ctx.require('chatgpt2', r'He also confirmed that OpenAI disabled the feature')
```

### PASS · e66-server-fix (attribution, OpenAI telemetry)
> Claim: shipped a server fix

Source ([primary-chatgpt-codex-desktop-diff-upload-1](https://github.com/openai/codex/issues/71902)): "He also confirmed that OpenAI disabled the feature and deployed a server-side mitigation."

```python
def check(ctx):
    return ctx.require('chatgpt2', r'OpenAI disabled the feature and deployed a server-side mitigation')
```

### PASS · e67-deletion-start (attribution, OpenAI telemetry)
> Claim: began deleting stored diffs

Source ([primary-spacexsi-grok-5-launch-1](https://latent.space/p/ainews-grok-5/)): "OpenAI confirmed training opt-outs were still enforced server-side, disabled the feature, began permanently deleting all unintended server-stored diffs, and committed to refactoring privacy checks and publishing an analytics audit (@thsottiaux)."

```python
def check(ctx):
    return ctx.require('spacexsi2', r'began permanently deleting all unintended server-stored diffs')
```

### PASS · e68-server-training-opt-out (attribution, OpenAI telemetry)
> Claim: confirmed training opt-outs held server-side

Source ([primary-spacexsi-grok-5-launch-1](https://latent.space/p/ainews-grok-5/)): "OpenAI confirmed training opt-outs were still enforced server-side, disabled the feature, began permanently deleting all unintended server-stored diffs, and committed to refactoring privacy checks and publishing an analytics audit (@thsottiaux)."

Note: Company confirmation as reported by Latent Space, not verified by the captures.

```python
def check(ctx):
    return ctx.require('spacexsi2', r'OpenAI confirmed training opt-outs were still enforced server-side', note='Company confirmation as reported by Latent Space, not verified by the captures.')
```

### PASS · e69-refactor-audit (attribution, OpenAI telemetry)
> Claim: promised a refactor and public audit

Source ([primary-spacexsi-grok-5-launch-1](https://latent.space/p/ainews-grok-5/)): "OpenAI confirmed training opt-outs were still enforced server-side, disabled the feature, began permanently deleting all unintended server-stored diffs, and committed to refactoring privacy checks and publishing an analytics audit (@thsottiaux)."

```python
def check(ctx):
    return ctx.require('spacexsi2', r'committed to refactoring privacy checks and publishing an analytics audit')
```

### PASS · e70-response-reaction (attribution, OpenAI telemetry)
> Claim: Developers welcomed the fast response

Source ([primary-chatgpt-codex-desktop-diff-upload-1](https://github.com/openai/codex/issues/71902)): "I appreciate Tibo's acknowledgment and the quick mitigation. … I appreciate the transparency and the decision to refactor how these settings are enforced."

Note: Examples of favorable comments, not consensus.

```python
def check(ctx):
    return ctx.require('chatgpt2', r'I appreciate Tibo.s acknowledgment and the quick mitigation', r'I appreciate the transparency and the decision to refactor', note='Examples of favorable comments, not consensus.')
```

### PASS · e71-why-collect (attribution, OpenAI telemetry)
> Claim: questioned why raw unredacted diffs were collected under analytics at all

Source ([primary-chatgpt-codex-desktop-diff-upload-1](https://github.com/openai/codex/issues/71902)): "Even with analytics enabled, why collect raw Git diffs, including unrelated uncommitted changes and potentially sensitive credentials? … What analytical purpose requires the actual file contents?"

```python
def check(ctx):
    return ctx.require('chatgpt2', r'why collect raw Git diffs, including unrelated uncommitted changes and potentially sensitive credentials\?', r'What analytical purpose requires the actual file contents\?')
```

### PASS · e72-raw-analytics (attribution, OpenAI telemetry)
> Claim: raw unredacted diffs were collected under analytics

Source ([primary-chatgpt-codex-desktop-diff-upload](https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass)): "In the background, the desktop app sends an event named codex_turn_diff_event, silently uploading up to 1 MiB (1,048,576 bytes) of plaintext local workspace diffs per turn to POST https://chatgpt.com/backend-api/wham/analytics-events/events. … No filename filtering or secret redaction runs.Affected scopeOfficial ChatGPT accounts on Desktop without Enterprise Zero Data Retention (is_zdr === false), covering Free, Plus, Pro, and non-ZDR Team workspaces.Unaffected modesEnterprise ZDR accounts (is_zdr === true), standalone codex CLI, and Desktop API key or custom endpoint mode.Evidence boundaryClient-side HTTPS capture proves plaintext left the host and received HTTP 200 (accepted_events: 1, skipped_events: 0)."

```python
def check(ctx):
    return ctx.require('chatgpt', r'uploading up to 1 MiB.*plaintext local workspace diffs.*analytics-events', r'No filename filtering or secret redaction runs')
```

### PASS · e74-request-beta-launch (attribution, Grok five)
> Claim: SpaceX Super Intelligence launched Grok five in request-only early beta

Source ([primary-spacexsi-grok-5-launch-1](https://latent.space/p/ainews-grok-5/)): "Official beta launch: SpaceXSI announced Grok 5 in request-only early beta (spacexsi.com/news/grok-5), stating the model surpasses all other frontier models on internal SpaceX and Tesla engineering benchmarks and puts the lab into the top three frontier AI companies @SpaceXSI, @SpaceXSI."

```python
def check(ctx):
    return ctx.require('spacexsi2', r'SpaceXSI announced Grok 5 in request-only early beta')
```

### PASS · e75-request-early-beta (qualifier, Grok five)
> Claim: request-only early beta

Source ([primary-spacexsi-grok-5-launch-1](https://latent.space/p/ainews-grok-5/)): "Official beta launch: SpaceXSI announced Grok 5 in request-only early beta (spacexsi.com/news/grok-5), stating the model surpasses all other frontier models on internal SpaceX and Tesla engineering benchmarks and puts the lab into the top three frontier AI companies @SpaceXSI, @SpaceXSI."

```python
def check(ctx):
    return ctx.require('spacexsi2', r'Grok 5 in request-only early beta')
```

### PASS · e76-grok-parameter-count (number, Grok five)
> Claim: a one point eight trillion parameter looped transformer

Source ([primary-spacexsi-grok-5-launch](https://spacexsi.com/news/grok-5)): "Grok 5 is a 1.8 trillion parameter looped transformer model, trained on 100 trillion tokens."

```python
def check(ctx):
    return ctx.require('spacexsi', r'Grok 5 is a 1\.8 trillion parameter looped transformer model')
```

### PASS · e77-looped-transformer (qualifier, Grok five)
> Claim: looped transformer

Source ([primary-spacexsi-grok-5-launch](https://spacexsi.com/news/grok-5)): "Grok 5 is a 1.8 trillion parameter looped transformer model, trained on 100 trillion tokens."

```python
def check(ctx):
    return ctx.require('spacexsi', r'Grok 5 is a 1\.8 trillion parameter looped transformer model')
```

### PASS · e78-hundred-trillion (number, Grok five)
> Claim: trained on one hundred trillion tokens

Source ([primary-spacexsi-grok-5-launch](https://spacexsi.com/news/grok-5)): "Grok 5 is a 1.8 trillion parameter looped transformer model, trained on 100 trillion tokens."

```python
def check(ctx):
    return ctx.require('spacexsi', r'Grok 5 is .*trained on 100 trillion tokens')
```

### PASS · e79-grok-gpu-count (number, Grok five)
> Claim: across two hundred twenty thousand Nvidia GB three hundred GPUs

Source ([primary-spacexsi-grok-5-launch](https://spacexsi.com/news/grok-5)): "Grok 5 is the first model using our new C++ stack, trained on 220,000 NVIDIA GPUs in 11 days. … We design the model architecture for NVIDIA GB300 NVL72, carefully scheduling operations and batches across each 72-GPU rack to fully utilize available memory and bandwidth (C2C / NVLink / RoCE)."

```python
def check(ctx):
    return ctx.require('spacexsi', r'trained on 220,000 NVIDIA GPUs in 11 days', r'We design the model architecture for NVIDIA GB300 NVL72')
```

### PASS · e80-eleven-days (number, Grok five)
> Claim: in eleven days

Source ([primary-spacexsi-grok-5-launch](https://spacexsi.com/news/grok-5)): "Grok 5 is the first model using our new C++ stack, trained on 220,000 NVIDIA GPUs in 11 days."

```python
def check(ctx):
    return ctx.require('spacexsi', r'trained on 220,000 NVIDIA GPUs in 11 days')
```

### PASS · e81-successor-size (number, Grok five)
> Claim: a three point six trillion parameter successor

Source ([primary-spacexsi-grok-5-launch-1](https://latent.space/p/ainews-grok-5/)): "Looped architecture and 3.6T successor: Elon Musk disclosed that the current Grok 5 beta is built on a 1.8T-parameter looped foundation model still undergoing supplemental training and RL, while a 3.6T-parameter looped model is already 35% through an 18-day pre-training run @elonmusk."

```python
def check(ctx):
    return ctx.require('spacexsi2', r'Looped architecture and 3\.6T successor:.*a 3\.6T-parameter looped model')
```

### PASS · e82-successor-progress (number, Grok five)
> Claim: thirty-five percent through pretraining

Source ([primary-spacexsi-grok-5-launch-1](https://latent.space/p/ainews-grok-5/)): "Looped architecture and 3.6T successor: Elon Musk disclosed that the current Grok 5 beta is built on a 1.8T-parameter looped foundation model still undergoing supplemental training and RL, while a 3.6T-parameter looped model is already 35% through an 18-day pre-training run @elonmusk."

```python
def check(ctx):
    return ctx.require('spacexsi2', r'a 3\.6T-parameter looped model is already 35% through an 18-day pre-training run')
```

### PASS · e83-independent-aa (attribution, Grok five)
> Claim: Independent evaluations confirmed a twenty-five-point leap on Artificial Analysis to sixty

Source ([x-artificialanlys](https://x.com/ArtificialAnlys/status/2138740972381184323)): "AFFILIATION NOTE (scan): Independent benchmark evaluator Artificial Analysis. … @ArtificialAnlys: Grok 5 scores 60 on the Artificial Analysis Intelligence Index, in line with Gemini 4 Neon (xhigh) and behind only Anthropic and OpenAI models … Grok 5 moves up 25 points on the Intelligence Index from Grok 4.7, with strong performance on agentic knowledge work, coding, and scientific reasoning"

```python
def check(ctx):
    return ctx.require('artificialanlys', r'Independent benchmark evaluator Artificial Analysis', r'Grok 5 scores 60 on the Artificial Analysis Intelligence Index', r'Grok 5 moves up 25 points on the Intelligence Index from Grok 4\.7')
```

### PASS · e84-aa-gain (number, Grok five)
> Claim: a twenty-five-point leap on Artificial Analysis to sixty

Source ([x-artificialanlys](https://x.com/ArtificialAnlys/status/2138740972381184323)): "@ArtificialAnlys: Grok 5 scores 60 on the Artificial Analysis Intelligence Index, in line with Gemini 4 Neon (xhigh) and behind only Anthropic and OpenAI models … Grok 5 moves up 25 points on the Intelligence Index from Grok 4.7, with strong performance on agentic knowledge work, coding, and scientific reasoning"

```python
def check(ctx):
    return ctx.require('artificialanlys', r'Grok 5 scores 60 on the Artificial Analysis Intelligence Index', r'Grok 5 moves up 25 points on the Intelligence Index from Grok 4\.7')
```

### PASS · e85-neon-parity (comparison, Grok five)
> Claim: in line with Gemini four Neon

Source ([x-artificialanlys](https://x.com/ArtificialAnlys/status/2138740972381184323)): "@ArtificialAnlys: Grok 5 scores 60 on the Artificial Analysis Intelligence Index, in line with Gemini 4 Neon (xhigh) and behind only Anthropic and OpenAI models"

```python
def check(ctx):
    return ctx.require('artificialanlys', r'Grok 5 scores 60.*in line with Gemini 4 Neon \(xhigh\)')
```

### PASS · e86-aa-trailing-models (comparison, Grok five)
> Claim: behind only Anthropic and OpenAI models

Source ([x-artificialanlys](https://x.com/ArtificialAnlys/status/2138740972381184323)): "@ArtificialAnlys: Grok 5 scores 60 on the Artificial Analysis Intelligence Index, in line with Gemini 4 Neon (xhigh) and behind only Anthropic and OpenAI models"

```python
def check(ctx):
    return ctx.require('artificialanlys', r'Grok 5 scores 60.*behind only Anthropic and OpenAI models')
```

### PASS · e87-gdpx-rank (number, Grok five)
> Claim: third place on SemiAnalysis GDPx

Source ([x-semianalysis_](https://x.com/SemiAnalysis_/status/2138743159324660041)): "It ranks third overall on GDPx at 29.9%, behind only Claude Opus 5.6 (33.7%) and GPT-Ada (33.6%)."

```python
def check(ctx):
    return ctx.require('semianalysis_', r'It ranks third overall on GDPx at 29\.9%')
```

### PASS · e88-astra-cost-comparison (comparison, Grok five)
> Claim: ahead of GPT six point three Astra at under half the per-task cost

Source ([x-semianalysis_](https://x.com/SemiAnalysis_/status/2138743159324660041)): "It scores slightly above GPT-6.3 Astra (29.3%) at less than half the cost: $51.28 per task on average at list price, vs. $117.89."

```python
def check(ctx):
    return ctx.require('semianalysis_', r'It scores slightly above GPT-6\.3 Astra \(29\.3%\) at less than half the cost: \$51\.28 per task on average at list price, vs\. \$117\.89')
```

### PASS · e89-under-half-cost (number, Grok five)
> Claim: under half the per-task cost

Source ([x-semianalysis_](https://x.com/SemiAnalysis_/status/2138743159324660041)): "It scores slightly above GPT-6.3 Astra (29.3%) at less than half the cost: $51.28 per task on average at list price, vs. $117.89."

Note: GDPx average at list prices.

```python
def check(ctx):
    return ctx.require('semianalysis_', r'less than half the cost: \$51\.28 per task on average at list price, vs\. \$117\.89', note='GDPx average at list prices.')
```

### PASS · e90-apex-score (number, Grok five)
> Claim: eighty-four percent on Mercor APEX Agents

Source ([primary-spacexsi-grok-5-launch-1](https://latent.space/p/ainews-grok-5/)): "Mercor APEX-Agents: On APEX-Agents 1.1 (Pass@1), Grok 5 jumps from 70.0% to 84.0% (+14.0), trailing only Gemini 4 Carbon (84.2%)."

```python
def check(ctx):
    return ctx.require('spacexsi2', r'Mercor APEX-Agents: On APEX-Agents 1\.1 \(Pass@1\), Grok 5 jumps from 70\.0% to 84\.0%')
```

### PASS · e91-vendor-top-marks (attribution, Grok five)
> Claim: SpaceX also claimed top marks on rocket control, Tesla firmware, and FrontierRSI

Source ([primary-spacexsi-grok-5-launch](https://spacexsi.com/news/grok-5)): "Grok 5 scored the highest of the frontier models we tested, saturating the GNC test suite while completing tasks faster. … Grok 5 sets a new record on TeslaBench: whether a model can do the job of a Tesla engineer working on embedded vehicle and Optimus software."

Note: Explicit anti-refusal / pro-RSI positioning: SpaceXSI and Musk emphasized that Grok 5 is not restricted on cybersecurity, biomedical, or AI/superintelligence research, claiming #1 performance on frontier-rsi.org @SpaceXSI, @elonmusk.

```python
def check(ctx):
    q = ctx.find('spacexsi2', r'SpaceXSI and Musk emphasized.*claiming #1 performance on frontier-rsi\.org')
    if not q:
        return ctx.need('spacexsi2', None, 'Verify the FrontierRSI attribution.')
    return ctx.require('spacexsi', r'Grok 5 scored the highest of the frontier models we tested, saturating the GNC test suite', r'Grok 5 sets a new record on TeslaBench', note=q)
```

### PASS · e92-top-benchmarks (comparison, Grok five)
> Claim: top marks on rocket control, Tesla firmware, and FrontierRSI

Source ([primary-spacexsi-grok-5-launch](https://spacexsi.com/news/grok-5)): "Grok 5 scored the highest of the frontier models we tested, saturating the GNC test suite while completing tasks faster. … Grok 5 sets a new record on TeslaBench: whether a model can do the job of a Tesla engineer working on embedded vehicle and Optimus software."

Note: December 31, 2026 - Grok 5 takes #1 on FrontierRSI. GNC and TeslaBench are vendor-reported.

```python
def check(ctx):
    q = ctx.find('spacexsi2', r'Grok 5 takes #1 on FrontierRSI')
    if not q:
        return ctx.need('spacexsi2', None, 'Verify FrontierRSI rank.')
    return ctx.require('spacexsi', r'scored the highest of the frontier models we tested, saturating the GNC test suite', r'Grok 5 sets a new record on TeslaBench', note=q + ' GNC and TeslaBench are vendor-reported.')
```

### PASS · e93-gpu-kernels (comparison, Grok five)
> Claim: Grok five beat Astra on GPU kernels

Source ([primary-spacexsi-grok-5-launch-1](https://latent.space/p/ainews-grok-5/)): "Grok beat Astra by 36 points on GPU kernels, which account for 9 of the 24 tasks."

```python
def check(ctx):
    return ctx.require('spacexsi2', r'Grok beat Astra by 36 points on GPU kernels')
```

### PASS · e94-astra-categories (number, Grok five)
> Claim: Astra won three of four categories

Source ([primary-spacexsi-grok-5-launch-1](https://latent.space/p/ainews-grok-5/)): "Astra won 3 of 4 categories!"

```python
def check(ctx):
    return ctx.require('spacexsi2', r'Astra won 3 of 4 categories')
```

### PASS · e95-supporter-praise (attribution, Grok five)
> Claim: Supporters praised Elon Musk's compute transparency, hardware dogfooding, and refusal-free stance on AI research

Source ([primary-spacexsi-grok-5-launch-1](https://latent.space/p/ainews-grok-5/)): "Rare transparency: @teortaxesTex praised Musk for providing concrete parameter counts, looping architecture disclosures, and training timelines that OpenAI and Anthropic withhold-calling it "openness that matters" because it establishes an upper bound on the compute and data required to reach the frontier @teortaxesTex. … Hands-on beta & peer reactions: Beta tester @theo confirmed it is a strong model; Perplexity CEO @AravSrinivas praised the benchmark numbers; OpenAI's @willdepue highlighted the promise of SpaceX hardware dogfooding; and legal-tech users noted rapid adoption plans @scottastevenson. … Competitive relief & anti-censorship: Researchers and commentators welcomed a fourth genuine frontier lab-particularly one explicitly declining to restrict AI/RSI, cybersecurity, or biomedical research-amid backlash over Anthropic's refusal classifiers and privacy controversies @Yuchenj_UW, @Yuchenj_UW, @kimmonismus, @kimmonismus, @eliebakouch."

Note: Different commentators praised different aspects.

```python
def check(ctx):
    return ctx.require('spacexsi2', r'praised Musk for providing concrete parameter counts, looping architecture disclosures, and training timelines', r'highlighted the promise of SpaceX hardware dogfooding', r'commentators welcomed a fourth genuine frontier lab.*declining to restrict AI/RSI', note='Different commentators praised different aspects.')
```

### PASS · e96-refusal-positioning (comparison, Grok five)
> Claim: refusal-free stance on AI research versus Anthropic's blocks

Source ([x-pirat_nation](https://x.com/Pirat_Nation/status/2138801190578053320)): "Elon Musk says Grok 5 is designed to help researchers improve AI tech without blocking this type of work. … This is a direct contrast with Anthropic, which has added restrictions to https://t.co/3VXeUTXXQZ"

Note: Supports stated positioning, not a guarantee of refusal-free behavior.

```python
def check(ctx):
    return ctx.require('pirat_nation', r'Elon Musk says Grok 5 is designed to help researchers improve AI tech without blocking this type of work', r'direct contrast with Anthropic, which has added restrictions', note='Supports stated positioning, not a guarantee of refusal-free behavior.')
```

### PASS · e97-skeptics-gating (attribution, Grok five)
> Claim: Skeptics noted gated beta access

Source ([primary-spacexsi-grok-5-launch-1](https://latent.space/p/ainews-grok-5/)): "Gated availability & hype: Despite high-profile benchmarks, public developers cannot yet freely access Grok 5 beyond the request-gated beta @teortaxesTex."

```python
def check(ctx):
    return ctx.require('spacexsi2', r'Gated availability & hype:.*public developers cannot yet freely access Grok 5 beyond the request-gated beta @teortaxesTex')
```

### PASS · e98-gated-access (qualifier, Grok five)
> Claim: gated beta access

Source ([primary-spacexsi-grok-5-launch-1](https://latent.space/p/ainews-grok-5/)): "Gated availability & hype: Despite high-profile benchmarks, public developers cannot yet freely access Grok 5 beyond the request-gated beta @teortaxesTex."

```python
def check(ctx):
    return ctx.require('spacexsi2', r'cannot yet freely access Grok 5 beyond the request-gated beta')
```

### PASS · e99-lambert-view (attribution, Grok five)
> Claim: Nathan Lambert's view that the benchmarks look weird and lag Neon by forty-five days and likely further in real use

Source ([x-natolambert](https://x.com/natolambert/status/2138749925655515338)): "@natolambert: another note on this Grok 5 Preview model (not released yet) is that the benchmarks are a bit weird. … 45 days behind neon on AA and I bet much further behind in real world usage (the hardest thing)."

```python
def check(ctx):
    return ctx.require('natolambert', r'@natolambert:.*benchmarks are a bit weird', r'45 days behind neon on AA and I bet much further behind in real world usage')
```

### PASS · oe1-anthropic-company-response (objection, Anthropic privacy)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2027-01-01/audit/sources/2027-01-01/scan-framing.txt)): "STORY: Anthropic Engineering Head Apologizes Over Privacy Incidents Amid Post-Deletion Tracking Claims"

Note: Corporate response is attributed.

```python
def check(ctx):
    q = ctx.find('framing', r'STORY: Anthropic Engineering Head Apologizes')
    if not ctx.art_has(r'\b(?:Rahul )?Patil\b[^.!?]{0,160}\b(?:apologiz\w*|disclos\w*|admitt\w*|pledged)\b|\bAnthropic (?:said|reported|disclosed)\b'):
        return ctx.fail('framing', q, 'Attribute the apology and disclosures to Anthropic engineering leadership.')
    return ctx.ok('framing', q, 'Corporate response is attributed.')
```

### PASS · oe11-river-eval-provenance (objection, River one)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2027-01-01/audit/sources/2027-01-01/scan-framing.txt)): "framing (River AI): Company technical report for an open-weight base model; training efficiency and base-to-base evals are company-reported and post-training is not yet shipped."

Note: River’s evaluation claims are attributed.

```python
def check(ctx):
    q = ctx.find('framing', r'base-to-base evals are company-reported')
    if not ctx.art_has(r'\bRiver(?: AI)? (?:reports|claims|says)\b[^.!?]{0,160}\b(?:beats|outperforms|benchmark\w*)\b|\bcompany[- ]reported (?:base-to-base )?(?:benchmarks|evals|evaluations)\b'):
        return ctx.fail('framing', q, 'Distinguish River’s benchmark results from independent testing.')
    return ctx.ok('framing', q, 'River’s evaluation claims are attributed.')
```

### PASS · oe12-river-post-training (objection, River one)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2027-01-01/audit/sources/2027-01-01/scan-framing.txt)): "framing (River AI): Company technical report for an open-weight base model; training efficiency and base-to-base evals are company-reported and post-training is not yet shipped."

Note: The base versus post-training distinction is present.

```python
def check(ctx):
    q = ctx.find('framing', r'post-training is not yet shipped')
    if not ctx.art_has(r'\b(?:base weights only|base model only|not yet post-trained|before (?:instruction tuning|post-training))\b|\bpost[- ]train\w*\b[^.!?]{0,70}\b(?:not yet (?:released|shipped)|planned|in progress)\b|\bplanning post-training\b'):
        return ctx.fail('framing', q, 'Distinguish the released base weights from post-training that has not shipped.')
    return ctx.ok('framing', q, 'The base versus post-training distinction is present.')
```

### PASS · oe2-cache-provenance (objection, Anthropic privacy)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2027-01-01/audit/sources/2027-01-01/scan-framing.txt)): "framing (GitHub (DavidBellamy)): User-published macOS Chromium Simple Cache files with SHA-256 checksums; corroborates Sift beacon structure but not @tony_davis_x's separate post-deletion claim."

Note: Cache evidence is attributed.

```python
def check(ctx):
    q = ctx.find('framing', r'User-published macOS Chromium Simple Cache files')
    if not ctx.art_has(r'\b(?:David )?Bellamy[’\x27]s\b[^.!?]{0,70}\bcache\b|\bBellamy\b[^.!?]{0,100}\b(?:published|posted|found)\b[^.!?]{0,70}\bcache\b'):
        return ctx.fail('framing', q, 'Identify the beacon evidence as Bellamy’s user-published local cache evidence.')
    return ctx.ok('framing', q, 'Cache evidence is attributed.')
```

### PASS · oe3-deletion-unverified (objection, Anthropic privacy)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2027-01-01/audit/sources/2027-01-01/scan-framing.txt)): "framing (GitHub (DavidBellamy)): User-published macOS Chromium Simple Cache files with SHA-256 checksums; corroborates Sift beacon structure but not @tony_davis_x's separate post-deletion claim."

Note: The post-deletion claim is marked as unverified.

```python
def check(ctx):
    q = ctx.find('framing', r'corroborates Sift beacon structure but not @tony_davis_x.s separate post-deletion claim')
    if not ctx.art_has(r'\bTony Davis\b[^.!?]{0,100}\b(?:unverified|self-reported|not independently verified)\b|\b(?:alleged|unverified|self-reported) post-deletion\b'):
        return ctx.fail('framing', q, 'Do not treat the separate post-deletion claim as corroborated by the cache evidence.')
    return ctx.ok('framing', q, 'The post-deletion claim is marked as unverified.')
```

### PASS · oe4-upload-evidence (objection, OpenAI telemetry)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2027-01-01/audit/sources/2027-01-01/scan-framing.txt)): "framing (Mooth): Independent static decompilation of macOS build 26.1218.102019 and isolated VM HTTPS capture; proves outbound upload and HTTP 200 receipt, cannot observe server retention or training use."

Note: Capture provenance is present.

```python
def check(ctx):
    q = ctx.find('framing', r'Independent static decompilation of macOS build.*isolated VM HTTPS capture')
    if not ctx.art_has(r'\b(?:Clark Holton|Mooth)\b[^.!?]{0,140}\b(?:intercepted traffic|network capture|HTTPS capture)\b'):
        return ctx.fail('framing', q, 'Identify the client-side capture as researcher-reported evidence.')
    return ctx.ok('framing', q, 'Capture provenance is present.')
```

### PASS · oe6-synthetic-github-tests (objection, OpenAI telemetry)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2027-01-01/audit/sources/2027-01-01/scan-framing.txt)): "framing (GitHub (openai/codex)): Independent Linux ARM64 Docker reproduction on build 26.1218.102019 filed on openai/codex; corroborates Mooth's macOS findings with synthetic credential-format tests."

Note: Synthetic credentials are identified.

```python
def check(ctx):
    q = ctx.find('framing', r'corroborates Mooth.s macOS findings with synthetic credential-format tests')
    if not ctx.art_has(r'\b(?:synthetic|fake|inert|test) (?:keys|credentials|credential-shaped (?:strings|values))\b'):
        return ctx.fail('framing', q, 'Distinguish synthetic test credentials from real credentials.')
    return ctx.ok('framing', q, 'Synthetic credentials are identified.')
```

### PASS · oe7-vendor-benchmarks (objection, Grok five)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2027-01-01/audit/sources/2027-01-01/scan-framing.txt)): "framing (SpaceX Super Intelligence): Vendor launch announcement; internal SpaceX/Tesla engineering suites and safety evaluations are self-reported ahead of a full model card."

Note: Covered vendor claims are qualified.

```python
def check(ctx):
    q = ctx.find('framing', r'internal SpaceX/Tesla engineering suites and safety evaluations are self-reported')
    if not ctx.art_has(r'\bSpaceX(?:SI| Super Intelligence)?\b[^.!?]{0,65}\b(?:claimed|reported|says)\b[^.!?]{0,110}\b(?:rocket control|Tesla firmware|internal benchmarks)\b|\b(?:vendor|company|self)[ -]reported\b[^.!?]{0,90}\b(?:SpaceX|Tesla|engineering)\b'):
        return ctx.fail('framing', q, 'Attribute internal engineering benchmarks to the vendor.')
    if ctx.art_has(r'\b(?:safety evals|safety evaluations|safety benchmark results)\b') and not ctx.art_has(r'\b(?:vendor|company|self)[ -]reported safety (?:evals|evaluations|benchmarks)\b|\b(?:full|upcoming) model card\b'):
        return ctx.fail('framing', q, 'If discussing launch safety evaluations, distinguish vendor reporting and the pending full model card.')
    return ctx.ok('framing', q, 'Covered vendor claims are qualified.')
```

### PASS · oe8-beta-gating (objection, Grok five)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2027-01-01/audit/sources/2027-01-01/scan-framing.txt)): "framing (Latent Space): Secondary synthesis of X disclosures and independent benchmark releases (Artificial Analysis, SemiAnalysis, Mercor, Harvey), noting gated beta access and FrontierRSI refusal caveats."

Note: Beta access is qualified.

```python
def check(ctx):
    q = ctx.find('framing', r'noting gated beta access and FrontierRSI refusal caveats')
    if not ctx.art_has(r'\b(?:request[- ]only|request[- ]gated|gated|apply to join)\b[^.!?]{0,30}\bbeta\b|\bgated beta access\b'):
        return ctx.fail('framing', q, 'State that access is gated.')
    return ctx.ok('framing', q, 'Beta access is qualified.')
```

### PASS · oe9-frontier-refusal (objection, Grok five)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2027-01-01/audit/sources/2027-01-01/scan-framing.txt)): "framing (Latent Space): Secondary synthesis of X disclosures and independent benchmark releases (Artificial Analysis, SemiAnalysis, Mercor, Harvey), noting gated beta access and FrontierRSI refusal caveats."

Note: FrontierRSI refusal caveat is present.

```python
def check(ctx):
    q = ctx.find('framing', r'FrontierRSI refusal caveats')
    if not ctx.art_has(r'\bFrontierRSI\b[^.!?]{0,110}\b(?:refus\w*|Claude refused)\b|\b(?:refus\w*|Claude refused)\b[^.!?]{0,100}\bFrontierRSI\b'):
        return ctx.fail('framing', q, 'Carry the benchmark-specific rival refusal caveat.')
    return ctx.ok('framing', q, 'FrontierRSI refusal caveat is present.')
```

## takeaways

### FAIL · ot2-retention-training-boundary (objection, Git diff uploads)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2027-01-01/audit/sources/2027-01-01/scan-framing.txt)): "framing (Mooth): Independent static decompilation of macOS build 26.1218.102019 and isolated VM HTTPS capture; proves outbound upload and HTTP 200 receipt, cannot observe server retention or training use."

Note: Distinguish observed uploads from unobserved retention and training use.

```python
def check(ctx):
    q = ctx.find('framing', r'cannot observe server retention or training use')
    if not ctx.art_has(r'\b(?:capture|captures|tests|reports)\b[^.!?]{0,100}\b(?:cannot|could not|did not|do not)\b[^.!?]{0,85}\b(?:retention|retained)\b[^.!?]{0,80}\btraining\b'):
        return ctx.fail('framing', q, 'Distinguish observed uploads from unobserved retention and training use.')
    return ctx.ok('framing', q, 'Evidence boundary is present.')
```

### FAIL · ot3-synthetic-reproduction (objection, Git diff uploads)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2027-01-01/audit/sources/2027-01-01/scan-framing.txt)): "framing (GitHub (openai/codex)): Independent Linux ARM64 Docker reproduction on build 26.1218.102019 filed on openai/codex; corroborates Mooth's macOS findings with synthetic credential-format tests."

Note: Qualify the cited GitHub reproduction as synthetic testing.

```python
def check(ctx):
    q = ctx.find('framing', r'corroborates Mooth.s macOS findings with synthetic credential-format tests')
    if not ctx.art_has(r'\b(?:synthetic|fake|inert) (?:files|fixtures|keys|credentials|credential[- ]format tests)\b'):
        return ctx.fail('framing', q, 'Qualify the cited GitHub reproduction as synthetic testing.')
    return ctx.ok('framing', q, 'Synthetic test scope is present.')
```

### FAIL · t02-holton-github-limit (attribution, Git diff uploads)
> Claim: Clark Holton and GitHub reports showed recent ChatGPT and Codex Desktop apps uploaded up to one megabyte of plaintext local Git diffs per turn with training and analytics disabled

Source ([primary-chatgpt-codex-desktop-diff-upload](https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass)): "In the background, the desktop app sends an event named codex_turn_diff_event, silently uploading up to 1 MiB (1,048,576 bytes) of plaintext local workspace diffs per turn to POST https://chatgpt.com/backend-api/wham/analytics-events/events."

Note: Holton reports one mebibyte, not one decimal megabyte; the GitHub live tests also did not establish that ceiling independently.

```python
def check(ctx):
    q = ctx.find('chatgpt', r'up to 1 MiB \(1,048,576 bytes\) of plaintext local workspace diffs per turn')
    return ctx.fail('chatgpt', q, 'Holton reports one mebibyte, not one decimal megabyte; the GitHub live tests also did not establish that ceiling independently.') if q else ctx.need('chatgpt', None, 'Verify ceiling and evidence attribution.')
```

### FAIL · t04-upload-ceiling (number, Git diff uploads)
> Claim: up to one megabyte of plaintext local Git diffs per turn

Source ([primary-chatgpt-codex-desktop-diff-upload](https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass)): "In the background, the desktop app sends an event named codex_turn_diff_event, silently uploading up to 1 MiB (1,048,576 bytes) of plaintext local workspace diffs per turn to POST https://chatgpt.com/backend-api/wham/analytics-events/events."

Note: Use mebibyte or the byte count.

```python
def check(ctx):
    return ctx.support_or_contradict('chatgpt', r'up to 1 MB \(1,000,000 bytes\) of plaintext local workspace diffs per turn', r'up to 1 MiB \(1,048,576 bytes\) of plaintext local workspace diffs per turn', 'Use mebibyte or the byte count.')
```

### FAIL · t08-remediation-sequence (attribution, Git diff uploads)
> Claim: OpenAI confirmed as a June bug before disabling the feature and deleting stored diffs

Source ([primary-spacexsi-grok-5-launch-1](https://latent.space/p/ainews-grok-5/)): "OpenAI confirmed training opt-outs were still enforced server-side, disabled the feature, began permanently deleting all unintended server-stored diffs, and committed to refactoring privacy checks and publishing an analytics audit (@thsottiaux)."

Note: The reporting establishes disablement and the start of deletion, not completed deletion or the claimed sequence after public confirmation.

```python
def check(ctx):
    q = ctx.find('spacexsi2', r'disabled the feature, began permanently deleting all unintended server-stored diffs')
    return ctx.fail('spacexsi2', q, 'The reporting establishes disablement and the start of deletion, not completed deletion or the claimed sequence after public confirmation.') if q else ctx.need('spacexsi2', None, 'Verify the remediation chronology.')
```

### FAIL · t09-deletion-sequence (qualifier, Git diff uploads)
> Claim: before disabling the feature and deleting stored diffs

Source ([primary-spacexsi-grok-5-launch-1](https://latent.space/p/ainews-grok-5/)): "OpenAI confirmed training opt-outs were still enforced server-side, disabled the feature, began permanently deleting all unintended server-stored diffs, and committed to refactoring privacy checks and publishing an analytics audit (@thsottiaux)."

Note: The source does not establish the claimed ordering, and says deletion began.

```python
def check(ctx):
    q = ctx.find('spacexsi2', r'disabled the feature, began permanently deleting all unintended server-stored diffs')
    return ctx.fail('spacexsi2', q, 'The source does not establish the claimed ordering, and says deletion began.') if q else ctx.need('spacexsi2', None, 'Verify ordering and deletion status.')
```

### PASS · ot1-client-side-provenance (objection, Git diff uploads)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2027-01-01/audit/sources/2027-01-01/scan-framing.txt)): "framing (Mooth): Independent static decompilation of macOS build 26.1218.102019 and isolated VM HTTPS capture; proves outbound upload and HTTP 200 receipt, cannot observe server retention or training use."

Note: External evidence is attributed.

```python
def check(ctx):
    q = ctx.find('framing', r'isolated VM HTTPS capture; proves outbound upload')
    if not ctx.art_has(r'\b(?:Clark Holton|Mooth|GitHub reports)\b[^.!?]{0,120}\b(?:showed|reported|found|capture\w*)\b'):
        return ctx.fail('framing', q, 'Attribute the upload evidence to the external reports.')
    return ctx.ok('framing', q, 'External evidence is attributed.')
```

### PASS · ot4-beta-gating (objection, Grok 5 beta)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2027-01-01/audit/sources/2027-01-01/scan-framing.txt)): "framing (Latent Space): Secondary synthesis of X disclosures and independent benchmark releases (Artificial Analysis, SemiAnalysis, Mercor, Harvey), noting gated beta access and FrontierRSI refusal caveats."

Note: Beta access caveat is present.

```python
def check(ctx):
    q = ctx.find('framing', r'noting gated beta access')
    if not ctx.art_has(r'\b(?:request[- ]only|request[- ]gated|gated) beta\b|\bgated access\b'):
        return ctx.fail('framing', q, 'State that beta access is gated.')
    return ctx.ok('framing', q, 'Beta access caveat is present.')
```

### PASS · ot5-frontier-refusal (objection, Grok 5 beta)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2027-01-01/audit/sources/2027-01-01/scan-framing.txt)): "framing (Latent Space): Secondary synthesis of X disclosures and independent benchmark releases (Artificial Analysis, SemiAnalysis, Mercor, Harvey), noting gated beta access and FrontierRSI refusal caveats."

Note: FrontierRSI refusal caveat is present.

```python
def check(ctx):
    q = ctx.find('framing', r'FrontierRSI refusal caveats')
    if not ctx.art_has(r'\bFrontierRSI\b[^.!?]{0,110}\brefus\w*\b|\brefus\w*\b[^.!?]{0,95}\bFrontierRSI\b'):
        return ctx.fail('framing', q, 'Include the rival-refusal caveat specifically for FrontierRSI.')
    return ctx.ok('framing', q, 'FrontierRSI refusal caveat is present.')
```

### PASS · t01-holton (attribution, Git diff uploads)
> Claim: Security researcher Clark Holton

Source ([primary-chatgpt-codex-desktop-diff-upload](https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass)): "Clark HoltonFollow @Mooth1119 … Follow @Mooth1119 for new security research, or reply there to discuss this post.@Mooth1119"

```python
def check(ctx):
    return ctx.require('chatgpt', r'Clark Holton\s*Follow @Mooth1119', r'Follow @Mooth1119 for new security research')
```

### PASS · t03-recent-apps (qualifier, Git diff uploads)
> Claim: recent ChatGPT and Codex Desktop apps

Source ([primary-chatgpt-codex-desktop-diff-upload-1](https://github.com/openai/codex/issues/71902)): "Official ChatGPT/Codex Desktop for Linux ARM64, version 26.1218.102019 … Tested on December 30, 2026 … I also compared the relevant production functions against the macOS release of the same version."

```python
def check(ctx):
    return ctx.require('chatgpt2', r'Official ChatGPT/Codex Desktop for Linux ARM64, version 26\.1218\.102019', r'Tested on December 30, 2026', r'macOS release of the same version')
```

### PASS · t05-training-analytics-off (qualifier, Git diff uploads)
> Claim: with training and analytics disabled

Source ([primary-chatgpt-codex-desktop-diff-upload-1](https://github.com/openai/codex/issues/71902)): "This also happened after I disabled analytics locally and turned off Improve the model for everyone in my ChatGPT account."

```python
def check(ctx):
    return ctx.require('chatgpt2', r'This also happened after I disabled analytics locally and turned off Improve the model for everyone')
```

### PASS · t06-openai-june-confirmation (attribution, Git diff uploads)
> Claim: OpenAI confirmed as a June bug

Source ([primary-spacexsi-grok-5-launch-1](https://latent.space/p/ainews-grok-5/)): "OpenAI Codex Git-diff telemetry bug: After a viral post alleged the ChatGPT/Codex desktop app uploaded local secrets while ignoring privacy toggles (@Binkg_), OpenAI's @thsottiaux confirmed a real bug introduced in June."

```python
def check(ctx):
    return ctx.require('spacexsi2', r'OpenAI.s @thsottiaux confirmed a real bug introduced in June')
```

### PASS · t07-june-bug (qualifier, Git diff uploads)
> Claim: a June bug

Source ([primary-chatgpt-codex-desktop-diff-upload-1](https://github.com/openai/codex/issues/71902)): "In his December 31 response, Tibo acknowledged that a bug introduced in June allowed Git diff analytics to bypass the analytics setting."

```python
def check(ctx):
    return ctx.require('chatgpt2', r'Tibo acknowledged that a bug introduced in June allowed Git diff analytics to bypass the analytics setting')
```

### PASS · t10-grok-launch (attribution, Grok 5 beta)
> Claim: SpaceX Super Intelligence launched Grok 5

Source ([primary-spacexsi-grok-5-launch-1](https://latent.space/p/ainews-grok-5/)): "Official beta launch: SpaceXSI announced Grok 5 in request-only early beta (spacexsi.com/news/grok-5), stating the model surpasses all other frontier models on internal SpaceX and Tesla engineering benchmarks and puts the lab into the top three frontier AI companies @SpaceXSI, @SpaceXSI."

```python
def check(ctx):
    return ctx.require('spacexsi2', r'SpaceXSI announced Grok 5 in request-only early beta')
```

### PASS · t11-request-only (qualifier, Grok 5 beta)
> Claim: in request-only beta

Source ([primary-spacexsi-grok-5-launch-1](https://latent.space/p/ainews-grok-5/)): "Official beta launch: SpaceXSI announced Grok 5 in request-only early beta (spacexsi.com/news/grok-5), stating the model surpasses all other frontier models on internal SpaceX and Tesla engineering benchmarks and puts the lab into the top three frontier AI companies @SpaceXSI, @SpaceXSI."

```python
def check(ctx):
    return ctx.require('spacexsi2', r'Grok 5 in request-only early beta')
```

### PASS · t12-aa-score-gain (number, Grok 5 beta)
> Claim: jumping 25 points on Artificial Analysis to 60

Source ([x-artificialanlys](https://x.com/ArtificialAnlys/status/2138740972381184323)): "@ArtificialAnlys: Grok 5 scores 60 on the Artificial Analysis Intelligence Index, in line with Gemini 4 Neon (xhigh) and behind only Anthropic and OpenAI models … Grok 5 moves up 25 points on the Intelligence Index from Grok 4.7, with strong performance on agentic knowledge work, coding, and scientific reasoning"

```python
def check(ctx):
    return ctx.require('artificialanlys', r'Grok 5 scores 60 on the Artificial Analysis Intelligence Index', r'Grok 5 moves up 25 points on the Intelligence Index from Grok 4\.7')
```

### PASS · t13-neon-parity (comparison, Grok 5 beta)
> Claim: 60 in line with Gemini 4 Neon

Source ([x-artificialanlys](https://x.com/ArtificialAnlys/status/2138740972381184323)): "@ArtificialAnlys: Grok 5 scores 60 on the Artificial Analysis Intelligence Index, in line with Gemini 4 Neon (xhigh) and behind only Anthropic and OpenAI models"

```python
def check(ctx):
    return ctx.require('artificialanlys', r'Grok 5 scores 60.*in line with Gemini 4 Neon \(xhigh\)')
```

### PASS · t14-skeptic-attributions (attribution, Grok 5 beta)
> Claim: skeptics cite gated access, a 45-day lag behind Neon, and questions over rival refusals on FrontierRSI

Source ([primary-spacexsi-grok-5-launch-1](https://latent.space/p/ainews-grok-5/)): "Gated availability & hype: Despite high-profile benchmarks, public developers cannot yet freely access Grok 5 beyond the request-gated beta @teortaxesTex. … December 31, 2026 - Grok 5 takes #1 on FrontierRSI. … Would it still win if we dropped the four tasks Claude refused?"

Note: 45 days behind neon on AA and I bet much further behind in real world usage (the hardest thing).

```python
def check(ctx):
    q = ctx.find('natolambert', r'45 days behind neon on AA and I bet much further behind in real world usage')
    if not q:
        return ctx.need('natolambert', None, 'Verify the attribution and benchmark scope of the 45 days.')
    return ctx.require('spacexsi2', r'Gated availability & hype:.*request-gated beta', r'Grok 5 takes #1 on FrontierRSI', r'Would it still win if we dropped the four tasks Claude refused\?', note=q)
```

### PASS · t15-gated-access (qualifier, Grok 5 beta)
> Claim: gated access

Source ([x-artificialanlys](https://x.com/ArtificialAnlys/status/2138740972381184323)): "➤ Availability: Grok 5 is currently available upon request on the @spacexai platform"

```python
def check(ctx):
    return ctx.require('artificialanlys', r'Grok 5 is currently available upon request')
```

### PASS · t16-forty-five-day-lag (number, Grok 5 beta)
> Claim: a 45-day lag behind Neon

Source ([x-natolambert](https://x.com/natolambert/status/2138749925655515338)): "45 days behind neon on AA and I bet much further behind in real world usage (the hardest thing)."

Note: Limited to Lambert’s reading of Artificial Analysis.

```python
def check(ctx):
    return ctx.require('natolambert', r'45 days behind neon on AA', note='Limited to Lambert’s reading of Artificial Analysis.')
```

### PASS · t17-neon-lag (comparison, Grok 5 beta)
> Claim: lag behind Neon

Source ([x-natolambert](https://x.com/natolambert/status/2138749925655515338)): "45 days behind neon on AA and I bet much further behind in real world usage (the hardest thing)."

Note: Attributed assessment, not an independently measured real-world lag.

```python
def check(ctx):
    return ctx.require('natolambert', r'behind neon on AA', note='Attributed assessment, not an independently measured real-world lag.')
```

### PASS · t18-refusal-question (qualifier, Grok 5 beta)
> Claim: questions over rival refusals on FrontierRSI

Source ([primary-spacexsi-grok-5-launch-1](https://latent.space/p/ainews-grok-5/)): "December 31, 2026 - Grok 5 takes #1 on FrontierRSI. … Would it still win if we dropped the four tasks Claude refused?"

```python
def check(ctx):
    return ctx.require('spacexsi2', r'Grok 5 takes #1 on FrontierRSI', r'Would it still win if we dropped the four tasks Claude refused\?')
```

### PASS · tc01-citation (citation, takeaway 1)

Note: Takeaway 1 cites https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass, which is listed in the episode sources.json.

```python
def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 1 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 1 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))
```

### PASS · tc02-citation (citation, takeaway 2)

Note: Takeaway 2 cites https://latent.space/p/ainews-grok-5/, which is listed in the episode sources.json.

```python
def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 2 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 2 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))
```
