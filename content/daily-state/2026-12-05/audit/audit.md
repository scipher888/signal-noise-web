# Executable audit, Daily State of AI 2026-12-05

Each claim is tested by a deterministic Python check against snapshotted source texts and X posts. PASS = the source sentence quoted supports the claim; FAIL = the source contradicts it or a required caveat is missing; NEEDS-HUMAN = opinion or not decidable by string/number match.

| artifact | PASS | FAIL | NEEDS-HUMAN | ERROR |
|---|---|---|---|---|
| episode | 39 | 13 | 28 | 0 |
| takeaways | 18 | 6 | 3 | 0 |

## Sources
- `primary-anthropic-measuring-capabilities-pacing-`: [Measuring model capabilities for pacing the frontier](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier) (sha256 4008f2c2fc16…)
- `x-anthropicai`: [X post by @AnthropicAI (Anthropic)](https://x.com/AnthropicAI/status/2128932614069444731) (sha256 ee206f55b28d…)
- `x-sam_mccandlish`: [X post by @Sam_McCandlish (Sam McCandlish)](https://x.com/Sam_McCandlish/status/2128885908955160845) (sha256 c3bd7dfa6fe8…)
- `x-ramez`: [X post by @ramez (Ramez Naam)](https://x.com/ramez/status/2128969599442096316) (sha256 3b4b4ff5cce5…)
- `x-jeremyphoward`: [X post by @jeremyphoward (Jeremy Howard)](https://x.com/jeremyphoward/status/2129164741318955441) (sha256 11979f33c7e1…)
- `x-krishnanrohit`: [X post by @krishnanrohit (rohit)](https://x.com/krishnanrohit/status/2128901221234933787) (sha256 96c0927914db…)
- `primary-atlantic-cc-generative-curation`: [marin-community/atlantic-cc](https://github.com/marin-community/atlantic-cc) (sha256 8ccc2716d644…)
- `x-michaelryan207`: [X post by @michaelryan207 (Michael Ryan)](https://x.com/michaelryan207/status/2128902066462740623) (sha256 db8454b783fc…)
- `primary-bfl-flung-8b-language-flow`: [FLUNG: Towards Training Your Language Flow Model from Scratch](https://bfl.ai/research/flung) (sha256 726886039cad…)
- `x-adnenabdessaied`: [X post by @adnenabdessaied (Adnen Abdessaied)](https://x.com/adnenabdessaied/status/2128888838395461903) (sha256 9c7bc7a08de9…)
- `scan-framing`: [Morning X-first scan: verification framing per story](https://www.signalandnoise.email/content/daily-state/2026-12-05/audit/sources/2026-12-05/scan-framing.txt) (sha256 c28a71a4411a…)

## episode

### FAIL · e09-simultaneous-disclosure (attribution, Anthropic disclosures)
> Claim: Simultaneously, Anthropic co-founder Sam McCandlish disclosed

Source ([primary-anthropic-measuring-capabilities-pacing-](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier)): "As Sam McCandlish noted earlier, training compute for our models has typically been over-estimated in public discussions."

Note: Kaplan describes the disclosure as earlier, not simultaneous.

```python
def check(ctx):
    q = ctx.find('anthropic', r'As Sam McCandlish noted earlier, training compute for our models has typically been over-estimated')
    if q:
        return ctx.fail('anthropic', q, 'Kaplan describes the disclosure as earlier, not simultaneous.')
    return ctx.need('sam_mccandlish', ctx.find('sam_mccandlish', r'Anthropic co-founder and Chief Architect'), 'Verify timing.')
```

### FAIL · e10-compute-population (number, Anthropic disclosures)
> Claim: most frontier-pushing Claude models released this year trained on less than ten to the twenty-sixth floating point operations, and often much less

Source ([x-sam_mccandlish](https://x.com/Sam_McCandlish/status/2128885908955160845)): "Most of the Claude models we released this year, including ones that have pushed the frontier of capabilities, were trained with less compute than 1e26 FLOPs (the number of calculations in a training run)."

Note: Most applies to all Claude releases, not to the frontier-pushing subset; the source does not give the subset proportion.

```python
def check(ctx):
    return ctx.support_or_contradict('sam_mccandlish', r'^Most of the frontier-pushing Claude models we released this year.*less compute than 1e26 FLOPs.*considerably less', r'Most of the Claude models we released this year, including ones that have pushed the frontier of capabilities, were trained with less compute than 1e26 FLOPs', 'Most applies to all Claude releases, not to the frontier-pushing subset; the source does not give the subset proportion.')
```

### FAIL · e19-awareness-legibility (comparison, Loss as a safety gate)
> Claim: stronger models also show higher evaluation awareness and degraded chain-of-thought legibility

Source ([primary-anthropic-measuring-capabilities-pacing-](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier)): "Among the four models in Figure 4, legibility shows no trend with size."

Note: The audit does not show decreasing legibility with increasing size; the reported degradation compares the group with earlier models.

```python
def check(ctx):
    q = ctx.find('anthropic', r'Among the four models in Figure 4, legibility shows no trend with size')
    if q:
        return ctx.fail('anthropic', q, 'The audit does not show decreasing legibility with increasing size; the reported degradation compares the group with earlier models.')
    return ctx.need('anthropic', None, 'Verify the legibility trend separately from evaluation awareness.')
```

### FAIL · e20-naam-attribution (attribution, Loss as a safety gate)
> Claim: Independent commentator Ramez Naam also noted a similar downward bend in pretraining loss across OpenAI, Anthropic, and frontier open-weight models alike

Source ([x-ramez](https://x.com/ramez/status/2128969599442096316)): "Points out why pre-training loss is _not_ a good overall capability metric, and you're better off looking at a more general capability metric like ECI, along with alignment and evasion metrics."

Note: The cited post discusses loss as a proxy, but does not make the attributed three-way trend comparison.

```python
def check(ctx):
    p = r'(?=.*OpenAI)(?=.*Anthropic)(?=.*open[- ]weight)(?=.*loss)(?=.*(?:bend|accelerat))'
    q = ctx.find('ramez', p)
    if q:
        return ctx.need('ramez', q, 'Verify that Naam asserts the same trend across all three groups.')
    q = ctx.find('ramez', r'pre-training loss is _not_ a good overall capability metric')
    return ctx.fail('ramez', q, 'The cited post discusses loss as a proxy, but does not make the attributed three-way trend comparison.') if q else ctx.need('ramez', None, 'Verify attribution.')
```

### FAIL · e24-threshold-modality (number, Compute thresholds)
> Claim: thresholds starting at ten to the twenty-sixth operations miss efficient frontier systems

Source ([x-sam_mccandlish](https://x.com/Sam_McCandlish/status/2128885908955160845)): "Re: regulation, rules that only start at 1e26 can miss really powerful models."

Note: The figure matches, but the unqualified miss drops the source’s can.

```python
def check(ctx):
    q = ctx.find('sam_mccandlish', r'rules that only start at 1e26 can miss really powerful models')
    return ctx.fail('sam_mccandlish', q, 'The figure matches, but the unqualified miss drops the source’s can.') if q else ctx.need('sam_mccandlish', None, 'Verify figure and modality.')
```

### FAIL · e37-llm-curation-role (comparison, Atlantic-CC)
> Claim: Instead of cheap heuristic rules, a language model guided by a natural-language spec cleans pages and discards junk

Source ([x-michaelryan207](https://x.com/michaelryan207/status/2128902066462740623)): "This comes from distilling into a custom Resiliparse for extraction (GC Cascade) rather than using an LLM in production."

Note: The spec-guided LLM guides curation, but the production dataset uses distilled extraction and classifiers, not direct LLM cleaning.

```python
def check(ctx):
    q = ctx.find('michaelryan207', r'distilling into a custom Resiliparse for extraction \(GC Cascade\) rather than using an LLM in production')
    if q:
        return ctx.fail('michaelryan207', q, 'The spec-guided LLM guides curation, but the production dataset uses distilled extraction and classifiers, not direct LLM cleaning.')
    return ctx.need('atlantic', ctx.find('atlantic', r'curates with a strong LLM that follows a natural-language specification'), 'Verify the distinction between the curator and production pipeline.')
```

### FAIL · oe10-flung-peer-review (objection, FLUNG 8B)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-05/audit/sources/2026-12-05/scan-framing.txt)): "framing (arXiv): Company-authored arXiv preprint accompanying the FLUNG 8B release; not independently peer-reviewed."

Note: Say explicitly that FLUNG has not been independently peer reviewed.

```python
def check(ctx):
    q = ctx.find('framing', r'FLUNG 8B release; not independently peer-reviewed')
    p = r'\b(?:FLUNG|Black Forest Labs|BFL)\b[^.!?]{0,160}\b(?:not (?:yet |independently )?peer[- ]reviewed|awaits peer review|unreviewed)\b|\b(?:not (?:yet |independently )?peer[- ]reviewed|awaits peer review|unreviewed)\b[^.!?]{0,160}\b(?:FLUNG|Black Forest Labs|BFL)\b'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Say explicitly that FLUNG has not been independently peer reviewed.')
```

### FAIL · oe11-flung-ablation-scale (objection, FLUNG 8B)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-05/audit/sources/2026-12-05/scan-framing.txt)): "framing (Black Forest Labs): Official Black Forest Labs research post reporting matched 1B ablations and 8B benchmark tables; company-reported results with explicit acknowledgment of a remaining gap behind autoregressive baselines like OLMo 3 7B."

Note: Distinguish the matched 1B parallel-decoding ablation from the 8B benchmark results.

```python
def check(ctx):
    q = ctx.find('framing', r'reporting matched 1B ablations and 8B benchmark tables')
    p = r'\b(?:matched|controlled|ablation)\b[^.!?]{0,100}\b(?:1B|one billion|1 billion)\b[^.!?]{0,100}\b(?:parallel|decoding|diffusion|FLUNG)\b|\b(?:parallel|decoding|diffusion|FLUNG)\b[^.!?]{0,100}\b(?:1B|one billion|1 billion)\b[^.!?]{0,100}\b(?:matched|controlled|ablation)\b'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Distinguish the matched 1B parallel-decoding ablation from the 8B benchmark results.')
```

### FAIL · oe3-atlantic-author-reported (objection, Atlantic-CC)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-05/audit/sources/2026-12-05/scan-framing.txt)): "framing (arXiv): Author-reported arXiv preprint evaluating GC-LLM and GC-Cascade across 157M, 1B, and 2.9B pretraining runs; not independently peer-reviewed or replicated."

Note: Attribute the Atlantic-CC results to the authors or their preprint.

```python
def check(ctx):
    q = ctx.find('framing', r'Author-reported arXiv preprint evaluating GC-LLM and GC-Cascade')
    p = r'\b(?:Atlantic-CC|curation|curator|cascade|preprint)\b[^.!?]{0,110}\b(?:authors?|researchers?|team)\b[^.!?]{0,70}\b(?:report(?:ed|s)?|found|measured)\b|\b(?:author[- ]reported|the preprint reports)\b[^.!?]{0,110}\b(?:Atlantic-CC|curation|cascade|tokens|bits per byte)\b'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Attribute the Atlantic-CC results to the authors or their preprint.')
```

### FAIL · oe5-atlantic-peer-review (objection, Atlantic-CC)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-05/audit/sources/2026-12-05/scan-framing.txt)): "framing (arXiv): Author-reported arXiv preprint evaluating GC-LLM and GC-Cascade across 157M, 1B, and 2.9B pretraining runs; not independently peer-reviewed or replicated."

Note: Say explicitly that Atlantic-CC has not been peer reviewed.

```python
def check(ctx):
    q = ctx.find('framing', r'157M, 1B, and 2\.9B pretraining runs; not independently peer-reviewed or replicated')
    p = r'\b(?:Atlantic-CC|curation|cascade|Stanford-led)\b[\s\S]{0,180}\b(?:not (?:yet |independently )?peer[- ]reviewed|awaits peer review|unreviewed)\b|\b(?:not (?:yet |independently )?peer[- ]reviewed|awaits peer review|unreviewed)\b[\s\S]{0,180}\b(?:Atlantic-CC|curation|cascade|Stanford-led)\b'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Say explicitly that Atlantic-CC has not been peer reviewed.')
```

### FAIL · oe6-atlantic-replication (objection, Atlantic-CC)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-05/audit/sources/2026-12-05/scan-framing.txt)): "framing (arXiv): Author-reported arXiv preprint evaluating GC-LLM and GC-Cascade across 157M, 1B, and 2.9B pretraining runs; not independently peer-reviewed or replicated."

Note: Do not imply that open reproduction code amounts to independent replication.

```python
def check(ctx):
    q = ctx.find('framing', r'157M, 1B, and 2\.9B pretraining runs; not independently peer-reviewed or replicated')
    p = r'\b(?:Atlantic-CC|curation|cascade|Stanford-led)\b[\s\S]{0,220}\b(?:not (?:yet )?independently replicated|no independent replication|not independently peer[- ]reviewed or replicated|awaits independent replication)\b|\b(?:not (?:yet )?independently replicated|no independent replication|not independently peer[- ]reviewed or replicated|awaits independent replication)\b[\s\S]{0,180}\b(?:Atlantic-CC|curation|cascade|Stanford-led)\b'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Do not imply that open reproduction code amounts to independent replication.')
```

### FAIL · oe8-flung-company-reported (objection, FLUNG 8B)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-05/audit/sources/2026-12-05/scan-framing.txt)): "framing (Black Forest Labs): Official Black Forest Labs research post reporting matched 1B ablations and 8B benchmark tables; company-reported results with explicit acknowledgment of a remaining gap behind autoregressive baselines like OLMo 3 7B."

Note: Attribute the benchmark findings, not just the release, to Black Forest Labs.

```python
def check(ctx):
    q = ctx.find('framing', r'Official Black Forest Labs research post reporting matched 1B ablations and 8B benchmark tables; company-reported results')
    p = r'\b(?:Black Forest Labs|BFL)\b[^.!?]{0,45}\b(?:reports?|finds?|measured|benchmarked)\b[^.!?]{0,105}\b(?:FLUNG|benchmarks?|parallel|tok(?:ens)?|diffusion)\b|\b(?:FLUNG|Black Forest Labs|BFL)\b[^.!?]{0,100}\bcompany[- ]reported\b|\bcompany[- ]reported\b[^.!?]{0,100}\bFLUNG\b'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Attribute the benchmark findings, not just the release, to Black Forest Labs.')
```

### FAIL · oe9-flung-preprint (objection, FLUNG 8B)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-05/audit/sources/2026-12-05/scan-framing.txt)): "framing (arXiv): Company-authored arXiv preprint accompanying the FLUNG 8B release; not independently peer-reviewed."

Note: Identify the FLUNG paper as a company-authored preprint.

```python
def check(ctx):
    q = ctx.find('framing', r'Company-authored arXiv preprint accompanying the FLUNG 8B release')
    p = r'\b(?:FLUNG|Black Forest Labs|BFL)\b[^.!?]{0,120}\bpreprint\b|\bpreprint\b[^.!?]{0,120}\b(?:FLUNG|Black Forest Labs|BFL)\b'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Identify the FLUNG paper as a company-authored preprint.')
```

### NEEDS-HUMAN · e01-historical-yardsticks (number, Frontier AI yardsticks)
> Claim: a few years ago, you looked at two numbers: how many chips went into pretraining, and how low next-word prediction error dropped

Source ([primary-anthropic-measuring-capabilities-pacing-](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier)): "Note that loss is still a far better metric for model capabilities than total training compute."

Note: The source discusses compute and loss but does not establish historical reliance on exactly two measures or equate compute with chip count.

```python
def check(ctx):
    q = ctx.find('anthropic', r'loss is still a far better metric for model capabilities than total training compute')
    return ctx.need('anthropic', q, 'The source discusses compute and loss but does not establish historical reliance on exactly two measures or equate compute with chip count.')
```

### NEEDS-HUMAN · e02-bending-yardsticks (opinion, Frontier AI yardsticks)
> Claim: Today, both yardsticks are bending out of shape.

Source ([primary-anthropic-measuring-capabilities-pacing-](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier)): "Note that loss is still a far better metric for model capabilities than total training compute."

Note: Editorial metaphor.

```python
def check(ctx):
    return ctx.need('anthropic', ctx.find('anthropic', r'loss is still a far better metric for model capabilities than total training compute'), 'Editorial metaphor.')
```

### NEEDS-HUMAN · e03-edition-date (number, Daily State of AI)
> Claim: the Daily State of AI for Saturday, December 5th, 2026

Note: no source sentence matches /Daily State of AI for Saturday, December 5(?:th)?, 2026/. 

```python
def check(ctx):
    return ctx.require('framing', r'Daily State of AI for Saturday, December 5(?:th)?, 2026')
```

### NEEDS-HUMAN · e05-debate-causation (qualifier, Anthropic disclosures)
> Claim: sparking a debate over whether labs and regulators are watching the right dials

Source ([primary-anthropic-measuring-capabilities-pacing-](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier)): "I'm grateful to Jakub and to OpenAI for advancing the conversation on pacing the frontier."

Note: The sources show discussion, but do not establish that this disclosure sparked it.

```python
def check(ctx):
    return ctx.need('anthropic', ctx.find('anthropic', r'advancing the conversation on pacing the frontier'), 'The sources show discussion, but do not establish that this disclosure sparked it.')
```

### NEEDS-HUMAN · e07-loss-limits (attribution, Anthropic disclosures)
> Claim: proposed safety limits tied to loss

Note: no source sentence matches /adopt “common limits” based on loss and other measurements, and commit not to cross each limit until their ability to understand and monitor AI behavior has reached a particular milestone/. 

```python
def check(ctx):
    return ctx.require('anthropic', r'adopt “common limits” based on loss and other measurements, and commit not to cross each limit until their ability to understand and monitor AI behavior has reached a particular milestone')
```

### NEEDS-HUMAN · e08-kaplan-response (attribution, Anthropic disclosures)
> Claim: Responding to OpenAI Chief Scientist Jakub Pachocki, who shared OpenAI's loss curve last month and proposed safety limits tied to loss, Anthropic Chief Science Officer Jared Kaplan released Anthropic's own curves and internal capability index

Note: no source sentence matches /adopt “common limits” based on loss and other measurements/. 

```python
def check(ctx):
    return ctx.require('anthropic', r'By Jared Kaplan, Co-founder and Chief Science Officer, Anthropic', r'Last month Jakub Pachocki, OpenAI[’\x27]s Chief Scientist, published OpenAI[’\x27]s pretraining loss trend', r'adopt “common limits” based on loss and other measurements', r'responding in kind by sharing Anthropic[’\x27]s pretraining loss curve', r'Anthropic ECI \(Anthropic[’\x27]s internal version of the Epoch Capabilities Index\) values over time')
```

### NEEDS-HUMAN · e15-loss-cap-incentives (opinion, Loss as a safety gate)
> Claim: capping loss invites gaming or pushes labs toward heavy reinforcement learning on smaller models

Source ([primary-anthropic-measuring-capabilities-pacing-](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier)): "The natural result would be swarms of small, cheap models that have been optimized very hard with RL."

Note: This is a predicted incentive effect, not an observed outcome.

```python
def check(ctx):
    return ctx.need('anthropic', ctx.find('anthropic', r'The natural result would be swarms of small, cheap models that have been optimized very hard with RL'), 'This is a predicted incentive effect, not an observed outcome.')
```

### NEEDS-HUMAN · e21-cross-lab-bend (comparison, Loss as a safety gate)
> Claim: a similar downward bend in pretraining loss across OpenAI, Anthropic, and frontier open-weight models alike

Source ([primary-anthropic-measuring-capabilities-pacing-](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier)): "The two labs' pretraining loss curves have rather different shapes, but as can be seen below, the labs' best released models have stayed within about ten points of each other on the AECI."

Note: Different overall shapes do not rule out a shared local bend. The supplied comparison does not establish the open-weight trend.

```python
def check(ctx):
    q = ctx.find('anthropic', r'The two labs[’\x27] pretraining loss curves have rather different shapes')
    return ctx.need('anthropic', q, 'Different overall shapes do not rule out a shared local bend. The supplied comparison does not establish the open-weight trend.')
```

### NEEDS-HUMAN · e22-lab-pact (opinion, Loss as a safety gate)
> Claim: complicating any lab-only pact

Source ([primary-anthropic-measuring-capabilities-pacing-](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier)): "Jakub's proposal includes shared norms for how to evaluate models and safety cases, transparency standards, and commitments not to cross certain limits (based on perplexity and other measurements) until our ability to understand and monitor AI behavior is above some level."

Note: Editorial inference about the effect on a pact.

```python
def check(ctx):
    return ctx.need('anthropic', ctx.find('anthropic', r'The proposal.*includes shared norms|Jakub[’\x27]s proposal includes shared norms'), 'Editorial inference about the effect on a pact.')
```

### NEEDS-HUMAN · e28-no-harm-hypothesis (qualifier, Compute thresholds)
> Claim: if Anthropic shipped strong models below that bar without harm

Source ([x-krishnanrohit](https://x.com/krishnanrohit/status/2128901221234933787)): "If you have shipped such powerful models and nothing bad has happened, then why would you need to cover even smaller models?"

Note: The hypothetical is explicit; confirm which bar the artifact refers to. The post’s sentence does not identify it.

```python
def check(ctx):
    q = ctx.find('krishnanrohit', r'If you have shipped such powerful models and nothing bad has happened, then why would you need to cover even smaller models')
    return ctx.need('krishnanrohit', q, 'The hypothetical is explicit; confirm which bar the artifact refers to. The post’s sentence does not identify it.')
```

### NEEDS-HUMAN · e29-regulatory-capture (opinion, Compute thresholds)
> Claim: lowering the threshold without clear pass or fail release criteria risks regulatory capture

Source ([x-krishnanrohit](https://x.com/krishnanrohit/status/2128901221234933787)): "If the regulation does not tell you what passing means, then this is ripe for all manner of regulatory capture, whether wilfully or not that's the end result."

Note: Attributed policy concern; the risk itself is a judgment.

```python
def check(ctx):
    return ctx.need('krishnanrohit', ctx.find('krishnanrohit', r'If the regulation does not tell you what passing means, then this is ripe for all manner of regulatory capture'), 'Attributed policy concern; the risk itself is a judgment.')
```

### NEEDS-HUMAN · e30-has-a-point (opinion, Compute thresholds)
> Claim: He has a point.

Source ([x-krishnanrohit](https://x.com/krishnanrohit/status/2128901221234933787)): "If the regulation does not tell you what passing means, then this is ripe for all manner of regulatory capture, whether wilfully or not that's the end result."

Note: Editorial agreement.

```python
def check(ctx):
    return ctx.need('krishnanrohit', ctx.find('krishnanrohit', r'If the regulation does not tell you what passing means'), 'Editorial agreement.')
```

### NEEDS-HUMAN · e31-sharing-helps (opinion, Compute thresholds)
> Claim: Sharing real efficiency data helps

Source ([x-sam_mccandlish](https://x.com/Sam_McCandlish/status/2128885908955160845)): "We think this matters too much to keep to ourselves."

Note: Editorial assessment of the benefit of disclosure.

```python
def check(ctx):
    return ctx.need('sam_mccandlish', ctx.find('sam_mccandlish', r'We think this matters too much to keep to ourselves'), 'Editorial assessment of the benefit of disclosure.')
```

### NEEDS-HUMAN · e32-vague-proxies (opinion, Compute thresholds)
> Claim: lowering thresholds without objective safety gates trades one vague proxy for another

Source ([x-krishnanrohit](https://x.com/krishnanrohit/status/2128901221234933787)): "I have read the model cards, and the various reports from metr etc, and none of them seem nearly specific enough about whether they indicate you should release a model or not."

Note: Editorial judgment about policy proxies.

```python
def check(ctx):
    return ctx.need('krishnanrohit', ctx.find('krishnanrohit', r'none of them seem nearly specific enough about whether they indicate you should release a model or not'), 'Editorial judgment about policy proxies.')
```

### NEEDS-HUMAN · e34-untapped-web-value (opinion, Atlantic-CC)
> Claim: much value sits untapped in raw web text

Source ([x-michaelryan207](https://x.com/michaelryan207/status/2128902066462740623)): "The result: much more data, at much higher quality! 🔥"

Note: Broad editorial extrapolation from the dataset release.

```python
def check(ctx):
    return ctx.need('michaelryan207', ctx.find('michaelryan207', r'much more data, at much higher quality'), 'Broad editorial extrapolation from the dataset release.')
```

### NEEDS-HUMAN · e38-dclm-multiplier (comparison, Atlantic-CC)
> Claim: thirteen point five times more usable tokens than DCLM

Note: no source sentence matches /(?:13\.5\s*[×x]|13\.5 times)\s+(?:as many |more )?(?:usable )?tokens\s+(?:as|than)\s+DCLM\b/. The supplied repository text gives corpus size but not the DCLM ratio.

```python
def check(ctx):
    return ctx.require('atlantic', r'(?:13\.5\s*[×x]|13\.5 times)\s+(?:as many |more )?(?:usable )?tokens\s+(?:as|than)\s+DCLM\b', note='The supplied repository text gives corpus size but not the DCLM ratio.')
```

### NEEDS-HUMAN · e39-nemotron-multiplier (comparison, Atlantic-CC)
> Claim: one point three times more than Nemotron-CC

Note: no source sentence matches /(?:1\.3\s*[×x]|1\.3 times)\s+(?:as many |more )?(?:usable )?tokens\s+(?:as|than)\s+Nemotron-CC\b/. 

```python
def check(ctx):
    return ctx.require('atlantic', r'(?:1\.3\s*[×x]|1\.3 times)\s+(?:as many |more )?(?:usable )?tokens\s+(?:as|than)\s+Nemotron-CC\b')
```

### NEEDS-HUMAN · e40-bpb-improvement-ceiling (comparison, Atlantic-CC)
> Claim: up to twelve point nine percent lower bits per byte on models up to two point nine billion parameters

Note: no source sentence matches /up to 12\.9% lower bits per byte.*(?:up to )?2\.9\s*B(?:illion)?(?:-parameter| parameters)/. The framing lists model sizes, but does not supply this BPB maximum.

```python
def check(ctx):
    return ctx.require('atlantic', r'up to 12\.9% lower bits per byte.*(?:up to )?2\.9\s*B(?:illion)?(?:-parameter| parameters)', note='The framing lists model sizes, but does not supply this BPB maximum.')
```

### NEEDS-HUMAN · e43-distilled-modernbert (attribution, Atlantic-CC)
> Claim: they distilled that curator into a three-stage cascade ending in a sixty-eight million parameter ModernBERT model

Note: no source sentence matches /(?:68M[- ]parameter ModernBERT|ModernBERT[^\n]{0,30}68M parameters)/. The source names the final classifier but does not give its parameter count.

```python
def check(ctx):
    return ctx.require('atlantic', r'distilled the LLM into a fast cascade of three classifiers', r'Classifiers:\s*fastText\s*→\s*pooled transformer\s*→\s*ModernBERT', r'(?:68M[- ]parameter ModernBERT|ModernBERT[^\n]{0,30}68M parameters)', note='The source names the final classifier but does not give its parameter count.')
```

### NEEDS-HUMAN · e45-modernbert-size (number, Atlantic-CC)
> Claim: sixty-eight million parameter ModernBERT model

Note: no source sentence matches /(?:68M[- ]parameter ModernBERT|ModernBERT[^\n]{0,30}68M parameters)/. 

```python
def check(ctx):
    return ctx.require('atlantic', r'(?:68M[- ]parameter ModernBERT|ModernBERT[^\n]{0,30}68M parameters)')
```

### NEEDS-HUMAN · e46-curator-agreement (number, Atlantic-CC)
> Claim: It agrees with the full curator ninety-four point six percent of the time

Note: no source sentence matches /(?:94\.6% agreement with (?:the )?(?:LLM|full curator|GC-LLM)|agrees with (?:the )?(?:LLM|full curator|GC-LLM).*94\.6%)/. 

```python
def check(ctx):
    return ctx.require('atlantic', r'(?:94\.6% agreement with (?:the )?(?:LLM|full curator|GC-LLM)|agrees with (?:the )?(?:LLM|full curator|GC-LLM).*94\.6%)')
```

### NEEDS-HUMAN · e47-cascade-additional-bpb (comparison, Atlantic-CC)
> Claim: trims best observed bits per byte another five point three to nine point one percent on one billion and two point nine billion parameter runs

Note: no source sentence matches /(?=.*best observed bits per byte)(?=.*5\.3\s*%?\s*(?:[–-]|to)\s*9\.1\s*%)(?=.*\b1B\b)(?=.*\b2\.9B\b)(?=.*(?:further|additional|another|beyond))/. 

```python
def check(ctx):
    return ctx.require('atlantic', r'(?=.*best observed bits per byte)(?=.*5\.3\s*%?\s*(?:[–-]|to)\s*9\.1\s*%)(?=.*\b1B\b)(?=.*\b2\.9B\b)(?=.*(?:further|additional|another|beyond))')
```

### NEEDS-HUMAN · e50-curation-multiplier-opinion (opinion, Atlantic-CC)
> Claim: smarter curation clearly multiplies usable data on the same web crawl

Source ([x-michaelryan207](https://x.com/michaelryan207/status/2128902066462740623)): "The result: much more data, at much higher quality! 🔥"

Note: The supplied post gives an author assessment but no same-crawl baseline, multiplier, or definition of usable.

```python
def check(ctx):
    return ctx.need('michaelryan207', ctx.find('michaelryan207', r'much more data, at much higher quality'), 'The supplied post gives an author assessment but no same-crawl baseline, multiplier, or definition of usable.')
```

### NEEDS-HUMAN · e51-bfl-release (attribution, FLUNG 8B)
> Claim: Black Forest Labs, known for Flux image models, debuted FLUNG 8B

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-05/audit/sources/2026-12-05/scan-framing.txt)): "STORY: Black Forest Labs releases FLUNG 8B, a continuous language flow model trained from scratch on ~1T tokens"

Note: The release is documented; known for is a reputation claim not established by the product listing.

```python
def check(ctx):
    q = ctx.find('framing', r'Black Forest Labs releases FLUNG 8B')
    return ctx.need('framing', q, 'The release is documented; known for is a reputation claim not established by the product listing.')
```

### NEEDS-HUMAN · e52-flux-reputation (qualifier, FLUNG 8B)
> Claim: known for Flux image models

Note: The product listing shows the image-model association but does not establish reputation.

```python
def check(ctx):
    return ctx.need('bfl', ctx.find('bfl', r'FLUX 3 Image Max'), 'The product listing shows the image-model association but does not establish reputation.')
```

### NEEDS-HUMAN · e66-training-orchestration (opinion, Frontier AI yardsticks)
> Claim: AI progress is shifting away from brute scale toward how every stage of training is orchestrated

Source ([primary-anthropic-measuring-capabilities-pacing-](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier)): "This is because algorithmic progress has been swift, and has dominated the growth in model capabilities over the last few years."

Note: Editorial synthesis broader than the measurement in any one source.

```python
def check(ctx):
    return ctx.need('anthropic', ctx.find('anthropic', r'algorithmic progress has been swift, and has dominated the growth in model capabilities'), 'Editorial synthesis broader than the measurement in any one source.')
```

### NEEDS-HUMAN · e67-saturday-edition (qualifier, Daily State of AI)
> Claim: the Daily State of AI for Saturday

Note: no source sentence matches /Daily State of AI for Saturday\b/. 

```python
def check(ctx):
    return ctx.require('framing', r'Daily State of AI for Saturday\b')
```

### NEEDS-HUMAN · e68-tomorrow-signoff (qualifier, Daily State of AI)
> Claim: we will see you tomorrow

Note: Forward-looking sign-off; no edition schedule is supplied.

```python
def check(ctx):
    return ctx.need(None, None, 'Forward-looking sign-off; no edition schedule is supplied.')
```

### PASS · e04-disclosures (attribution, Anthropic disclosures)
> Claim: Anthropic just published its pretraining loss curves and an aggregate compute disclosure

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-05/audit/sources/2026-12-05/scan-framing.txt)): "STORY: Anthropic publishes pretraining loss, ECI trends, and sub-1e26 FLOP compute disclosures"

```python
def check(ctx):
    return ctx.require('framing', r'Anthropic publishes pretraining loss, ECI trends, and sub-1e26 FLOP compute disclosures')
```

### PASS · e06-pachocki-curve (attribution, Anthropic disclosures)
> Claim: OpenAI Chief Scientist Jakub Pachocki, who shared OpenAI's loss curve last month

Source ([primary-anthropic-measuring-capabilities-pacing-](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier)): "Last month Jakub Pachocki, OpenAI's Chief Scientist, published OpenAI's pretraining loss trend over time, going back to GPT-3.5."

```python
def check(ctx):
    return ctx.require('anthropic', r'Last month Jakub Pachocki, OpenAI[’\x27]s Chief Scientist, published OpenAI[’\x27]s pretraining loss trend over time')
```

### PASS · e11-algorithmic-gains (comparison, Anthropic disclosures)
> Claim: because algorithmic gains now outpace raw compute

Source ([primary-anthropic-measuring-capabilities-pacing-](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier)): "This is because algorithmic progress has been swift, and has dominated the growth in model capabilities over the last few years."

```python
def check(ctx):
    return ctx.require('anthropic', r'algorithmic progress has been swift, and has dominated the growth in model capabilities over the last few years')
```

### PASS · e12-forecast-versus-gate (attribution, Loss as a safety gate)
> Claim: Kaplan argues that pretraining loss works well for forecasting, yet fails as a safety gate

Source ([primary-anthropic-measuring-capabilities-pacing-](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier)): "By Jared Kaplan, Co-founder and Chief Science Officer, Anthropic. … Loss is an excellent research tool-for example, it can be used to forecast the strength of a model after its pretraining. … But AI can accelerate other areas of research too, and loss would be a poor gate on other risks, such as misalignment."

Note: Supported as a criticism of loss alone, not of using loss alongside other measures.

```python
def check(ctx):
    return ctx.require('anthropic', r'By Jared Kaplan, Co-founder and Chief Science Officer', r'Loss is an excellent research tool.*forecast the strength of a model after its pretraining', r'loss would be a poor gate on other risks, such as misalignment', note='Supported as a criticism of loss alone, not of using loss alongside other measures.')
```

### PASS · e13-rl-capability-jumps (comparison, Loss as a safety gate)
> Claim: It misses reinforcement learning, which delivers major capability jumps without moving pretraining loss

Source ([primary-anthropic-measuring-capabilities-pacing-](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier)): "The most important of these is RL, now a crucial part of model training that can greatly increase what a model can do without changing its pretraining loss."

```python
def check(ctx):
    return ctx.require('anthropic', r'RL, now a crucial part of model training that can greatly increase what a model can do without changing its pretraining loss')
```

### PASS · e14-gpt-loss-aeci (comparison, Loss as a safety gate)
> Claim: In Anthropic's comparison, OpenAI's GPT-4o, o1, and o3 sit at nearly identical pretraining loss while climbing steeply on Anthropic's capability scale

Source ([primary-anthropic-measuring-capabilities-pacing-](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier)): "On OpenAI's loss plot (reproduced in Figure 1, above), GPT-4o and o1 were presented as a single point, with a loss of about 0.904. o3's loss was just slightly lower, at 0.902. … Yet the score on the AECI for these models rose from 127 for GPT-4o, to 142.5 for o1, and 149 for o3."

```python
def check(ctx):
    return ctx.require('anthropic', r'GPT-4o and o1 were presented as a single point, with a loss of about 0\.904', r'o3[’\x27]s loss was just slightly lower, at 0\.902', r'score on the AECI for these models rose from 127 for GPT-4o, to 142\.5 for o1, and 149 for o3')
```

### PASS · e16-four-audited-models (number, Loss as a safety gate)
> Claim: Anthropic's internal audits across four recent Claude models

Source ([primary-anthropic-measuring-capabilities-pacing-](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier)): "Claude Haiku 5.5, Sonnet 5.5, Opus 5.5, and Fable 5.2 went through post-training around the same time, and their recipes were informed by the same state of our knowledge of our RL algorithms and data. … Their overall misalignment scores in our automated audits improve in that order."

```python
def check(ctx):
    return ctx.require('anthropic', r'Claude Haiku 5\.5, Sonnet 5\.5, Opus 5\.5, and Fable 5\.2 went through post-training around the same time', r'Their overall misalignment scores in our automated audits improve in that order')
```

### PASS · e17-larger-base-alignment (comparison, Loss as a safety gate)
> Claim: larger pretrained bases scored better on alignment than smaller ones

Source ([primary-anthropic-measuring-capabilities-pacing-](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier)): "Larger models score as better alignedLower is better … Their overall misalignment scores in our automated audits improve in that order."

```python
def check(ctx):
    return ctx.require('anthropic', r'Larger models score as better aligned', r'overall misalignment scores in our automated audits improve in that order')
```

### PASS · e18-preliminary-alignment (attribution, Loss as a safety gate)
> Claim: Kaplan calls that evidence preliminary

Source ([primary-anthropic-measuring-capabilities-pacing-](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier)): "By Jared Kaplan, Co-founder and Chief Science Officer, Anthropic. … This can only be suggestive evidence, though: the runs were not identical, and Fable 5.2 scores highest on evaluation awareness. … All of the indications I've discussed here are thus preliminary and circumstantial."

```python
def check(ctx):
    return ctx.require('anthropic', r'By Jared Kaplan, Co-founder and Chief Science Officer', r'This can only be suggestive evidence, though: the runs were not identical', r'All of the indications I[’\x27]ve discussed here are thus preliminary and circumstantial')
```

### PASS · e23-mccandlish-threshold (attribution, Compute thresholds)
> Claim: McCandlish argued that thresholds starting at ten to the twenty-sixth operations miss efficient frontier systems

Source ([x-sam_mccandlish](https://x.com/Sam_McCandlish/status/2128885908955160845)): "Re: regulation, rules that only start at 1e26 can miss really powerful models. … We can't see other developers' numbers, but we think we train more efficiently than our peers, so a lower threshold would newly cover more of our models."

Note: McCandlish argues that such thresholds can miss powerful models, not that they invariably do.

```python
def check(ctx):
    return ctx.require('sam_mccandlish', r'rules that only start at 1e26 can miss really powerful models', r'we think we train more efficiently than our peers', note='McCandlish argues that such thresholds can miss powerful models, not that they invariably do.')
```

### PASS · e25-lower-trigger (number, Compute thresholds)
> Claim: backing a trigger at ten to the twenty-fifth for major developers

Source ([x-sam_mccandlish](https://x.com/Sam_McCandlish/status/2128885908955160845)): "This is partly why we called 1e26 a starting point when we endorsed SB 53, and since June we've proposed covering large developers' models from 1e25."

```python
def check(ctx):
    return ctx.require('sam_mccandlish', r'we[’\x27]ve proposed covering large developers[’\x27] models from 1e25\b')
```

### PASS · e26-more-claude-models (comparison, Compute thresholds)
> Claim: even though it would cover more of Claude

Source ([x-sam_mccandlish](https://x.com/Sam_McCandlish/status/2128885908955160845)): "We can't see other developers' numbers, but we think we train more efficiently than our peers, so a lower threshold would newly cover more of our models."

Note: This is the company’s estimate in the context of its own efficiency claim.

```python
def check(ctx):
    return ctx.require('sam_mccandlish', r'a lower threshold would newly cover more of our models', note='This is the company’s estimate in the context of its own efficiency claim.')
```

### PASS · e27-krishnan-pushback (attribution, Compute thresholds)
> Claim: Analyst Rohit Krishnan pushed back on X

Source ([x-krishnanrohit](https://x.com/krishnanrohit/status/2128901221234933787)): "AFFILIATION NOTE (scan): Independent writer/analyst (@krishnanrohit); critical external commentary. … But I find the first part and the second part of this tweet to be incongruous."

```python
def check(ctx):
    return ctx.require('krishnanrohit', r'Independent writer/analyst \(@krishnanrohit\); critical external commentary', r'I find the first part and the second part of this tweet to be incongruous')
```

### PASS · e33-stanford-release (attribution, Atlantic-CC)
> Claim: a Stanford-led team released a preprint and open codebase

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-05/audit/sources/2026-12-05/scan-framing.txt)): "STORY: Stanford-led researchers release Atlantic-CC, a 17.1T-token model-curated Common Crawl dataset … framing (arXiv): Author-reported arXiv preprint evaluating GC-LLM and GC-Cascade across 157M, 1B, and 2.9B pretraining runs; not independently peer-reviewed or replicated. … framing (GitHub (marin-community)): Author-published open-source reproduction repository (Apache-2.0 code, OpenMDW 1.1 classifier weights) documenting corpus scale and pipeline stages."

```python
def check(ctx):
    return ctx.require('framing', r'Stanford-led researchers release Atlantic-CC', r'Author-reported arXiv preprint evaluating GC-LLM and GC-Cascade', r'Author-published open-source reproduction repository')
```

### PASS · e35-dataset-size-and-origin (number, Atlantic-CC)
> Claim: Their Atlantic-CC dataset packs seventeen point one trillion tokens curated from Common Crawl

Source ([primary-atlantic-cc-generative-curation](https://github.com/marin-community/atlantic-cc)): "Atlantic-CC is a 17.1T-token open pretraining dataset built from Common Crawl with Generative Curation."

```python
def check(ctx):
    return ctx.require('atlantic', r'Atlantic-CC is a 17\.1T-token open pretraining dataset built from Common Crawl with Generative Curation')
```

### PASS · e36-common-crawl (attribution, Atlantic-CC)
> Claim: curated from Common Crawl

Source ([primary-atlantic-cc-generative-curation](https://github.com/marin-community/atlantic-cc)): "Atlantic-CC is a 17.1T-token open pretraining dataset built from Common Crawl with Generative Curation."

```python
def check(ctx):
    return ctx.require('atlantic', r'built from Common Crawl with Generative Curation')
```

### PASS · e41-evaluation-size (number, Atlantic-CC)
> Claim: models up to two point nine billion parameters

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-05/audit/sources/2026-12-05/scan-framing.txt)): "framing (arXiv): Author-reported arXiv preprint evaluating GC-LLM and GC-Cascade across 157M, 1B, and 2.9B pretraining runs; not independently peer-reviewed or replicated."

```python
def check(ctx):
    return ctx.require('framing', r'evaluating GC-LLM and GC-Cascade across 157M, 1B, and 2\.9B pretraining runs')
```

### PASS · e42-archive-file-count (number, Atlantic-CC)
> Claim: To scale across over eight million archive files

Source ([primary-atlantic-cc-generative-curation](https://github.com/marin-community/atlantic-cc)): "To scale this to all of Common Crawl, we distilled the LLM into a fast cascade of three classifiers and ran it over 8.58M WARCs"

```python
def check(ctx):
    q = ctx.find('atlantic', r'To scale this to all of Common Crawl, we distilled the LLM into a fast cascade of three classifiers\s+and\s+ran it over (?P<count>[\d.]+)M WARCs')
    if not q:
        return ctx.need('atlantic', None, 'Find the WARC count in the scale-up description.')
    n = re.search(r'over ([\d.]+)M WARCs', q, re.I)
    return ctx.ok('atlantic', q) if float(n.group(1)) > 8 else ctx.fail('atlantic', q, 'Archive count is not above eight million.')
```

### PASS · e44-cascade-stage-count (number, Atlantic-CC)
> Claim: three-stage cascade

Source ([primary-atlantic-cc-generative-curation](https://github.com/marin-community/atlantic-cc)): "To scale this to all of Common Crawl, we distilled the LLM into a fast cascade of three classifiers and"

```python
def check(ctx):
    return ctx.require('atlantic', r'distilled the LLM into a fast cascade of three classifiers')
```

### PASS · e48-cascade-run-sizes (number, Atlantic-CC)
> Claim: one billion and two point nine billion parameter runs

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-05/audit/sources/2026-12-05/scan-framing.txt)): "framing (arXiv): Author-reported arXiv preprint evaluating GC-LLM and GC-Cascade across 157M, 1B, and 2.9B pretraining runs; not independently peer-reviewed or replicated."

```python
def check(ctx):
    return ctx.require('framing', r'evaluating GC-LLM and GC-Cascade across 157M, 1B, and 2\.9B pretraining runs')
```

### PASS · e49-frontier-validation (qualifier, Atlantic-CC)
> Claim: Frontier-scale validation is still missing

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-05/audit/sources/2026-12-05/scan-framing.txt)): "framing (arXiv): Author-reported arXiv preprint evaluating GC-LLM and GC-Cascade across 157M, 1B, and 2.9B pretraining runs; not independently peer-reviewed or replicated."

Note: Limited to the validation documented in the scan.

```python
def check(ctx):
    return ctx.require('framing', r'evaluating GC-LLM and GC-Cascade across 157M, 1B, and 2\.9B pretraining runs; not independently peer-reviewed or replicated', note='Limited to the validation documented in the scan.')
```

### PASS · e53-continuous-from-scratch (qualifier, FLUNG 8B)
> Claim: a continuous language flow model trained from scratch on roughly one trillion open-source tokens

Source ([x-adnenabdessaied](https://x.com/adnenabdessaied/status/2128888838395461903)): "It is a continuous language flow model trained from scratch on ~1T open-source tokens."

```python
def check(ctx):
    return ctx.require('adnenabdessaied', r'It is a continuous language flow model trained from scratch on ~1T open-source tokens')
```

### PASS · e54-token-budget (number, FLUNG 8B)
> Claim: roughly one trillion open-source tokens

Source ([primary-bfl-flung-8b-language-flow](https://bfl.ai/research/flung)): "With this recipe, we train an 8B language flow model that we call FLUNG (FLUx + laNGuage) on roughly 1T tokens of open-source data."

```python
def check(ctx):
    return ctx.require('bfl', r'train an 8B language flow model.*on roughly 1T tokens of open-source data')
```

### PASS · e55-joint-denoising (comparison, FLUNG 8B)
> Claim: Instead of predicting one word at a time or initializing from an autoregressive model, FLUNG denoises blocks of one hundred twenty-eight tokens together

Source ([primary-bfl-flung-8b-language-flow](https://bfl.ai/research/flung)): "While autoregressive models emit one token per forward pass, discrete diffusion can emit several at once. … In contrast, FLUNG 8B is pre-trained without autoregressive initialization or an auxiliary autoregressive loss. … Text is generated semi-autoregressively in blocks of 128 tokens. … Within a block, all positions are denoised jointly, so the number of network forward passes per block sets the cost."

Note: The source compares tokens, not necessarily whole words, and describes generation, not every training stage.

```python
def check(ctx):
    return ctx.require('bfl', r'autoregressive models emit one token per forward pass', r'FLUNG 8B is pre-trained without autoregressive initialization', r'Text is generated semi-autoregressively in blocks of 128 tokens', r'Within a block, all positions are denoised jointly', note='The source compares tokens, not necessarily whole words, and describes generation, not every training stage.')
```

### PASS · e56-block-size (number, FLUNG 8B)
> Claim: blocks of one hundred twenty-eight tokens

Source ([primary-bfl-flung-8b-language-flow](https://bfl.ai/research/flung)): "FLUNG denoises blocks of 128 tokens and generates 2 tok/fwd at 64 steps per block and up to 6.5 tok/fwd at 32 steps with early stopping."

```python
def check(ctx):
    return ctx.require('bfl', r'FLUNG denoises blocks of 128 tokens')
```

### PASS · e57-noise-threshold (qualifier, FLUNG 8B)
> Claim: using a normalized embedding scale so training focuses where tokens become decodable

Source ([primary-bfl-flung-8b-language-flow](https://bfl.ai/research/flung)): "Unlike prior work, FLUNG keeps a learned embedding table but rescales every row to a fixed norm c: … The hard part of the task, where the readout has to combine partial evidence with the language prior, sits at and just above t*. … FLUNG therefore samples t from a logit-normal body centered there plus two thin uniform tails (s = 0.40, αhi = αlo = 0.05, thi = 0.55, tlo = 0.2) and moves the body with t* when c changes (Figure 6a)."

Note: Normalization fixes the scale; the noise schedule concentrates training near the boundary.

```python
def check(ctx):
    return ctx.require('bfl', r'FLUNG keeps a learned embedding table but rescales every row to a fixed norm', r'The hard part of the task, where the readout has to combine partial evidence with the language prior, sits at and just above', r'FLUNG therefore samples t from a logit-normal body centered there', note='Normalization fixes the scale; the noise schedule concentrates training near the boundary.')
```

### PASS · e58-flung-parameter-count (number, FLUNG 8B)
> Claim: At eight billion parameters

Source ([primary-bfl-flung-8b-language-flow](https://bfl.ai/research/flung)): "With this recipe, we train an 8B language flow model that we call FLUNG (FLUx + laNGuage) on roughly 1T tokens of open-source data."

Note: The architecture table gives 8B excluding embedding and head.

```python
def check(ctx):
    return ctx.require('bfl', r'train an 8B language flow model that we call FLUNG', note='The architecture table gives 8B excluding embedding and head.')
```

### PASS · e59-math-code-and-parallel (comparison, FLUNG 8B)
> Claim: it matches open discrete diffusion models on math and code while holding up better during parallel generation

Source ([primary-bfl-flung-8b-language-flow](https://bfl.ai/research/flung)): "As seen in Table 1, among open-source discrete diffusion models, FLUNG 8B matches or exceeds prior baselines across math, code, and instruction following. … Compared to the concurrent Sigma 8B5, our model tolerates more aggressive parallel decoding. … Trained under identical conditions at 1B, the flow model gives up much less quality than masked or uniform-noise discrete diffusion as decoding gets more parallel."

Note: The matched comparison with discrete diffusion is at 1B; the cited 8B parallel comparison is with Sigma. Math results are not uniformly at parity.

```python
def check(ctx):
    return ctx.require('bfl', r'FLUNG 8B matches or exceeds prior baselines across math, code, and instruction following', r'Compared to the concurrent Sigma 8B\d*, our model tolerates more aggressive parallel decoding', r'Trained under identical conditions at 1B, the flow model gives up much less quality than masked or uniform-noise discrete diffusion', note='The matched comparison with discrete diffusion is at 1B; the cited 8B parallel comparison is with Sigma. Math results are not uniformly at parity.')
```

### PASS · e60-tokens-per-pass (number, FLUNG 8B)
> Claim: emitting up to six point five tokens per forward pass with early stopping

Source ([primary-bfl-flung-8b-language-flow](https://bfl.ai/research/flung)): "FLUNG denoises blocks of 128 tokens and generates 2 tok/fwd at 64 steps per block and up to 6.5 tok/fwd at 32 steps with early stopping."

```python
def check(ctx):
    return ctx.require('bfl', r'up to 6\.5 tok/fwd at 32 steps with early stopping')
```

### PASS · e61-post-training-methods (qualifier, FLUNG 8B)
> Claim: supporting both preference optimization and online reinforcement learning

Source ([primary-bfl-flung-8b-language-flow](https://bfl.ai/research/flung)): "FLUNG post-trains the distilled model with reinforcement learning in two stages, using its cross-entropy energy in place of the intractable log-likelihood that DPO and GRPO rely on. … Instead, an online stage samples a group of rollouts per prompt after each gradient step and scores them with unit tests, reference answers, constraint checkers or an LLM judge. … Online RL improves on the offline stage on every metric: the code and math mean reaches 56.8, IFEval goes from 68.6 to 77.1, and both chat scores rise."

```python
def check(ctx):
    return ctx.require('bfl', r'FLUNG post-trains the distilled model with reinforcement learning in two stages.*DPO and GRPO', r'Instead, an online stage samples a group of rollouts per prompt', r'Online RL improves on the offline stage')
```

### PASS · e62-bfl-olmo-gap (attribution, FLUNG 8B)
> Claim: Black Forest Labs notes candidly that FLUNG still trails seven billion parameter autoregressive models like OLMo 3 trained on six times more data

Source ([primary-bfl-flung-8b-language-flow](https://bfl.ai/research/flung)): "Finally, compared to autoregressive baselines trained on much larger budgets such as OLMo 3 7B6, our model still trails behind on most benchmarks by a clear gap. … ModelTok.tok/fwdGSM8KMATHHumanEvalHumanEval+MBPPMBPP+IFEvalMT-BenchAutoregressiveLLaMA3 8B715T167.5*29.657.9*54.9*55.0*60.8*49.77.02*OLMo 3 7B66.1T192.6*87.383.5*80.5*68.6*60.285.68.14*Discrete diffusionLLaDA 8B22.3T179.1*31.940.9*36.0*41.0*50.5*62.25.81*LLaDA 1.5 8B42.3T179.9*42.641.5*37.8*40.8*49.5*66.26.01*iLLaDA 8B-thinking112T189.056.765.954.3*58.041.0*55.3*6.69*Dream 7B318.6T181.039.258.5*53.0*57.2*60.3*62.55.84*d1-LLaDA 8B82.3T282.140.2†37.8-44.7---STP 8B92.3T281.036.2†------ReFusion 7B1018T-80.246.468.9-61.6---FlowSigma 8B (8 / 4 steps)5≫2.3T2/3.689.2/68.1*68.8/32.3*75.0/63.4*72.4/61.0*58.9/49.9*63.3/56.3*45.2/33.1*4.69/2.30*FLUNG 8B (64 steps) / +ES1T2/4.888.9/87.951.0/50.571.7/70.767.1/65.757.7/56.562.7/60.876.3/76.05.78/5.68FLUNG 8B (32 steps) / +ES1T4/6.589.1/88.550.3/49.770.5/70.365.9/65.756.8/56.162.5/61.976.1/75.65.64/5.71Table 1: Post-trained models on zero-shot open-ended generative benchmarks (HE = HumanEval)."

Note: The comparison is about six times the estimated tokens seen during training, not necessarily six times as much unique data.

```python
def check(ctx):
    return ctx.require('bfl', r'compared to autoregressive baselines trained on much larger budgets such as OLMo 3 7B\d*, our model still trails behind on most benchmarks', r'OLMo 3 7B6\s*6\.1T\s*1(?=92\.6)', r'FLUNG 8B \(64 steps\) / \+ES\s*1T\s*2/4\.8', note='The comparison is about six times the estimated tokens seen during training, not necessarily six times as much unique data.')
```

### PASS · e63-olmo-gap-and-budget (comparison, FLUNG 8B)
> Claim: FLUNG still trails seven billion parameter autoregressive models like OLMo 3 trained on six times more data

Source ([primary-bfl-flung-8b-language-flow](https://bfl.ai/research/flung)): "Finally, compared to autoregressive baselines trained on much larger budgets such as OLMo 3 7B6, our model still trails behind on most benchmarks by a clear gap."

Note: Table 1 estimates 6.1T versus 1T tokens seen during training, about six times as many; the gap is on most benchmarks.

```python
def check(ctx):
    q = ctx.find('bfl', r'compared to autoregressive baselines trained on much larger budgets such as OLMo 3 7B\d*, our model still trails behind on most benchmarks')
    a = ctx.find('bfl', r'OLMo 3 7B6\s*6\.1T\s*1(?=92\.6)')
    b = ctx.find('bfl', r'FLUNG 8B \(64 steps\) / \+ES\s*1T\s*2/4\.8')
    if not (q and a and b):
        return ctx.need('bfl', q, 'Verify both table budgets and the benchmark comparison.')
    return ctx.ok('bfl', q, 'Table 1 estimates 6.1T versus 1T tokens seen during training, about six times as many; the gap is on most benchmarks.')
```

### PASS · e64-olmo-size (number, FLUNG 8B)
> Claim: seven billion parameter autoregressive models like OLMo 3

Source ([primary-bfl-flung-8b-language-flow](https://bfl.ai/research/flung)): "Finally, compared to autoregressive baselines trained on much larger budgets such as OLMo 3 7B6, our model still trails behind on most benchmarks by a clear gap."

```python
def check(ctx):
    return ctx.require('bfl', r'autoregressive baselines trained on much larger budgets such as OLMo 3 7B')
```

### PASS · e65-olmo-token-ratio (comparison, FLUNG 8B)
> Claim: trained on six times more data

Source ([primary-bfl-flung-8b-language-flow](https://bfl.ai/research/flung)): "ModelTok.tok/fwdGSM8KMATHHumanEvalHumanEval+MBPPMBPP+IFEvalMT-BenchAutoregressiveLLaMA3 8B715T167.5*29.657.9*54.9*55.0*60.8*49.77.02*OLMo 3 7B66.1T192.6*87.383.5*80.5*68.6*60.285.68.14*Discrete diffusionLLaDA 8B22.3T179.1*31.940.9*36.0*41.0*50.5*62.25.81*LLaDA 1.5 8B42.3T179.9*42.641.5*37.8*40.8*49.5*66.26.01*iLLaDA 8B-thinking112T189.056.765.954.3*58.041.0*55.3*6.69*Dream 7B318.6T181.039.258.5*53.0*57.2*60.3*62.55.84*d1-LLaDA 8B82.3T282.140.2†37.8-44.7---STP 8B92.3T281.036.2†------ReFusion 7B1018T-80.246.468.9-61.6---FlowSigma 8B (8 / 4 steps)5≫2.3T2/3.689.2/68.1*68.8/32.3*75.0/63.4*72.4/61.0*58.9/49.9*63.3/56.3*45.2/33.1*4.69/2.30*FLUNG 8B (64 steps) / +ES1T2/4.888.9/87.951.0/50.571.7/70.767.1/65.757.7/56.562.7/60.876.3/76.05.78/5.68FLUNG 8B (32 steps) / +ES1T4/6.589.1/88.550.3/49.770.5/70.365.9/65.756.8/56.162.5/61.976.1/75.65.64/5.71Table 1: Post-trained models on zero-shot open-ended generative benchmarks (HE = HumanEval)."

Note: 6.1T versus 1T estimated tokens seen during training rounds to six times as many.

```python
def check(ctx):
    a = ctx.find('bfl', r'OLMo 3 7B6\s*[\d.]+T\s*1(?=92\.6)')
    b = ctx.find('bfl', r'FLUNG 8B \(64 steps\) / \+ES\s*[\d.]+T\s*2/4\.8')
    if not (a and b):
        return ctx.need('bfl', a or b, 'Cannot recover both training token budgets from the table.')
    x = float(re.search(r'OLMo 3 7B6\s*([\d.]+)T', a, re.I).group(1))
    y = float(re.search(r'\+ES\s*([\d.]+)T', b, re.I).group(1))
    return ctx.ok('bfl', a, f'{x:g}T versus {y:g}T estimated tokens seen during training rounds to six times as many.') if y > 0 and 5.5 <= x/y < 6.5 else ctx.fail('bfl', a, f'{x:g}T versus {y:g}T does not round to six times as many.')
```

### PASS · oe1-anthropic-company-reported (objection, Anthropic disclosures)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-05/audit/sources/2026-12-05/scan-framing.txt)): "framing (Anthropic): Official Anthropic research article by Chief Science Officer Jared Kaplan sharing company-reported pretraining loss curves, internal AECI capability values, and automated alignment audit scores; authors explicitly label alignment comparisons preliminary and circumstantial."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'company-reported pretraining loss curves, internal AECI capability values, and automated alignment audit scores')
    p = r'\bcompany[- ]reported\b.{0,100}\b(?:Anthropic|Claude|AECI)\b|\b(?:Anthropic|McCandlish|Kaplan)\b.{0,80}\b(?:reported|disclosed|published|shared|released)\b.{0,100}\b(?:curves?|compute|FLOPs|capability index|audits?)\b'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Identify the measurements as Anthropic’s own reporting.')
```

### PASS · oe12-flung-autoregressive-gap (objection, FLUNG 8B)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-05/audit/sources/2026-12-05/scan-framing.txt)): "framing (Black Forest Labs): Official Black Forest Labs research post reporting matched 1B ablations and 8B benchmark tables; company-reported results with explicit acknowledgment of a remaining gap behind autoregressive baselines like OLMo 3 7B."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'remaining gap behind autoregressive baselines like OLMo 3 7B')
    p = r'\b(?:FLUNG|Black Forest Labs)\b[^.!?]{0,100}\b(?:trails?|lags?|behind|gap)\b[^.!?]{0,110}\b(?:autoregressive|OLMo 3)\b'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Carry the remaining gap to autoregressive baselines.')
```

### PASS · oe2-anthropic-preliminary (objection, Loss as a safety gate)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-05/audit/sources/2026-12-05/scan-framing.txt)): "framing (Anthropic): Official Anthropic research article by Chief Science Officer Jared Kaplan sharing company-reported pretraining loss curves, internal AECI capability values, and automated alignment audit scores; authors explicitly label alignment comparisons preliminary and circumstantial."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'alignment comparisons preliminary and circumstantial')
    p = r'\b(?:alignment|misalignment|audits?)\b[\s\S]{0,180}\b(?:preliminary|circumstantial|suggestive|not conclusive)\b|\b(?:preliminary|circumstantial|suggestive|not conclusive)\b[^.!?]{0,120}\b(?:alignment|misalignment|audits?)\b'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Qualify the alignment comparison as preliminary.')
```

### PASS · oe4-atlantic-preprint (objection, Atlantic-CC)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-05/audit/sources/2026-12-05/scan-framing.txt)): "framing (arXiv): Author-reported arXiv preprint evaluating GC-LLM and GC-Cascade across 157M, 1B, and 2.9B pretraining runs; not independently peer-reviewed or replicated."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Author-reported arXiv preprint evaluating GC-LLM and GC-Cascade')
    p = r'\b(?:Stanford-led|Atlantic-CC|Generative Curation)\b[^.!?]{0,130}\bpreprint\b|\bpreprint\b[^.!?]{0,130}\b(?:Stanford-led|Atlantic-CC|Generative Curation)\b'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Identify the Atlantic-CC paper as a preprint.')
```

### PASS · oe7-atlantic-evaluation-scope (objection, Atlantic-CC)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-05/audit/sources/2026-12-05/scan-framing.txt)): "framing (arXiv): Author-reported arXiv preprint evaluating GC-LLM and GC-Cascade across 157M, 1B, and 2.9B pretraining runs; not independently peer-reviewed or replicated."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'evaluating GC-LLM and GC-Cascade across 157M, 1B, and 2\.9B pretraining runs')
    p = r'\bfrontier[- ]scale validation (?:is still missing|remains missing|is lacking)\b|\b(?:evaluated|tested|models)\b[^.!?]{0,70}\bup to (?:2\.9|two point nine)\s*(?:billion|B)\b'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Keep the model-size ceiling or lack of frontier-scale validation explicit.')
```

## takeaways

### FAIL · ot3-atlantic-author-reported (objection, Atlantic-CC dataset)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-05/audit/sources/2026-12-05/scan-framing.txt)): "framing (arXiv): Author-reported arXiv preprint evaluating GC-LLM and GC-Cascade across 157M, 1B, and 2.9B pretraining runs; not independently peer-reviewed or replicated."

Note: Attribute the dataset findings to the authors or their preprint.

```python
def check(ctx):
    q = ctx.find('framing', r'Author-reported arXiv preprint evaluating GC-LLM and GC-Cascade')
    p = r'\b(?:Atlantic-CC|curation|cascade|preprint)\b[\s\S]{0,100}\b(?:authors?|researchers?|team)\b[^.!?]{0,70}\b(?:report(?:ed|s)?|found|measured)\b|\b(?:author[- ]reported|the preprint reports)\b[\s\S]{0,110}\b(?:Atlantic-CC|curation|cascade|tokens|bits per byte)\b'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Attribute the dataset findings to the authors or their preprint.')
```

### FAIL · ot5-atlantic-peer-review (objection, Atlantic-CC dataset)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-05/audit/sources/2026-12-05/scan-framing.txt)): "framing (arXiv): Author-reported arXiv preprint evaluating GC-LLM and GC-Cascade across 157M, 1B, and 2.9B pretraining runs; not independently peer-reviewed or replicated."

Note: Say explicitly that Atlantic-CC has not been peer reviewed.

```python
def check(ctx):
    q = ctx.find('framing', r'157M, 1B, and 2\.9B pretraining runs; not independently peer-reviewed or replicated')
    p = r'\b(?:Atlantic-CC|Stanford-led|curation cascade)\b[\s\S]{0,180}\b(?:not (?:yet |independently )?peer[- ]reviewed|awaits peer review|unreviewed)\b|\b(?:not (?:yet |independently )?peer[- ]reviewed|awaits peer review|unreviewed)\b[\s\S]{0,180}\b(?:Atlantic-CC|Stanford-led|curation cascade)\b'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Say explicitly that Atlantic-CC has not been peer reviewed.')
```

### FAIL · ot6-atlantic-replication (objection, Atlantic-CC dataset)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-05/audit/sources/2026-12-05/scan-framing.txt)): "framing (arXiv): Author-reported arXiv preprint evaluating GC-LLM and GC-Cascade across 157M, 1B, and 2.9B pretraining runs; not independently peer-reviewed or replicated."

Note: Carry the absence of independent replication.

```python
def check(ctx):
    q = ctx.find('framing', r'157M, 1B, and 2\.9B pretraining runs; not independently peer-reviewed or replicated')
    p = r'\b(?:Atlantic-CC|Stanford-led|curation cascade)\b[\s\S]{0,220}\b(?:not (?:yet )?independently replicated|no independent replication|not independently peer[- ]reviewed or replicated|awaits independent replication)\b|\b(?:not (?:yet )?independently replicated|no independent replication|not independently peer[- ]reviewed or replicated|awaits independent replication)\b[\s\S]{0,180}\b(?:Atlantic-CC|Stanford-led|curation cascade)\b'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Carry the absence of independent replication.')
```

### FAIL · t01-anthropic-report (attribution, Anthropic model scaling)
> Claim: Anthropic reported that most frontier Claude models this year used under 1e26 FLOPs

Source ([primary-anthropic-measuring-capabilities-pacing-](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier)): "To provide one datapoint, most of the Claude models Anthropic released this year, including ones that have pushed the frontier of capabilities, were trained with less compute than 1e26 FLOPs (the number of calculations in a training run)."

Note: Anthropic reported most releases overall, including some frontier-pushing models, not most of the frontier subset.

```python
def check(ctx):
    q = ctx.find('anthropic', r'most of the Claude models Anthropic released this year, including ones that have pushed the frontier of capabilities, were trained with less compute than 1e26 FLOPs')
    return ctx.fail('anthropic', q, 'Anthropic reported most releases overall, including some frontier-pushing models, not most of the frontier subset.') if q else ctx.need('anthropic', None, 'Verify the attribution and population together.')
```

### FAIL · t02-compute-cutoff-population (number, Anthropic model scaling)
> Claim: most frontier Claude models this year used under 1e26 FLOPs

Source ([primary-anthropic-measuring-capabilities-pacing-](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier)): "To provide one datapoint, most of the Claude models Anthropic released this year, including ones that have pushed the frontier of capabilities, were trained with less compute than 1e26 FLOPs (the number of calculations in a training run)."

Note: The threshold matches, but the denominator does not.

```python
def check(ctx):
    q = ctx.find('anthropic', r'most of the Claude models Anthropic released this year, including ones that have pushed the frontier of capabilities, were trained with less compute than 1e26 FLOPs')
    return ctx.fail('anthropic', q, 'The threshold matches, but the denominator does not.') if q else ctx.need('anthropic', None, 'Verify threshold and denominator.')
```

### FAIL · t03-frontier-subset (qualifier, Anthropic model scaling)
> Claim: most frontier Claude models this year

Source ([primary-anthropic-measuring-capabilities-pacing-](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier)): "To provide one datapoint, most of the Claude models Anthropic released this year, including ones that have pushed the frontier of capabilities, were trained with less compute than 1e26 FLOPs (the number of calculations in a training run)."

Note: Including frontier models does not establish most frontier models.

```python
def check(ctx):
    q = ctx.find('anthropic', r'most of the Claude models Anthropic released this year, including ones that have pushed the frontier of capabilities')
    return ctx.fail('anthropic', q, 'Including frontier models does not establish most frontier models.') if q else ctx.need('anthropic', None, 'Verify population qualifier.')
```

### NEEDS-HUMAN · t15-bpb-versus-baselines (comparison, Atlantic-CC dataset)
> Claim: trims best observed bits per byte by 5.3 to 9.1 percent beyond baselines

Note: no source sentence matches /(?=.*best observed bits per byte)(?=.*5\.3\s*%?\s*(?:[–-]|to)\s*9\.1\s*%)(?=.*baseline)(?=.*(?:lower|reduc|improv))/. The supplied source does not report this result or comparison baseline.

```python
def check(ctx):
    return ctx.require('atlantic', r'(?=.*best observed bits per byte)(?=.*5\.3\s*%?\s*(?:[–-]|to)\s*9\.1\s*%)(?=.*baseline)(?=.*(?:lower|reduc|improv))', note='The supplied source does not report this result or comparison baseline.')
```

### NEEDS-HUMAN · t16-bpb-range (number, Atlantic-CC dataset)
> Claim: 5.3 to 9.1 percent

Note: no source sentence matches /(?=.*(?:bits per byte|\bBPB\b))(?=.*\b5\.3\s*%?\s*(?:[–-]|to)\s*9\.1\s*%)/. 

```python
def check(ctx):
    return ctx.require('atlantic', r'(?=.*(?:bits per byte|\bBPB\b))(?=.*\b5\.3\s*%?\s*(?:[–-]|to)\s*9\.1\s*%)')
```

### NEEDS-HUMAN · t17-best-observed-qualifier (qualifier, Atlantic-CC dataset)
> Claim: best observed bits per byte

Note: no source sentence matches /best observed (?:bits per byte|BPB\b)/. 

```python
def check(ctx):
    return ctx.require('atlantic', r'best observed (?:bits per byte|BPB\b)')
```

### PASS · ot1-anthropic-company-reported (objection, Anthropic model scaling)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-05/audit/sources/2026-12-05/scan-framing.txt)): "framing (Anthropic): Official Anthropic research article by Chief Science Officer Jared Kaplan sharing company-reported pretraining loss curves, internal AECI capability values, and automated alignment audit scores; authors explicitly label alignment comparisons preliminary and circumstantial."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'company-reported pretraining loss curves, internal AECI capability values, and automated alignment audit scores')
    p = r'\bAnthropic\b[^.!?]{0,50}\b(?:reported|disclosed|published)\b[^.!?]{0,100}\b(?:Claude|compute|loss|audits?)\b|\bcompany[- ]reported\b[^.!?]{0,100}\b(?:Anthropic|Claude|AECI)\b'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Identify Anthropic as the source of its own measurements.')
```

### PASS · ot2-anthropic-preliminary (objection, Anthropic model scaling)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-05/audit/sources/2026-12-05/scan-framing.txt)): "framing (Anthropic): Official Anthropic research article by Chief Science Officer Jared Kaplan sharing company-reported pretraining loss curves, internal AECI capability values, and automated alignment audit scores; authors explicitly label alignment comparisons preliminary and circumstantial."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'alignment comparisons preliminary and circumstantial')
    p = r'\b(?:alignment|misalignment|audits?)\b[\s\S]{0,180}\b(?:preliminary|circumstantial|suggestive|not conclusive)\b|\b(?:preliminary|circumstantial|suggestive|not conclusive)\b[^.!?]{0,120}\b(?:alignment|misalignment|audits?)\b'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Qualify the alignment comparison as preliminary.')
```

### PASS · ot4-atlantic-preprint (objection, Atlantic-CC dataset)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-05/audit/sources/2026-12-05/scan-framing.txt)): "framing (arXiv): Author-reported arXiv preprint evaluating GC-LLM and GC-Cascade across 157M, 1B, and 2.9B pretraining runs; not independently peer-reviewed or replicated."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Author-reported arXiv preprint evaluating GC-LLM and GC-Cascade')
    p = r'\bpreprint\b[\s\S]{0,210}\b(?:Atlantic-CC|Stanford-led|curation cascade)\b|\b(?:Atlantic-CC|Stanford-led|curation cascade)\b[\s\S]{0,150}\bpreprint\b'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Identify the Atlantic-CC paper as a preprint.')
```

### PASS · ot7-atlantic-evaluation-scope (objection, Atlantic-CC dataset)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-05/audit/sources/2026-12-05/scan-framing.txt)): "framing (arXiv): Author-reported arXiv preprint evaluating GC-LLM and GC-Cascade across 157M, 1B, and 2.9B pretraining runs; not independently peer-reviewed or replicated."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'evaluating GC-LLM and GC-Cascade across 157M, 1B, and 2\.9B pretraining runs')
    p = r'\b(?:evaluated|tested)\b[^.!?]{0,70}\bup to 2\.9\s*(?:billion|B)\b|\bfrontier[- ]scale validation (?:remains missing|is still missing|is lacking)\b'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Keep the model-size ceiling or lack of frontier-scale validation explicit.')
```

### PASS · t04-loss-rl-attribution (attribution, Anthropic model scaling)
> Claim: argued pretraining loss misses reinforcement learning gains

Source ([primary-anthropic-measuring-capabilities-pacing-](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier)): "By Jared Kaplan, Co-founder and Chief Science Officer, Anthropic. … The arrival of large-scale RL brought large gains in capability, as measured on metrics like the Epoch Capabilities Index (ECI), but almost no change in loss."

```python
def check(ctx):
    return ctx.require('anthropic', r'By Jared Kaplan, Co-founder and Chief Science Officer, Anthropic', r'The arrival of large-scale RL brought large gains in capability.*but almost no change in loss')
```

### PASS · t05-rl-gains (opinion, Anthropic model scaling)
> Claim: pretraining loss misses reinforcement learning gains

Source ([primary-anthropic-measuring-capabilities-pacing-](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier)): "The most important of these is RL, now a crucial part of model training that can greatly increase what a model can do without changing its pretraining loss."

Note: Despite its label, this is a testable statement about what pretraining loss measures.

```python
def check(ctx):
    return ctx.require('anthropic', r'RL, now a crucial part of model training that can greatly increase what a model can do without changing its pretraining loss', note='Despite its label, this is a testable statement about what pretraining loss measures.')
```

### PASS · t06-audit-preliminary-attribution (attribution, Anthropic model scaling)
> Claim: it noted its own alignment audit linking larger base models to lower misalignment remains preliminary

Source ([primary-anthropic-measuring-capabilities-pacing-](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier)): "Larger models score as better alignedLower is better … Overall misaligned behavior in our automated audit, from the relevant system cards (lower is better). … This can only be suggestive evidence, though: the runs were not identical, and Fable 5.2 scores highest on evaluation awareness."

```python
def check(ctx):
    return ctx.require('anthropic', r'Larger models score as better aligned', r'Overall misaligned behavior in our automated audit', r'This can only be suggestive evidence, though: the runs were not identical')
```

### PASS · t07-internal-audit (attribution, Anthropic model scaling)
> Claim: its own alignment audit

Source ([primary-anthropic-measuring-capabilities-pacing-](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier)): "Overall misaligned behavior in our automated audit, from the relevant system cards (lower is better)."

```python
def check(ctx):
    return ctx.require('anthropic', r'Overall misaligned behavior in our automated audit, from the relevant system cards')
```

### PASS · t08-base-size-association (comparison, Anthropic model scaling)
> Claim: linking larger base models to lower misalignment

Source ([primary-anthropic-measuring-capabilities-pacing-](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier)): "Larger models score as better alignedLower is better … Overall misaligned behavior in our automated audit, from the relevant system cards (lower is better)."

```python
def check(ctx):
    return ctx.require('anthropic', r'Larger models score as better aligned', r'Overall misaligned behavior in our automated audit.*lower is better')
```

### PASS · t09-preliminary-evidence (qualifier, Anthropic model scaling)
> Claim: remains preliminary

Source ([primary-anthropic-measuring-capabilities-pacing-](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier)): "This can only be suggestive evidence, though: the runs were not identical, and Fable 5.2 scores highest on evaluation awareness. … All of the indications I've discussed here are thus preliminary and circumstantial."

```python
def check(ctx):
    return ctx.require('anthropic', r'This can only be suggestive evidence, though: the runs were not identical', r'All of the indications I[’\x27]ve discussed here are thus preliminary and circumstantial')
```

### PASS · t10-preprint-status (qualifier, Atlantic-CC dataset)
> Claim: In a preprint

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-05/audit/sources/2026-12-05/scan-framing.txt)): "framing (arXiv): Author-reported arXiv preprint evaluating GC-LLM and GC-Cascade across 157M, 1B, and 2.9B pretraining runs; not independently peer-reviewed or replicated."

```python
def check(ctx):
    return ctx.require('framing', r'Author-reported arXiv preprint evaluating GC-LLM and GC-Cascade')
```

### PASS · t11-evaluation-limit (qualifier, Atlantic-CC dataset)
> Claim: evaluated only on models up to 2.9 billion parameters

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-05/audit/sources/2026-12-05/scan-framing.txt)): "framing (arXiv): Author-reported arXiv preprint evaluating GC-LLM and GC-Cascade across 157M, 1B, and 2.9B pretraining runs; not independently peer-reviewed or replicated."

Note: Scope of the reported pretraining evaluations.

```python
def check(ctx):
    return ctx.require('framing', r'evaluating GC-LLM and GC-Cascade across 157M, 1B, and 2\.9B pretraining runs', note='Scope of the reported pretraining evaluations.')
```

### PASS · t12-parameter-ceiling (number, Atlantic-CC dataset)
> Claim: up to 2.9 billion parameters

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-05/audit/sources/2026-12-05/scan-framing.txt)): "framing (arXiv): Author-reported arXiv preprint evaluating GC-LLM and GC-Cascade across 157M, 1B, and 2.9B pretraining runs; not independently peer-reviewed or replicated."

```python
def check(ctx):
    return ctx.require('framing', r'evaluating GC-LLM and GC-Cascade across 157M, 1B, and 2\.9B pretraining runs')
```

### PASS · t13-dataset-builder-and-cascade (attribution, Atlantic-CC dataset)
> Claim: Stanford-led researchers built the 17.1-trillion-token Atlantic-CC dataset using a distilled curation cascade

Source ([primary-atlantic-cc-generative-curation](https://github.com/marin-community/atlantic-cc)): "To scale this to all of Common Crawl, we distilled the LLM into a fast cascade of three classifiers and"

Note: STORY: Stanford-led researchers release Atlantic-CC, a 17.1T-token model-curated Common Crawl dataset

```python
def check(ctx):
    q = ctx.find('framing', r'Stanford-led researchers release Atlantic-CC, a 17\.1T-token model-curated Common Crawl dataset')
    p = ctx.find('atlantic', r'distilled the LLM into a fast cascade of three classifiers')
    if q and p:
        return ctx.ok('atlantic', p, q)
    return ctx.need('atlantic', p, 'Require both Stanford-led attribution with corpus size and the documented distillation.')
```

### PASS · t14-dataset-size (number, Atlantic-CC dataset)
> Claim: 17.1-trillion-token Atlantic-CC dataset

Source ([primary-atlantic-cc-generative-curation](https://github.com/marin-community/atlantic-cc)): "Atlantic-CC is a 17.1T-token open pretraining dataset built from Common Crawl with Generative Curation."

```python
def check(ctx):
    return ctx.require('atlantic', r'Atlantic-CC is a 17\.1T-token open pretraining dataset')
```

### PASS · t18-frontier-validation (qualifier, Atlantic-CC dataset)
> Claim: frontier-scale validation remains missing

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-05/audit/sources/2026-12-05/scan-framing.txt)): "framing (arXiv): Author-reported arXiv preprint evaluating GC-LLM and GC-Cascade across 157M, 1B, and 2.9B pretraining runs; not independently peer-reviewed or replicated."

Note: Limited to the validation documented in the scan.

```python
def check(ctx):
    return ctx.require('framing', r'evaluating GC-LLM and GC-Cascade across 157M, 1B, and 2\.9B pretraining runs; not independently peer-reviewed or replicated', note='Limited to the validation documented in the scan.')
```

### PASS · tc01-citation (citation, takeaway 1)

Note: Takeaway 1 cites https://www.anthropic.com/research/measuring-capabilities-pacing-frontier, which is listed in the episode sources.json.

```python
def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 1 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 1 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))
```

### PASS · tc02-citation (citation, takeaway 2)

Note: Takeaway 2 cites https://arxiv.org/abs/2612.02061, which is listed in the episode sources.json.

```python
def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 2 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 2 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))
```
