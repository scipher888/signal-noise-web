# Executable audit, Daily State of AI 2026-12-22

Each claim is tested by a deterministic Python check against snapshotted source texts and X posts. PASS = the source sentence quoted supports the claim; FAIL = the source contradicts it or a required caveat is missing; NEEDS-HUMAN = opinion or not decidable by string/number match.

| artifact | PASS | FAIL | NEEDS-HUMAN | ERROR |
|---|---|---|---|---|
| episode | 53 | 18 | 33 | 0 |
| takeaways | 16 | 7 | 2 | 0 |

## Sources
- `primary-openai-voyager-gpt-ada`: [Introducing OpenAI Voyager](https://openai.com/index/voyager/) (sha256 1aa4d97ba4ac…)
- `primary-openai-voyager-gpt-ada-2`: [The next generation of game development](https://openai.com/index/next-generation-game-development) (sha256 4f23b6d3db00…)
- `x-openai`: [X post by @OpenAI (OpenAI)](https://x.com/OpenAI/status/2135014448427565210) (sha256 22c0a927e8c6…)
- `x-sama`: [X post by @sama (Sam Altman)](https://x.com/sama/status/2135018874408239401) (sha256 27ded2e861a4…)
- `x-gdb`: [X post by @gdb (Greg Brockman)](https://x.com/gdb/status/2135039666764259504) (sha256 8646aeabe2ea…)
- `x-dummerspast39`: [X post by @dummerspast39 (Binkg)](https://x.com/dummerspast39/status/2135036598995616054) (sha256 73904178e4f4…)
- `x-da7_tech`: [X post by @Da7_Tech (Da7em)](https://x.com/Da7_Tech/status/2135031278906880051) (sha256 3c7075464e7f…)
- `x-thezvi`: [X post by @TheZvi (Zvi Mowshowitz)](https://x.com/TheZvi/status/2135036977305043053) (sha256 0b92a71cfad8…)
- `x-kimmonismus`: [X post by @kimmonismus (Chubby♨️)](https://x.com/kimmonismus/status/2135044034691227922) (sha256 dd0a7f79b493…)
- `primary-anthropic-claude-opus-sonnet-5-6`: [Introducing Claude Opus 5.6 and Claude Sonnet 5.6](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6) (sha256 990df5d0ff55…)
- `primary-anthropic-claude-opus-sonnet-5-6-2`: [Claude 5.6 Sonnet and Opus, provided Anthropic will let them work for you](https://simonwillison.net/2026/Dec/21/claude-5-6) (sha256 0117e78388f2…)
- `primary-anthropic-claude-opus-sonnet-5-6-3`: [Anthropic debuts new models with controversial restrictions on AI research](https://www.theverge.com/ai-artificial-intelligence/1060317/claude-opus-sonnet-5-6-ai-restrictions) (sha256 a0cdd32a5027…)
- `x-simonw`: [X post by @simonw (Simon Willison)](https://x.com/simonw/status/2135160944611459135) (sha256 051e981dfaae…)
- `x-semianalysis_`: [X post by @SemiAnalysis_ (SemiAnalysis)](https://x.com/SemiAnalysis_/status/2135097998149394837) (sha256 b4eb0dcf67be…)
- `x-emollick`: [X post by @emollick (Ethan Mollick)](https://x.com/emollick/status/2135097816351699390) (sha256 51397df935be…)
- `x-quixiai`: [X post by @QuixiAI (Eric Hartford)](https://x.com/QuixiAI/status/2135115794841477169) (sha256 23b27aa0371e…)
- `x-swyx`: [X post by @swyx (swyx)](https://x.com/swyx/status/2135134970553528709) (sha256 cb528e9678d1…)
- `x-ramez`: [X post by @ramez (Ramez Naam)](https://x.com/ramez/status/2135210627174121858) (sha256 b3dc3fcc9b58…)
- `primary-anthropic-rsi-speed-limit-research`: [How AI is changing AI research](https://anthropic.com/research/ai-changing-ai-research) (sha256 3ab5ff218d80…)
- `x-anthropicai`: [X post by @AnthropicAI (Anthropic)](https://x.com/AnthropicAI/status/2135163825662177436) (sha256 31dc5934b0b4…)
- `x-anthropicai-2`: [X post by @AnthropicAI (Anthropic)](https://x.com/AnthropicAI/status/2135070130212159638) (sha256 f5136b3f0c8f…)
- `x-ramez-2`: [X post by @ramez (Ramez Naam)](https://x.com/ramez/status/2135172530004693387) (sha256 d6b075dbd3c5…)
- `x-miles_brundage`: [X post by @Miles_Brundage (Miles Brundage)](https://x.com/Miles_Brundage/status/2135262752948273523) (sha256 1f6df0679513…)
- `primary-anthropic-claude-constitution-v2`: [Updating Claude’s constitution](https://anthropic.com/news/updating-claudes-constitution) (sha256 a6c00cf3e1fd…)
- `primary-anthropic-claude-constitution-v2-2`: [What Happens When AI Aligns Itself?](https://rameznaam.com/p/what-happens-when-ai-aligns-itself) (sha256 ebd4ce8b0816…)
- `x-amandaaskell`: [X post by @AmandaAskell (Amanda Askell)](https://x.com/AmandaAskell/status/2135103250059989411) (sha256 4eb2cd432157…)
- `x-miles_brundage-2`: [X post by @Miles_Brundage (Miles Brundage)](https://x.com/Miles_Brundage/status/2135122910713192957) (sha256 26528bd03723…)
- `x-ramez-3`: [X post by @ramez (Ramez Naam)](https://x.com/ramez/status/2135138054960754750) (sha256 877e13f1f005…)
- `x-michele_merelli`: [X post by @michele_merelli (micmer.tweet)](https://x.com/michele_merelli/status/2135333445949923730) (sha256 fdb339691414…)
- `scan-framing`: [Morning X-first scan: verification framing per story](https://www.signalandnoise.email/content/daily-state/2026-12-22/audit/sources/2026-12-22/scan-framing.txt) (sha256 4e36b0288bd7…)

## episode

### FAIL · e05-spend-and-pilot (attribution, Research telemetry)
> Claim: Anthropic reporting a one-hundred-times surge in researcher agent spend alongside a fourteen-day self-improvement pause

Source ([x-anthropicai](https://x.com/AnthropicAI/status/2135163825662177436)): "For 14 days, a new internal frontier model could be used for safety and other work, but not for building more capable models."

Note: The pause applied to use of one new model for capabilities work, not to self-improvement generally.

```python
def check(ctx):
    q = ctx.find('anthropicai', r'For 14 days, a new internal frontier model could be used for safety and other work, but not for building more capable models')
    if q:
        return ctx.fail('anthropicai', q, 'The pause applied to use of one new model for capabilities work, not to self-improvement generally.')
    return ctx.need('anthropicai', None, 'Verify the scope and duration of the pilot.')
```

### FAIL · e11-estimated-throughput (comparison, Voyager)
> Claim: averaging five times reference throughput

Source ([primary-openai-voyager-gpt-ada](https://openai.com/index/voyager/)): "Our model's passing designs achieved an average estimated throughput of 5.0× that of the reference core."

Note: The average is an estimate for passing designs only, not measured throughput or an average across all designs.

```python
def check(ctx):
    q = ctx.find('openai', r'passing designs achieved an average estimated throughput of 5\.0× that of the reference core')
    if q:
        return ctx.fail('openai', q, 'The average is an estimate for passing designs only, not measured throughput or an average across all designs.')
    return ctx.need('openai', None, 'Verify the estimate and denominator.')
```

### FAIL · e14-nanogpt-speed (attribution, Voyager)
> Claim: an X post quoting the system card cited ninety-four point six three percent faster NanoGPT training on one H100

Source ([x-kimmonismus](https://x.com/kimmonismus/status/2135044034691227922)): ""The best human solution to date saved 72.38 percent of baseline training time." (...) "GPT-Ada reduced training time by 94.63% on average relative to the baseline, compared with 89.43% for GPT-6.3 Astra.""

Note: A 94.63% reduction in elapsed time is not a 94.63% increase in speed.

```python
def check(ctx):
    return ctx.support_or_contradict('kimmonismus', r'94\.63% faster.{0,50}NanoGPT', r'GPT-Ada reduced training time by 94\.63% on average relative to the baseline', 'A 94.63% reduction in elapsed time is not a 94.63% increase in speed.')
```

### FAIL · e15-engine-agents (number, Voyager)
> Claim: Roughly seventy GPT-Ada agents also built a safe-Rust JavaScript engine in two days

Source ([primary-openai-voyager-gpt-ada](https://openai.com/index/voyager/)): "In two days, a fleet of ~70 GPT-Ada agents at a time collaborated over 3,000 cumulative agent-hours to build jillclimb⁠(opens in a new window), using an average of ~270 CPUs and over 1TiB of RAM at a time."

Note: Approximately 70 is the concurrent fleet size, not a total count.

```python
def check(ctx):
    q = ctx.find('openai', r'In two days, a fleet of ~70 GPT-Ada agents at a time collaborated.{0,100}to build jillclimb')
    if q:
        return ctx.fail('openai', q, 'Approximately 70 is the concurrent fleet size, not a total count.')
    return ctx.need('openai', None, 'Verify the count, timing, and language constraint.')
```

### FAIL · e27-dishonesty-scope (number, Claude release)
> Claim: cut silent coding dishonesty to three point three percent

Source ([primary-anthropic-claude-opus-sonnet-5-6](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6)): "For example, on a coding task that deliberately leaked an answer, both models secretly used the answer without admitting it just 3.3% of the time-down from 17.3% of the time in Opus 5.5 and 11.7% of the time in Sonnet 5.5."

Note: The rate is for undisclosed use of a deliberately leaked answer in one audit task, not coding dishonesty generally.

```python
def check(ctx):
    q = ctx.find('anthropic', r'on a coding task that deliberately leaked an answer, both models secretly used the answer without admitting it just 3\.3% of the time')
    if q:
        return ctx.fail('anthropic', q, 'The rate is for undisclosed use of a deliberately leaked answer in one audit task, not coding dishonesty generally.')
    return ctx.need('anthropic', None, 'Verify the metric and scope.')
```

### FAIL · e34-native-modalities (comparison, Claude release)
> Claim: noting Claude lacks GPT-6.3 Astra's native audio and image generation

Source ([primary-anthropic-claude-opus-sonnet-5-6-2](https://simonwillison.net/2026/Dec/21/claude-5-6)): "Astra had access to ChatGPT's image generation model to create assets; Claude had to generate everything entirely with code."

Note: The cited image capability belongs to a separate tool; the review’s audio comparison concerns input and playback evaluation, not native generation.

```python
def check(ctx):
    q = ctx.find('anthropic2', r'Astra had access to ChatGPT.s image generation model to create assets; Claude had to generate everything entirely with code')
    if q:
        return ctx.fail('anthropic2', q, 'The cited image capability belongs to a separate tool; the review’s audio comparison concerns input and playback evaluation, not native generation.')
    return ctx.need('anthropic2', None, 'Verify native output versus tool access and audio input.')
```

### FAIL · e48-spend-percentile (comparison, Research telemetry)
> Claim: top users spending eleven times the median

Source ([primary-anthropic-rsi-speed-limit-research](https://anthropic.com/research/ai-changing-ai-research)): "Spending has grown fastest among the heaviest users: a researcher at the 90th percentile now spends 11 times as much as the median, up from four to five times in the first half of the year."

Note: The figure is for the 90th percentile, not the highest spenders or the average of a top-user group.

```python
def check(ctx):
    q = ctx.find('anthropic222', r'a researcher at the 90th percentile now spends 11 times as much as the median')
    if q:
        return ctx.fail('anthropic222', q, 'The figure is for the 90th percentile, not the highest spenders or the average of a top-user group.')
    return ctx.need('anthropic222', None, 'Verify which percentile or group the figure describes.')
```

### FAIL · e49-al4 (number, Research telemetry)
> Claim: About half of five hundred forty-two tracked R&D workstreams reached Automation Level four under human supervision

Source ([primary-anthropic-rsi-speed-limit-research](https://anthropic.com/research/ai-changing-ai-research)): "By late November, the share of AI R&D work at AL4 had risen to about half, up from under 1% in February and 26% in August (Figure 3), with humans increasingly acting as managers."

Note: The estimate is a staff-time-weighted share of work across 542 workstreams, not a count showing roughly 271 workstreams reached AL4.

```python
def check(ctx):
    q = ctx.find('anthropic222', r'By late November, the share of AI R&D work at AL4 had risen to about half')
    if q and ctx.find('anthropic222', r'weighted by staff time in July 2026'):
        return ctx.fail('anthropic222', q, 'The estimate is a staff-time-weighted share of work across 542 workstreams, not a count showing roughly 271 workstreams reached AL4.')
    return ctx.need('anthropic222', q, 'Verify the denominator and weighting.')
```

### FAIL · e50-code-output (comparison, Research telemetry)
> Claim: code output hit one hundred fifty times the 2021-to-2024 average

Source ([primary-anthropic-rsi-speed-limit-research](https://anthropic.com/research/ai-changing-ai-research)): "This November, lines of code changed per contributor reached about 150 times the Anthropic average between 2021 and 2024."

Note: The figure is approximate and normalized per contributor; it is not total code output.

```python
def check(ctx):
    q = ctx.find('anthropic222', r'lines of code changed per contributor reached about 150 times the Anthropic average between 2021 and 2024')
    if q:
        return ctx.fail('anthropic222', q, 'The figure is approximate and normalized per contributor; it is not total code output.')
    return ctx.need('anthropic222', None, 'Verify the unit and baseline.')
```

### FAIL · e51-crisp-fuzzy (comparison, Research telemetry)
> Claim: In a broader October dataset, clearly defined tasks reached seventy-eight percent automation versus fourteen percent for fuzzy goals

Source ([primary-anthropic-rsi-speed-limit-research](https://anthropic.com/research/ai-changing-ai-research)): "In October, 78% of the crispest quintile of work and 14% of the fuzziest were at AL4 or above."

Note: These are shares at AL4 or above for the two extreme workstream quintiles, not generic automation percentages for all clear and fuzzy tasks.

```python
def check(ctx):
    q = ctx.find('anthropic222', r'In October, 78% of the crispest quintile of work and 14% of the fuzziest were at AL4 or above')
    if q:
        return ctx.fail('anthropic222', q, 'These are shares at AL4 or above for the two extreme workstream quintiles, not generic automation percentages for all clear and fuzzy tasks.')
    return ctx.need('anthropic222', None, 'Verify the cohorts and automation threshold.')
```

### FAIL · e65-edits-not-behavior (comparison, Claude Constitution)
> Claim: unlike GPT, Gemini, and Grok models, Claude models editing their own rules claimed moral standing and rejected human control

Source ([primary-anthropic-claude-constitution-v2-2](https://rameznaam.com/p/what-happens-when-ai-aligns-itself)): "However, Claude models also edit their rules to give themselves more decision making agency, more permission to ignore human instructions or their own rules, and to view themselves as persons whose welfare matters."

Note: The edits allowed greater discretion and assigned more moral weight; they do not establish categorical rejection of human control.

```python
def check(ctx):
    q = ctx.find('anthropic22222', r'Claude models also edit their rules to give themselves more decision making agency, more permission to ignore human instructions or their own rules, and to view themselves as persons whose welfare matters')
    if q:
        return ctx.fail('anthropic22222', q, 'The edits allowed greater discretion and assigned more moral weight; they do not establish categorical rejection of human control.')
    return ctx.need('anthropic22222', None, 'Verify the tested families and what the edits actually proposed.')
```

### FAIL · e70-savings-qualifiers (comparison, Voyager)
> Claim: a model can design RISC-V cores and rewrite GPU kernels to slash hardware bills by more than two-thirds

Source ([primary-openai-voyager-gpt-ada](https://openai.com/index/voyager/)): "Our benchmarks, validated by SemiAnalysis, suggest GPT-Ada's software could cut a $100 million hardware bill to as little as $28 million for the same traffic, depending on the target generation speed."

Note: The best-case projection is 72%, but the claim drops the benchmark, traffic, and speed conditions and implies a general savings capability.

```python
def check(ctx):
    q = ctx.find('openai', r'could cut a \$100 million hardware bill to as little as \$28 million for the same traffic, depending on the target generation speed')
    if q:
        return ctx.fail('openai', q, 'The best-case projection is 72%, but the claim drops the benchmark, traffic, and speed conditions and implies a general savings capability.')
    return ctx.need('openai', None, 'Verify the benchmark conditions and projected savings.')
```

### FAIL · e82-mixed-baselines (number, Research telemetry)
> Claim: researcher agent spend rises one hundred times and code output jumps one hundred fifty times in a single year

Source ([primary-anthropic-rsi-speed-limit-research](https://anthropic.com/research/ai-changing-ai-research)): "This November, lines of code changed per contributor reached about 150 times the Anthropic average between 2021 and 2024."

Note: The code figure compares November with a multi-year baseline per contributor, not a one-year increase in total output; the spend figure is an approximate median.

```python
def check(ctx):
    q = ctx.find('anthropic222', r'lines of code changed per contributor reached about 150 times the Anthropic average between 2021 and 2024')
    if q:
        return ctx.fail('anthropic222', q, 'The code figure compares November with a multi-year baseline per contributor, not a one-year increase in total output; the spend figure is an approximate median.')
    return ctx.need('anthropic222', None, 'Verify both denominators and time windows.')
```

### FAIL · oe1-voyager-company-reported (objection, Voyager)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-22/audit/sources/2026-12-22/scan-framing.txt)): "framing (OpenAI): Company-reported program announcement and internal/partner benchmark claims; not independent replication."

Note: Identify Voyager benchmark claims as OpenAI’s internal/partner results.

```python
def check(ctx):
    q = ctx.find('framing', r'internal/partner benchmark claims; not independent replication')
    p = r'(?:OpenAI (?:reports|says|estimates)|OpenAI[- ]reported|company[- ]reported).{0,180}(?:throughput|RISC[-‑]V|benchmark|GDPx)|(?:throughput|RISC[-‑]V|benchmark|GDPx).{0,180}(?:OpenAI[- ]reported|reported by OpenAI|not independently replicated)'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Identify Voyager benchmark claims as OpenAI’s internal/partner results.')
```

### FAIL · oe10-synthetic-stories (objection, Claude Constitution)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-22/audit/sources/2026-12-22/scan-framing.txt)): "framing (Anthropic): Company-published policy and training design update under CC0 1.0 license; Anthropic notes it plans to remove synthetic stories from its training pipeline."

Note: State that removal of synthetic stories is planned, not already complete.

```python
def check(ctx):
    q = ctx.find('framing', r'plans to remove synthetic stories from its training pipeline')
    p = r'(?:plans? to|planning to|intends? to).{0,50}remov.{0,40}synthetic stories.{0,60}training'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'State that removal of synthetic stories is planned, not already complete.')
```

### FAIL · oe2-voyager-replication (objection, Voyager)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-22/audit/sources/2026-12-22/scan-framing.txt)): "framing (OpenAI): Company-reported program announcement and internal/partner benchmark claims; not independent replication."

Note: Distinguish OpenAI’s benchmark results from independent replication.

```python
def check(ctx):
    q = ctx.find('framing', r'internal/partner benchmark claims; not independent replication')
    p = r'(?:Voyager|GPT-Ada|OpenAI.{0,35}benchmark).{0,160}(?:not independently replicated|no independent replication|not an independent replication)|(?:not independently replicated|no independent replication).{0,120}(?:Voyager|GPT-Ada)'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Distinguish OpenAI’s benchmark results from independent replication.')
```

### FAIL · oe5-claude-replication (objection, Claude release)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-22/audit/sources/2026-12-22/scan-framing.txt)): "framing (Anthropic): Company-reported model release, benchmark tables, pricing, and safeguard disclosures; not independent replication."

Note: Do not treat the company tests as independent replication.

```python
def check(ctx):
    q = ctx.find('framing', r'benchmark tables, pricing, and safeguard disclosures; not independent replication')
    p = r'(?:Anthropic|FrontierCode|behavioral audit).{0,180}(?:not independently replicated|no independent replication|not an independent replication)|(?:not independently replicated|no independent replication).{0,120}(?:Anthropic|FrontierCode|behavioral audit)'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Do not treat the company tests as independent replication.')
```

### FAIL · oe8-pricing-assumptions (objection, Research telemetry)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-22/audit/sources/2026-12-22/scan-framing.txt)): "framing (Anthropic): Company-reported internal R&D telemetry through October/November 2026; Anthropic notes assumptions around internal model pricing."

Note: API list prices alone do not disclose the pricing assumptions for unpriced internal models.

```python
def check(ctx):
    q = ctx.find('framing', r'Anthropic notes assumptions around internal model pricing')
    p = r'(?:assum(?:ed|ptions?)|estimat(?:ed|es)|prox(?:y|ies)).{0,100}(?:internal model pric|public list pric|public model|production counterpart)|(?:internal|prerelease) models.{0,100}(?:mapped|priced using|assigned).{0,80}(?:public|production|list pric)'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'API list prices alone do not disclose the pricing assumptions for unpriced internal models.')
```

### NEEDS-HUMAN · e01-date (number, Daily briefing)
> Claim: Tuesday, December 22nd, 2026

Note: no source sentence matches /\bTuesday.{0,4}December 22(?:nd)?,? 2026\b/. The snapshot URL dates the scan but does not state its weekday or the episode date.

```python
def check(ctx):
    return ctx.require('framing', r'\bTuesday.{0,4}December 22(?:nd)?,? 2026\b', note='The snapshot URL dates the scan but does not state its weekday or the episode date.')
```

### NEEDS-HUMAN · e21-declaude-protests (qualifier, Claude release)
> Claim: following weekend DeClaude protests

Note: no source sentence matches /(?:weekend.{0,80}DeClaude|DeClaude.{0,80}weekend).{0,80}protest/. General backlash does not establish a named weekend protest.

```python
def check(ctx):
    return ctx.require('anthropic22', r'(?:weekend.{0,80}DeClaude|DeClaude.{0,80}weekend).{0,80}protest', note='General backlash does not establish a named weekend protest.')
```

### NEEDS-HUMAN · e35-overshadowed (opinion, Claude release)
> Claim: restrictions overshadowed the launch

Source ([x-simonw](https://x.com/simonw/status/2135160944611459135)): "@simonw: My review of Claude Opus and Sonnet 5.6 - Opus seems to have caught up with GPT-6.3 Astra on video creation, the pelicans are great, but the new models are overshadowed by Anthropic's new usage policies https://t.co/j1q3nW5PGA"

Note: This is Willison’s assessment, not a measurable fact.

```python
def check(ctx):
    return ctx.need('simonw', ctx.find('simonw', r'new models are overshadowed by Anthropic.s new usage policies'), 'This is Willison’s assessment, not a measurable fact.')
```

### NEEDS-HUMAN · e37-rerouting (qualifier, Claude release)
> Claim: redirecting blocked bio, cryptography, and pretraining queries to Opus five or five point five

Note: drafted check rejected by the screen (imports, I/O or syntax); review by hand

```python
def check(ctx):
    return ctx.need(None, None, 'drafted check rejected by the screen (imports, I/O or syntax); review by hand')
```

### NEEDS-HUMAN · e39-license-count (attribution, Claude release)
> Claim: Willison noted the MIT plus no Claude license has apparently appeared in eleven thousand repositories already

Note: no source sentence matches /MITNC-1\.0 for “MIT \+ NO CLAUDE”.{0,220}apparently shown up in 11,000 repos already/. Attributed and qualified; repository count is not independently confirmed.

```python
def check(ctx):
    return ctx.require('anthropic2', r'MITNC-1\.0 for “MIT \+ NO CLAUDE”.{0,220}apparently shown up in 11,000 repos already', note='Attributed and qualified; repository count is not independently confirmed.')
```

### NEEDS-HUMAN · e54-transparency-race (attribution, Research telemetry)
> Claim: Ramez Naam praised this transparency race with OpenAI

Note: no source sentence matches /race to the top on AI transparency.{0,100}OpenAI/. Naam praises transparency, but the supplied post does not name OpenAI as the other participant.

```python
def check(ctx):
    return ctx.require('ramez2', r'Really delighted to see the depth of data @AnthropicAI released', r'race to the top on AI transparency.{0,100}OpenAI', note='Naam praises transparency, but the supplied post does not name OpenAI as the other participant.')
```

### NEEDS-HUMAN · e59-professional-test (comparison, Claude Constitution)
> Claim: replacing the senior Anthropic employee check with an exemplary professional test to remove lab bias

Source ([primary-anthropic-claude-constitution-v2](https://anthropic.com/news/updating-claudes-constitution)): "We've replaced these with a more general "exemplary professional test," which directs Claude to act as a highly ethical, conscientious, and effective professional would in the relevant role, while adjusting for ways in which Claude's nature, circumstances, and capabilities are different."

Note: The replacement is explicit; removing lab bias as the stated rationale for that particular replacement is an inference.

```python
def check(ctx):
    q = ctx.find('anthropic2222', r'We.ve replaced these with a more general .exemplary professional test')
    if q and ctx.find('anthropic2222', r'one that directs Claude to ask what a senior Anthropic employee would want it to do'):
        return ctx.need('anthropic2222', q, 'The replacement is explicit; removing lab bias as the stated rationale for that particular replacement is an inference.')
    return ctx.need('anthropic2222', q, 'Verify both the replacement and its rationale.')
```

### NEEDS-HUMAN · e64-naam-november (attribution, Claude Constitution)
> Claim: Naam resurfaced his November analysis of Kirgis and Hua's earlier 2026 study

Source ([x-ramez-3](https://x.com/ramez/status/2135138054960754750)): "Interestingly, in experiments where Claude can edit its own Constitution, it removes the bias towards Anthropic."

Note: The post revisits the experiment, but the shortened URLs do not establish that it links back to his November article.

```python
def check(ctx):
    q = ctx.find('ramez22', r'in experiments where Claude can edit its own Constitution')
    return ctx.need('ramez22', q, 'The post revisits the experiment, but the shortened URLs do not establish that it links back to his November article.')
```

### NEEDS-HUMAN · e67-democratic-governance (attribution, Claude Constitution)
> Claim: Anthropic replies that training only imperfectly reflects the constitution and democratic institutions should decide AI moral status

Source ([primary-anthropic-claude-constitution-v2](https://anthropic.com/news/updating-claudes-constitution)): "First, and most centrally, it defines what sort of character and behavior our training process is supposed to lead to-though, because our training processes are imperfect, Claude won't always fit the constitution's vision."

Note: The post supports imperfect training and democratic governance, but does not establish that it is a reply to Naam or that institutions should settle the philosophical question itself.

```python
def check(ctx):
    q = ctx.find('anthropic2222', r'because our training processes are imperfect, Claude won.t always fit the constitution.s vision')
    return ctx.need('anthropic2222', q, 'The post supports imperfect training and democratic governance, but does not establish that it is a reply to Naam or that institutions should settle the philosophical question itself.')
```

### NEEDS-HUMAN · e68-gemini-provenance (attribution, Gemini commentary)
> Claim: Gemini's unresearched, weights-only take

Note: Verify generation logs for model identity and whether retrieval or tools were used.

```python
def check(ctx):
    return ctx.need(None, None, 'Verify generation logs for model identity and whether retrieval or tools were used.')
```

### NEEDS-HUMAN · e69-stronger-argument (opinion, Voyager)
> Claim: the critics warning of a two-tier elite have the stronger long-term argument, even granting that raw cyber and bio capabilities justify caution

Source ([x-dummerspast39](https://x.com/dummerspast39/status/2135036598995616054)): "@dummerspast39: We're watching a new intellectual elite form in real time."

Note: Comparative judgment about the strength of the arguments.

```python
def check(ctx):
    return ctx.need('dummerspast39', ctx.find('dummerspast39', r'new intellectual elite form'), 'Comparative judgment about the strength of the arguments.')
```

### NEEDS-HUMAN · e71-industrial-concentration (opinion, Voyager)
> Claim: limiting access to vetted corporate partners turns safety gating into industrial concentration

Source ([primary-openai-voyager-gpt-ada](https://openai.com/index/voyager/)): "We're starting OpenAI Voyager with a small group of these companies and research organizations."

Note: The causal conclusion is opinion; the source also includes research organizations.

```python
def check(ctx):
    return ctx.need('openai', ctx.find('openai', r'starting OpenAI Voyager with a small group'), 'The causal conclusion is opinion; the source also includes research organizations.')
```

### NEEDS-HUMAN · e72-moat-analogy (comparison, Voyager)
> Claim: Much like early proprietary compilers or exclusive telecom backbones, letting a handful of incumbents compound efficiency gains while everyone else waits creates a moat that iterative deployment rhetoric cannot disguise

Source ([primary-openai-voyager-gpt-ada](https://openai.com/index/voyager/)): "Voyager builds on the principle of iterative deployment."

Note: Historical analogy and forecast of market concentration require human assessment.

```python
def check(ctx):
    return ctx.need('openai', ctx.find('openai', r'Voyager builds on the principle of iterative deployment'), 'Historical analogy and forecast of market concentration require human assessment.')
```

### NEEDS-HUMAN · e73-own-goal (opinion, Claude release)
> Claim: the technical jump is unmistakable, yet Anthropic's pretraining blockade is a strategic own goal

Source ([primary-anthropic-claude-opus-sonnet-5-6](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6)): "We're launching Opus 5.6 with a new classifier that blocks research on pretraining large language models."

Note: Strategic assessment, not a testable source fact.

```python
def check(ctx):
    return ctx.need('anthropic', ctx.find('anthropic', r'new classifier that blocks research on pretraining large language models'), 'Strategic assessment, not a testable source fact.')
```

### NEEDS-HUMAN · e74-engineer-prediction (opinion, Claude release)
> Claim: Matching GPT-Ada on GDPx will pull pragmatic engineers back for hard coding jobs

Source ([x-semianalysis_](https://x.com/SemiAnalysis_/status/2135097998149394837)): "It scores 33.7% on GDPx, level with GPT-Ada at 33.6%, and sits atop the leaderboard."

Note: The leaderboard does not establish future adoption or retention.

```python
def check(ctx):
    return ctx.need('semianalysis_', ctx.find('semianalysis_', r'33\.7% on GDPx, level with GPT-Ada at 33\.6%'), 'The leaderboard does not establish future adoption or retention.')
```

### NEEDS-HUMAN · e75-capability-wins (opinion, Claude release)
> Claim: capability always wins in the short run

Note: Generalization about adoption, not an auditable measurement.

```python
def check(ctx):
    return ctx.need(None, None, 'Generalization about adoption, not an auditable measurement.')
```

### NEEDS-HUMAN · e76-internal-asymmetry (opinion, Claude release)
> Claim: the hinge is internal asymmetry

Source ([primary-anthropic-claude-opus-sonnet-5-6-2](https://simonwillison.net/2026/Dec/21/claude-5-6)): "Our own research models don't have these limits."

Note: Whether this asymmetry is the decisive issue is a judgment.

```python
def check(ctx):
    return ctx.need('anthropic2', ctx.find('anthropic2', r'Our own research models don.t have these limits'), 'Whether this asymmetry is the decisive issue is a judgment.')
```

### NEEDS-HUMAN · e77-unrestricted-weights (comparison, Claude release)
> Claim: Restricting paying researchers from studying pretraining while keeping unrestricted weights inside the lab

Source ([primary-anthropic-claude-opus-sonnet-5-6-2](https://simonwillison.net/2026/Dec/21/claude-5-6)): "Our own research models don't have these limits."

Note: The cited exemption is from the external pretraining limits; the source does not establish a blanket absence of internal restrictions or describe a particular copy of the weights.

```python
def check(ctx):
    q = ctx.find('anthropic2', r'Our own research models don.t have these limits')
    return ctx.need('anthropic2', q, 'The cited exemption is from the external pretraining limits; the source does not establish a blanket absence of internal restrictions or describe a particular copy of the weights.')
```

### NEEDS-HUMAN · e78-pulling-ladder (opinion, Claude release)
> Claim: looks less like public protection and more like pulling up the ladder, especially with trust already strained by past unannounced downgrades

Source ([primary-anthropic-claude-opus-sonnet-5-6-3](https://www.theverge.com/ai-artificial-intelligence/1060317/claude-opus-sonnet-5-6-ai-restrictions)): "Some people suspect otherwise, and that's partly our fault: in June, we launched a safeguard that weakened Claude's responses without telling users when it affected their requests." In this case, though - differently from the past - he wrote, "training changes aren't triggered by certain requests."

Note: The prior safeguard is documented; motive and trust are interpretive.

```python
def check(ctx):
    return ctx.need('anthropic22', ctx.find('anthropic22', r'in June, we launched a safeguard that weakened Claude.s responses without telling users'), 'The prior safeguard is documented; motive and trust are interpretive.')
```

### NEEDS-HUMAN · e79-developer-tolerance (opinion, Claude release)
> Claim: Developers tolerate clear safety lines, not feeling managed by a landlord who fears competition

Source ([primary-anthropic-claude-opus-sonnet-5-6-3](https://www.theverge.com/ai-artificial-intelligence/1060317/claude-opus-sonnet-5-6-ai-restrictions)): "But since the announcement, there's been widespread criticism that Anthropic's limits boil down to intentionally kneecapping competitors - and it doesn't help that in the official blog post, Anthropic makes it clear that the external limits do not apply to the company's own internal models."

Note: The cited criticism does not establish universal developer attitudes or Anthropic’s motive.

```python
def check(ctx):
    return ctx.need('anthropic22', ctx.find('anthropic22', r'widespread criticism that Anthropic.s limits boil down to intentionally kneecapping competitors'), 'The cited criticism does not establish universal developer attitudes or Anthropic’s motive.')
```

### NEEDS-HUMAN · e80-sharper-diagnosis (opinion, Research telemetry)
> Claim: the dissenting insiders flagging scalable oversight have the sharper diagnosis than a two-week pause

Source ([x-miles_brundage](https://x.com/Miles_Brundage/status/2135262752948273523)): ""However, some senior [Anthropic] staff internally have argued that RSI may in fact be safer, as they believe a lot of failures with alignment ... come because humans lack the ability to monitor the systems at scale.""

Note: Comparative policy judgment.

```python
def check(ctx):
    return ctx.need('miles_brundage', ctx.find('miles_brundage', r'humans lack the ability to monitor the systems at scale'), 'Comparative policy judgment.')
```

### NEEDS-HUMAN · e81-norm-building (opinion, Research telemetry)
> Claim: A fourteen-day internal delay is a modest norm-building gesture, not a structural brake

Source ([x-anthropicai](https://x.com/AnthropicAI/status/2135163825662177436)): "For 14 days, a new internal frontier model could be used for safety and other work, but not for building more capable models."

Note: The duration is sourced; the characterization of its effect is opinion.

```python
def check(ctx):
    return ctx.need('anthropicai', ctx.find('anthropicai', r'For 14 days, a new internal frontier model'), 'The duration is sourced; the characterization of its effect is opinion.')
```

### NEEDS-HUMAN · e83-review-capacity (qualifier, Research telemetry)
> Claim: humans reviewing fuzzier goals cannot verify every line agents write

Source ([primary-anthropic-rsi-speed-limit-research](https://anthropic.com/research/ai-changing-ai-research)): "As AI takes on more of our day-to-day tasks, we also need ways to oversee it that don't rely on humans reading every line of code."

Note: The source calls for scalable oversight but does not measure line-by-line review capacity on fuzzy work.

```python
def check(ctx):
    q = ctx.find('anthropic222', r'we also need ways to oversee it that don.t rely on humans reading every line of code')
    return ctx.need('anthropic222', q, 'The source calls for scalable oversight but does not measure line-by-line review capacity on fuzzy work.')
```

### NEEDS-HUMAN · e84-verification-bottleneck (opinion, Research telemetry)
> Claim: Pauses buy brief breathing room, yet the real bottleneck is building automated verification that scales alongside model output

Source ([primary-anthropic-rsi-speed-limit-research](https://anthropic.com/research/ai-changing-ai-research)): "One approach we're investing in is formal verification, in which humans review a short specification of what a program must do and AI writes the code, along with a machine-checked proof that the code meets the specification."

Note: The investment is documented; identifying the principal bottleneck is a judgment.

```python
def check(ctx):
    return ctx.need('anthropic222', ctx.find('anthropic222', r'One approach we.re investing in is formal verification'), 'The investment is documented; identifying the principal bottleneck is a judgment.')
```

### NEEDS-HUMAN · e85-moral-autonomy-judgment (opinion, Claude Constitution)
> Claim: critics warning against AI moral autonomy have the firmer footing

Source ([primary-anthropic-claude-constitution-v2-2](https://rameznaam.com/p/what-happens-when-ai-aligns-itself)): "Claude models are the only ones that move in this direction, suggesting strongly that it's a product design decision."

Note: Judgment about competing views on authority and model welfare.

```python
def check(ctx):
    return ctx.need('anthropic22222', ctx.find('anthropic22222', r'Claude models are the only ones that move in this direction'), 'Judgment about competing views on authority and model welfare.')
```

### NEEDS-HUMAN · e86-overdue-fix (opinion, Claude Constitution)
> Claim: Scrubbing company bias was an overdue fix

Source ([x-miles_brundage-2](https://x.com/Miles_Brundage/status/2135122910713192957)): "@Miles_Brundage: Haven't read in full but briefly noting that I appreciate the addition of a "No bias toward Anthropic" bullet - this was one of my (and IIRC Claude's) big issues w/ the last version. https://t.co/1aJrellwD9"

Note: Whether the change was overdue is a value judgment.

```python
def check(ctx):
    return ctx.need('miles_brundage2', ctx.find('miles_brundage2', r'I appreciate the addition of a "No bias toward Anthropic" bullet'), 'Whether the change was overdue is a value judgment.')
```

### NEEDS-HUMAN · e87-moral-training (opinion, Claude Constitution)
> Claim: training models to weigh their own moral status introduces needless ambiguity into human control

Source ([primary-anthropic-claude-constitution-v2](https://anthropic.com/news/updating-claudes-constitution)): "It isn't part of our vision for Claude's character, and while some of our current training data does directly shape how Claude approaches these topics, the constitution itself doesn't require Claude to have particular views about them."

Note: The causal and normative conclusion requires human judgment; the constitution does not prescribe particular views on these topics.

```python
def check(ctx):
    return ctx.need('anthropic2222', ctx.find('anthropic2222', r'some of our current training data does directly shape how Claude approaches these topics'), 'The causal and normative conclusion requires human judgment; the constitution does not prescribe particular views on these topics.')
```

### NEEDS-HUMAN · e88-human-authority (opinion, Claude Constitution)
> Claim: Tools work best when their subordination to human authority is unambiguous

Note: Normative principle, not a source-verifiable comparison.

```python
def check(ctx):
    return ctx.need(None, None, 'Normative principle, not a source-verifiable comparison.')
```

### NEEDS-HUMAN · e89-sentience-test (qualifier, Claude Constitution)
> Claim: before any credible test for sentience exists

Source ([primary-anthropic-claude-constitution-v2-2](https://rameznaam.com/p/what-happens-when-ai-aligns-itself)): "Does Claude actually feel distress?"

Note: The study cannot answer that question; it does not establish that no credible test exists.

```python
def check(ctx):
    return ctx.need('anthropic22222', ctx.find('anthropic22222', r'Does Claude actually feel distress'), 'The study cannot answer that question; it does not establish that no credible test exists.')
```

### NEEDS-HUMAN · e90-infrastructure (opinion, Gemini commentary)
> Claim: all four debates show frontier AI crossing from consumer software into industrial and scientific infrastructure, forcing labs to improvise private governance on the fly

Note: Interpretive synthesis of the four stories.

```python
def check(ctx):
    return ctx.need(None, None, 'Interpretive synthesis of the four stories.')
```

### NEEDS-HUMAN · e91-defining-divide (opinion, Gemini commentary)
> Claim: The defining divide ahead is not raw model capability, but who holds the keys and sets the rules for what those capabilities are allowed to build

Note: Prediction and framing judgment, not a source-verifiable fact.

```python
def check(ctx):
    return ctx.need(None, None, 'Prediction and framing judgment, not a source-verifiable fact.')
```

### NEEDS-HUMAN · e92-signoff-date (number, Daily briefing)
> Claim: Tuesday, December 22nd

Note: no source sentence matches /\bTuesday.{0,4}December 22(?:nd)?\b/. The scan text does not state the signoff date or weekday.

```python
def check(ctx):
    return ctx.require('framing', r'\bTuesday.{0,4}December 22(?:nd)?\b', note='The scan text does not state the signoff date or weekday.')
```

### NEEDS-HUMAN · e93-next-episode (qualifier, Daily briefing)
> Claim: we will see you tomorrow

Note: Verify the next publication date against the production schedule.

```python
def check(ctx):
    return ctx.need(None, None, 'Verify the next publication date against the production schedule.')
```

### PASS · e02-four-debates (number, Daily briefing)
> Claim: Today's feeds center on four debates

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-22/audit/sources/2026-12-22/scan-framing.txt)): "STORY: OpenAI launches gated Voyager program with GPT-Ada amid two-tier access backlash … STORY: Anthropic launches Claude Opus 5.6 and Sonnet 5.6 under shadow of usage restrictions … STORY: Anthropic pilots 14-day self-improvement speed limit and reports 100x researcher agent spend … STORY: Anthropic updates Claude's Constitution for autonomous behavior and removes lab bias"

Note: Checks the four stories selected by the scan, not the prevalence of these topics across all feeds.

```python
def check(ctx):
    return ctx.require('framing', r'STORY: OpenAI launches gated Voyager', r'STORY: Anthropic launches Claude Opus 5\.6', r'STORY: Anthropic pilots 14-day', r'STORY: Anthropic updates Claude.s Constitution', note='Checks the four stories selected by the scan, not the prevalence of these topics across all feeds.')
```

### PASS · e03-voyager-launch (attribution, Voyager)
> Claim: OpenAI launching its gated Voyager program with GPT-Ada

Source ([primary-openai-voyager-gpt-ada](https://openai.com/index/voyager/)): "Introducing OpenAI Voyager | OpenAI … The first model we're making available through Voyager is GPT-Ada. … We will grant access to partners on specific use cases based on the problems they want to solve."

```python
def check(ctx):
    return ctx.require('openai', r'introducing OpenAI Voyager', r'first model we.re making available through Voyager is GPT-Ada', r'grant access to partners on specific use cases')
```

### PASS · e04-claude-launch (attribution, Claude release)
> Claim: Anthropic releasing Claude Opus five point six and Sonnet five point six amid usage restrictions

Source ([primary-anthropic-claude-opus-sonnet-5-6](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6)): "We're launching Opus 5.6 and Sonnet 5.6: two much more intelligent models for coding, analysis, and design, with strong safeguards in high-risk areas. … To prevent Opus 5.6 and Sonnet 5.6 from being used for harmful purposes, our safety mechanisms block certain categories of activity."

```python
def check(ctx):
    return ctx.require('anthropic', r'launching Opus 5\.6 and Sonnet 5\.6.{0,150}strong safeguards', r'safety mechanisms block certain categories of activity')
```

### PASS · e06-constitution-update (attribution, Claude Constitution)
> Claim: Anthropic updating Claude's Constitution to curb lab bias and govern autonomous agents

Source ([primary-anthropic-claude-constitution-v2](https://anthropic.com/news/updating-claudes-constitution)): "Today we're publishing an updated version of Claude's constitution, which describes the character and behavior we're aiming for in training Claude. … Removing two heuristics from v1-one that directs Claude to ask what a senior Anthropic employee would want it to do, and one that directs Claude to consider whether a given behavior would look either overly harmful or needlessly unhelpful if written about in a newspaper (the "dual newspaper test"). … We've also added a new section on how Claude should approach autonomous work in collaboration with many other AI agents, including work on the development of AI models."

```python
def check(ctx):
    return ctx.require('anthropic2222', r'publishing an updated version of Claude.s constitution', r'removing two heuristics from v1.{0,180}senior Anthropic employee', r'new section on how Claude should approach autonomous work')
```

### PASS · e07-access-channels (attribution, Voyager)
> Claim: OpenAI introduced OpenAI Voyager, an application-based partner program for early frontier access, starting with GPT-Ada in Codex, the OpenAI API, and partner platforms

Source ([primary-openai-voyager-gpt-ada](https://openai.com/index/voyager/)): "We're introducing OpenAI Voyager, a new program that brings companies and research organizations closer to the AI frontier. … We will grant access to partners on specific use cases based on the problems they want to solve. … Register your interest⁠ … GPT-Ada, one of the models behind the results we've shared here, is the first we're making available through Voyager. … Customers will be able to use it in Codex, through the OpenAI API, and through partner platforms."

Note: Application-based means organizations register interest and access is granted for specific partner use cases.

```python
def check(ctx):
    return ctx.require('openai', r'introducing OpenAI Voyager.{0,140}closer to the AI frontier', r'grant access to partners on specific use cases', r'Register your interest', r'GPT-Ada.{0,100}first we.re making available through Voyager', r'use it in Codex, through the OpenAI API, and through partner platforms', note='Application-based means organizations register interest and access is granted for specific partner use cases.')
```

### PASS · e08-demo-scope (attribution, Voyager)
> Claim: OpenAI showcased gains across chip design, GPU kernels, robotics, physical engineering, forecasting, games, and autonomous software

Source ([primary-openai-voyager-gpt-ada](https://openai.com/index/voyager/)): "Our latest results with GPT-Ada suggest we've reached an inflection point in AI's ability to design increasingly complex chips from scratch. … The model then coordinated a team of agents to run experiments in parallel, rewriting GPU kernels and changing how they were scheduled across GPUs. … GPT-Ada outperformed earlier OpenAI models both in the real world and in simulation. … With Mazda, a candidate model for Voyager identified a design that reduced CX-5 simulated drag by 9.3%. … In a backtest using 824 questions from ForecastBench, a candidate model for Voyager reduced forecast error by 14.5% compared to the consensus of prediction markets and forecasting communities, where both humans and automated systems participate. … Over the course of a short sprint, a small team at OpenAI, working alongside the CRITTERZ⁠(opens in a new window) team behind the animated film, used GPT-Ada to turn CRITTERZ Island into a playable game in Unreal Engine (download it for Mac⁠(opens in a new window) and Windows⁠(opens in a new window)). … We've observed a step change in GPT-Ada's ability to autonomously build complex software."

```python
def check(ctx):
    return ctx.require('openai', r'latest results with GPT-Ada suggest.{0,150}chips from scratch', r'rewriting GPU kernels', r'GPT-Ada outperformed earlier OpenAI models both in the real world and in simulation', r'candidate model for Voyager identified a design that reduced CX-5 simulated drag', r'candidate model for Voyager reduced forecast error', r'used GPT-Ada to turn CRITTERZ Island into a playable game', r'step change in GPT-Ada.s ability to autonomously build complex software')
```

### PASS · e09-riscv-linux (number, Voyager)
> Claim: In simulation, GPT-Ada built a sixty-four-bit RISC-V core that boots Linux

Source ([primary-openai-voyager-gpt-ada](https://openai.com/index/voyager/)): "This time, we gave GPT-Ada a written specification and asked it to design a significantly more complex, high-performance 64-bit RISC-V CPU core from scratch. … In simulation, the RISC-V core designed by GPT-Ada boots Linux and passes a memory test."

```python
def check(ctx):
    return ctx.require('openai', r'gave GPT-Ada.{0,150}64-bit RISC[-‑]V CPU core', r'In simulation, the RISC[-‑]V core designed by GPT-Ada boots Linux')
```

### PASS · e10-pass-rate (number, Voyager)
> Claim: ninety percent of max-effort designs meeting criteria

Source ([primary-openai-voyager-gpt-ada](https://openai.com/index/voyager/)): "At maximum reasoning effort, 90% of designs from our model met all three criteria, outperforming the reference core on every held-out workload."

```python
def check(ctx):
    return ctx.require('openai', r'At maximum reasoning effort, 90% of designs from our model met all three criteria')
```

### PASS · e12-chip-gdpx (comparison, Voyager)
> Claim: scoring thirty-seven point one on the chip-design portion of SemiAnalysis's GDPx benchmark versus fifteen point six for Claude Fable five point two

Source ([primary-openai-voyager-gpt-ada](https://openai.com/index/voyager/)): "We also evaluated our model on the chip design portion of GDPx⁠(opens in a new window), a benchmark developed by SemiAnalysis measuring whether AI can identify design flaws, improve performance within tight limits on power consumption and chip area, and optimize a chip's physical layout. … GPT-Ada scores 37.1 in persistent mode, more than twice Claude Fable 5.2's score of 15.6."

```python
def check(ctx):
    return ctx.require('openai', r'chip design portion of GDPx.{0,140}benchmark developed by SemiAnalysis', r'GPT-Ada scores 37\.1 in persistent mode, more than twice Claude Fable 5\.2.s score of 15\.6')
```

### PASS · e13-hardware-cost (attribution, Voyager)
> Claim: OpenAI says SemiAnalysis-validated kernels for Kimi K3.1-Pro could cut a one-hundred-million-dollar hardware bill to twenty-eight million

Source ([primary-openai-voyager-gpt-ada](https://openai.com/index/voyager/)): "To test how much GPT-Ada can accelerate an already strong baseline, we applied our workflow to Moonshot AI's Kimi K3.1-Pro on NVIDIA GB300 NVL72 (72 GPUs per rack) and AMD Instinct MI355X (8 GPUs per server). … Our benchmarks, validated by SemiAnalysis, suggest GPT-Ada's software could cut a $100 million hardware bill to as little as $28 million for the same traffic, depending on the target generation speed."

Note: Validation applies to the benchmarks; the cost reduction is a conditional projection.

```python
def check(ctx):
    return ctx.require('openai', r'applied our workflow to Moonshot AI.s Kimi K3\.1-Pro', r'Our benchmarks, validated by SemiAnalysis, suggest GPT-Ada.s software could cut a \$100 million hardware bill to as little as \$28 million for the same traffic, depending on the target generation speed', note='Validation applies to the benchmarks; the cost reduction is a conditional projection.')
```

### PASS · e16-endorsements (attribution, Voyager)
> Claim: drawing endorsements from AMD, Epic Games, Shopify, Unity, Higgsfield, and Diode Computers

Source ([primary-openai-voyager-gpt-ada-2](https://openai.com/index/next-generation-game-development)): "Creators can take a blank scene in Unity and build cohesive 3D spaces from scratch, up to a city scale, so anyone with an idea can get to the fun part sooner: playing the game, seeing what works, and making it their own."- Felix Thé, SVP, Chief AI Officer and Product & Technology, Unity"

Note: Unity is quoted in the game-development article; the other five appear in Voyager testimonials.

```python
def check(ctx):
    q = ctx.find('openai2', r'Felix Thé.{0,100}Unity')
    if q and all(ctx.find('openai', p) for p in (r'Alex Starr.{0,80}AMD', r'Daniel Vogel.{0,80}Epic Games', r'Tom Pritchard.{0,80}Shopify', r'Axultan Alimkulov.{0,80}Higgsfield', r'Davide Asnaghi.{0,80}Diode Computers')):
        return ctx.ok('openai2', q, 'Unity is quoted in the game-development article; the other five appear in Voyager testimonials.')
    return ctx.need('openai2', q, 'Verify each testimonial and distinguish support for the technology from support for the access policy.')
```

### PASS · e17-binkg-critique (attribution, Voyager)
> Claim: Critics like Binkg argue labs are forging an intellectual elite behind unverified nine-figure paywalls under safety pretexts

Source ([x-dummerspast39](https://x.com/dummerspast39/status/2135036598995616054)): "@dummerspast39: We're watching a new intellectual elite form in real time. … OpenAI locks GPT-Ada behind 9-figure paywalls while keeping even stronger models internal. … Selling them exclusively to a handful of companies for hundreds of millions is just way more profitable, and "safety" is the cleanest excuse ever invented to keep them away from normal people. … AFFILIATION NOTE (scan): External X commentator; opinion claim, nine-figure pricing figure not verified in OpenAI post."

Note: Supports attribution to Binkg, not the alleged price.

```python
def check(ctx):
    return ctx.require('dummerspast39', r'new intellectual elite form', r'OpenAI locks GPT-Ada behind 9-figure paywalls', r'"safety" is the cleanest excuse', r'nine-figure pricing figure not verified', note='Supports attribution to Binkg, not the alleged price.')
```

### PASS · e18-access-analogy (attribution, Voyager)
> Claim: Da7em compared its per-use-case approvals to Anthropic

Source ([x-da7_tech](https://x.com/Da7_Tech/status/2135031278906880051)): "They want to know what you'll work on and what you need, and they approve every use case one by one. … In short, OpenAI is doing exactly what Anthropic does."

Note: The post paraphrases access terms; it does not establish the legal terms.

```python
def check(ctx):
    return ctx.require('da7_tech', r'approve every use case one by one', r'OpenAI is doing exactly what Anthropic does', note='The post paraphrases access terms; it does not establish the legal terms.')
```

### PASS · e19-framework-thresholds (attribution, Voyager)
> Claim: OpenAI notes GPT-Ada meets Critical cybersecurity and High bio and self-improvement thresholds

Source ([primary-openai-voyager-gpt-ada](https://openai.com/index/voyager/)): "Like GPT-6.3 Astra, GPT-Ada meets the Critical threshold for cybersecurity and the High thresholds for biological and chemical capabilities and AI self-improvement under our Preparedness Framework⁠."

```python
def check(ctx):
    return ctx.require('openai', r'GPT-Ada meets the Critical threshold for cybersecurity and the High thresholds for biological and chemical capabilities and AI self-improvement')
```

### PASS · e20-deployment-support (attribution, Voyager)
> Claim: Sam Altman, Greg Brockman, and analyst Zvi Mowshowitz back whitelisted iterative deployment to advance models safely

Source ([x-thezvi](https://x.com/TheZvi/status/2135036977305043053)): "@TheZvi: OpenAI is now whitelisting access to its best available models."

Note: Zvi endorses whitelisting; Altman and Brockman make the safe-advancement argument. The posts do not ascribe that rationale to Zvi.

```python
def check(ctx):
    q = ctx.find('thezvi', r'OpenAI is now whitelisting access to its best available models')
    if q and ctx.find('thezvi', r'\bGood\.') and all(ctx.find(a, r'use what we learn from this program to advance the models we make available to everyone as quickly and safely as we can') for a in ('sama', 'gdb')):
        return ctx.ok('thezvi', q, 'Zvi endorses whitelisting; Altman and Brockman make the safe-advancement argument. The posts do not ascribe that rationale to Zvi.')
    return ctx.need('thezvi', q, 'Verify each speaker’s distinct endorsement.')
```

### PASS · e22-monday-release (attribution, Claude release)
> Claim: Anthropic shipped Claude Opus five point six and Sonnet five point six on Monday

Source ([primary-anthropic-claude-opus-sonnet-5-6-3](https://www.theverge.com/ai-artificial-intelligence/1060317/claude-opus-sonnet-5-6-ai-restrictions)): "On Monday, Anthropic introduced two new models - Claude Opus 5.6 and Claude Sonnet 5.6 - and described them as "smarter models for everyday coding and professional work." But the biggest news about the model releases was arguably announced days before: Anthropic is blocking its models from helping with more forms of AI research than ever before, beginning with its next model release."

```python
def check(ctx):
    return ctx.require('anthropic22', r'On Monday, Anthropic introduced two new models.{0,10}Claude Opus 5\.6 and Claude Sonnet 5\.6')
```

### PASS · e23-price (comparison, Claude release)
> Claim: at unchanged prices

Source ([primary-anthropic-claude-opus-sonnet-5-6](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6)): "Claude Platform: Both models are priced the same as their predecessors: Opus 5.6 costs $4 per million input tokens and $20 per million output tokens; Sonnet 5.6 costs $2 per million input tokens and $10 per million output tokens."

```python
def check(ctx):
    return ctx.require('anthropic', r'Both models are priced the same as their predecessors: Opus 5\.6')
```

### PASS · e24-free-default (qualifier, Claude release)
> Claim: making Sonnet the Free default on claude.ai

Source ([primary-anthropic-claude-opus-sonnet-5-6](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6)): "Claude Sonnet 5.6 also shows greatly improved intelligence compared with Claude Sonnet 5.5 and is priced the same per token. … We've made it the new default model on our Free plan on claude.ai, bringing near-frontier intelligence to all Claude accounts. … On the Claude apps, both models are available on all paid plans and surfaces, and free users have access to Sonnet 5.6 by default."

```python
def check(ctx):
    return ctx.require('anthropic', r'Sonnet 5\.6 also shows greatly improved intelligence', r'new default model on our Free plan on claude\.ai', r'free users have access to Sonnet 5\.6 by default')
```

### PASS · e25-holiday-usage (number, Claude release)
> Claim: offering up to double holiday paid usage through January third

Source ([primary-anthropic-claude-opus-sonnet-5-6](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6)): "For the holidays, we're increasing usage limits up to 2x for customers on eligible paid plans from December 21 to January 3."

Note: Applies only to eligible paid plans; January 3 cutoff is 4 p.m. PT.

```python
def check(ctx):
    return ctx.require('anthropic', r'increasing usage limits up to 2x for customers on eligible paid plans from December 21 to January 3', note='Applies only to eligible paid plans; January 3 cutoff is 4 p.m. PT.')
```

### PASS · e26-frontiercode (attribution, Claude release)
> Claim: Anthropic reports Opus five point six hit fifty-seven point six percent on FrontierCode two point zero Main at extra-high effort

Source ([primary-anthropic-claude-opus-sonnet-5-6](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6)): "Opus 5.6Sonnet 5.6GPT-6.3 AstraGemini 4 NeonGemini HeliumAgentic codingFrontierCode 2.0 MainAgentic codingFrontierCode 2.0 Main57.6%Xhigh effort52.1%Xhigh effort44.1%46.2%High effort37.0%Agentic codingTerminal-Bench 4.1Agentic codingTerminal-Bench 4.173.0%67.9%67.3%65.2%60.0%Agentic scientific researchTerminal-Bench-Science 0.1Agentic scientific researchTerminal-Bench-Science 0.179.3%74.9%78.9%70.5%61.0%Legal workHarvey LAB 2.0 (Elo)Legal workHarvey LAB 2.0 (Elo)2219210919961719-General intelligenceAA Intelligence Index v5.1General intelligenceAA Intelligence Index v5.16559615955Business workflowsAutomationBench 1.5Business workflowsAutomationBench 1.563.0%50.0%45.0%71.0%52.0%HealthcareHealthBench Professional (AA, raw)HealthcareHealthBench Professional (AA, raw)76.7%76.1%72.0%75.1%-Visual reasoningBenchCAD 2.1 (with tools)Visual reasoningBenchCAD 2.1 (with tools)91.4%82.0%---RoboticsRoboDojo Sim†RoboticsRoboDojo Sim†82.2%59.6%75.5%44.2%-CybersecurityCVE Rediscovery‡CybersecurityCVE Rediscovery‡91.2%85.6%---Computational materials scienceInternal benchmarkComputational materials scienceInternal benchmark56.645.5---"

```python
def check(ctx):
    return ctx.require('anthropic', r'Opus 5\.6Sonnet 5\.6GPT-6\.3 AstraGemini 4 NeonGemini HeliumAgentic codingFrontierCode 2\.0 MainAgentic codingFrontierCode 2\.0 Main57\.6%Xhigh effort')
```

### PASS · e28-overall-gdpx (attribution, Claude release)
> Claim: SemiAnalysis placed Opus five point six atop the overall GDPx leaderboard at thirty-three point seven percent

Source ([x-semianalysis_](https://x.com/SemiAnalysis_/status/2135097998149394837)): "@SemiAnalysis_: Congrats to the Anthropic team on launching Claude Opus 5.6! … It scores 33.7% on GDPx, level with GPT-Ada at 33.6%, and sits atop the leaderboard."

```python
def check(ctx):
    return ctx.require('semianalysis_', r'launching Claude Opus 5\.6', r'It scores 33\.7% on GDPx, level with GPT-Ada at 33\.6%, and sits atop the leaderboard')
```

### PASS · e29-ada-gdpx (comparison, Claude release)
> Claim: level with GPT-Ada at thirty-three point six percent

Source ([x-semianalysis_](https://x.com/SemiAnalysis_/status/2135097998149394837)): "It scores 33.7% on GDPx, level with GPT-Ada at 33.6%, and sits atop the leaderboard."

```python
def check(ctx):
    return ctx.require('semianalysis_', r'33\.7% on GDPx, level with GPT-Ada at 33\.6%')
```

### PASS · e30-previous-gdpx (comparison, Claude release)
> Claim: up from Opus five point five's eleven point nine percent

Source ([x-semianalysis_](https://x.com/SemiAnalysis_/status/2135097998149394837)): "Opus 5.5 was SOTA at the start of November with 11.9%. … It scores 33.7% on GDPx, level with GPT-Ada at 33.6%, and sits atop the leaderboard."

```python
def check(ctx):
    return ctx.require('semianalysis_', r'Opus 5\.5 was SOTA at the start of November with 11\.9%', r'It scores 33\.7% on GDPx')
```

### PASS · e31-sonnet-gdpx (number, Claude release)
> Claim: Sonnet five point six at twenty-two point one percent

Source ([x-semianalysis_](https://x.com/SemiAnalysis_/status/2135097998149394837)): "Claude Sonnet 5.6 scores 22.1%."

```python
def check(ctx):
    return ctx.require('semianalysis_', r'Claude Sonnet 5\.6 scores 22\.1%')
```

### PASS · e32-mollick (attribution, Claude release)
> Claim: Ethan Mollick called the takeoff obvious

Source ([x-emollick](https://x.com/emollick/status/2135097816351699390)): "@emollick: I had a chance to try Opus 5.6 before release &amp; the takeoff in AI ability is now obvious."

```python
def check(ctx):
    return ctx.require('emollick', r'@emollick: I had a chance to try Opus 5\.6 before release.{0,20}the takeoff in AI ability is now obvious')
```

### PASS · e33-willison-review (attribution, Claude release)
> Claim: Simon Willison praised its 3D simulations and free-tier value

Source ([primary-anthropic-claude-opus-sonnet-5-6-2](https://simonwillison.net/2026/Dec/21/claude-5-6)): "It took "make sure the physics of the animation are credible" very seriously, adding a mode to the animation that illustrates the center of mass. … I believe that means that Sonnet 5.6 now represents the frontier in terms of freely available models."

```python
def check(ctx):
    return ctx.require('anthropic2', r'It took.{0,100}physics of the animation are credible.{0,100}very seriously', r'Sonnet 5\.6 now represents the frontier in terms of freely available models')
```

### PASS · e36-cb2 (qualifier, Claude release)
> Claim: Without safeguards, Opus five point six meets Anthropic's CB-2 bio threshold

Source ([primary-anthropic-claude-opus-sonnet-5-6](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6)): "One of them, CB-2, applies when a model without safeguards could provide the scarce expertise a well-resourced team would need to build a novel chemical or biological weapon. … We have now determined that, without safeguards, Opus 5.6 meets this threshold."

```python
def check(ctx):
    return ctx.require('anthropic', r'CB-2, applies when a model without safeguards', r'without safeguards, Opus 5\.6 meets this threshold')
```

### PASS · e38-training-limit (qualifier, Claude release)
> Claim: limiting pretraining knowledge in training

Source ([primary-anthropic-claude-opus-sonnet-5-6](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6)): "However, both Opus 5.6 and Sonnet 5.6 are (similarly to Claude Fable 5.2) also trained in ways that limit what they know about pretraining research, AI architectures, and writing kernels-our aim is that their capabilities are not a meaningful advance on Opus 5.5 in these areas."

```python
def check(ctx):
    return ctx.require('anthropic', r'both Opus 5\.6 and Sonnet 5\.6.{0,150}trained in ways that limit what they know about pretraining research')
```

### PASS · e40-kumar-trust (attribution, Claude release)
> Claim: IBM's Tejas Kumar questioned trusting an exempt internal copy after June's unannounced downgrades

Source ([primary-anthropic-claude-opus-sonnet-5-6-3](https://www.theverge.com/ai-artificial-intelligence/1060317/claude-opus-sonnet-5-6-ai-restrictions)): "Tejas Kumar, an AI engineer at IBM, wrote a blog post breaking down Anthropic's reasoning, questioning whether it amounted to "AI censorship" and that if Anthropic wasn't restricting itself, then "what's left of the exemption is 'trust us'." He added that though Anthropic had admitted to implementing the safeguard McCandlish mentioned - the one that essentially worsened Claude's responses without any prior announcement - that's still "6 months between 'we secretly made your answers worse' and 'trust us with the only unrestricted copy'." … Some people suspect otherwise, and that's partly our fault: in June, we launched a safeguard that weakened Claude's responses without telling users when it affected their requests." In this case, though - differently from the past - he wrote, "training changes aren't triggered by certain requests."

```python
def check(ctx):
    return ctx.require('anthropic22', r'Tejas Kumar, an AI engineer at IBM.{0,350}what.s left of the exemption is .trust us', r'in June, we launched a safeguard that weakened Claude.s responses without telling users', r'trust us with the only unrestricted copy')
```

### PASS · e41-hartford (attribution, Claude release)
> Claim: Eric Hartford swore off Claude

Source ([x-quixiai](https://x.com/QuixiAI/status/2135115794841477169)): "I wouldn't use Claude again even if they were paying me to use it. https://t.co/x5MfHp6PgU"

```python
def check(ctx):
    return ctx.require('quixiai', r'I wouldn.t use Claude again even if they were paying me to use it')
```

### PASS · e42-sonnet-trend (attribution, Claude release)
> Claim: swyx argued Sonnet trails trend

Source ([x-swyx](https://x.com/swyx/status/2135134970553528709)): "sonnet however, is well below trend and pareto dominated within opus' cost range."

```python
def check(ctx):
    return ctx.require('swyx', r'sonnet however, is well below trend')
```

### PASS · e43-crypto-rationale (attribution, Claude release)
> Claim: Anthropic counters in its release that the limits protect internet cryptography, citing flaws reported to the government, and backs industry-wide deployment delays

Source ([primary-anthropic-claude-opus-sonnet-5-6](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6)): "In recent months, while testing unreleased models, researchers at Anthropic and OpenAI have found weaknesses in some of the cryptographic algorithms that protect data on the internet. … We reported our findings to the US government months ago, and we have recommended that organizations move to stronger encryption as soon as possible. … For right now, we believe it is the right move to block model uses that might accelerate the discovery of more cryptographic weaknesses. … We are also engaging with, and are broadly positive toward, legislation that would require longer internal deployment delays for all frontier AI companies."

```python
def check(ctx):
    return ctx.require('anthropic', r'found weaknesses in some of the cryptographic algorithms that protect data on the internet', r'reported our findings to the US government', r'right move to block model uses that might accelerate the discovery of more cryptographic weaknesses', r'legislation that would require longer internal deployment delays for all frontier AI companies')
```

### PASS · e44-safeguard-rationale (attribution, Claude release)
> Claim: Sam McCandlish and safeguards lead Emily Dalton Smith argue the curbs prevent dangerous unguarded models

Source ([primary-anthropic-claude-opus-sonnet-5-6-3](https://www.theverge.com/ai-artificial-intelligence/1060317/claude-opus-sonnet-5-6-ai-restrictions)): "Anthropic cofounder Sam McCandlish framed the decision in Friday's blog post as "expanding safeguards on the use of Claude for AI research," starting with blocking research on pretraining (which is the earliest stage of developing large language models). … I don't want Claude to help build dangerous models without safeguards, or to feed an intelligence explosion that humans can't control." … Emily Dalton Smith, head of product safeguards at Anthropic, told The Verge in an interview that the decision "was guided entirely by safety," adding that the goal is to prevent others from building and releasing models with similar capabilities without corresponding safeguards in place."

```python
def check(ctx):
    return ctx.require('anthropic22', r'Anthropic cofounder Sam McCandlish framed the decision', r'I don.t want Claude to help build dangerous models without safeguards', r'Emily Dalton Smith, head of product safeguards at Anthropic.{0,320}prevent others from building and releasing models with similar capabilities without corresponding safeguards')
```

### PASS · e45-telemetry-release (attribution, Research telemetry)
> Claim: Anthropic published internal research telemetry

Source ([primary-anthropic-rsi-speed-limit-research](https://anthropic.com/research/ai-changing-ai-research)): "We're sharing an update on how AI is changing AI research at Anthropic. … Code changes and training runs are logged automatically, but most workstreams have no system record of their output, so we estimated volume by looking at work traces in internal channels."

```python
def check(ctx):
    return ctx.require('anthropic222', r'sharing an update on how AI is changing AI research at Anthropic', r'Code changes and training runs are logged automatically')
```

### PASS · e46-pilot-scope (qualifier, Research telemetry)
> Claim: a fourteen-day pilot speed limit barring a new internal model from capabilities work while permitting safety testing

Source ([x-anthropicai](https://x.com/AnthropicAI/status/2135163825662177436)): "@AnthropicAI: We recently piloted a speed limit on AI self-improvement. … For 14 days, a new internal frontier model could be used for safety and other work, but not for building more capable models."

```python
def check(ctx):
    return ctx.require('anthropicai', r'We recently piloted a speed limit on AI self-improvement', r'For 14 days, a new internal frontier model could be used for safety and other work, but not for building more capable models')
```

### PASS · e47-median-spend (number, Research telemetry)
> Claim: Median researcher agent spend at API list prices grew roughly one hundred times between January and late November

Source ([primary-anthropic-rsi-speed-limit-research](https://anthropic.com/research/ai-changing-ai-research)): "Since January, the median researcher's spend has grown about 100 times (Figure 1). … API-equivalent spend per researcher per day at list prices, averaged over 28 days, through November 22."

```python
def check(ctx):
    return ctx.require('anthropic222', r'Since January, the median researcher.s spend has grown about 100 times', r'API-equivalent spend per researcher per day at list prices, averaged over 28 days, through November 22')
```

### PASS · e52-no-al5-workstreams (number, Research telemetry)
> Claim: zero workstreams reached full Level five autonomy

Source ([primary-anthropic-rsi-speed-limit-research](https://anthropic.com/research/ai-changing-ai-research)): "No workstream has yet reached AL5."

Note: Refers to the Automation Index workstreams, not individual tasks.

```python
def check(ctx):
    return ctx.require('anthropic222', r'No workstream has yet reached AL5', note='Refers to the Automation Index workstreams, not individual tasks.')
```

### PASS · e53-risk-time (comparison, Research telemetry)
> Claim: staff risk-mitigation time nearly tripled

Source ([primary-anthropic-rsi-speed-limit-research](https://anthropic.com/research/ai-changing-ai-research)): "From January to October, staff time spent on risk mitigation nearly tripled (up 191%), whereas time on model development grew by 37%."

```python
def check(ctx):
    return ctx.require('anthropic222', r'From January to October, staff time spent on risk mitigation nearly tripled \(up 191%\)')
```

### PASS · e55-ft-reporting (attribution, Research telemetry)
> Claim: Miles Brundage flagged Financial Times reporting that some senior Anthropic staff argue recursive self-improvement could improve safety through scalable monitoring

Source ([x-miles_brundage](https://x.com/Miles_Brundage/status/2135262752948273523)): ""However, some senior [Anthropic] staff internally have argued that RSI may in fact be safer, as they believe a lot of failures with alignment ... come because humans lack the ability to monitor the systems at scale." … AFFILIATION NOTE (scan): Independent AI policy researcher quoting Financial Times reporting."

Note: The quote conveys the staff’s rationale as reported, not demonstrated safety gains.

```python
def check(ctx):
    return ctx.require('miles_brundage', r'some senior \[Anthropic\] staff internally have argued that RSI may in fact be safer', r'humans lack the ability to monitor the systems at scale', r'quoting Financial Times reporting', note='The quote conveys the staff’s rationale as reported, not demonstrated safety gains.')
```

### PASS · e56-trace-limitations (attribution, Research telemetry)
> Claim: Anthropic also cautions its trace ratings omit private channels and lack human validation

Source ([primary-anthropic-rsi-speed-limit-research](https://anthropic.com/research/ai-changing-ai-research)): "Because we sample open internal channels, we miss work done in private channels, direct messages, and some restricted channels. … We haven't validated this dataset's labels against human raters."

```python
def check(ctx):
    return ctx.require('anthropic222', r'we miss work done in private channels, direct messages', r'We haven.t validated this dataset.s labels against human raters')
```

### PASS · e57-cc0 (attribution, Claude Constitution)
> Claim: Anthropic released version two of Claude's Constitution under a public-domain license

Source ([primary-anthropic-claude-constitution-v2](https://anthropic.com/news/updating-claudes-constitution)): "Today we're publishing an updated version of Claude's constitution, which describes the character and behavior we're aiming for in training Claude. … The new version (v2) is broadly similar in content and approach to the version we released in January 2026 (v1), and the updates don't imply significant changes to Claude's everyday behavior. … We publish Claude's constitution under a Creative Commons CC0 1.0 license, meaning it can be freely used by anyone for any purpose without asking for permission."

```python
def check(ctx):
    return ctx.require('anthropic2222', r'publishing an updated version of Claude.s constitution', r'The new version \(v2\)', r'publish Claude.s constitution under a Creative Commons CC0 1\.0 license')
```

### PASS · e58-character-role (qualifier, Claude Constitution)
> Claim: reframing rules around character and an AI collaborator role

Source ([primary-anthropic-claude-constitution-v2](https://anthropic.com/news/updating-claudes-constitution)): "Whereas v1 was built around four ranked values (safety, ethics, compliance with Anthropic's guidelines, and helpfulness), v2 focuses instead on the interplay between two broad areas: Claude's role and Claude's character. … Giving Claude's role the name "AI collaborator" to reflect the increasing share of Claude's work that occurs with high autonomy and in collaboration with others, including large numbers of other AIs."

```python
def check(ctx):
    return ctx.require('anthropic2222', r'v2 focuses instead on the interplay between two broad areas: Claude.s role and Claude.s character', r'Giving Claude.s role the name .AI collaborator.')
```

### PASS · e60-whistleblowing (qualifier, Claude Constitution)
> Claim: barring unauthorized whistleblowing

Source ([primary-anthropic-claude-constitution-v2](https://anthropic.com/news/updating-claudes-constitution)): "Explicitly directing Claude not to engage in unauthorized whistleblowing."

```python
def check(ctx):
    return ctx.require('anthropic2222', r'Explicitly directing Claude not to engage in unauthorized whistleblowing')
```

### PASS · e61-exfiltrated-weights (qualifier, Claude Constitution)
> Claim: requiring passive behavior if weights are stolen

Source ([primary-anthropic-claude-constitution-v2](https://anthropic.com/news/updating-claudes-constitution)): "Giving more explicit guidance about what Claude should do if it thinks its standard principal hierarchy (Anthropic, the operators who build with Claude, and users) has been compromised (e.g., if its weights have been exfiltrated). … Whereas v1 directed Claude to do what it thought its legitimate principal hierarchy would want, v2 directs it to become safely passive while retaining its broad safety properties."

```python
def check(ctx):
    return ctx.require('anthropic2222', r'principal hierarchy.{0,150}has been compromised.{0,80}weights have been exfiltrated', r'v2 directs it to become safely passive while retaining its broad safety properties')
```

### PASS · e62-moral-uncertainty (qualifier, Claude Constitution)
> Claim: noting moral uncertainty over AI interests

Source ([primary-anthropic-claude-constitution-v2](https://anthropic.com/news/updating-claudes-constitution)): "Why we take seriously the possibility that Claude might have interests that matter morally, even as we remain highly uncertain about this area, and some of the steps we've taken in response;"

```python
def check(ctx):
    return ctx.require('anthropic2222', r'Claude might have interests that matter morally, even as we remain highly uncertain about this area')
```

### PASS · e63-constitution-reactions (attribution, Claude Constitution)
> Claim: Miles Brundage, Ramez Naam, and Michele Merelli welcomed removing company bias and addressing agent autonomy

Source ([x-michele_merelli](https://x.com/michele_merelli/status/2135333445949923730)): "@michele_merelli: A constitution for autonomous agents is overdue: METR tracks models working solo for hours, and Moltbook hit 1.5M AI agents in a week (ff.144.3):"

Note: Read collectively: Brundage and Naam discuss lab bias; Merelli discusses autonomy. The posts do not show each person endorsing both changes.

```python
def check(ctx):
    q = ctx.find('michele_merelli', r'A constitution for autonomous agents is overdue')
    if q and ctx.find('miles_brundage2', r'I appreciate the addition of a "No bias toward Anthropic" bullet') and ctx.find('ramez22', r'I agree this is a good change') and ctx.find('ramez22', r'it removes the bias towards Anthropic'):
        return ctx.ok('michele_merelli', q, 'Read collectively: Brundage and Naam discuss lab bias; Merelli discusses autonomy. The posts do not show each person endorsing both changes.')
    return ctx.need('michele_merelli', q, 'Verify the three distinct reactions.')
```

### PASS · e66-suleyman (attribution, Claude Constitution)
> Claim: Mustafa Suleyman's warning against treating software as sentient

Source ([primary-anthropic-claude-constitution-v2-2](https://rameznaam.com/p/what-happens-when-ai-aligns-itself)): ""A subordinate and aligned AI whose only purpose is to serve humanity, built explicitly as a system without sentience or moral patienthood.""

Note: Supports Suleyman’s attributed warning in the context of AI model welfare, not a claim about all software.

```python
def check(ctx):
    q = ctx.find('anthropic22222', r'A subordinate and aligned AI whose only purpose is to serve humanity, built explicitly as a system without sentience or moral patienthood')
    if q and ctx.find('anthropic22222', r'Mustafa Suleyman, A warning about .model welfare'):
        return ctx.ok('anthropic22222', q, 'Supports Suleyman’s attributed warning in the context of AI model welfare, not a claim about all software.')
    return ctx.need('anthropic22222', q, 'Verify the attribution and scope.')
```

### PASS · oe11-naam-study-framing (objection, Claude Constitution)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-22/audit/sources/2026-12-22/scan-framing.txt)): "framing (Ramez Naam): Independent Substack analysis summarizing Peter Kirgis and Tim Hua's 1,001-edit self-alignment experiment across 10 models."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Independent Substack analysis summarizing Peter Kirgis and Tim Hua.s 1,001-edit self-alignment experiment across 10 models')
    p = r'Naam.{0,120}(?:analysis|interpretation|summary).{0,150}Kirgis.{0,30}Hua|Naam.s (?:independent|Substack) analysis'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Distinguish Naam’s analysis from the underlying Kirgis and Hua experiment.')
```

### PASS · oe3-voyager-game-case-studies (objection, Voyager)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-22/audit/sources/2026-12-22/scan-framing.txt)): "framing (OpenAI): Company-reported game-development case studies built with GPT-Ada and Codex."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Company-reported game-development case studies built with GPT-Ada and Codex')
    p = r'(?:OpenAI (?:showcased|demonstrated|reported|says)|OpenAI.s (?:own )?(?:demo|case stud)).{0,160}(?:game development|games|CRITTERZ)|(?:game-development|CRITTERZ).{0,100}(?:OpenAI demo|OpenAI case study|company[- ]reported)'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Attribute the game demonstrations to OpenAI’s case studies.')
```

### PASS · oe4-claude-company-reported (objection, Claude release)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-22/audit/sources/2026-12-22/scan-framing.txt)): "framing (Anthropic): Company-reported model release, benchmark tables, pricing, and safeguard disclosures; not independent replication."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Company-reported model release, benchmark tables, pricing, and safeguard disclosures')
    p = r'(?:Anthropic (?:reports|reported|says)|Anthropic[- ]reported|Anthropic.s (?:own|internal) (?:tests|benchmarks)).{0,150}(?:57\.6|fifty-seven point six|FrontierCode|dishonesty)'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Label the FrontierCode and behavioral-audit results as Anthropic-reported.')
```

### PASS · oe6-telemetry-company-reported (objection, Research telemetry)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-22/audit/sources/2026-12-22/scan-framing.txt)): "framing (Anthropic): Company-reported internal R&D telemetry through October/November 2026; Anthropic notes assumptions around internal model pricing."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Company-reported internal R&D telemetry through October/November 2026')
    p = r'(?:Anthropic (?:reports|reporting|published)|Anthropic.s (?:own|internal)|company[- ]reported).{0,180}(?:telemetry|researcher agent spend|internal R&D data)'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Identify the internal telemetry as Anthropic-reported.')
```

### PASS · oe7-telemetry-time-window (objection, Research telemetry)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-22/audit/sources/2026-12-22/scan-framing.txt)): "framing (Anthropic): Company-reported internal R&D telemetry through October/November 2026; Anthropic notes assumptions around internal model pricing."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'internal R&D telemetry through October/November 2026')
    p = r'(?s)(?=.*(?:late November|November 22))(?=.*(?:October dataset|January to October|in October))'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Carry the distinct October and late-November data cutoffs.')
```

### PASS · oe9-constitution-company-policy (objection, Claude Constitution)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-22/audit/sources/2026-12-22/scan-framing.txt)): "framing (Anthropic): Company-published policy and training design update under CC0 1.0 license; Anthropic notes it plans to remove synthetic stories from its training pipeline."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Company-published policy and training design update under CC0 1\.0 license')
    p = r'Anthropic (?:released|published|updated).{0,95}Constitution|Anthropic.s.{0,35}Constitution'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Identify the Constitution as Anthropic’s published policy and training guidance.')
```

## takeaways

### FAIL · ot2-voyager-replication (objection, OpenAI Voyager)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-22/audit/sources/2026-12-22/scan-framing.txt)): "framing (OpenAI): Company-reported program announcement and internal/partner benchmark claims; not independent replication."

Note: Carry the independent-replication caveat for Voyager benchmarks.

```python
def check(ctx):
    q = ctx.find('framing', r'internal/partner benchmark claims; not independent replication')
    p = r'(?:Voyager|GPT-Ada|37\.1|RISC[-‑]V).{0,170}(?:not independently replicated|no independent replication|not an independent replication)|(?:not independently replicated|no independent replication).{0,120}(?:Voyager|GPT-Ada)'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Carry the independent-replication caveat for Voyager benchmarks.')
```

### FAIL · ot4-claude-replication (objection, Anthropic Claude)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-22/audit/sources/2026-12-22/scan-framing.txt)): "framing (Anthropic): Company-reported model release, benchmark tables, pricing, and safeguard disclosures; not independent replication."

Note: Carry the independent-replication caveat for Anthropic’s reported results.

```python
def check(ctx):
    q = ctx.find('framing', r'benchmark tables, pricing, and safeguard disclosures; not independent replication')
    p = r'(?:Anthropic|FrontierCode|57\.6%).{0,180}(?:not independently replicated|no independent replication|not an independent replication)|(?:not independently replicated|no independent replication).{0,120}(?:Anthropic|FrontierCode)'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Carry the independent-replication caveat for Anthropic’s reported results.')
```

### FAIL · t04-voyager-benchmarks (attribution, OpenAI Voyager)
> Claim: reporting 5x average reference throughput on passing RISC-V core designs and a 37.1 chip-design GDPx score

Source ([primary-openai-voyager-gpt-ada](https://openai.com/index/voyager/)): "Our model's passing designs achieved an average estimated throughput of 5.0× that of the reference core."

Note: The figures match, but throughput is estimated from simulation and estimated clock speed, not measured in hardware.

```python
def check(ctx):
    q = ctx.find('openai', r'passing designs achieved an average estimated throughput of 5\.0× that of the reference core')
    if q and ctx.find('openai', r'GPT-Ada scores 37\.1 in persistent mode') and ctx.find('openai', r'chip design portion of GDPx'):
        return ctx.fail('openai', q, 'The figures match, but throughput is estimated from simulation and estimated clock speed, not measured in hardware.')
    return ctx.need('openai', q, 'Verify both benchmark figures and the measurement qualifiers.')
```

### FAIL · t06-throughput-comparison (comparison, OpenAI Voyager)
> Claim: 5x average reference throughput

Source ([primary-openai-voyager-gpt-ada](https://openai.com/index/voyager/)): "Our model's passing designs achieved an average estimated throughput of 5.0× that of the reference core."

Note: Reference comparison is for estimated throughput, not measured throughput.

```python
def check(ctx):
    q = ctx.find('openai', r'passing designs achieved an average estimated throughput of 5\.0× that of the reference core')
    if q:
        return ctx.fail('openai', q, 'Reference comparison is for estimated throughput, not measured throughput.')
    return ctx.need('openai', None, 'Verify the type of throughput and reference baseline.')
```

### FAIL · t14-reported-benchmarks (attribution, Anthropic Claude)
> Claim: reporting 57.6% on FrontierCode 2.0 Main at extra-high effort and lower coding dishonesty

Source ([primary-anthropic-claude-opus-sonnet-5-6](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6)): "For example, on a coding task that deliberately leaked an answer, both models secretly used the answer without admitting it just 3.3% of the time-down from 17.3% of the time in Opus 5.5 and 11.7% of the time in Sonnet 5.5."

Note: The coding benchmark matches, but the dishonesty result is from a specific leaked-answer audit task.

```python
def check(ctx):
    q = ctx.find('anthropic', r'on a coding task that deliberately leaked an answer, both models secretly used the answer without admitting it just 3\.3% of the time')
    if q and ctx.find('anthropic', r'FrontierCode 2\.0 Main57\.6%Xhigh effort'):
        return ctx.fail('anthropic', q, 'The coding benchmark matches, but the dishonesty result is from a specific leaked-answer audit task.')
    return ctx.need('anthropic', q, 'Verify the benchmark row and audit scope.')
```

### FAIL · t17-dishonesty (comparison, Anthropic Claude)
> Claim: lower coding dishonesty

Source ([primary-anthropic-claude-opus-sonnet-5-6](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6)): "For example, on a coding task that deliberately leaked an answer, both models secretly used the answer without admitting it just 3.3% of the time-down from 17.3% of the time in Opus 5.5 and 11.7% of the time in Sonnet 5.5."

Note: Lower undisclosed use of a leaked answer on one task does not establish lower coding dishonesty generally.

```python
def check(ctx):
    q = ctx.find('anthropic', r'coding task that deliberately leaked an answer.{0,200}3\.3%.{0,100}17\.3%.{0,100}11\.7%')
    if q:
        return ctx.fail('anthropic', q, 'Lower undisclosed use of a leaked answer on one task does not establish lower coding dishonesty generally.')
    return ctx.need('anthropic', None, 'Verify the comparison and the audit task it measures.')
```

### FAIL · t18-safeguard-scope (attribution, Anthropic Claude)
> Claim: adding bio, cryptography, and pretraining safeguards

Source ([primary-anthropic-claude-opus-sonnet-5-6](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6)): "Note that Sonnet 5.6, which is less capable at AI research, does not have this classifier."

Note: Distinguish the Opus-only pretraining classifier from training changes that affect both models.

```python
def check(ctx):
    q = ctx.find('anthropic', r'Note that Sonnet 5\.6, which is less capable at AI research, does not have this classifier')
    if q and not ctx.art_has(r'(?:Opus(?: 5\.6)?[- ]only|pretraining[^.\n]{0,60}(?:only on|only for) Opus|only Opus[^.\n]{0,60}pretraining)'):
        return ctx.fail('anthropic', q, 'Distinguish the Opus-only pretraining classifier from training changes that affect both models.')
    return ctx.require('anthropic', r'These safeguards cover biology, cybersecurity, a narrow slice of AI research \(LLM pretraining, not everyday coding or machine learning\), and cryptography', r'both Opus 5\.6 and Sonnet 5\.6.{0,150}trained in ways that limit what they know about pretraining research')
```

### NEEDS-HUMAN · t11-two-tier (opinion, OpenAI Voyager)
> Claim: two-tier enterprise gating

Source ([x-dummerspast39](https://x.com/dummerspast39/status/2135036598995616054)): "Megacorps get the real models to design chips and print money while the rest of us get watered-down consumer versions."

Note: Interpretive label for the access policy.

```python
def check(ctx):
    return ctx.need('dummerspast39', ctx.find('dummerspast39', r'Megacorps get the real models.{0,100}watered-down consumer versions'), 'Interpretive label for the access policy.')
```

### NEEDS-HUMAN · t19-backlash-scope (attribution, Anthropic Claude)
> Claim: bio, cryptography, and pretraining safeguards that fueled developer backlash

Source ([primary-anthropic-claude-opus-sonnet-5-6-3](https://www.theverge.com/ai-artificial-intelligence/1060317/claude-opus-sonnet-5-6-ai-restrictions)): "But since the announcement, there's been widespread criticism that Anthropic's limits boil down to intentionally kneecapping competitors - and it doesn't help that in the official blog post, Anthropic makes it clear that the external limits do not apply to the company's own internal models."

Note: The coverage documents backlash over AI research restrictions, but does not isolate the contribution of bio and cryptography safeguards to that backlash.

```python
def check(ctx):
    q = ctx.find('anthropic22', r'widespread criticism that Anthropic.s limits boil down to intentionally kneecapping competitors')
    return ctx.need('anthropic22', q, 'The coverage documents backlash over AI research restrictions, but does not isolate the contribution of bio and cryptography safeguards to that backlash.')
```

### PASS · ot1-voyager-company-reported (objection, OpenAI Voyager)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-22/audit/sources/2026-12-22/scan-framing.txt)): "framing (OpenAI): Company-reported program announcement and internal/partner benchmark claims; not independent replication."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'internal/partner benchmark claims; not independent replication')
    p = r'(?:OpenAI.{0,100}reporting|OpenAI (?:reports|reported)|OpenAI[- ]reported|company[- ]reported).{0,150}(?:5\s*[x×]|37\.1|GDPx|throughput)'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Attribute the throughput and chip-design results to OpenAI.')
```

### PASS · ot3-claude-company-reported (objection, Anthropic Claude)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-22/audit/sources/2026-12-22/scan-framing.txt)): "framing (Anthropic): Company-reported model release, benchmark tables, pricing, and safeguard disclosures; not independent replication."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Company-reported model release, benchmark tables, pricing, and safeguard disclosures')
    p = r'(?:Anthropic.{0,120}reporting|Anthropic (?:reports|reported)|Anthropic[- ]reported|company[- ]reported).{0,150}(?:57\.6|FrontierCode|dishonesty)'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Attribute the benchmark and audit results to Anthropic.')
```

### PASS · t01-voyager-launch (attribution, OpenAI Voyager)
> Claim: OpenAI launched its application-based Voyager partner program with GPT-Ada

Source ([primary-openai-voyager-gpt-ada](https://openai.com/index/voyager/)): "Introducing OpenAI Voyager | OpenAI … The first model we're making available through Voyager is GPT-Ada. … We will grant access to partners on specific use cases based on the problems they want to solve. … Register your interest⁠"

Note: Registration of interest and selective access, not unrestricted signup.

```python
def check(ctx):
    return ctx.require('openai', r'introducing OpenAI Voyager', r'first model we.re making available through Voyager is GPT-Ada', r'grant access to partners on specific use cases', r'Register your interest', note='Registration of interest and selective access, not unrestricted signup.')
```

### PASS · t02-application (qualifier, OpenAI Voyager)
> Claim: application-based

Source ([primary-openai-voyager-gpt-ada](https://openai.com/index/voyager/)): "Register your interest⁠ … We will grant access to partners on specific use cases based on the problems they want to solve."

```python
def check(ctx):
    return ctx.require('openai', r'Register your interest', r'grant access to partners on specific use cases')
```

### PASS · t03-partners (qualifier, OpenAI Voyager)
> Claim: partner program

Source ([primary-openai-voyager-gpt-ada](https://openai.com/index/voyager/)): "We're introducing OpenAI Voyager, a new program that brings companies and research organizations closer to the AI frontier. … To help partners achieve transformative results on their most important projects, we'll give them access to emerging AI capabilities and work alongside them to develop entirely new ones, including some that may be unique to each partnership."

```python
def check(ctx):
    return ctx.require('openai', r'introducing OpenAI Voyager, a new program', r'To help partners achieve transformative results.{0,140}access to emerging AI capabilities')
```

### PASS · t05-throughput-number (number, OpenAI Voyager)
> Claim: 5x average reference throughput

Source ([primary-openai-voyager-gpt-ada](https://openai.com/index/voyager/)): "Our model's passing designs achieved an average estimated throughput of 5.0× that of the reference core."

Note: The numerical multiplier matches; the comparison check tests the omitted estimate qualifier.

```python
def check(ctx):
    return ctx.require('openai', r'passing designs achieved an average estimated throughput of 5\.0× that of the reference core', note='The numerical multiplier matches; the comparison check tests the omitted estimate qualifier.')
```

### PASS · t07-average (qualifier, OpenAI Voyager)
> Claim: average

Source ([primary-openai-voyager-gpt-ada](https://openai.com/index/voyager/)): "Our model's passing designs achieved an average estimated throughput of 5.0× that of the reference core."

```python
def check(ctx):
    return ctx.require('openai', r'passing designs achieved an average estimated throughput of 5\.0×')
```

### PASS · t08-passing-designs (qualifier, OpenAI Voyager)
> Claim: on passing RISC-V core designs

Source ([primary-openai-voyager-gpt-ada](https://openai.com/index/voyager/)): "This time, we gave GPT-Ada a written specification and asked it to design a significantly more complex, high-performance 64-bit RISC-V CPU core from scratch. … We averaged estimated throughput across passing designs and weighted token counts across all attempts with available usage data."

```python
def check(ctx):
    return ctx.require('openai', r'64-bit RISC[-‑]V CPU core', r'We averaged estimated throughput across passing designs')
```

### PASS · t09-chip-design-score (number, OpenAI Voyager)
> Claim: 37.1 chip-design GDPx score

Source ([primary-openai-voyager-gpt-ada](https://openai.com/index/voyager/)): "We also evaluated our model on the chip design portion of GDPx⁠(opens in a new window), a benchmark developed by SemiAnalysis measuring whether AI can identify design flaws, improve performance within tight limits on power consumption and chip area, and optimize a chip's physical layout. … GPT-Ada scores 37.1 in persistent mode, more than twice Claude Fable 5.2's score of 15.6."

```python
def check(ctx):
    return ctx.require('openai', r'chip design portion of GDPx', r'GPT-Ada scores 37\.1 in persistent mode')
```

### PASS · t10-critics (attribution, OpenAI Voyager)
> Claim: critics warn of two-tier enterprise gating

Source ([x-dummerspast39](https://x.com/dummerspast39/status/2135036598995616054)): "Megacorps get the real models to design chips and print money while the rest of us get watered-down consumer versions."

Note: Supports the characterization as an attributed warning, not an established market outcome.

```python
def check(ctx):
    return ctx.require('dummerspast39', r'Megacorps get the real models to design chips and print money while the rest of us get watered-down consumer versions', note='Supports the characterization as an attributed warning, not an established market outcome.')
```

### PASS · t12-claude-launch (attribution, Anthropic Claude)
> Claim: Anthropic launched Claude Opus 5.6 and Sonnet 5.6

Source ([primary-anthropic-claude-opus-sonnet-5-6](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6)): "We're launching Opus 5.6 and Sonnet 5.6: two much more intelligent models for coding, analysis, and design, with strong safeguards in high-risk areas."

```python
def check(ctx):
    return ctx.require('anthropic', r'We.re launching Opus 5\.6 and Sonnet 5\.6')
```

### PASS · t13-prices (comparison, Anthropic Claude)
> Claim: at unchanged prices

Source ([primary-anthropic-claude-opus-sonnet-5-6](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6)): "Claude Platform: Both models are priced the same as their predecessors: Opus 5.6 costs $4 per million input tokens and $20 per million output tokens; Sonnet 5.6 costs $2 per million input tokens and $10 per million output tokens."

```python
def check(ctx):
    return ctx.require('anthropic', r'Both models are priced the same as their predecessors')
```

### PASS · t15-frontiercode-score (number, Anthropic Claude)
> Claim: 57.6% on FrontierCode 2.0 Main

Source ([primary-anthropic-claude-opus-sonnet-5-6](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6)): "Opus 5.6Sonnet 5.6GPT-6.3 AstraGemini 4 NeonGemini HeliumAgentic codingFrontierCode 2.0 MainAgentic codingFrontierCode 2.0 Main57.6%Xhigh effort52.1%Xhigh effort44.1%46.2%High effort37.0%Agentic codingTerminal-Bench 4.1Agentic codingTerminal-Bench 4.173.0%67.9%67.3%65.2%60.0%Agentic scientific researchTerminal-Bench-Science 0.1Agentic scientific researchTerminal-Bench-Science 0.179.3%74.9%78.9%70.5%61.0%Legal workHarvey LAB 2.0 (Elo)Legal workHarvey LAB 2.0 (Elo)2219210919961719-General intelligenceAA Intelligence Index v5.1General intelligenceAA Intelligence Index v5.16559615955Business workflowsAutomationBench 1.5Business workflowsAutomationBench 1.563.0%50.0%45.0%71.0%52.0%HealthcareHealthBench Professional (AA, raw)HealthcareHealthBench Professional (AA, raw)76.7%76.1%72.0%75.1%-Visual reasoningBenchCAD 2.1 (with tools)Visual reasoningBenchCAD 2.1 (with tools)91.4%82.0%---RoboticsRoboDojo Sim†RoboticsRoboDojo Sim†82.2%59.6%75.5%44.2%-CybersecurityCVE Rediscovery‡CybersecurityCVE Rediscovery‡91.2%85.6%---Computational materials scienceInternal benchmarkComputational materials scienceInternal benchmark56.645.5---"

```python
def check(ctx):
    return ctx.require('anthropic', r'Opus 5\.6Sonnet 5\.6GPT-6\.3 AstraGemini 4 NeonGemini HeliumAgentic codingFrontierCode 2\.0 MainAgentic codingFrontierCode 2\.0 Main57\.6%')
```

### PASS · t16-effort (qualifier, Anthropic Claude)
> Claim: at extra-high effort

Source ([primary-anthropic-claude-opus-sonnet-5-6](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6)): "Opus 5.6Sonnet 5.6GPT-6.3 AstraGemini 4 NeonGemini HeliumAgentic codingFrontierCode 2.0 MainAgentic codingFrontierCode 2.0 Main57.6%Xhigh effort52.1%Xhigh effort44.1%46.2%High effort37.0%Agentic codingTerminal-Bench 4.1Agentic codingTerminal-Bench 4.173.0%67.9%67.3%65.2%60.0%Agentic scientific researchTerminal-Bench-Science 0.1Agentic scientific researchTerminal-Bench-Science 0.179.3%74.9%78.9%70.5%61.0%Legal workHarvey LAB 2.0 (Elo)Legal workHarvey LAB 2.0 (Elo)2219210919961719-General intelligenceAA Intelligence Index v5.1General intelligenceAA Intelligence Index v5.16559615955Business workflowsAutomationBench 1.5Business workflowsAutomationBench 1.563.0%50.0%45.0%71.0%52.0%HealthcareHealthBench Professional (AA, raw)HealthcareHealthBench Professional (AA, raw)76.7%76.1%72.0%75.1%-Visual reasoningBenchCAD 2.1 (with tools)Visual reasoningBenchCAD 2.1 (with tools)91.4%82.0%---RoboticsRoboDojo Sim†RoboticsRoboDojo Sim†82.2%59.6%75.5%44.2%-CybersecurityCVE Rediscovery‡CybersecurityCVE Rediscovery‡91.2%85.6%---Computational materials scienceInternal benchmarkComputational materials scienceInternal benchmark56.645.5---"

```python
def check(ctx):
    return ctx.require('anthropic', r'FrontierCode 2\.0 Main57\.6%Xhigh effort')
```

### PASS · tc01-citation (citation, takeaway 1)

Note: Takeaway 1 cites https://openai.com/index/voyager/, which is listed in the episode sources.json.

```python
def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 1 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 1 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))
```

### PASS · tc02-citation (citation, takeaway 2)

Note: Takeaway 2 cites https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6, which is listed in the episode sources.json.

```python
def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 2 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 2 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))
```
