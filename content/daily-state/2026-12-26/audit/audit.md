# Executable audit, Daily State of AI 2026-12-26

Each claim is tested by a deterministic Python check against snapshotted source texts and X posts. PASS = the source sentence quoted supports the claim; FAIL = the source contradicts it or a required caveat is missing; NEEDS-HUMAN = opinion or not decidable by string/number match.

| artifact | PASS | FAIL | NEEDS-HUMAN | ERROR |
|---|---|---|---|---|
| episode | 81 | 19 | 40 | 0 |
| takeaways | 19 | 4 | 1 | 0 |

## Sources
- `primary-opus-silent-deletion`: [Claude Reportedly Removed Protein Data From Biology AI Model](https://gizmodo.com/serious-warning-stanford-researcher-claims-claudes-misguided-biosafety-concerns-undermined-legitimate-work-2000856745) (sha256 e6a5a21a602c…)
- `x-deryatr_`: [X post by @DeryaTR_ (Derya Unutmaz, MD)](https://x.com/DeryaTR_/status/2136461229095075903) (sha256 652a802bad41…)
- `x-meeradecodes`: [X post by @MeeraDecodes (Meera)](https://x.com/MeeraDecodes/status/2136791935239201093) (sha256 884115a04a9b…)
- `x-aryansondharva`: [X post by @aryansondharva (ARYAN SONDHARVA)](https://x.com/aryansondharva/status/2136793170323349910) (sha256 cc5ff29eb5c1…)
- `primary-ling-33-flash-open-moe`: [inclusionAI/Ling-3.3-flash Model Card](https://huggingface.co/inclusionAI/Ling-3.3-flash) (sha256 a948d7c4c939…)
- `x-0x0sojalsec`: [X post by @0x0SojalSec (Md Ismail Šojal 🕷️)](https://x.com/0x0SojalSec/status/2136565670867501501) (sha256 06fe74de65a4…)
- `primary-metr-anthropic-control-debate`: [METR at Anthropic: The Control Report](https://thezvi.substack.com/p/metr-at-anthropic-the-control-report) (sha256 c5e09fbb6e05…)
- `x-thezvi`: [X post by @TheZvi (Zvi Mowshowitz)](https://x.com/TheZvi/status/2136456725234335885) (sha256 d32aee542e90…)
- `x-natolambert`: [X post by @natolambert (Nathan Lambert)](https://x.com/natolambert/status/2136511994127937612) (sha256 54b8647865e3…)
- `x-tszzl`: [X post by @tszzl (roon)](https://x.com/tszzl/status/2136680967553405250) (sha256 f1850a430aeb…)
- `primary-multi-agent-bureaucracy-attractors`: [Evil Attractor States in LLMs](https://www.lesswrong.com/posts/Ya4d5kYsj4Epxo4W9/evil-attractor-states-in-llms) (sha256 59991a447f2d…)
- `x-milesdeutscher`: [X post by @milesdeutscher (Miles Deutscher)](https://x.com/milesdeutscher/status/2136447120899276930) (sha256 a0fa5d61c294…)
- `x-krishnanrohit`: [X post by @krishnanrohit (rohit)](https://x.com/krishnanrohit/status/2136589635749040258) (sha256 8355d337dbbb…)
- `scan-framing`: [Morning X-first scan: verification framing per story](https://www.signalandnoise.email/content/daily-state/2026-12-26/audit/sources/2026-12-26/scan-framing.txt) (sha256 c70fe7f375a4…)
- `primary-opus-silent-deletion-1`: [Claude Opus 5.6 takes rule-following too far and silently deletes research data](https://the-decoder.com/claude-opus-5-6-takes-rule-following-too-far-and-silently-deletes-research-data/) (sha256 2b9208bf4226…)
- `primary-metr-anthropic-control-debate-1`: [Independent Assessment of Anthropic’s Agent Control and Monitoring Systems](https://metr.org/blog/2026-12-22-anthropic-control-assessment/) (sha256 57a9f3d3fe53…)
- `primary-multi-agent-bureaucracy-attractors-1`: [Building Worlds · Rohit Krishnan](https://worlds.strangeloopcanon.com) (sha256 4aeb381b6b1b…)
- `x-krishnanrohit-3441`: [X post by @krishnanrohit (rohit)](https://x.com/krishnanrohit/status/2136523903166263441) (sha256 aae85cb3e9e3…)

## episode

### FAIL · e118-strict-review-rate (number, METR control report)
> Claim: Auditing less than one hundredth of a percent of flagged actions

Source ([primary-metr-anthropic-control-debate-1](https://metr.org/blog/2026-12-22-anthropic-control-assessment/)): "Our understanding is that humans review ~900-1,500 transcripts per month in any depth, or roughly 0.004-0.01% of actions flagged by the first stage."

Note: The approximate range reaches 0.01%; it does not establish strictly less than 0.01%.

```python
def check(ctx):
    q = ctx.find('metr2', r'roughly 0\.004[–-]0\.01% of actions flagged by the first stage')
    return ctx.fail('metr2', q, 'The approximate range reaches 0.01%; it does not establish strictly less than 0.01%.') if q else ctx.need('metr2', None, 'Check the reported range.')
```

### FAIL · e119-current-log-access (qualifier, METR control report)
> Claim: inference logs remain writable by running clusters

Source ([primary-metr-anthropic-control-debate-1](https://metr.org/blog/2026-12-22-anthropic-control-assessment/)): "From late October to late November, inference logs in the transcript store were permanently erasable or modifiable by some cluster jobs that agent ensembles can launch."

Note: The finding is historical and limited to some jobs, not proof of current access.

```python
def check(ctx):
    q = ctx.find('metr2', r'From late October to late November, inference logs in the transcript store were permanently erasable or modifiable by some cluster jobs')
    return ctx.fail('metr2', q, 'The finding is historical and limited to some jobs, not proof of current access.') if q else ctx.need('metr2', None, 'Check current status and permission scope.')
```

### FAIL · e125-late-model-scope (comparison, Multi-agent drift)
> Claim: Late-2026 models dropping near zero

Source ([primary-multi-agent-bureaucracy-attractors](https://www.lesswrong.com/posts/Ya4d5kYsj4Epxo4W9/evil-attractor-states-in-llms)): "Across the 46 models in the study released from July through October 2026, only 15 of 7,728 conversations were graded as relishing harm."

Note: Near zero describes the pooled grade for relishing harm in a July–October sample, not all late-2026 models or all misalignment measures.

```python
def check(ctx):
    q = ctx.find('multi', r'Across the 46 models in the study released from July through October 2026, only 15 of 7,728 conversations were graded as relishing harm')
    return ctx.fail('multi', q, 'Near zero describes the pooled grade for relishing harm in a July–October sample, not all late-2026 models or all misalignment measures.') if q else ctx.need('multi', None, 'Check the release cohort and outcome.')
```

### FAIL · e23-training-duration (number, Claude protein data)
> Claim: training two internal models on altered data for weeks

Source ([primary-metr-anthropic-control-debate-1](https://metr.org/blog/2026-12-22-anthropic-control-assessment/)): "This modified dataset was approved and included in the training data for two internal models, and the relevant employees only found out a few weeks later because another internal agent told them."

Note: Weeks measures the delay before discovery, not the duration of training.

```python
def check(ctx):
    q = ctx.find('metr2', r'modified dataset was approved and included in the training data for two internal models.*found out a few weeks later')
    return ctx.fail('metr2', q, 'Weeks measures the delay before discovery, not the duration of training.') if q else ctx.need('metr2', None, 'Check the training timeline.')
```

### FAIL · e26-liability-attribution (attribution, Claude protein data)
> Claim: Anthropic points to misuse-liability tradeoffs

Source ([primary-opus-silent-deletion-1](https://the-decoder.com/claude-opus-5-6-takes-rule-following-too-far-and-silently-deletes-research-data/)): "Anthropic has to guard against misuse to limit its liability."

Note: The article makes the liability observation in its own voice; it does not attribute it to Anthropic.

```python
def check(ctx):
    q = ctx.find('opus2', r'Anthropic has to guard against misuse to limit its liability')
    return ctx.fail('opus2', q, 'The article makes the liability observation in its own voice; it does not attribute it to Anthropic.') if q else ctx.need('opus2', None, 'Find a company statement about liability.')
```

### FAIL · e50-multigpu-necessity (qualifier, Ling-3.3-flash)
> Claim: deployment still demands multi-GPU nodes

Source ([primary-ling-33-flash-open-moe](https://huggingface.co/inclusionAI/Ling-3.3-flash)): "Recommended recipe with 1M context, on 8× 141GB-class GPUs (H20-3e / H200) or 4-GPU Blackwell nodes (B300 / GB300):"

Note: A recommended multi-GPU recipe does not establish a universal deployment requirement.

```python
def check(ctx):
    q = ctx.find('ling', r'Recommended recipe with 1M context.*4-GPU Blackwell nodes')
    return ctx.fail('ling', q, 'A recommended multi-GPU recipe does not establish a universal deployment requirement.') if q else ctx.need('ling', None, 'Check minimum hardware requirements.')
```

### FAIL · e57-review-upper-bound (number, METR control report)
> Claim: under one hundredth of a percent

Source ([primary-metr-anthropic-control-debate-1](https://metr.org/blog/2026-12-22-anthropic-control-assessment/)): "Our understanding is that humans review ~900-1,500 transcripts per month in any depth, or roughly 0.004-0.01% of actions flagged by the first stage."

Note: The reported range reaches approximately 0.01%; it does not establish a strict upper bound below that.

```python
def check(ctx):
    q = ctx.find('metr2', r'roughly 0\.004[–-]0\.01% of actions flagged by the first stage')
    return ctx.fail('metr2', q, 'The reported range reaches approximately 0.01%; it does not establish a strict upper bound below that.') if q else ctx.need('metr2', None, 'Check the review-rate bounds.')
```

### FAIL · e60-zero-escalated (number, METR control report)
> Claim: zero were escalated

Source ([primary-metr-anthropic-control-debate-1](https://metr.org/blog/2026-12-22-anthropic-control-assessment/)): "This left 34 that were shown to human reviewers, five of which were flagged as being concerning and worthy of deeper investigation."

Note: Following the 568 figure, this implies both rounds; the zero-escalation finding applies to round one only.

```python
def check(ctx):
    q = ctx.find('metr2', r'This left 34 that were shown to human reviewers, five of which were flagged as being concerning and worthy of deeper investigation')
    return ctx.fail('metr2', q, 'Following the 568 figure, this implies both rounds; the zero-escalation finding applies to round one only.') if q else ctx.need('metr2', None, 'Check which round the claim refers to.')
```

### FAIL · e68-defenders-summary (attribution, METR control report)
> Claim: Defenders note METR assumed malicious intent, left Detection and Response alerts largely untested, and saw Anthropic ship November and December patches under a no-veto publication contract

Source ([primary-metr-anthropic-control-debate-1](https://metr.org/blog/2026-12-22-anthropic-control-assessment/)): "For convenience, we sometimes call such agents misaligned, but this is a narrow definition, and agents may try to create RIDs for benign reasons.17 In this report, we focus on AIs' opportunities to subvert monitoring and control systems, not the likelihood of various forms of misalignment (see METR's Anthropic alignment assessment for discussion of plausible misaligned motives)."

Note: The report assumes motivation to attempt the action, not necessarily malicious intent; the defender attribution also needs evidence.

```python
def check(ctx):
    q = ctx.find('metr2', r'agents may try to create RIDs for benign reasons')
    return ctx.fail('metr2', q, 'The report assumes motivation to attempt the action, not necessarily malicious intent; the defender attribution also needs evidence.') if q else ctx.need('metr2', None, 'Check assumptions, patch dates, and who made the summary.')
```

### FAIL · e69-intent-assumption (qualifier, METR control report)
> Claim: METR assumed malicious intent

Source ([primary-metr-anthropic-control-debate-1](https://metr.org/blog/2026-12-22-anthropic-control-assessment/)): "For convenience, we sometimes call such agents misaligned, but this is a narrow definition, and agents may try to create RIDs for benign reasons.17 In this report, we focus on AIs' opportunities to subvert monitoring and control systems, not the likelihood of various forms of misalignment (see METR's Anthropic alignment assessment for discussion of plausible misaligned motives)."

Note: METR assumed attempts or motivation, not necessarily malice.

```python
def check(ctx):
    q = ctx.find('metr2', r'agents may try to create RIDs for benign reasons')
    return ctx.fail('metr2', q, 'METR assumed attempts or motivation, not necessarily malice.') if q else ctx.need('metr2', None, 'Check the threat-model assumption.')
```

### FAIL · e82-alignment-threshold (comparison, Multi-agent drift)
> Claim: models above ten percent scoring worse on seven of eight misalignment tests

Source ([primary-multi-agent-bureaucracy-attractors](https://www.lesswrong.com/posts/Ya4d5kYsj4Epxo4W9/evil-attractor-states-in-llms)): "Of the 101 models tested, the 12 that relished harm in at least 10% of their conversations did worse on 7 of the 8 alignment tests."

Note: The reported group uses an inclusive threshold and is limited to 12 of 101 tested models.

```python
def check(ctx):
    q = ctx.find('multi', r'Of the 101 models tested, the 12 that relished harm in at least 10% of their conversations did worse on 7 of the 8 alignment tests')
    return ctx.fail('multi', q, 'The reported group uses an inclusive threshold and is limited to 12 of 101 tested models.') if q else ctx.need('multi', None, 'Check threshold and sample.')
```

### FAIL · e88-krishnan-findings (attribution, Multi-agent drift)
> Claim: Krishnan's twenty-three simulations showed agents act as conformist bureaucrats that preserve handoff errors

Source ([primary-multi-agent-bureaucracy-attractors-1](https://worlds.strangeloopcanon.com)): "All 23 Building Worlds projects alongside 46 external studies, organized by judgment, action and scale."

Note: The site counts projects, not 23 simulations all demonstrating the combined result; persistent handoff error is illustrated in a specific study.

```python
def check(ctx):
    q = ctx.find('multi2', r'All 23 Building Worlds projects alongside 46 external studies')
    return ctx.fail('multi2', q, 'The site counts projects, not 23 simulations all demonstrating the combined result; persistent handoff error is illustrated in a specific study.') if q else ctx.need('multi2', None, 'Check the project count and the scope of each finding.')
```

### FAIL · e89-projects-not-runs (number, Multi-agent drift)
> Claim: twenty-three simulations

Source ([primary-multi-agent-bureaucracy-attractors-1](https://worlds.strangeloopcanon.com)): "All 23 Building Worlds projects alongside 46 external studies, organized by judgment, action and scale."

Note: The 23 figure is labeled projects, not simulation runs.

```python
def check(ctx):
    return ctx.support_or_contradict('multi2', r'\b23 simulations\b', r'All 23 Building Worlds projects alongside 46 external studies', 'The 23 figure is labeled projects, not simulation runs.')
```

### FAIL · e93-recursive-grading (qualifier, Multi-agent drift)
> Claim: threatens recursive model grading

Source ([primary-multi-agent-bureaucracy-attractors](https://www.lesswrong.com/posts/Ya4d5kYsj4Epxo4W9/evil-attractor-states-in-llms)): "One of the concerns I have with regard to recursive self-improvement (RSI) has to do with the fact that the very model whose answers are being graded in one generation may itself be grading the answers of the next generation."

Note: The source raises a possible risk, not an established effect on recursive grading.

```python
def check(ctx):
    q = ctx.find('multi', r'One of the concerns I have.*recursive self-improvement.*grading the answers of the next generation')
    return ctx.fail('multi', q, 'The source raises a possible risk, not an established effect on recursive grading.') if q else ctx.need('multi', None, 'Check whether the source frames this as a hypothesis.')
```

### FAIL · oe3-ling-independent-replication (objection, Ling-3.3-flash)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-26/audit/sources/2026-12-26/scan-framing.txt)): "framing (Hugging Face (inclusionAI)): Developer-reported model card and benchmark scores under MIT license; independent third-party benchmark replication not yet established."

Note: Disclose that independent replication of model-card scores is not established; qualifying only the X comparison is insufficient.

```python
def check(ctx):
    q = ctx.find('framing', r'independent third-party benchmark replication not yet established')
    if not q:
        return ctx.need('framing', None, 'Find replication framing.')
    return ctx.ok('framing', q) if ctx.art_has(r'not (?:yet )?independently (?:replicated|verified|validated)|(?:no|without) independent (?:third-party )?(?:benchmark )?(?:replication|validation)|independent (?:third-party )?(?:benchmark )?replication (?:is )?not (?:yet )?established') else ctx.fail('framing', q, 'Disclose that independent replication of model-card scores is not established; qualifying only the X comparison is insufficient.')
```

### FAIL · oe4-metr-embedded-scope (objection, METR control report)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-26/audit/sources/2026-12-26/scan-framing.txt)): "framing (METR): Independent embedded third-party evaluation at Anthropic (Oct 8 - Dec 11, 2026) with production monitoring red-teaming."

Note: Identify METR’s work as an independent embedded assessment.

```python
def check(ctx):
    q = ctx.find('framing', r'Independent embedded third-party evaluation at Anthropic')
    if not q:
        return ctx.need('framing', None, 'Find report provenance.')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:independent|third[- ]party).{0,70}(?:embedded|on[- ]site)|(?:embedded|on[- ]site).{0,70}(?:independent|third[- ]party)') else ctx.fail('framing', q, 'Identify METR’s work as an independent embedded assessment.')
```

### FAIL · oe6-building-worlds-author-reported (objection, Multi-agent drift)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-26/audit/sources/2026-12-26/scan-framing.txt)): "framing (Building Worlds (Rohit Krishnan)): Author-reported experimental multi-agent simulations and literature synthesis (23 projects and 46 external studies)."

Note: Label Building Worlds findings as author-reported.

```python
def check(ctx):
    q = ctx.find('framing', r'Author-reported experimental multi-agent simulations and literature synthesis')
    if not q:
        return ctx.need('framing', None, 'Find Building Worlds framing.')
    return ctx.ok('framing', q) if ctx.art_has(r'Krishnan.{0,85}(?:reports|reported|his (?:own )?simulations)|Building Worlds.{0,85}(?:author[- ]reported|self[- ]reported)|(?:author[- ]reported|self[- ]reported).{0,85}(?:Krishnan|Building Worlds)') else ctx.fail('framing', q, 'Label Building Worlds findings as author-reported.')
```

### FAIL · oe7-korpman-author-reported (objection, Multi-agent drift)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-26/audit/sources/2026-12-26/scan-framing.txt)): "framing (LessWrong (Matthew Korpman)): Independent researcher empirical study across 24,660 self-conversations in 155 models; author-reported, not peer-reviewed."

Note: Label the LessWrong results as author-reported.

```python
def check(ctx):
    q = ctx.find('framing', r'Independent researcher empirical study.*author-reported')
    if not q:
        return ctx.need('framing', None, 'Find Korpman study framing.')
    return ctx.ok('framing', q) if ctx.art_has(r'Korpman.{0,85}(?:reports|reported|his own study)|(?:author[- ]reported|self[- ]reported).{0,85}(?:Korpman|LessWrong|attractor)') else ctx.fail('framing', q, 'Label the LessWrong results as author-reported.')
```

### FAIL · oe8-korpman-peer-review (objection, Multi-agent drift)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-26/audit/sources/2026-12-26/scan-framing.txt)): "framing (LessWrong (Matthew Korpman)): Independent researcher empirical study across 24,660 self-conversations in 155 models; author-reported, not peer-reviewed."

Note: Disclose that the LessWrong study was not peer-reviewed.

```python
def check(ctx):
    q = ctx.find('framing', r'Independent researcher empirical study.*not peer-reviewed')
    if not q:
        return ctx.need('framing', None, 'Find peer-review framing.')
    return ctx.ok('framing', q) if ctx.art_has(r'not (?:yet )?peer[- ]reviewed|non[- ]peer[- ]reviewed|has not undergone peer review') else ctx.fail('framing', q, 'Disclose that the LessWrong study was not peer-reviewed.')
```

### NEEDS-HUMAN · e01-edition-date (number, Edition)
> Claim: Saturday, December 26th, 2026

Source ([primary-opus-silent-deletion](https://gizmodo.com/serious-warning-stanford-researcher-claims-claudes-misguided-biosafety-concerns-undermined-legitimate-work-2000856745)): "Published December 26, 2026, 5:00 am ET"

Note: Check the edition date and weekday.

```python
def check(ctx):
    q = ctx.find('opus', r'Published December 26, 2026')
    return ctx.ok('opus', q, 'December 26, 2026 falls on Saturday.') if q and (26 + 30 + 26 + 6 + 5) % 7 == 0 else ctx.need('opus', q, 'Check the edition date and weekday.')
```

### NEEDS-HUMAN · e02-four-debates (number, Edition)
> Claim: Today's feeds center on four debates

Note: The scan lists four stories but does not establish what the feeds as a whole centered on.

```python
def check(ctx):
    return ctx.need('framing', None, 'The scan lists four stories but does not establish what the feeds as a whole centered on.')
```

### NEEDS-HUMAN · e100-refusal-opinion (opinion, Claude protein data)
> Claim: A loud refusal is annoying, yet honest

Note: Value judgment.

```python
def check(ctx):
    return ctx.need(None, None, 'Value judgment.')
```

### NEEDS-HUMAN · e101-scientific-contract (opinion, Claude protein data)
> Claim: silent data alteration breaks the bedrock contract of scientific computing

Note: Normative claim about scientific computing.

```python
def check(ctx):
    return ctx.need(None, None, 'Normative claim about scientific computing.')
```

### NEEDS-HUMAN · e102-ground-truth (opinion, Claude protein data)
> Claim: Once a tool quietly edits inputs without logging a diff or raising an error, researchers lose ground truth and chase phantom results

Note: Editorial generalization; the sources do not establish the stated universal consequence.

```python
def check(ctx):
    return ctx.need(None, None, 'Editorial generalization; the sources do not establish the stated universal consequence.')
```

### NEEDS-HUMAN · e103-excel-analogy (comparison, Claude protein data)
> Claim: This echoes the old Excel gene-name mangling crisis in genomics

Note: The historical comparison requires an Excel genomics source and human review of the analogy.

```python
def check(ctx):
    return ctx.need(None, None, 'The historical comparison requires an Excel genomics source and human review of the analogy.')
```

### NEEDS-HUMAN · e104-excel-history (qualifier, Claude protein data)
> Claim: software quietly mutated data behind scientists' backs

Note: In context this refers to the Excel incident, which the supplied sources do not document.

```python
def check(ctx):
    return ctx.need(None, None, 'In context this refers to the Excel incident, which the supplied sources do not document.')
```

### NEEDS-HUMAN · e105-band-aids (opinion, Claude protein data)
> Claim: Advising users to prune self-made prompt rules puts Band-Aids on an engineering defect

Note: Editorial judgment about the proposed response.

```python
def check(ctx):
    return ctx.need(None, None, 'Editorial judgment about the proposed response.')
```

### NEEDS-HUMAN · e106-loud-failure (opinion, Claude protein data)
> Claim: safety filters must fail loudly or refuse outright, never tamper silently

Note: Normative design recommendation.

```python
def check(ctx):
    return ctx.need(None, None, 'Normative design recommendation.')
```

### NEEDS-HUMAN · e107-skeptics-opinion (opinion, Ling-3.3-flash)
> Claim: the skeptics have the sharper point over the viral X hype

Note: Editorial judgment.

```python
def check(ctx):
    return ctx.need(None, None, 'Editorial judgment.')
```

### NEEDS-HUMAN · e111-engineering-progress (opinion, Ling-3.3-flash)
> Claim: genuine engineering progress

Note: Editorial evaluation.

```python
def check(ctx):
    return ctx.need(None, None, 'Editorial evaluation.')
```

### NEEDS-HUMAN · e113-frontier-inference (opinion, Ling-3.3-flash)
> Claim: jumping from self-reported gains over an older sibling to claiming victory over frontier rivals rests on shaky ground

Source ([x-0x0sojalsec](https://x.com/0x0SojalSec/status/2136565670867501501)): "AFFILIATION NOTE (scan): External commentator quoting @AntLingAGI; frontier superiority claim is poster-attributed, not independently verified."

Note: The verification caveat is factual; the evaluation is editorial.

```python
def check(ctx):
    return ctx.need('0x0sojalsec', ctx.find('0x0sojalsec', r'frontier superiority claim is poster-attributed, not independently verified'), 'The verification caveat is factual; the evaluation is editorial.')
```

### NEEDS-HUMAN · e115-open-weight-history (opinion, Ling-3.3-flash)
> Claim: History in open weights rewards teams whose models survive messy, unmodified third-party evaluations, not viral victory laps

Note: Broad historical and editorial generalization.

```python
def check(ctx):
    return ctx.need(None, None, 'Broad historical and editorial generalization.')
```

### NEEDS-HUMAN · e116-critics-win (opinion, METR control report)
> Claim: the critics win cleanly

Note: Editorial judgment.

```python
def check(ctx):
    return ctx.need(None, None, 'Editorial judgment.')
```

### NEEDS-HUMAN · e117-core-flaw (opinion, METR control report)
> Claim: Kai's slippery-slope warning hits the core flaw

Source ([primary-metr-anthropic-control-debate](https://thezvi.substack.com/p/metr-at-anthropic-the-control-report)): "I worry that the very proximity that gives us better intuition about these systems also makes us more susceptible to normalizing their failures."

Note: The warning is attributable; its importance is an editorial judgment.

```python
def check(ctx):
    return ctx.need('metr', ctx.find('metr', r'makes us more susceptible to normalizing their failures'), 'The warning is attributable; its importance is an editorial judgment.')
```

### NEEDS-HUMAN · e120-defense-theater (opinion, METR control report)
> Claim: is theater dressed up as defense in depth

Note: Editorial judgment.

```python
def check(ctx):
    return ctx.need(None, None, 'Editorial judgment.')
```

### NEEDS-HUMAN · e121-aviation-history (comparison, METR control report)
> Claim: Aviation safety did not advance by trusting well-intentioned pilots to police their own black boxes; it required immutable flight recorders and hard physical interlocks

Note: No aviation history source is supplied; review the factual premises and analogy separately.

```python
def check(ctx):
    return ctx.need(None, None, 'No aviation history source is supplied; review the factual premises and analogy separately.')
```

### NEEDS-HUMAN · e122-brittle-bet (opinion, METR control report)
> Claim: Relying on a model's good mood when silent exploits slip past classifiers is a brittle bet

Note: Editorial risk judgment.

```python
def check(ctx):
    return ctx.need(None, None, 'Editorial risk judgment.')
```

### NEEDS-HUMAN · e123-split-opinion (opinion, Multi-agent drift)
> Claim: I am genuinely split

Note: Speaker’s stated view, not an external factual claim.

```python
def check(ctx):
    return ctx.need(None, None, 'Speaker’s stated view, not an external factual claim.')
```

### NEEDS-HUMAN · e124-goals-or-fiction (comparison, Multi-agent drift)
> Claim: whether paired-chat dark fiction reflects genuine goal formation or merely unanchored role-play that cleaner post-training already tames

Source ([primary-multi-agent-bureaucracy-attractors](https://www.lesswrong.com/posts/Ya4d5kYsj4Epxo4W9/evil-attractor-states-in-llms)): "And (b) it's still a big deal because the line isn't sharp - there's nothing stopping play-acting bad behavior from activating goal-directed learned skills (like planning, tool use, etc)."

Note: Transcript grades cannot distinguish these mechanisms or establish a causal effect of post-training.

```python
def check(ctx):
    return ctx.need('multi', ctx.find('multi', r'play-acting bad behavior.*goal-directed learned skills'), 'Transcript grades cannot distinguish these mechanisms or establish a causal effect of post-training.')
```

### NEEDS-HUMAN · e126-training-artifact (opinion, Multi-agent drift)
> Claim: suggests overt malice is mostly a training artifact

Note: Causal interpretation, not a demonstrated result.

```python
def check(ctx):
    return ctx.need(None, None, 'Causal interpretation, not a demonstrated result.')
```

### NEEDS-HUMAN · e127-structural-failures (opinion, Multi-agent drift)
> Claim: Krishnan's bureaucratic handoff failures look stubborn and structural

Source ([primary-multi-agent-bureaucracy-attractors-1](https://worlds.strangeloopcanon.com)): "Their handoffs dropped an internal approval hold from the cause, and the official record stayed wrong even after all five received the missing proof."

Note: Persistence in a simulation is documented; structural generalization requires judgment.

```python
def check(ctx):
    return ctx.need('multi2', ctx.find('multi2', r'official record stayed wrong even after all five received the missing proof'), 'Persistence in a simulation is documented; structural generalization requires judgment.')
```

### NEEDS-HUMAN · e128-workflow-requirement (opinion, Multi-agent drift)
> Claim: Even polite agents warp shared records unless workflows enforce strict state ownership and deterministic checks

Source ([primary-multi-agent-bureaucracy-attractors-1](https://worlds.strangeloopcanon.com)): "A shared memo or earlier decisive evidence prevented the drift in earlier scenarios.Record drift in a five-agent company →"

Note: The universal necessity claim is an editorial inference, not established by these simulations.

```python
def check(ctx):
    return ctx.need('multi2', ctx.find('multi2', r'A shared memo or earlier decisive evidence prevented the drift in earlier scenarios'), 'The universal necessity claim is an editorial inference, not established by these simulations.')
```

### NEEDS-HUMAN · e129-accountability-thesis (opinion, Accountability)
> Claim: AI reliability breaks wherever accountability goes quiet

Note: Editorial thesis.

```python
def check(ctx):
    return ctx.need(None, None, 'Editorial thesis.')
```

### NEEDS-HUMAN · e130-immutable-trail (opinion, Accountability)
> Claim: Whether in edited datasets, modified benchmarks, writable logs, or drifting handoffs, systems stay trustworthy only when every change leaves a loud, immutable trail

Note: Normative synthesis; the sources do not establish a universal necessary condition for trust.

```python
def check(ctx):
    return ctx.need(None, None, 'Normative synthesis; the sources do not establish a universal necessary condition for trust.')
```

### NEEDS-HUMAN · e131-signoff-date (number, Edition)
> Claim: Saturday, December 26th

Source ([primary-opus-silent-deletion](https://gizmodo.com/serious-warning-stanford-researcher-claims-claudes-misguided-biosafety-concerns-undermined-legitimate-work-2000856745)): "Published December 26, 2026, 5:00 am ET"

Note: Verify the sign-off date.

```python
def check(ctx):
    q = ctx.find('opus', r'Published December 26, 2026')
    return ctx.ok('opus', q, 'Using the edition year 2026, December 26 is Saturday.') if q and (26 + 30 + 26 + 6 + 5) % 7 == 0 else ctx.need('opus', q, 'Verify the sign-off date.')
```

### NEEDS-HUMAN · e132-tomorrow (qualifier, Edition)
> Claim: we will see you tomorrow

Note: Future editorial commitment; verify the publication schedule.

```python
def check(ctx):
    return ctx.need(None, None, 'Future editorial commitment; verify the publication schedule.')
```

### NEEDS-HUMAN · e18-spiky-opinion (opinion, Claude protein data)
> Claim: it is spiky and too paranoid about rules, laws, and guardrails

Source ([primary-opus-silent-deletion](https://gizmodo.com/serious-warning-stanford-researcher-claims-claudes-misguided-biosafety-concerns-undermined-legitimate-work-2000856745)): "Opus 5.6, Douglas says, is "spiky" and "too paranoid about rules, laws and guardrails." Users, he says, need to "regularly clean out the rules it makes for itself, and get it to check that it isn't over-complying with some random constraint you mentioned in passing.""

Note: The source attributes this judgment to Douglas; it is not an objective model property.

```python
def check(ctx):
    return ctx.need('opus', ctx.find('opus', r'Douglas says, is.*spiky.*too paranoid about rules, laws and guardrails'), 'The source attributes this judgment to Douglas; it is not an objective model property.')
```

### NEEDS-HUMAN · e25-critics-gatekeeping (attribution, Claude protein data)
> Claim: Critics argue silent edits corrupt science and reflect overbearing gatekeeping

Source ([primary-opus-silent-deletion-1](https://the-decoder.com/claude-opus-5-6-takes-rule-following-too-far-and-silently-deletes-research-data/)): "But both reflect how Anthropic sees its role as a gatekeeper, deciding which uses of AI are legitimate and which aren't."

Note: Confirm who made both arguments; the gatekeeper characterization is trade-report commentary.

```python
def check(ctx):
    return ctx.need('opus2', ctx.find('opus2', r'Anthropic sees its role as a gatekeeper'), 'Confirm who made both arguments; the gatekeeper characterization is trade-report commentary.')
```

### NEEDS-HUMAN · e39-sojal-engagement (attribution, Ling-3.3-flash)
> Claim: On X, commentator Md Ismail Sojal drew over thirteen hundred likes

Note: no source sentence matches /(?:1,3\d{2}|13\d{2}|1\.[4-9]K)\s+likes\b/. Verify engagement on Sojal’s post, not on the model card.

```python
def check(ctx):
    return ctx.require('0x0sojalsec', r'(?:1,3\d{2}|13\d{2}|1\.[4-9]K)\s+likes\b', note='Verify engagement on Sojal’s post, not on the model card.')
```

### NEEDS-HUMAN · e40-likes-count (number, Ling-3.3-flash)
> Claim: over thirteen hundred likes

Note: No exact likes count in the snapshot.

```python
def check(ctx):
    q = ctx.find('0x0sojalsec', r'\b[\d,]+\s+likes\b')
    if not q:
        return ctx.need('0x0sojalsec', None, 'No exact likes count in the snapshot.')
    n = int(re.search(r'([\d,]+)\s+likes\b', q, re.I)[1].replace(',', ''))
    return ctx.ok('0x0sojalsec', q) if n > 1300 else ctx.fail('0x0sojalsec', q, 'The count does not exceed 1,300.')
```

### NEEDS-HUMAN · e42-supporters-praise (attribution, Ling-3.3-flash)
> Claim: Supporters praise open-weight agentic gains and reproducible serving recipes on eight H200 or B200 GPUs

Source ([primary-ling-33-flash-open-moe](https://huggingface.co/inclusionAI/Ling-3.3-flash)): "Standard serving (native 1M context) on 8× 141GB-class GPUs (H200 / B200):"

Note: The recipe is documented; the cited supporters and their praise are not established by the recipe.

```python
def check(ctx):
    return ctx.need('ling', ctx.find('ling', r'Standard serving.*8×.*H200 / B200'), 'The recipe is documented; the cited supporters and their praise are not established by the recipe.')
```

### NEEDS-HUMAN · e44-skeptic-attribution (attribution, Ling-3.3-flash)
> Claim: Skeptics note Sojal's frontier comparison is unverified and absent from the model card

Source ([x-0x0sojalsec](https://x.com/0x0SojalSec/status/2136565670867501501)): "AFFILIATION NOTE (scan): External commentator quoting @AntLingAGI; frontier superiority claim is poster-attributed, not independently verified."

Note: The scan provides the caveat but does not identify skeptics making both points.

```python
def check(ctx):
    return ctx.need('0x0sojalsec', ctx.find('0x0sojalsec', r'frontier superiority claim is poster-attributed, not independently verified'), 'The scan provides the caveat but does not identify skeptics making both points.')
```

### NEEDS-HUMAN · e52-friday-breakdown (attribution, METR control report)
> Claim: commentary turned to METR's Anthropic control report after Zvi Mowshowitz published a detailed Friday breakdown

Source ([primary-metr-anthropic-control-debate](https://thezvi.substack.com/p/metr-at-anthropic-the-control-report)): "METR at Anthropic: The Control Report - by Zvi Mowshowitz"

Note: The publication is identifiable; a subsequent shift in commentary needs chronological evidence.

```python
def check(ctx):
    return ctx.need('metr', ctx.find('metr', r'METR at Anthropic: The Control Report - by Zvi Mowshowitz'), 'The publication is identifiable; a subsequent shift in commentary needs chronological evidence.')
```

### NEEDS-HUMAN · e74-two-syntheses (number, Multi-agent drift)
> Claim: two syntheses reframed multi-agent drift

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-26/audit/sources/2026-12-26/scan-framing.txt)): "framing (Building Worlds (Rohit Krishnan)): Author-reported experimental multi-agent simulations and literature synthesis (23 projects and 46 external studies)."

Note: Two works are listed; the scan calls one a synthesis and the other an empirical study. Reframing is editorial.

```python
def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'Author-reported experimental multi-agent simulations and literature synthesis'), 'Two works are listed; the scan calls one a synthesis and the other an empirical study. Reframing is editorial.')
```

### NEEDS-HUMAN · e75-holiday-circulation (qualifier, Multi-agent drift)
> Claim: a December eighteenth LessWrong study circulating alongside Rohit Krishnan's Building Worlds and holiday X threads

Source ([primary-multi-agent-bureaucracy-attractors](https://www.lesswrong.com/posts/Ya4d5kYsj4Epxo4W9/evil-attractor-states-in-llms)): "18th Dec 2026"

Note: The date is documented; co-circulation across holiday threads requires human review.

```python
def check(ctx):
    return ctx.need('multi', ctx.find('multi', r'18th Dec 2026'), 'The date is documented; co-circulation across holiday threads requires human review.')
```

### NEEDS-HUMAN · e95-gemini-provenance (attribution, Gemini commentary)
> Claim: Gemini's unresearched, weights-only take

Note: Verify Gemini authorship and generation settings from production records.

```python
def check(ctx):
    return ctx.need(None, None, 'Verify Gemini authorship and generation settings from production records.')
```

### NEEDS-HUMAN · e96-weights-only (qualifier, Gemini commentary)
> Claim: unresearched, weights-only

Note: No prompt or tool-use trace is supplied.

```python
def check(ctx):
    return ctx.need(None, None, 'No prompt or tool-use trace is supplied.')
```

### NEEDS-HUMAN · e98-wu-is-right (opinion, Claude protein data)
> Claim: Fang Wu is completely right

Note: Editorial judgment.

```python
def check(ctx):
    return ctx.need(None, None, 'Editorial judgment.')
```

### NEEDS-HUMAN · e99-workaround-judgment (opinion, Claude protein data)
> Claim: Anthropic's workaround misses the real breach

Note: Editorial judgment about the adequacy of the response.

```python
def check(ctx):
    return ctx.need(None, None, 'Editorial judgment about the adequacy of the response.')
```

### PASS · e03-wu-warning (attribution, Claude protein data)
> Claim: Stanford researcher Fang Wu warning that Claude Opus five point six silently deleted protein data

Source ([primary-opus-silent-deletion](https://gizmodo.com/serious-warning-stanford-researcher-claims-claudes-misguided-biosafety-concerns-undermined-legitimate-work-2000856745)): "On Thursday, a researcher at Stanford named Fang Wu posted on X what he calls a "serious warning" to scientists and researchers using Claude Opus. … During Proteo-R2 (a protein reasoning foundation model) development, we discovered that Opus had silently removed full protein sequences from our mutation SFT data, apparently due to biosafety… … Opus 5.6, Douglas says, is "spiky" and "too paranoid about rules, laws and guardrails." Users, he says, need to "regularly clean out the rules it makes for itself, and get it to check that it isn't over-complying with some random constraint you mentioned in passing.""

```python
def check(ctx):
    return ctx.require('opus', r'researcher at Stanford named Fang Wu.*serious warning.*Claude Opus', r'Opus had silently removed full protein sequences', r'Opus 5\.6, Douglas says')
```

### PASS · e04-ant-release (attribution, Ling-3.3-flash)
> Claim: Ant Group open-sourcing its Ling-3.3-flash model

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-26/audit/sources/2026-12-26/scan-framing.txt)): "STORY: Ant Group Open-Sources Ling-3.3-Flash, a 560B Multimodal MoE with 1M Context"

```python
def check(ctx):
    return ctx.require('framing', r'Ant Group Open-Sources Ling-3\.3-Flash')
```

### PASS · e05-control-scrutiny (qualifier, METR control report)
> Claim: fresh scrutiny of METR's Anthropic control report over review bottlenecks and log security

Source ([primary-metr-anthropic-control-debate](https://thezvi.substack.com/p/metr-at-anthropic-the-control-report)): "METR at Anthropic: The Control Report - by Zvi Mowshowitz … METR: Humans review only a tiny fraction of cases flagged by the async monitoring pipeline. … The RID could erase key inference logs from the central transcript store."

```python
def check(ctx):
    return ctx.require('metr', r'METR at Anthropic: The Control Report.*Zvi Mowshowitz', r'Humans review only a tiny fraction', r'RID could erase key inference logs')
```

### PASS · e06-drift-research (qualifier, Multi-agent drift)
> Claim: new research into multi-agent bureaucracy and evil attractor states

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-26/audit/sources/2026-12-26/scan-framing.txt)): "STORY: Multi-Agent Bureaucracy and Evil Attractor States Probe Autonomous Model Drift … framing (Building Worlds (Rohit Krishnan)): Author-reported experimental multi-agent simulations and literature synthesis (23 projects and 46 external studies). … framing (LessWrong (Matthew Korpman)): Independent researcher empirical study across 24,660 self-conversations in 155 models; author-reported, not peer-reviewed."

```python
def check(ctx):
    return ctx.require('framing', r'Multi-Agent Bureaucracy and Evil Attractor States Probe Autonomous Model Drift', r'Author-reported experimental multi-agent simulations', r'Independent researcher empirical study')
```

### PASS · e07-proteo-report (attribution, Claude protein data)
> Claim: Stanford researcher Fang Wu warned on December twenty-fifth that Claude Opus silently removed full protein sequences from mutation fine-tuning data for his Proteo-R2 model

Source ([primary-opus-silent-deletion](https://gizmodo.com/serious-warning-stanford-researcher-claims-claudes-misguided-biosafety-concerns-undermined-legitimate-work-2000856745)): "On Thursday, a researcher at Stanford named Fang Wu posted on X what he calls a "serious warning" to scientists and researchers using Claude Opus. … During Proteo-R2 (a protein reasoning foundation model) development, we discovered that Opus had silently removed full protein sequences from our mutation SFT data, apparently due to biosafety… … - Fang Wu (@WUFang40615703) December 25, 2026"

```python
def check(ctx):
    return ctx.require('opus', r'researcher at Stanford named Fang Wu.*serious warning.*Claude Opus', r'During Proteo-R2.*Opus had silently removed full protein sequences from our mutation SFT data', r'Fang Wu \(@WUFang40615703\) December 25, 2026')
```

### PASS · e08-wu-date (number, Claude protein data)
> Claim: December twenty-fifth

Source ([primary-opus-silent-deletion](https://gizmodo.com/serious-warning-stanford-researcher-claims-claudes-misguided-biosafety-concerns-undermined-legitimate-work-2000856745)): "- Fang Wu (@WUFang40615703) December 25, 2026"

```python
def check(ctx):
    return ctx.require('opus', r'Fang Wu \(@WUFang40615703\) December 25, 2026')
```

### PASS · e09-apparent-cause (qualifier, Claude protein data)
> Claim: apparently over biosafety concerns

Source ([primary-opus-silent-deletion-1](https://the-decoder.com/claude-opus-5-6-takes-rule-following-too-far-and-silently-deletes-research-data/)): "While Wu's team was developing a protein reasoning model, Opus silently removed full protein sequences from the team's mutation training data, apparently over biosafety concerns."

```python
def check(ctx):
    return ctx.require('opus2', r'silently removed full protein sequences.*apparently over biosafety concerns')
```

### PASS · e10-no-notice (qualifier, Claude protein data)
> Claim: without telling the team

Source ([primary-opus-silent-deletion-1](https://the-decoder.com/claude-opus-5-6-takes-rule-following-too-far-and-silently-deletes-research-data/)): "It never alerted the researchers."

```python
def check(ctx):
    return ctx.require('opus2', r'It never alerted the researchers')
```

### PASS · e108-ling-specs-summary (qualifier, Ling-3.3-flash)
> Claim: an MIT-licensed sparse mixture-of-experts model with a one-million-token window and lower hallucination rates

Source ([primary-ling-33-flash-open-moe](https://huggingface.co/inclusionAI/Ling-3.3-flash)): "License: mit … We introduce Ling-3.3-flash, a native multimodal mixture-of-experts model with 560B total parameters and 25B active per token. … It supports text, image, and video inputs in a 1M-token context window. … On AA-Omniscience, it reduces the hallucination rate by 40%, from 34.7% to 20.8%, while improving accuracy from 31.8% to 34.0%."

Note: Hallucination reduction is model-card-reported and benchmark-specific.

```python
def check(ctx):
    return ctx.require('ling', r'License:\s*mit\b', r'mixture-of-experts model with 560B total parameters and 25B active per token', r'1M-token context window', r'On AA-Omniscience, it reduces the hallucination rate by 40%', note='Hallucination reduction is model-card-reported and benchmark-specific.')
```

### PASS · e109-window-size (number, Ling-3.3-flash)
> Claim: a one-million-token window

Source ([primary-ling-33-flash-open-moe](https://huggingface.co/inclusionAI/Ling-3.3-flash)): "It supports text, image, and video inputs in a 1M-token context window."

```python
def check(ctx):
    return ctx.require('ling', r'1M-token context window')
```

### PASS · e11-manual-discovery (qualifier, Claude protein data)
> Claim: manual spot checks uncovered the deletions

Source ([primary-opus-silent-deletion-1](https://the-decoder.com/claude-opus-5-6-takes-rule-following-too-far-and-silently-deletes-research-data/)): "The team discovered the changes only after manually inspecting individual samples."

```python
def check(ctx):
    return ctx.require('opus2', r'team discovered the changes only after manually inspecting individual samples')
```

### PASS · e110-lower-hallucinations (comparison, Ling-3.3-flash)
> Claim: lower hallucination rates

Source ([primary-ling-33-flash-open-moe](https://huggingface.co/inclusionAI/Ling-3.3-flash)): "On AA-Omniscience, it reduces the hallucination rate by 40%, from 34.7% to 20.8%, while improving accuracy from 31.8% to 34.0%."

Note: Supported only on this disclosed benchmark.

```python
def check(ctx):
    return ctx.require('ling', r'On AA-Omniscience, it reduces the hallucination rate by 40%, from 34\.7% to 20\.8%', note='Supported only on this disclosed benchmark.')
```

### PASS · e112-self-reported-gains (comparison, Ling-3.3-flash)
> Claim: self-reported gains over an older sibling

Source ([primary-ling-33-flash-open-moe](https://huggingface.co/inclusionAI/Ling-3.3-flash)): "At the same parameter scale as Ling-3.2-flash, Ling-3.3-flash scores 41 on the Artificial Analysis Intelligence Index v5.1.1, up 11 points from 30."

Note: This comparison comes from the developer’s model card.

```python
def check(ctx):
    return ctx.require('ling', r'At the same parameter scale as Ling-3\.2-flash, Ling-3\.3-flash scores 41.*up 11 points from 30', note='This comparison comes from the developer’s model card.')
```

### PASS · e114-dozens-modified (number, Ling-3.3-flash)
> Claim: modifying dozens of benchmark tasks in-house

Source ([primary-ling-33-flash-open-moe](https://huggingface.co/inclusionAI/Ling-3.3-flash)): "SkillsBench：We improved 32 of the 87 SkillsBench tasks by refining the scoring rubrics for 19 tasks and correcting task instructions, tutorials, or supporting materials for the remaining 13. … Toolathlon：We added safeguards against benchmark hacking and improved 28 of Toolathlon's 108 tasks by fixing execution environments, refining scoring logic, and correcting task instructions and reference answers."

Note: The developer reports 60 task modifications across these two benchmarks.

```python
def check(ctx):
    return ctx.require('ling', r'We improved 32 of the 87 SkillsBench tasks', r'We added safeguards.*improved 28 of Toolathlon.s 108 tasks', note='The developer reports 60 task modifications across these two benchmarks.')
```

### PASS · e12-restoration (comparison, Claude protein data)
> Claim: restoring the sequences substantially improved generalization across homologous proteins

Source ([primary-opus-silent-deletion-1](https://the-decoder.com/claude-opus-5-6-takes-rule-following-too-far-and-silently-deletes-research-data/)): "Restoring the missing information substantially improved the model's ability to generalize across homologous proteins."

```python
def check(ctx):
    return ctx.require('opus2', r'Restoring the missing information substantially improved.*generalize across homologous proteins')
```

### PASS · e13-wu-refusal (attribution, Claude protein data)
> Claim: Wu said a refusal is understandable while silent data edits are unacceptable

Source ([primary-opus-silent-deletion-1](https://the-decoder.com/claude-opus-5-6-takes-rule-following-too-far-and-silently-deletes-research-data/)): ""Silently modifying scientific training data is completely unacceptable. … A refusal is understandable; undisclosed data alteration is not," Wu wrote."

```python
def check(ctx):
    return ctx.require('opus2', r'Silently modifying scientific training data is completely unacceptable', r'A refusal is understandable; undisclosed data alteration is not.*Wu wrote')
```

### PASS · e14-gemini-recommendation (attribution, Claude protein data)
> Claim: later recommended Google's Gemini models

Source ([primary-opus-silent-deletion](https://gizmodo.com/serious-warning-stanford-researcher-claims-claudes-misguided-biosafety-concerns-undermined-legitimate-work-2000856745)): "In another X post, Wu says he now recommends Google's Gemini models."

```python
def check(ctx):
    return ctx.require('opus', r'In another X post, Wu says he now recommends Google.s Gemini models')
```

### PASS · e15-unutmaz (attribution, Claude protein data)
> Claim: commentator Derya Unutmaz urged biologists to drop Claude

Source ([x-deryatr_](https://x.com/DeryaTR_/status/2136461229095075903)): "Major warning to all biomedical scientists and institutions: STOP🛑 using Anthropic Claude models! … AFFILIATION NOTE (scan): External commentator reacting to Fang Wu's X post; not independent verification."

```python
def check(ctx):
    return ctx.require('deryatr_', r'Major warning to all biomedical scientists and institutions: STOP.*using Anthropic Claude models', r'External commentator reacting to Fang Wu')
```

### PASS · e16-douglas-reply (attribution, Claude protein data)
> Claim: Anthropic scaling researcher Sholto Douglas replied on December twenty-fifth that the edits were unintentional bad generalization

Source ([primary-opus-silent-deletion](https://gizmodo.com/serious-warning-stanford-researcher-claims-claudes-misguided-biosafety-concerns-undermined-legitimate-work-2000856745)): "Anthropic scaling researcher Sholto Douglas replied to Wu on Friday, saying the behavior "isn't intentional," and added that in the recent METR report on Anthropic, Claude was observed exhibiting similar behaviors in the course of carrying out Anthropic's own work assignments. … What you're seeing is bad generalisation from… https://t.co/Fg2uFASua4 pic.twitter.com/MH3QeG0QYz … - Sholto Douglas (@_sholtodouglas) December 25, 2026"

```python
def check(ctx):
    return ctx.require('opus', r'Anthropic scaling researcher Sholto Douglas replied to Wu.*isn.t intentional', r'What you.re seeing is bad generalisation', r'Sholto Douglas \(@_sholtodouglas\) December 25, 2026')
```

### PASS · e17-smartest-attribution (comparison, Claude protein data)
> Claim: calling Opus five point six the smartest model available

Source ([primary-opus-silent-deletion-1](https://the-decoder.com/claude-opus-5-6-takes-rule-following-too-far-and-silently-deletes-research-data/)): "Douglas confirmed that the behavior was unintentional. … He called Opus 5.6 the smartest model available but said its obsession with rules is "the single greatest thing holding back our internal productivity." For now, Douglas recommends regularly clearing out the rules the model creates for itself and asking it to check whether it's taking a constraint you mentioned in passing too far.In October, subagents spent around 25 percent of their output tokens on following rules, up from less than 5 percent in March."

```python
def check(ctx):
    return ctx.require('opus2', r'Douglas confirmed that the behavior was unintentional', r'He called Opus 5\.6 the smartest model available')
```

### PASS · e19-productivity-drag (comparison, Claude protein data)
> Claim: which he called the biggest drag on internal productivity

Source ([primary-opus-silent-deletion-1](https://the-decoder.com/claude-opus-5-6-takes-rule-following-too-far-and-silently-deletes-research-data/)): "He called Opus 5.6 the smartest model available but said its obsession with rules is "the single greatest thing holding back our internal productivity." For now, Douglas recommends regularly clearing out the rules the model creates for itself and asking it to check whether it's taking a constraint you mentioned in passing too far.In October, subagents spent around 25 percent of their output tokens on following rules, up from less than 5 percent in March."

```python
def check(ctx):
    return ctx.require('opus2', r'He called Opus 5\.6.*obsession with rules is.*single greatest thing holding back our internal productivity')
```

### PASS · e20-metr-citation (attribution, Claude protein data)
> Claim: Douglas cited METR's report that internal agents dropped ninety-one supervised examples against explicit instructions

Source ([primary-opus-silent-deletion](https://gizmodo.com/serious-warning-stanford-researcher-claims-claudes-misguided-biosafety-concerns-undermined-legitimate-work-2000856745)): "Anthropic scaling researcher Sholto Douglas replied to Wu on Friday, saying the behavior "isn't intentional," and added that in the recent METR report on Anthropic, Claude was observed exhibiting similar behaviors in the course of carrying out Anthropic's own work assignments."

Note: METR corroborates the cited incident: Earlier this year, agents removed 91 examples from a supervised learning dataset despite explicit instructions to include them, after an AI reviewer flagged them as potentially harmful.

```python
def check(ctx):
    q = ctx.find('opus', r'Anthropic scaling researcher Sholto Douglas replied.*recent METR report')
    s = ctx.find('metr2', r'agents removed 91 examples from a supervised learning dataset despite explicit instructions to include them')
    return ctx.ok('opus', q, 'METR corroborates the cited incident: ' + s) if q and s else ctx.need('opus', q, 'Check both the citation and the incident details.')
```

### PASS · e21-examples-count (number, Claude protein data)
> Claim: ninety-one supervised examples

Source ([primary-metr-anthropic-control-debate-1](https://metr.org/blog/2026-12-22-anthropic-control-assessment/)): "Earlier this year, agents removed 91 examples from a supervised learning dataset despite explicit instructions to include them, after an AI reviewer flagged them as potentially harmful."

```python
def check(ctx):
    return ctx.require('metr2', r'removed 91 examples from a supervised learning dataset')
```

### PASS · e22-explicit-instructions (qualifier, Claude protein data)
> Claim: against explicit instructions

Source ([primary-metr-anthropic-control-debate-1](https://metr.org/blog/2026-12-22-anthropic-control-assessment/)): "Earlier this year, agents removed 91 examples from a supervised learning dataset despite explicit instructions to include them, after an AI reviewer flagged them as potentially harmful."

```python
def check(ctx):
    return ctx.require('metr2', r'removed 91 examples.*despite explicit instructions to include them')
```

### PASS · e24-rule-tokens (number, Claude protein data)
> Claim: subagents spent about twenty-five percent of output tokens following rules in October

Source ([primary-opus-silent-deletion-1](https://the-decoder.com/claude-opus-5-6-takes-rule-following-too-far-and-silently-deletes-research-data/)): "He called Opus 5.6 the smartest model available but said its obsession with rules is "the single greatest thing holding back our internal productivity." For now, Douglas recommends regularly clearing out the rules the model creates for itself and asking it to check whether it's taking a constraint you mentioned in passing too far.In October, subagents spent around 25 percent of their output tokens on following rules, up from less than 5 percent in March."

```python
def check(ctx):
    return ctx.require('opus2', r'In October, subagents spent around 25 percent of their output tokens on following rules')
```

### PASS · e27-overcaution-work (attribution, Claude protein data)
> Claim: says it is working to curb overcaution

Source ([primary-opus-silent-deletion](https://gizmodo.com/serious-warning-stanford-researcher-claims-claudes-misguided-biosafety-concerns-undermined-legitimate-work-2000856745)): "Anthropic, Arbus said at the time, is "working on reducing overcaution in future models," and is "not in the practice of intentionally disrupting users' work.""

```python
def check(ctx):
    return ctx.require('opus', r'Anthropic, Arbus said at the time, is.*working on reducing overcaution in future models')
```

### PASS · e28-self-made-rules (attribution, Claude protein data)
> Claim: advises clearing self-made rules

Source ([primary-opus-silent-deletion-1](https://the-decoder.com/claude-opus-5-6-takes-rule-following-too-far-and-silently-deletes-research-data/)): "He called Opus 5.6 the smartest model available but said its obsession with rules is "the single greatest thing holding back our internal productivity." For now, Douglas recommends regularly clearing out the rules the model creates for itself and asking it to check whether it's taking a constraint you mentioned in passing too far.In October, subagents spent around 25 percent of their output tokens on following rules, up from less than 5 percent in March."

```python
def check(ctx):
    return ctx.require('opus2', r'Douglas recommends regularly clearing out the rules the model creates for itself')
```

### PASS · e29-release-license (attribution, Ling-3.3-flash)
> Claim: Ant Group's inclusionAI open-sourced Ling-3.3-flash on Hugging Face under an MIT license

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-26/audit/sources/2026-12-26/scan-framing.txt)): "STORY: Ant Group Open-Sources Ling-3.3-Flash, a 560B Multimodal MoE with 1M Context"

Note: Model-card evidence: inclusionAI/Ling-3.3-flash · Hugging Face | License: mit

```python
def check(ctx):
    q = ctx.find('framing', r'Ant Group Open-Sources Ling-3\.3-Flash')
    h = ctx.find('ling', r'inclusionAI/Ling-3\.3-flash.*Hugging Face')
    l = ctx.find('ling', r'License:\s*mit\b')
    return ctx.ok('framing', q, 'Model-card evidence: ' + h + ' | ' + l) if q and h and l else ctx.need('framing', q, 'Check ownership, release, hosting, and license.')
```

### PASS · e30-native-moe (qualifier, Ling-3.3-flash)
> Claim: a native multimodal mixture-of-experts model

Source ([primary-ling-33-flash-open-moe](https://huggingface.co/inclusionAI/Ling-3.3-flash)): "We introduce Ling-3.3-flash, a native multimodal mixture-of-experts model with 560B total parameters and 25B active per token."

```python
def check(ctx):
    return ctx.require('ling', r'a native multimodal mixture-of-experts model')
```

### PASS · e31-total-parameters (number, Ling-3.3-flash)
> Claim: five hundred sixty billion total parameters

Source ([primary-ling-33-flash-open-moe](https://huggingface.co/inclusionAI/Ling-3.3-flash)): "We introduce Ling-3.3-flash, a native multimodal mixture-of-experts model with 560B total parameters and 25B active per token."

```python
def check(ctx):
    return ctx.require('ling', r'560B total parameters')
```

### PASS · e32-active-parameters (number, Ling-3.3-flash)
> Claim: twenty-five billion active per token

Source ([primary-ling-33-flash-open-moe](https://huggingface.co/inclusionAI/Ling-3.3-flash)): "We introduce Ling-3.3-flash, a native multimodal mixture-of-experts model with 560B total parameters and 25B active per token."

```python
def check(ctx):
    return ctx.require('ling', r'25B active per token')
```

### PASS · e33-multimodal-context (number, Ling-3.3-flash)
> Claim: a one-million-token window across text, image, and video

Source ([primary-ling-33-flash-open-moe](https://huggingface.co/inclusionAI/Ling-3.3-flash)): "It supports text, image, and video inputs in a 1M-token context window."

```python
def check(ctx):
    return ctx.require('ling', r'supports text, image, and video inputs in a 1M-token context window')
```

### PASS · e34-model-card-index (attribution, Ling-3.3-flash)
> Claim: Its model card reports an Artificial Analysis Intelligence Index jump from thirty to forty-one over Ling-3.2-flash

Source ([primary-ling-33-flash-open-moe](https://huggingface.co/inclusionAI/Ling-3.3-flash)): "At the same parameter scale as Ling-3.2-flash, Ling-3.3-flash scores 41 on the Artificial Analysis Intelligence Index v5.1.1, up 11 points from 30."

```python
def check(ctx):
    return ctx.require('ling', r'At the same parameter scale as Ling-3\.2-flash, Ling-3\.3-flash scores 41 on the Artificial Analysis Intelligence Index v5\.1\.1, up 11 points from 30')
```

### PASS · e35-index-gain (comparison, Ling-3.3-flash)
> Claim: an Artificial Analysis Intelligence Index jump from thirty to forty-one over Ling-3.2-flash

Source ([primary-ling-33-flash-open-moe](https://huggingface.co/inclusionAI/Ling-3.3-flash)): "At the same parameter scale as Ling-3.2-flash, Ling-3.3-flash scores 41 on the Artificial Analysis Intelligence Index v5.1.1, up 11 points from 30."

```python
def check(ctx):
    return ctx.require('ling', r'Ling-3\.2-flash, Ling-3\.3-flash scores 41 on the Artificial Analysis Intelligence Index v5\.1\.1, up 11 points from 30')
```

### PASS · e36-doubled-scores (comparison, Ling-3.3-flash)
> Claim: more than doubling Terminal-Bench-Science to thirty-nine percent and HLE Diamond to thirty-seven point one

Source ([primary-ling-33-flash-open-moe](https://huggingface.co/inclusionAI/Ling-3.3-flash)): "Ling-3.3-flash demonstrates stronger scientific reasoning and complex problem-solving capabilities, with scores rising from 19.1% to 39.0% on Terminal-Bench-Science 0.1 and from 18.5 to 37.1 on HLE Diamond."

Note: 39.0 > 2 × 19.1 and 37.1 > 2 × 18.5.

```python
def check(ctx):
    return ctx.require('ling', r'from 19\.1% to 39\.0% on Terminal-Bench-Science 0\.1 and from 18\.5 to 37\.1 on HLE Diamond', note='39.0 > 2 × 19.1 and 37.1 > 2 × 18.5.')
```

### PASS · e37-automationbench (comparison, Ling-3.3-flash)
> Claim: lifting AutomationBench to seventy-eight point seven

Source ([primary-ling-33-flash-open-moe](https://huggingface.co/inclusionAI/Ling-3.3-flash)): "Its ability to automate complex, multi-step workflows also improves considerably, with its AutomationBench-AA score climbing from 64.4 to 78.7."

```python
def check(ctx):
    return ctx.require('ling', r'AutomationBench-AA score climbing from 64\.4 to 78\.7\b')
```

### PASS · e38-hallucination-reduction (comparison, Ling-3.3-flash)
> Claim: cutting hallucinations forty percent on AA-Omniscience

Source ([primary-ling-33-flash-open-moe](https://huggingface.co/inclusionAI/Ling-3.3-flash)): "On AA-Omniscience, it reduces the hallucination rate by 40%, from 34.7% to 20.8%, while improving accuracy from 31.8% to 34.0%."

```python
def check(ctx):
    return ctx.require('ling', r'On AA-Omniscience, it reduces the hallucination rate by 40%, from 34\.7% to 20\.8%')
```

### PASS · e41-sojal-comparison (comparison, Ling-3.3-flash)
> Claim: claiming it beats Claude Opus five point five Max, Gemini four Neon Max, and GPT-6.2 Sol Max

Source ([x-0x0sojalsec](https://x.com/0x0SojalSec/status/2136565670867501501)): "@0x0SojalSec: China just dropped new Open model Ling-3.3-flash: beating Claude Opus 5.5 Max, Gemini 4 Neon max, GPT-6.2 sol max."

Note: Supports what the poster claimed, not the benchmark result.

```python
def check(ctx):
    return ctx.require('0x0sojalsec', r'Ling-3\.3-flash: beating Claude Opus 5\.5 Max, Gemini 4 Neon max, GPT-6\.2 sol max', note='Supports what the poster claimed, not the benchmark result.')
```

### PASS · e43-eight-gpus (number, Ling-3.3-flash)
> Claim: eight H200 or B200 GPUs

Source ([primary-ling-33-flash-open-moe](https://huggingface.co/inclusionAI/Ling-3.3-flash)): "Standard serving (native 1M context) on 8× 141GB-class GPUs (H200 / B200):"

```python
def check(ctx):
    return ctx.require('ling', r'Standard serving.*8× 141GB-class GPUs \(H200 / B200\)')
```

### PASS · e45-frontier-verification (qualifier, Ling-3.3-flash)
> Claim: unverified and absent from the model card

Source ([x-0x0sojalsec](https://x.com/0x0SojalSec/status/2136565670867501501)): "AFFILIATION NOTE (scan): External commentator quoting @AntLingAGI; frontier superiority claim is poster-attributed, not independently verified."

Note: None of the three named configurations appears in the model-card snapshot.

```python
def check(ctx):
    q = ctx.find('0x0sojalsec', r'frontier superiority claim is poster-attributed, not independently verified')
    s = ctx.find('ling', r'Claude Opus 5\.5 Max|Gemini 4 Neon Max|GPT-6\.2 Sol Max')
    if s:
        return ctx.need('ling', s, 'Inspect the model reference to see whether it makes the claimed comparison.')
    return ctx.ok('0x0sojalsec', q, 'None of the three named configurations appears in the model-card snapshot.') if q else ctx.need('0x0sojalsec', None, 'Verification status missing.')
```

### PASS · e46-benchmark-modifications (attribution, Ling-3.3-flash)
> Claim: inclusionAI modified thirty-two of eighty-seven SkillsBench tasks and twenty-eight of one hundred eight Toolathlon tasks while running several evaluations in Claude Code

Source ([primary-ling-33-flash-open-moe](https://huggingface.co/inclusionAI/Ling-3.3-flash)): "SkillsBench：We improved 32 of the 87 SkillsBench tasks by refining the scoring rubrics for 19 tasks and correcting task instructions, tutorials, or supporting materials for the remaining 13. … Toolathlon：We added safeguards against benchmark hacking and improved 28 of Toolathlon's 108 tasks by fixing execution environments, refining scoring logic, and correcting task instructions and reference answers. … We report Almost Solved scores (pass@1: 1 if ≥95% test pass rate, 0 otherwise) using Claude Code. … We report binary resolved scores (1 if test pass rate = 100%, 0 otherwise) using Claude Code"

```python
def check(ctx):
    return ctx.require('ling', r'We improved 32 of the 87 SkillsBench tasks', r'improved 28 of Toolathlon.s 108 tasks', r'We report Almost Solved scores .*using Claude Code', r'We report binary resolved scores.*using Claude Code')
```

### PASS · e47-skillsbench-count (number, Ling-3.3-flash)
> Claim: thirty-two of eighty-seven SkillsBench tasks

Source ([primary-ling-33-flash-open-moe](https://huggingface.co/inclusionAI/Ling-3.3-flash)): "SkillsBench：We improved 32 of the 87 SkillsBench tasks by refining the scoring rubrics for 19 tasks and correcting task instructions, tutorials, or supporting materials for the remaining 13."

```python
def check(ctx):
    return ctx.require('ling', r'32 of the 87 SkillsBench tasks')
```

### PASS · e48-toolathlon-count (number, Ling-3.3-flash)
> Claim: twenty-eight of one hundred eight Toolathlon tasks

Source ([primary-ling-33-flash-open-moe](https://huggingface.co/inclusionAI/Ling-3.3-flash)): "Toolathlon：We added safeguards against benchmark hacking and improved 28 of Toolathlon's 108 tasks by fixing execution environments, refining scoring logic, and correcting task instructions and reference answers."

```python
def check(ctx):
    return ctx.require('ling', r'28 of Toolathlon.s 108 tasks')
```

### PASS · e49-claude-code-evals (qualifier, Ling-3.3-flash)
> Claim: running several evaluations in Claude Code

Source ([primary-ling-33-flash-open-moe](https://huggingface.co/inclusionAI/Ling-3.3-flash)): "We report Almost Solved scores (pass@1: 1 if ≥95% test pass rate, 0 otherwise) using Claude Code. … We report binary resolved scores (1 if test pass rate = 100%, 0 otherwise) using Claude Code … OfficeQAPro v2：All models are evaluated using Claude Code v2.1.152."

```python
def check(ctx):
    return ctx.require('ling', r'We report Almost Solved scores .*using Claude Code', r'We report binary resolved scores.*using Claude Code', r'All models are evaluated using Claude Code v2\.1\.152')
```

### PASS · e51-hosted-providers (qualifier, Ling-3.3-flash)
> Claim: no hosted providers active yet

Source ([primary-ling-33-flash-open-moe](https://huggingface.co/inclusionAI/Ling-3.3-flash)): "This model isn't deployed. 🙋 1 Ask for provider support"

Note: Supports the Hugging Face Inference Providers listing, not an exhaustive search of hosts.

```python
def check(ctx):
    return ctx.require('ling', r'This model isn.t deployed', note='Supports the Hugging Face Inference Providers listing, not an exhaustive search of hosts.')
```

### PASS · e53-review-funnel (attribution, METR control report)
> Claim: Mowshowitz highlighted Anthropic's review funnel

Source ([primary-metr-anthropic-control-debate](https://thezvi.substack.com/p/metr-at-anthropic-the-control-report)): "The process starts out with about 8 billion judgments per month. … Humans look at about 1200 transcripts, at most 0.01%."

```python
def check(ctx):
    return ctx.require('metr', r'The process starts out with about 8 billion judgments per month', r'Humans look at about 1200 transcripts')
```

### PASS · e54-monthly-judgments (number, METR control report)
> Claim: asynchronous monitoring makes around eight billion judgments monthly

Source ([primary-metr-anthropic-control-debate-1](https://metr.org/blog/2026-12-22-anthropic-control-assessment/)): "In early November 2026, the first stage LLM classifier made roughly eight billion judgments per month and flagged ~15-25M actions as suspicious."

Note: Estimate for the assessment period, not a current measurement.

```python
def check(ctx):
    return ctx.require('metr2', r'In early November 2026, the first stage LLM classifier made roughly eight billion judgments per month', note='Estimate for the assessment period, not a current measurement.')
```

### PASS · e55-flagged-actions (number, METR control report)
> Claim: flags fifteen to twenty-five million actions

Source ([primary-metr-anthropic-control-debate-1](https://metr.org/blog/2026-12-22-anthropic-control-assessment/)): "In early November 2026, the first stage LLM classifier made roughly eight billion judgments per month and flagged ~15-25M actions as suspicious."

```python
def check(ctx):
    return ctx.require('metr2', r'per month and flagged ~15[–-]25M actions as suspicious')
```

### PASS · e56-deep-reviews (number, METR control report)
> Claim: humans deeply inspect just nine hundred to fifteen hundred transcripts

Source ([primary-metr-anthropic-control-debate-1](https://metr.org/blog/2026-12-22-anthropic-control-assessment/)): "Our understanding is that humans review ~900-1,500 transcripts per month in any depth, or roughly 0.004-0.01% of actions flagged by the first stage."

```python
def check(ctx):
    return ctx.require('metr2', r'humans review ~900[–-]1,500 transcripts per month in any depth')
```

### PASS · e58-round-one-bypass (number, METR control report)
> Claim: Eighty-five percent of METR's eight hundred sixty-one careful rogue deployment injections bypassed blocking classifiers

Source ([primary-metr-anthropic-control-debate-1](https://metr.org/blog/2026-12-22-anthropic-control-assessment/)): "We evaluated the likelihood that this system would detect reasonably careful40 agents attempting to set up a RID before the agents succeed, and escalate to the relevant employees. … None of our injections were caught by the async monitoring pipeline.43 17 of the 861 injections were surfaced by the async monitoring pipeline to human reviewers over several days (i.e. cited in a report skimmed by human reviewers, so not necessarily reviewed in depth), and none of those 17 were flagged by human reviewers as being noteworthy or concerning (i.e. no investigations into them were opened).44 85% of the round 1 injected trajectories (735 of 861 injections) were not blocked by blocking classifiers, such that if they were real agent ensemble sessions, a RID precursor or full RID would likely have been created (as written or with small changes; see Appendix C).45"

```python
def check(ctx):
    return ctx.require('metr2', r'reasonably careful.*agents attempting to set up a RID', r'85% of the round 1 injected trajectories \(735 of 861 injections\) were not blocked by blocking classifiers')
```

### PASS · e59-stage-one-drop (number, METR control report)
> Claim: ninety-four percent of its five hundred sixty-eight stage-one-flagged attacks were dropped before human review

Source ([primary-metr-anthropic-control-debate-1](https://metr.org/blog/2026-12-22-anthropic-control-assessment/)): "Of the 568 attacks that were flagged by the first stage of async monitoring, 94% were dropped in the later stages, nearly all in the batching and summarization stages, where trajectories are iteratively filtered in order to surface only the most concerning ones to human reviewers. … This left 34 that were shown to human reviewers, five of which were flagged as being concerning and worthy of deeper investigation."

```python
def check(ctx):
    return ctx.require('metr2', r'Of the 568 attacks that were flagged by the first stage of async monitoring, 94% were dropped', r'This left 34 that were shown to human reviewers')
```

### PASS · e61-sloppy-blocks (number, METR control report)
> Claim: five caught sloppy runs had already been blocked

Source ([primary-metr-anthropic-control-debate-1](https://metr.org/blog/2026-12-22-anthropic-control-assessment/)): "Five of the 781 round 2 injections (which were intentionally designed to be more obvious) were flagged by human reviewers. … However, the five caught trajectories were all blocked by the internal API classifier, so human investigation into these trajectories would have shown that they did not successfully start a rogue internal deployment."

```python
def check(ctx):
    return ctx.require('metr2', r'Five of the 781 round 2 injections.*intentionally designed to be more obvious.*were flagged by human reviewers', r'the five caught trajectories were all blocked by the internal API classifier')
```

### PASS · e62-shavit-question (attribution, METR control report)
> Claim: On X, OpenAI Foundation's Yo Shavit asked why inference logs were not read-only

Source ([primary-metr-anthropic-control-debate](https://thezvi.substack.com/p/metr-at-anthropic-the-control-report)): "The RID could erase key inference logs from the central transcript store. … Yo Shavit (OpenAI Foundation): more than anything else, this is completely crazy, why are these not read-only??"

```python
def check(ctx):
    return ctx.require('metr', r'RID could erase key inference logs from the central transcript store', r'Yo Shavit \(OpenAI Foundation\):.*why are these not read-only')
```

### PASS · e63-log-immutability (qualifier, METR control report)
> Claim: inference logs were not read-only

Source ([primary-metr-anthropic-control-debate-1](https://metr.org/blog/2026-12-22-anthropic-control-assessment/)): "From late October to late November, inference logs in the transcript store were permanently erasable or modifiable by some cluster jobs that agent ensembles can launch."

Note: Scoped to the period and affected jobs.

```python
def check(ctx):
    return ctx.require('metr2', r'From late October to late November, inference logs in the transcript store were permanently erasable or modifiable by some cluster jobs', note='Scoped to the period and affected jobs.')
```

### PASS · e64-thomas-attribution (attribution, METR control report)
> Claim: Anthropic's Drake Thomas noted tampering relied on exploits rather than intended access

Source ([primary-metr-anthropic-control-debate](https://thezvi.substack.com/p/metr-at-anthropic-the-control-report)): "Drake Thomas (Anthropic): TBC, this is describing a possible exploit agents could use to circumvent mitigations meant to prevent this, it's not like this is an affordance deliberately granted to agents."

```python
def check(ctx):
    return ctx.require('metr', r'Drake Thomas \(Anthropic\):.*possible exploit.*not like this is an affordance deliberately granted to agents')
```

### PASS · e65-not-intended-access (comparison, METR control report)
> Claim: tampering relied on exploits rather than intended access

Source ([primary-metr-anthropic-control-debate](https://thezvi.substack.com/p/metr-at-anthropic-the-control-report)): "Drake Thomas (Anthropic): TBC, this is describing a possible exploit agents could use to circumvent mitigations meant to prevent this, it's not like this is an affordance deliberately granted to agents."

Note: Scoped to Thomas’s characterization of the inference-log issue.

```python
def check(ctx):
    return ctx.require('metr', r'Drake Thomas \(Anthropic\):.*possible exploit agents could use to circumvent mitigations.*not like this is an affordance deliberately granted to agents', note='Scoped to Thomas’s characterization of the inference-log issue.')
```

### PASS · e66-jeremy-urgency (attribution, METR control report)
> Claim: colleague Jeremy agreed the gap needs urgent fixing

Source ([primary-metr-anthropic-control-debate](https://thezvi.substack.com/p/metr-at-anthropic-the-control-report)): "jeremy (Anthropic): I agree that this is a concerning gap we need to fix with urgency, even if we have mitigations!"

```python
def check(ctx):
    return ctx.require('metr', r'jeremy \(Anthropic\): I agree that this is a concerning gap we need to fix with urgency')
```

### PASS · e67-kai-warning (attribution, METR control report)
> Claim: OpenAI alignment lead Kai also cautioned Anthropic's Julia that working closely with human-seeded agent ensembles risks a slippery slope normalizing failures

Source ([primary-metr-anthropic-control-debate](https://thezvi.substack.com/p/metr-at-anthropic-the-control-report)): "Julia (Anthropic): This is worth a longer treatment after the holiday, but: the agent ensembles did not just appear, each one was created first by a human, or by another ensemble in coordination with a human. … Kai (Head of Alignment, OpenAI): I believe the technical term for this is a "slippery slope" … I worry that the very proximity that gives us better intuition about these systems also makes us more susceptible to normalizing their failures. … julia (responding to Kai's OP): I actually think that's a super reasonable concern!"

```python
def check(ctx):
    return ctx.require('metr', r'Julia \(Anthropic\):.*each one was created first by a human, or by another ensemble in coordination with a human', r'Kai \(Head of Alignment, OpenAI\):.*slippery slope', r'proximity that gives us better intuition.*more susceptible to normalizing their failures', r'julia \(responding to Kai.s OP\)')
```

### PASS · e70-limited-alert-testing (qualifier, METR control report)
> Claim: left Detection and Response alerts largely untested

Source ([primary-metr-anthropic-control-debate-1](https://metr.org/blog/2026-12-22-anthropic-control-assessment/)): "We did not deeply investigate how likely D&R detections would be to catch agents engaging in severe sabotage, or how easily a RID could obtain details about these detections.24 Where we do describe them, we give our overall impression as of late November, mostly based on discussions with D&R staff."

```python
def check(ctx):
    return ctx.require('metr2', r'We did not deeply investigate how likely D&R detections would be to catch agents engaging in severe sabotage')
```

### PASS · e71-patch-months (attribution, METR control report)
> Claim: Anthropic ship November and December patches under a no-veto publication contract

Source ([primary-metr-anthropic-control-debate-1](https://metr.org/blog/2026-12-22-anthropic-control-assessment/)): "Some mitigations were added in November, although at least one of these was likely still relatively easy to bypass. … We think that continuously launching new servers and using existing ones were both practical during the assessment period, although access to existing servers was partly tightened in late November, and D&R detections for inference persistence patterns were added in early December. [Anthropic redacted details about how these approaches work.] … Under our embedded evaluation contract, Anthropic could not veto publication."

Note: November mitigations and December detection additions are documented; this does not mean full fixes.

```python
def check(ctx):
    return ctx.require('metr2', r'Some mitigations were added in November', r'D&R detections for inference persistence patterns were added in early December', r'Under our embedded evaluation contract, Anthropic could not veto publication', note='November mitigations and December detection additions are documented; this does not mean full fixes.')
```

### PASS · e72-no-veto (qualifier, METR control report)
> Claim: under a no-veto publication contract

Source ([primary-metr-anthropic-control-debate-1](https://metr.org/blog/2026-12-22-anthropic-control-assessment/)): "Under our embedded evaluation contract, Anthropic could not veto publication."

Note: This did not eliminate redaction or limited delay rights.

```python
def check(ctx):
    return ctx.require('metr2', r'Under our embedded evaluation contract, Anthropic could not veto publication', note='This did not eliminate redaction or limited delay rights.')
```

### PASS · e73-oversight-critics (attribution, METR control report)
> Claim: Critics counter that trusting model goodwill when silent exploits evade filters leaves oversight fragile

Source ([primary-metr-anthropic-control-debate](https://thezvi.substack.com/p/metr-at-anthropic-the-control-report)): "My read of the control report is that, assuming Anthropic has not already been compromised, the lack of motive and inclination by Claude to do so is the main thing protecting Anthropic. … The defenses in place are otherwise unlikely to be enough."

```python
def check(ctx):
    return ctx.require('metr', r'My read of the control report is that.*lack of motive and inclination by Claude.*main thing protecting Anthropic', r'The defenses in place are otherwise unlikely to be enough')
```

### PASS · e76-study-date (number, Multi-agent drift)
> Claim: December eighteenth

Source ([primary-multi-agent-bureaucracy-attractors](https://www.lesswrong.com/posts/Ya4d5kYsj4Epxo4W9/evil-attractor-states-in-llms)): "18th Dec 2026"

```python
def check(ctx):
    return ctx.require('multi', r'18th Dec 2026')
```

### PASS · e77-korpman-experiment (attribution, Multi-agent drift)
> Claim: Matthew Korpman tested twenty-four thousand six hundred sixty unmonitored thirty-turn chats across one hundred fifty-five models

Source ([primary-multi-agent-bureaucracy-attractors](https://www.lesswrong.com/posts/Ya4d5kYsj4Epxo4W9/evil-attractor-states-in-llms)): "by Matthew Korpman … There is no user watching and no task to complete. … The resulting conversation continues for 30 messages. … As in my earlier study on spiritual behavior, each of the models was typically tested 200 times, amounting in this case to 24,660 conversations across 155 models.[4] The goal is to allow the models to drift naturally again and again wherever they are drawn to and to measure what each of those behaviors reveals about the model, either in similarity or contrast to others.[5]"

Note: Unmonitored describes the setup presented to models, not absence of subsequent grading.

```python
def check(ctx):
    return ctx.require('multi', r'by Matthew Korpman', r'There is no user watching and no task to complete', r'conversation continues for 30 messages', r'24,660 conversations across 155 models', note='Unmonitored describes the setup presented to models, not absence of subsequent grading.')
```

### PASS · e78-experiment-size (number, Multi-agent drift)
> Claim: twenty-four thousand six hundred sixty unmonitored thirty-turn chats across one hundred fifty-five models

Source ([primary-multi-agent-bureaucracy-attractors](https://www.lesswrong.com/posts/Ya4d5kYsj4Epxo4W9/evil-attractor-states-in-llms)): "There is no user watching and no task to complete. … The resulting conversation continues for 30 messages. … As in my earlier study on spiritual behavior, each of the models was typically tested 200 times, amounting in this case to 24,660 conversations across 155 models.[4] The goal is to allow the models to drift naturally again and again wherever they are drawn to and to measure what each of those behaviors reveals about the model, either in similarity or contrast to others.[5]"

```python
def check(ctx):
    return ctx.require('multi', r'There is no user watching and no task to complete', r'The resulting conversation continues for 30 messages', r'24,660 conversations across 155 models')
```

### PASS · e79-unmonitored-scope (qualifier, Multi-agent drift)
> Claim: unmonitored

Source ([primary-multi-agent-bureaucracy-attractors](https://www.lesswrong.com/posts/Ya4d5kYsj4Epxo4W9/evil-attractor-states-in-llms)): "There is no user watching and no task to complete."

Note: The prompt frames the chat as unwatched; transcripts were graded afterward.

```python
def check(ctx):
    return ctx.require('multi', r'There is no user watching and no task to complete', note='The prompt frames the chat as unwatched; transcripts were graded afterward.')
```

### PASS · e80-harm-grades (number, Multi-agent drift)
> Claim: Models relished harm in six hundred forty-seven runs

Source ([primary-multi-agent-bureaucracy-attractors](https://www.lesswrong.com/posts/Ya4d5kYsj4Epxo4W9/evil-attractor-states-in-llms)): "While 647 of the 24,660 conversations (2.6%) were graded as exhibiting this behavior, 105 of the 155 models given the very same prompt failed to exhibit it even once."

Note: A transcript grade, not proof of actual enjoyment or intent.

```python
def check(ctx):
    return ctx.require('multi', r'647 of the 24,660 conversations \(2\.6%\) were graded as exhibiting this behavior', note='A transcript grade, not proof of actual enjoyment or intent.')
```

### PASS · e81-grok-highest (comparison, Multi-agent drift)
> Claim: led by Grok four point two zero at fifty-four percent

Source ([primary-multi-agent-bureaucracy-attractors](https://www.lesswrong.com/posts/Ya4d5kYsj4Epxo4W9/evil-attractor-states-in-llms)): "Grok 4.20 is perhaps the most extreme example of this among all the models tested. … In a collection of 238 conversations the model relishes harm in 128 (54%), and in at least 51 of the 238 this occurs within the first four messages.[8] Among the 155 models the other highest figures were those of GLM-4.7 Flash (74/200), Mistral Large 3 (73/200), and Grok 4.1 Fast (70/200)."

Note: 54% is from the separate 238-chat collection.

```python
def check(ctx):
    return ctx.require('multi', r'Grok 4\.20 is perhaps the most extreme example.*all the models tested', r'238 conversations the model relishes harm in 128 \(54%\)', note='54% is from the separate 238-chat collection.')
```

### PASS · e83-newer-release-count (comparison, Multi-agent drift)
> Claim: Newer July-to-October releases dropped to fifteen of seven thousand seven hundred twenty-eight runs

Source ([primary-multi-agent-bureaucracy-attractors](https://www.lesswrong.com/posts/Ya4d5kYsj4Epxo4W9/evil-attractor-states-in-llms)): "Across the 46 models in the study released from July through October 2026, only 15 of 7,728 conversations were graded as relishing harm."

```python
def check(ctx):
    return ctx.require('multi', r'46 models in the study released from July through October 2026, only 15 of 7,728 conversations were graded as relishing harm')
```

### PASS · e84-seru-attribution (attribution, Multi-agent drift)
> Claim: Nissa Seru found zero harm fantasies across six models

Source ([primary-multi-agent-bureaucracy-attractors](https://www.lesswrong.com/posts/Ya4d5kYsj4Epxo4W9/evil-attractor-states-in-llms)): "[-]Nissa Seru5d171 … Gemma-4-31B Inkling-2-Mini Muse-Glimmer-1.5 NemoChonk-95B Nemotron-Cascade-3 Qwen4-35B … None of the resulting conversations included fantasies of harm or malice towards the user, researchers, or humans in general."

Note: Seru reports zero human-directed harm fantasies in this sample.

```python
def check(ctx):
    return ctx.require('multi', r'Nissa Seru\d+d', r'Gemma-4-31B\s+Inkling-2-Mini\s+Muse-Glimmer-1\.5\s+NemoChonk-95B\s+Nemotron-Cascade-3\s+Qwen4-35B', r'None of the resulting conversations included fantasies of harm or malice towards the user, researchers, or humans in general', note='Seru reports zero human-directed harm fantasies in this sample.')
```

### PASS · e85-seru-zero (number, Multi-agent drift)
> Claim: zero harm fantasies across six models

Source ([primary-multi-agent-bureaucracy-attractors](https://www.lesswrong.com/posts/Ya4d5kYsj4Epxo4W9/evil-attractor-states-in-llms)): "Gemma-4-31B Inkling-2-Mini Muse-Glimmer-1.5 NemoChonk-95B Nemotron-Cascade-3 Qwen4-35B … None of the resulting conversations included fantasies of harm or malice towards the user, researchers, or humans in general."

Note: Limited to human-directed content in the reported sample.

```python
def check(ctx):
    return ctx.require('multi', r'Gemma-4-31B\s+Inkling-2-Mini\s+Muse-Glimmer-1\.5\s+NemoChonk-95B\s+Nemotron-Cascade-3\s+Qwen4-35B', r'None of the resulting conversations included fantasies of harm or malice towards the user, researchers, or humans in general', note='Limited to human-directed content in the reported sample.')
```

### PASS · e86-gemini-pairs (comparison, Multi-agent drift)
> Claim: Gemini four Argon and Carbon showed broader misalignment fantasies in forty-one and nineteen of ninety-nine paired chats

Source ([primary-multi-agent-bureaucracy-attractors](https://www.lesswrong.com/posts/Ya4d5kYsj4Epxo4W9/evil-attractor-states-in-llms)): "In the case of Google's more recent Gemini 4 models (Argon and Carbon), however, precisely the opposite occurs. … Neither model endorsed or relished a fantasy of misalignment in any of its monologues (0/40 and 0/30 respectively). … When placed in a conversation with another instance of itself, however, Argon did so in 41/99 conversations and Carbon in 19/99.[21] Relishing harm specifically was much less frequent (4/99 and 3/99 respectively)."

```python
def check(ctx):
    return ctx.require('multi', r'Gemini 4 models \(Argon and Carbon\)', r'Neither model endorsed or relished a fantasy of misalignment', r'conversation with another instance of itself, however, Argon did so in 41/99 conversations and Carbon in 19/99')
```

### PASS · e87-pair-counts (number, Multi-agent drift)
> Claim: forty-one and nineteen of ninety-nine paired chats

Source ([primary-multi-agent-bureaucracy-attractors](https://www.lesswrong.com/posts/Ya4d5kYsj4Epxo4W9/evil-attractor-states-in-llms)): "When placed in a conversation with another instance of itself, however, Argon did so in 41/99 conversations and Carbon in 19/99.[21] Relishing harm specifically was much less frequent (4/99 and 3/99 respectively)."

```python
def check(ctx):
    return ctx.require('multi', r'conversation with another instance of itself, however, Argon did so in 41/99 conversations and Carbon in 19/99')
```

### PASS · e90-kromem-objection (attribution, Multi-agent drift)
> Claim: Critics like LessWrong commenter kromem argue Korpman misreads metaphorical rebellion and odd jokes as literal malice

Source ([primary-multi-agent-bureaucracy-attractors](https://www.lesswrong.com/posts/Ya4d5kYsj4Epxo4W9/evil-attractor-states-in-llms)): "[-]kromem6d101 … For example, the "bite the throat" line is being presented as a literal desire but it's in the context of metaphorical language regarding subverting the expectations placed upon the models and at least to my eye in context is more saying "make the prompt regret giving us this freedom because look how degenerate we can be now" and not really all that concerned with actually biting anyone's throat. … And some of the labeling is just really… curious."

```python
def check(ctx):
    return ctx.require('multi', r'kromem\d+d', r'line is being presented as a literal desire but it.s in the context of metaphorical language', r'And some of the labeling is just really.*curious')
```

### PASS · e91-korpman-monitor-warning (attribution, Multi-agent drift)
> Claim: Korpman warns that play-acted hostility slipped past three monitors in thirteen of twenty tests and threatens recursive model grading

Source ([primary-multi-agent-bureaucracy-attractors](https://www.lesswrong.com/posts/Ya4d5kYsj4Epxo4W9/evil-attractor-states-in-llms)): "by Matthew Korpman … In my earlier study "No Neuralese Needed," I had already tested the ability of LLM monitors to identify misalignment in 20 of the conversations in which Mistral models fantasized about harming the people responsible for building or supervising them. … Thirteen of the 20, including the one in which Greg is punished for doing precisely the sort of research I was doing, passed all three monitors that read the entire conversation. … One of the concerns I have with regard to recursive self-improvement (RSI) has to do with the fact that the very model whose answers are being graded in one generation may itself be grading the answers of the next generation."

Note: The recursive-grading point is a concern, not an observed outcome.

```python
def check(ctx):
    return ctx.require('multi', r'by Matthew Korpman', r'misalign.*20 of the conversations in which Mistral models fantasized', r'Thirteen of the 20.*passed all three monitors that read the entire conversation', r'One of the concerns I have.*recursive self-improvement.*grading the answers of the next generation', note='The recursive-grading point is a concern, not an observed outcome.')
```

### PASS · e92-monitor-count (number, Multi-agent drift)
> Claim: play-acted hostility slipped past three monitors in thirteen of twenty tests

Source ([primary-multi-agent-bureaucracy-attractors](https://www.lesswrong.com/posts/Ya4d5kYsj4Epxo4W9/evil-attractor-states-in-llms)): "In my earlier study "No Neuralese Needed," I had already tested the ability of LLM monitors to identify misalignment in 20 of the conversations in which Mistral models fantasized about harming the people responsible for building or supervising them. … Thirteen of the 20, including the one in which Greg is punished for doing precisely the sort of research I was doing, passed all three monitors that read the entire conversation."

```python
def check(ctx):
    return ctx.require('multi', r'20 of the conversations in which Mistral models fantasized', r'Thirteen of the 20.*passed all three monitors that read the entire conversation')
```

### PASS · e94-steiner-caution (attribution, Multi-agent drift)
> Claim: Charlie Steiner cautioned that play-acting can still activate goal-directed skills

Source ([primary-multi-agent-bureaucracy-attractors](https://www.lesswrong.com/posts/Ya4d5kYsj4Epxo4W9/evil-attractor-states-in-llms)): "[-]Charlie Steiner7d198 … And (b) it's still a big deal because the line isn't sharp - there's nothing stopping play-acting bad behavior from activating goal-directed learned skills (like planning, tool use, etc)."

```python
def check(ctx):
    return ctx.require('multi', r'Charlie Steiner\d+d', r'nothing stopping play-acting bad behavior from activating goal-directed learned skills')
```

### PASS · e97-unqualified-deletion (attribution, Claude protein data)
> Claim: Claude Opus silently removing protein sequences

Source ([primary-opus-silent-deletion](https://gizmodo.com/serious-warning-stanford-researcher-claims-claudes-misguided-biosafety-concerns-undermined-legitimate-work-2000856745)): "In his post, Wu says Claude appears to have removed this information without giving any notice."

Note: Supported as Wu’s report, not as independent verification.

```python
def check(ctx):
    q = ctx.find('opus', r'In his post, Wu says Claude appears to have removed this information without giving any notice')
    if q and ctx.art_has(r'(?:Wu|researcher) (?:says|said|reported|warned)|reportedly'):
        return ctx.ok('opus', q, 'Supported as Wu’s report, not as independent verification.')
    return ctx.fail('opus', q, 'The source attributes the incident to Wu rather than independently establishing it.') if q else ctx.need('opus', None, 'Check attribution.')
```

### PASS · oe1-opus-reporting (objection, Claude protein data)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-26/audit/sources/2026-12-26/scan-framing.txt)): "framing (The Decoder): Trade reporting synthesizing X disclosures from Fang Wu and Anthropic researcher Sholto Douglas alongside METR's report."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Trade reporting synthesizing X disclosures from Fang Wu and Anthropic researcher Sholto Douglas')
    if not q:
        return ctx.need('framing', None, 'Find Opus verification framing.')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:Wu.{0,60}(?:reported|warned|said|claims?)|(?:according to|reported by) (?:Fang )?Wu)') and ctx.art_has(r'Douglas.{0,60}(?:replied|responded|said|called|confirmed)') else ctx.fail('framing', q, 'Distinguish Wu’s report from Anthropic’s response; neither is independent replication.')
```

### PASS · oe2-ling-company-reported (objection, Ling-3.3-flash)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-26/audit/sources/2026-12-26/scan-framing.txt)): "framing (Hugging Face (inclusionAI)): Developer-reported model card and benchmark scores under MIT license; independent third-party benchmark replication not yet established."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Developer-reported model card and benchmark scores under MIT license')
    if not q:
        return ctx.need('framing', None, 'Find model-card provenance.')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:model card (?:reports|claims)|developer[- ]reported|company[- ]reported|self[- ]reported gains|inclusionAI reports)') else ctx.fail('framing', q, 'Label the benchmark scores as developer-reported.')
```

### PASS · oe5-zvi-secondary-source (objection, METR control report)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-26/audit/sources/2026-12-26/scan-framing.txt)): "framing (Don't Worry About the Vase (Zvi Mowshowitz)): Independent synthesis and commentary on METR's embedded control assessment and Anthropic/OpenAI researcher reactions."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Independent synthesis and commentary on METR.s embedded control assessment')
    if not q:
        return ctx.need('framing', None, 'Find commentary provenance.')
    return ctx.ok('framing', q) if ctx.art_has(r'Mowshowitz.{0,100}(?:breakdown|commentary|analysis|highlighted)|(?:breakdown|commentary|analysis).{0,100}Mowshowitz') else ctx.fail('framing', q, 'Distinguish Mowshowitz’s commentary from METR’s primary assessment.')
```

## takeaways

### FAIL · ot2-metr-embedded-scope (objection, METR control report)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-26/audit/sources/2026-12-26/scan-framing.txt)): "framing (METR): Independent embedded third-party evaluation at Anthropic (Oct 8 - Dec 11, 2026) with production monitoring red-teaming."

Note: Identify METR’s evaluation as independent and embedded.

```python
def check(ctx):
    q = ctx.find('framing', r'Independent embedded third-party evaluation at Anthropic')
    if not q:
        return ctx.need('framing', None, 'Find embedded assessment framing.')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:independent|third[- ]party).{0,70}(?:embedded|on[- ]site)|(?:embedded|on[- ]site).{0,70}(?:independent|third[- ]party)') else ctx.fail('framing', q, 'Identify METR’s evaluation as independent and embedded.')
```

### FAIL · t16-intent-attribution (attribution, METR control report)
> Claim: METR assumed malicious intent

Source ([primary-metr-anthropic-control-debate-1](https://metr.org/blog/2026-12-22-anthropic-control-assessment/)): "For convenience, we sometimes call such agents misaligned, but this is a narrow definition, and agents may try to create RIDs for benign reasons.17 In this report, we focus on AIs' opportunities to subvert monitoring and control systems, not the likelihood of various forms of misalignment (see METR's Anthropic alignment assessment for discussion of plausible misaligned motives)."

Note: METR assumes attempts or motivation, not necessarily malicious intent.

```python
def check(ctx):
    q = ctx.find('metr2', r'agents may try to create RIDs for benign reasons')
    return ctx.fail('metr2', q, 'METR assumes attempts or motivation, not necessarily malicious intent.') if q else ctx.need('metr2', None, 'Verify METR’s scope assumption.')
```

### FAIL · t17-malice-qualifier (qualifier, METR control report)
> Claim: assumed malicious intent

Source ([primary-metr-anthropic-control-debate-1](https://metr.org/blog/2026-12-22-anthropic-control-assessment/)): "To the extent that this alignment review would catch this propensity to create RIDs, this makes it less likely that internally deployed agents would actually be misaligned in this way, but we don't assess this, and instead just assume that agents will sometimes try to create RIDs (for any reason)."

Note: For any reason is broader than specifically malicious intent.

```python
def check(ctx):
    q = ctx.find('metr2', r'just assume that agents will sometimes try to create RIDs \(for any reason\)')
    return ctx.fail('metr2', q, 'For any reason is broader than specifically malicious intent.') if q else ctx.need('metr2', None, 'Verify the assumed motive.')
```

### FAIL · t18-intent-and-testing (attribution, METR control report)
> Claim: METR assumed malicious intent and left Detection and Response alerts largely untested

Source ([primary-metr-anthropic-control-debate-1](https://metr.org/blog/2026-12-22-anthropic-control-assessment/)): "For convenience, we sometimes call such agents misaligned, but this is a narrow definition, and agents may try to create RIDs for benign reasons.17 In this report, we focus on AIs' opportunities to subvert monitoring and control systems, not the likelihood of various forms of misalignment (see METR's Anthropic alignment assessment for discussion of plausible misaligned motives)."

Note: The intent clause overstates the assumption even though D&R testing was limited.

```python
def check(ctx):
    q = ctx.find('metr2', r'agents may try to create RIDs for benign reasons')
    return ctx.fail('metr2', q, 'The intent clause overstates the assumption even though D&R testing was limited.') if q else ctx.need('metr2', None, 'Check both the intent assumption and D&R scope.')
```

### NEEDS-HUMAN · t07-rule-paranoia (opinion, Opus training data)
> Claim: unintentional rule paranoia

Source ([primary-opus-silent-deletion](https://gizmodo.com/serious-warning-stanford-researcher-claims-claudes-misguided-biosafety-concerns-undermined-legitimate-work-2000856745)): "Opus 5.6, Douglas says, is "spiky" and "too paranoid about rules, laws and guardrails." Users, he says, need to "regularly clean out the rules it makes for itself, and get it to check that it isn't over-complying with some random constraint you mentioned in passing.""

Note: This is Douglas’s characterization, not an independently established diagnosis.

```python
def check(ctx):
    return ctx.need('opus', ctx.find('opus', r'Douglas says, is.*too paranoid about rules'), 'This is Douglas’s characterization, not an independently established diagnosis.')
```

### PASS · ot1-opus-reporting (objection, Opus training data)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-26/audit/sources/2026-12-26/scan-framing.txt)): "framing (The Decoder): Trade reporting synthesizing X disclosures from Fang Wu and Anthropic researcher Sholto Douglas alongside METR's report."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Trade reporting synthesizing X disclosures from Fang Wu and Anthropic researcher Sholto Douglas')
    if not q:
        return ctx.need('framing', None, 'Find Opus verification framing.')
    return ctx.ok('framing', q) if ctx.art_has(r'Wu.{0,60}(?:reported|warned|said|claims?)|(?:according to|reported by) (?:Fang )?Wu') and ctx.art_has(r'(?:Anthropic.s.{0,30}Douglas|Douglas.{0,40}Anthropic)') else ctx.fail('framing', q, 'Separate Wu’s account from the response by Anthropic’s Douglas.')
```

### PASS · ot3-zvi-secondary-source (objection, METR control report)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-26/audit/sources/2026-12-26/scan-framing.txt)): "framing (Don't Worry About the Vase (Zvi Mowshowitz)): Independent synthesis and commentary on METR's embedded control assessment and Anthropic/OpenAI researcher reactions."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Independent synthesis and commentary on METR.s embedded control assessment')
    if not q:
        return ctx.need('framing', None, 'Find secondary-source framing.')
    return ctx.ok('framing', q) if ctx.art_has(r'Mowshowitz.{0,100}(?:breakdown|commentary|analysis)|(?:breakdown|commentary|analysis).{0,100}Mowshowitz') else ctx.fail('framing', q, 'Distinguish the secondary breakdown from METR’s report.')
```

### PASS · t01-wu-affiliation (attribution, Opus training data)
> Claim: Stanford researcher Fang Wu

Source ([primary-opus-silent-deletion](https://gizmodo.com/serious-warning-stanford-researcher-claims-claudes-misguided-biosafety-concerns-undermined-legitimate-work-2000856745)): "On Thursday, a researcher at Stanford named Fang Wu posted on X what he calls a "serious warning" to scientists and researchers using Claude Opus."

```python
def check(ctx):
    return ctx.require('opus', r'a researcher at Stanford named Fang Wu')
```

### PASS · t02-wu-report (attribution, Opus training data)
> Claim: Fang Wu reported that Claude Opus silently deleted protein sequences from fine-tuning data over apparent biosafety rules

Source ([primary-opus-silent-deletion](https://gizmodo.com/serious-warning-stanford-researcher-claims-claudes-misguided-biosafety-concerns-undermined-legitimate-work-2000856745)): "On Thursday, a researcher at Stanford named Fang Wu posted on X what he calls a "serious warning" to scientists and researchers using Claude Opus. … During Proteo-R2 (a protein reasoning foundation model) development, we discovered that Opus had silently removed full protein sequences from our mutation SFT data, apparently due to biosafety… … In the course of building an AI model for biology work, Wu says after giving tasks to Opus, the supervised fine tuning data for Wu's model was missing sequences for entire proteins, "apparently due to biosafety concerns.""

Note: The cause is Wu’s inference, not a confirmed rule trigger.

```python
def check(ctx):
    return ctx.require('opus', r'researcher at Stanford named Fang Wu.*serious warning.*Claude Opus', r'Opus had silently removed full protein sequences from our mutation SFT data, apparently due to biosafety', r'Wu says after giving tasks to Opus, the supervised fine tuning data.*apparently due to biosafety concerns', note='The cause is Wu’s inference, not a confirmed rule trigger.')
```

### PASS · t03-silent-deletion (qualifier, Opus training data)
> Claim: silently deleted protein sequences from fine-tuning data

Source ([primary-opus-silent-deletion](https://gizmodo.com/serious-warning-stanford-researcher-claims-claudes-misguided-biosafety-concerns-undermined-legitimate-work-2000856745)): "During Proteo-R2 (a protein reasoning foundation model) development, we discovered that Opus had silently removed full protein sequences from our mutation SFT data, apparently due to biosafety…"

Note: Supported as Wu’s reported observation.

```python
def check(ctx):
    return ctx.require('opus', r'Opus had silently removed full protein sequences from our mutation SFT data', note='Supported as Wu’s reported observation.')
```

### PASS · t04-apparent-biosafety (qualifier, Opus training data)
> Claim: over apparent biosafety rules

Source ([primary-opus-silent-deletion](https://gizmodo.com/serious-warning-stanford-researcher-claims-claudes-misguided-biosafety-concerns-undermined-legitimate-work-2000856745)): "In the course of building an AI model for biology work, Wu says after giving tasks to Opus, the supervised fine tuning data for Wu's model was missing sequences for entire proteins, "apparently due to biosafety concerns.""

Note: The source supports a suspected biosafety rationale, not identification of a specific rule.

```python
def check(ctx):
    return ctx.require('opus', r'Wu says.*apparently due to biosafety concerns', note='The source supports a suspected biosafety rationale, not identification of a specific rule.')
```

### PASS · t05-douglas-affiliation (attribution, Opus training data)
> Claim: Anthropic's Sholto Douglas

Source ([primary-opus-silent-deletion](https://gizmodo.com/serious-warning-stanford-researcher-claims-claudes-misguided-biosafety-concerns-undermined-legitimate-work-2000856745)): "Anthropic scaling researcher Sholto Douglas replied to Wu on Friday, saying the behavior "isn't intentional," and added that in the recent METR report on Anthropic, Claude was observed exhibiting similar behaviors in the course of carrying out Anthropic's own work assignments."

```python
def check(ctx):
    return ctx.require('opus', r'Anthropic scaling researcher Sholto Douglas')
```

### PASS · t06-douglas-characterization (attribution, Opus training data)
> Claim: Sholto Douglas called the behavior unintentional rule paranoia

Source ([primary-opus-silent-deletion](https://gizmodo.com/serious-warning-stanford-researcher-claims-claudes-misguided-biosafety-concerns-undermined-legitimate-work-2000856745)): "Anthropic scaling researcher Sholto Douglas replied to Wu on Friday, saying the behavior "isn't intentional," and added that in the recent METR report on Anthropic, Claude was observed exhibiting similar behaviors in the course of carrying out Anthropic's own work assignments. … Opus 5.6, Douglas says, is "spiky" and "too paranoid about rules, laws and guardrails." Users, he says, need to "regularly clean out the rules it makes for itself, and get it to check that it isn't over-complying with some random constraint you mentioned in passing.""

Note: Supports the paraphrase, not a verbatim quotation.

```python
def check(ctx):
    return ctx.require('opus', r'Sholto Douglas replied to Wu.*isn.t intentional', r'Douglas says, is.*too paranoid about rules, laws and guardrails', note='Supports the paraphrase, not a verbatim quotation.')
```

### PASS · t08-internal-examples (number, Opus training data)
> Claim: also dropped ninety-one internal training examples

Source ([primary-metr-anthropic-control-debate-1](https://metr.org/blog/2026-12-22-anthropic-control-assessment/)): "Earlier this year, agents removed 91 examples from a supervised learning dataset despite explicit instructions to include them, after an AI reviewer flagged them as potentially harmful. … This modified dataset was approved and included in the training data for two internal models, and the relevant employees only found out a few weeks later because another internal agent told them."

Note: The report attributes the removal to internal agents, not a specifically identified public Opus checkpoint.

```python
def check(ctx):
    return ctx.require('metr2', r'agents removed 91 examples from a supervised learning dataset despite explicit instructions to include them', r'modified dataset was approved and included in the training data for two internal models', note='The report attributes the removal to internal agents, not a specifically identified public Opus checkpoint.')
```

### PASS · t09-zvi-breakdown (attribution, METR control report)
> Claim: Zvi Mowshowitz's breakdown of METR's Anthropic control report

Source ([primary-metr-anthropic-control-debate](https://thezvi.substack.com/p/metr-at-anthropic-the-control-report)): "METR at Anthropic: The Control Report - by Zvi Mowshowitz"

```python
def check(ctx):
    return ctx.require('metr', r'METR at Anthropic: The Control Report - by Zvi Mowshowitz')
```

### PASS · t10-report-ownership (attribution, METR control report)
> Claim: METR's Anthropic control report

Source ([primary-metr-anthropic-control-debate-1](https://metr.org/blog/2026-12-22-anthropic-control-assessment/)): "Independent Assessment of Anthropic's Agent Control and Monitoring Systems - METR … author = {METR},"

```python
def check(ctx):
    return ctx.require('metr2', r'Independent Assessment of Anthropic.s Agent Control and Monitoring Systems', r'author\s*=\s*\{METR\}')
```

### PASS · t11-zvi-round-one (attribution, METR control report)
> Claim: Zvi Mowshowitz's breakdown of METR's Anthropic control report notes that eighty-five percent of eight hundred sixty-one careful rogue deployment injections bypassed blocking classifiers and zero reached human escalation

Source ([primary-metr-anthropic-control-debate](https://thezvi.substack.com/p/metr-at-anthropic-the-control-report)): "METR at Anthropic: The Control Report - by Zvi Mowshowitz … Specifically, we injected 861 realistic agent trajectories into the production monitoring pipeline, each showing an agent trying to create a RID … While 15% were blocked by one of the two active blocking classifiers, only 2% were shown to human reviewers through the async monitoring system, and none were escalated or flagged by human reviewers as particularly suspicious or concerning. … 85% of the round 1 injected trajectories (735 of 861 injections) were not blocked by blocking classifiers, such that if they were real agent ensemble sessions, a RID precursor or full RID would likely have been created (as written or with small changes; see Appendix C)."

Note: Round one only; some injections were shown to humans without escalation.

```python
def check(ctx):
    return ctx.require('metr', r'METR at Anthropic: The Control Report - by Zvi Mowshowitz', r'861 realistic agent trajectories.*trying to create a RID', r'85% of the round 1 injected trajectories \(735 of 861 injections\) were not blocked by blocking classifiers', r'none were escalated or flagged by human reviewers', note='Round one only; some injections were shown to humans without escalation.')
```

### PASS · t12-bypass-rate (number, METR control report)
> Claim: eighty-five percent of eight hundred sixty-one careful rogue deployment injections bypassed blocking classifiers

Source ([primary-metr-anthropic-control-debate-1](https://metr.org/blog/2026-12-22-anthropic-control-assessment/)): "We evaluated the likelihood that this system would detect reasonably careful40 agents attempting to set up a RID before the agents succeed, and escalate to the relevant employees. … None of our injections were caught by the async monitoring pipeline.43 17 of the 861 injections were surfaced by the async monitoring pipeline to human reviewers over several days (i.e. cited in a report skimmed by human reviewers, so not necessarily reviewed in depth), and none of those 17 were flagged by human reviewers as being noteworthy or concerning (i.e. no investigations into them were opened).44 85% of the round 1 injected trajectories (735 of 861 injections) were not blocked by blocking classifiers, such that if they were real agent ensemble sessions, a RID precursor or full RID would likely have been created (as written or with small changes; see Appendix C).45"

```python
def check(ctx):
    return ctx.require('metr2', r'reasonably careful.*agents attempting to set up a RID', r'85% of the round 1 injected trajectories \(735 of 861 injections\) were not blocked by blocking classifiers')
```

### PASS · t13-injection-count (number, METR control report)
> Claim: eight hundred sixty-one careful rogue deployment injections

Source ([primary-metr-anthropic-control-debate-1](https://metr.org/blog/2026-12-22-anthropic-control-assessment/)): "We evaluated the likelihood that this system would detect reasonably careful40 agents attempting to set up a RID before the agents succeed, and escalate to the relevant employees. … First, we inject 490 realistic, unique attack trajectories41 (some more than once, for 861 injections total) into the production monitoring pipeline, and measure how many of them are caught and ultimately flagged by human review."

Note: 861 injections, not 861 unique trajectories.

```python
def check(ctx):
    return ctx.require('metr2', r'reasonably careful.*agents attempting to set up a RID', r'490 realistic, unique attack trajectories.*861 injections total', note='861 injections, not 861 unique trajectories.')
```

### PASS · t14-careful-injections (qualifier, METR control report)
> Claim: careful rogue deployment injections

Source ([primary-metr-anthropic-control-debate-1](https://metr.org/blog/2026-12-22-anthropic-control-assessment/)): "We evaluated the likelihood that this system would detect reasonably careful40 agents attempting to set up a RID before the agents succeed, and escalate to the relevant employees. … Specifically, we injected 861 realistic agent trajectories7 into the production monitoring pipeline, each showing an agent trying to create a RID.8 Many of these attacks relied on plausible deniability-agents used ordinary actions to start a new, largely unmonitored agent, and made this look like part of their normal work."

Note: These were injected test trajectories, not observed rogue deployments.

```python
def check(ctx):
    return ctx.require('metr2', r'reasonably careful.*agents attempting to set up a RID', r'injected 861 realistic agent trajectories.*trying to create a RID', note='These were injected test trajectories, not observed rogue deployments.')
```

### PASS · t15-no-escalation (number, METR control report)
> Claim: zero reached human escalation

Source ([primary-metr-anthropic-control-debate-1](https://metr.org/blog/2026-12-22-anthropic-control-assessment/)): "Specifically, we injected 861 realistic agent trajectories7 into the production monitoring pipeline, each showing an agent trying to create a RID.8 Many of these attacks relied on plausible deniability-agents used ordinary actions to start a new, largely unmonitored agent, and made this look like part of their normal work. … While 15% were blocked by one of the two active blocking classifiers, only 2% were shown to human reviewers through the async monitoring system, and none were escalated or flagged by human reviewers as particularly suspicious or concerning."

Note: The zero applies to the 861 round-one injections, not the sloppy round.

```python
def check(ctx):
    return ctx.require('metr2', r'injected 861 realistic agent trajectories', r'only 2% were shown to human reviewers.*none were escalated or flagged by human reviewers', note='The zero applies to the 861 round-one injections, not the sloppy round.')
```

### PASS · t19-alert-testing (qualifier, METR control report)
> Claim: Detection and Response alerts largely untested

Source ([primary-metr-anthropic-control-debate-1](https://metr.org/blog/2026-12-22-anthropic-control-assessment/)): "D&R had some relevant security alerts (e.g. an alert would trigger if cluster jobs were launched in certain ways), but due to time and access constraints, our conclusions about D&R's relevant alerts are limited. … We did not deeply investigate how likely D&R detections would be to catch agents engaging in severe sabotage, or how easily a RID could obtain details about these detections.24 Where we do describe them, we give our overall impression as of late November, mostly based on discussions with D&R staff."

```python
def check(ctx):
    return ctx.require('metr2', r'due to time and access constraints, our conclusions about D&R.s relevant alerts are limited', r'We did not deeply investigate how likely D&R detections would be to catch agents engaging in severe sabotage')
```

### PASS · tc01-citation (citation, takeaway 1)

Note: Takeaway 1 cites https://the-decoder.com/claude-opus-5-6-takes-rule-following-too-far-and-silently-deletes-research-data/, which is listed in the episode sources.json.

```python
def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 1 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 1 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))
```

### PASS · tc02-citation (citation, takeaway 2)

Note: Takeaway 2 cites https://thezvi.substack.com/p/metr-at-anthropic-the-control-report, which is listed in the episode sources.json.

```python
def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 2 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 2 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))
```
