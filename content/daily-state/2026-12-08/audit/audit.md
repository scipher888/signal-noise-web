# Executable audit, Daily State of AI 2026-12-08

Each claim is tested by a deterministic Python check against snapshotted source texts and X posts. PASS = the source sentence quoted supports the claim; FAIL = the source contradicts it or a required caveat is missing; NEEDS-HUMAN = opinion or not decidable by string/number match.

| artifact | PASS | FAIL | NEEDS-HUMAN | ERROR |
|---|---|---|---|---|
| episode | 54 | 10 | 16 | 0 |
| takeaways | 26 | 3 | 0 | 0 |

## Sources
- `primary-anthropic-social-science-rct`: [Can coding agents accelerate social science?](https://www.anthropic.com/research/social-science-rct) (sha256 7db43ba4dbbc…)
- `x-emollick`: [X post by @emollick (Ethan Mollick)](https://x.com/emollick/status/2130136492358201712) (sha256 07ad1e4973c2…)
- `primary-cohere-transcribe-2-open-asr`: [Introducing Transcribe 2 — the new frontier for open-weight speech recognition](https://cohere.com/blog/transcribe-2) (sha256 a0ed038fba30…)
- `x-simonw`: [X post by @simonw (Simon Willison)](https://x.com/simonw/status/2130056958887780487) (sha256 978ebd339cbf…)
- `primary-hono-v5-agent-first-cli`: [Release v5.0.0 · honojs/hono](https://github.com/honojs/hono/releases/tag/v5.0.0) (sha256 684b06a03fbd…)
- `x-honojs`: [X thread by @honojs (Hono)](https://x.com/honojs/status/2130138379635560496) (sha256 820ddf3ca63c…)
- `scan-framing`: [Morning X-first scan: verification framing per story](https://www.signalandnoise.email/content/daily-state/2026-12-08/audit/sources/2026-12-08/scan-framing.txt) (sha256 2b1a84ceac88…)
- `primary-cohere-transcribe-2-simonw`: [A web app for running live transcription through Cohere Transcribe 2](https://simonwillison.net/2026/Dec/7/transcribe-2/) (sha256 cbad68521c74…)

## episode

### FAIL · e19-flat-null (qualifier, MIT–Anthropic trial)
> Claim: on finished output, the trial posted a flat null result

Source ([primary-anthropic-social-science-rct](https://www.anthropic.com/research/social-science-rct)): "Treated participants started 14% more empirical projects than control participants, but they didn't submit or post significantly more papers (Figure 5A)."

Note: The result was a lack of a statistically significant increase on measured outcomes, not proof of a flat effect on finished output.

```python
def check(ctx):
    q = ctx.find('anthropic', r'didn.t submit or post significantly more papers')
    if q:
        return ctx.fail('anthropic', q, 'The result was a lack of a statistically significant increase on measured outcomes, not proof of a flat effect on finished output.')
    return ctx.need('anthropic', None, 'Verify the outcome definition and statistical qualifier.')
```

### FAIL · e20-paper-count (comparison, MIT–Anthropic trial)
> Claim: After six months, treated researchers had not submitted or posted more papers than controls

Source ([primary-anthropic-social-science-rct](https://www.anthropic.com/research/social-science-rct)): "Treated participants started 14% more empirical projects than control participants, but they didn't submit or post significantly more papers (Figure 5A)."

Note: The detailed result is no significant increase, not a literal no-increase claim.

```python
def check(ctx):
    return ctx.support_or_contradict('anthropic', r'after six months.*treated participants submitted or posted exactly as many papers as controls', r'didn.t submit or post significantly more papers', 'The detailed result is no significant increase, not a literal no-increase claim.')
```

### FAIL · e22-early-adopter-output (comparison, MIT–Anthropic trial)
> Claim: the early adopters who sought out coding agents on their own did publish more papers and scored higher on quality

Source ([primary-anthropic-social-science-rct](https://www.anthropic.com/research/social-science-rct)): "Early adopters both started more empirical projects and submitted or posted more papers."

Note: Submissions and public postings are not necessarily publications. Higher automated quality scores are separately supported.

```python
def check(ctx):
    return ctx.support_or_contradict('anthropic', r'early adopters.*published more papers.*scored higher.*quality', r'Early adopters both started more empirical projects and submitted or posted more papers', 'Submissions and public postings are not necessarily publications. Higher automated quality scores are separately supported.')
```

### FAIL · e35-install-size-causes (comparison, Hono release)
> Claim: Dropping older module formats and moving runtime adapters into separate packages cut install size by forty-six percent

Source ([primary-hono-v5-agent-first-cli](https://github.com/honojs/hono/releases/tag/v5.0.0)): "This is because the CommonJS build is removed, the runtime adapters move to their own packages, and JSDoc is dropped from the published .js files."

Note: The 46% is the combined reduction; the source also credits removal of JSDoc, not the two changes alone.

```python
def check(ctx):
    q = ctx.find('hono', r'CommonJS build is removed, the runtime adapters move to their own packages, and JSDoc is dropped')
    if q and ctx.find('hono', r'Install size\s+1\.32 MB\s+0\.71 MB\s+-46%'):
        return ctx.fail('hono', q, 'The 46% is the combined reduction; the source also credits removal of JSDoc, not the two changes alone.')
    return ctx.need('hono', q, 'Verify the install-size figure and its stated causes.')
```

### FAIL · e36-templates-and-skills (attribution, Hono release)
> Claim: Hono paired starter templates containing agent instruction files and skills with Hono CLI one point zero

Source ([primary-hono-v5-agent-first-cli](https://github.com/honojs/hono/releases/tag/v5.0.0)): "With v5 we release the tools that help an agent do it well: Hono CLI 1.0, the new starter templates and the Hono skills."

Note: The release lists skills separately from templates; only the instruction file is documented as included in every template.

```python
def check(ctx):
    q = ctx.find('hono', r'With v5 we release the tools.*Hono CLI 1\.0, the new starter templates and the Hono skills')
    if q and ctx.find('hono', r'Every template has an AGENTS\.md') and ctx.find('hono', r'honojs/skills has three skills'):
        return ctx.fail('hono', q, 'The release lists skills separately from templates; only the instruction file is documented as included in every template.')
    return ctx.need('hono', q, 'Verify whether the templates bundle the skills.')
```

### FAIL · e48-code-comparator (comparison, Hono release)
> Claim: agents wrote thirty to forty percent less code

Source ([x-honojs](https://x.com/honojs/status/2130138379635560496)): "With Hono, an agent wrote 30-40% less code and used 15-30% fewer tokens than without a framework."

Note: In the episode this follows the CLI tests without identifying the different comparator: Hono versus no framework, not CLI versus no CLI.

```python
def check(ctx):
    q = ctx.find('honojs', r'With Hono, an agent wrote 30[–-]40% less code.*than without a framework')
    if q:
        return ctx.fail('honojs', q, 'In the episode this follows the CLI tests without identifying the different comparator: Hono versus no framework, not CLI versus no CLI.')
    return ctx.need('honojs', None, 'Verify the figure and comparator.')
```

### FAIL · e49-token-comparator (comparison, Hono release)
> Claim: using fifteen to thirty percent fewer tokens

Source ([x-honojs](https://x.com/honojs/status/2130138379635560496)): "With Hono, an agent wrote 30-40% less code and used 15-30% fewer tokens than without a framework."

Note: The savings were measured against building without a framework, not in the preceding CLI versus no-CLI tests.

```python
def check(ctx):
    q = ctx.find('honojs', r'used 15[–-]30% fewer tokens than without a framework')
    if q:
        return ctx.fail('honojs', q, 'The savings were measured against building without a framework, not in the preceding CLI versus no-CLI tests.')
    return ctx.need('honojs', None, 'Verify the figure and comparator.')
```

### FAIL · oe2-trial-peer-review (objection, MIT–Anthropic trial)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-08/audit/sources/2026-12-08/scan-framing.txt)): "framing (Anthropic (Lyttelton, Massenkoff, and Wilmers)): Preregistered randomized controlled trial by Anthropic and MIT researchers (400 treated, 560 control, 248 non-randomized early adopters); paper quality and effort scores rely on an automated Claude Opus 5.5 grader and have not been peer-reviewed."

Note: State the lack of peer review.

```python
def check(ctx):
    q = ctx.find('framing', r'have not been peer-reviewed')
    if not ctx.art_has(r'(?i)\b(?:preprint|not(?: yet)? peer[- ]reviewed|has(?:n.t| not) been peer[- ]reviewed|have(?:n.t| not) been peer[- ]reviewed)\b'):
        return ctx.fail('framing', q, 'State the lack of peer review.')
    return ctx.ok('framing', q)
```

### FAIL · oe7-cohere-first-party (objection, Cohere Transcribe)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-08/audit/sources/2026-12-08/scan-framing.txt)): "framing (Cohere): First-party Cohere launch blog reporting benchmark WER, vLLM throughput, and partner quotes; company-reported evaluations, not independent third-party audit."

Note: Attribute benchmark and throughput claims to Cohere rather than presenting them as independent findings.

```python
def check(ctx):
    q = ctx.find('framing', r'First-party Cohere launch blog.*company-reported evaluations')
    if not ctx.art_has(r'(?i)(?:Cohere.s own|Cohere.s internal|Cohere[- ]reported) (?:benchmarks|tests|evaluations)|(?:in|according to) Cohere.s (?:benchmarks|tests|evaluations)|Cohere (?:reports|reported).{0,100}(?:benchmark|throughput|word error rate)'):
        return ctx.fail('framing', q, 'Attribute benchmark and throughput claims to Cohere rather than presenting them as independent findings.')
    return ctx.ok('framing', q)
```

### FAIL · oe8-cohere-independent-audit (objection, Cohere Transcribe)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-08/audit/sources/2026-12-08/scan-framing.txt)): "framing (Cohere): First-party Cohere launch blog reporting benchmark WER, vLLM throughput, and partner quotes; company-reported evaluations, not independent third-party audit."

Note: State that Cohere’s reported evaluations are not an independent audit.

```python
def check(ctx):
    q = ctx.find('framing', r'company-reported evaluations, not independent third-party audit')
    if not ctx.art_has(r'(?is)Cohere.{0,260}(?:not independently (?:audited|verified|validated)|not (?:an? )?independent (?:third-party )?audit|no independent (?:third-party )?audit)'):
        return ctx.fail('framing', q, 'State that Cohere’s reported evaluations are not an independent audit.')
    return ctx.ok('framing', q)
```

### NEEDS-HUMAN · e01-access-finish-line (qualifier, Introduction)
> Claim: When teams talk about AI productivity, they usually treat model access as the finish line

Note: The sources do not measure how teams usually talk about AI productivity.

```python
def check(ctx):
    return ctx.need(None, None, 'The sources do not measure how teams usually talk about AI productivity.')
```

### NEEDS-HUMAN · e03-workflow-bottleneck (opinion, Introduction)
> Claim: the real bottleneck sits in the workflow around the model

Source ([primary-anthropic-social-science-rct](https://www.anthropic.com/research/social-science-rct)): "But realizing the full potential of these tools likely requires substantial changes in scientific workflow, rather than automating individual coding tasks."

Note: Editorial synthesis, not an established general bottleneck.

```python
def check(ctx):
    return ctx.need('anthropic', ctx.find('anthropic', r'full potential of these tools likely requires substantial changes in scientific workflow'), 'Editorial synthesis, not an established general bottleneck.')
```

### NEEDS-HUMAN · e04-episode-date (number, Daily State of AI)
> Claim: Tuesday, December 8th, 2026

Note: The source sentences do not state the episode date and weekday together.

```python
def check(ctx):
    return ctx.need(None, None, 'The source sentences do not state the episode date and weekday together.')
```

### NEEDS-HUMAN · e05-cleanest-test (opinion, MIT–Anthropic trial)
> Claim: The cleanest test comes from outside software engineering

Source ([primary-anthropic-social-science-rct](https://www.anthropic.com/research/social-science-rct)): "This study also provides a rare evaluation of the impact of AI coding agents on productivity in knowledge work other than software engineering."

Note: Cleanest is an editorial ranking.

```python
def check(ctx):
    return ctx.need('anthropic', ctx.find('anthropic', r'rare evaluation.*other than software engineering'), 'Cleanest is an editorial ranking.')
```

### NEEDS-HUMAN · e24-short-window (opinion, MIT–Anthropic trial)
> Claim: Six months is short for academic publishing

Source ([primary-anthropic-social-science-rct](https://www.anthropic.com/research/social-science-rct)): "The experiment also allowed only six months for treated participants to complete papers accelerated by coding agents."

Note: Short is a contextual judgment.

```python
def check(ctx):
    return ctx.need('anthropic', ctx.find('anthropic', r'allowed only six months for treated participants to complete papers'), 'Short is a contextual judgment.')
```

### NEEDS-HUMAN · e26-two-limits (number, MIT–Anthropic trial)
> Claim: the survey reveals two deeper limits

Source ([primary-anthropic-social-science-rct](https://www.anthropic.com/research/social-science-rct)): "Participants reported that data availability and writing, rather than coding and data management, were the key barriers to producing more and better research."

Note: The two-limit grouping is editorial, not a source enumeration.

```python
def check(ctx):
    return ctx.need('anthropic', ctx.find('anthropic', r'key barriers to producing more and better research'), 'The two-limit grouping is editorial, not a source enumeration.')
```

### NEEDS-HUMAN · e31-economist-gap (comparison, MIT–Anthropic trial)
> Claim: with economists far ahead

Source ([primary-anthropic-social-science-rct](https://www.anthropic.com/research/social-science-rct)): "Gaps in coding agent use between disciplines narrowed somewhat in the treated group, particularly between economics and sociology, but meaningful gaps persisted-and in some cases increased."

Note: The explicit 72% economist result is for untreated respondents; verify the magnitude in the treated group in Figure 3.

```python
def check(ctx):
    return ctx.need('anthropic', ctx.find('anthropic', r'Gaps in coding agent use between disciplines narrowed somewhat in the treated group, particularly between economics and sociology'), 'The explicit 72% economist result is for untreated respondents; verify the magnitude in the treated group in Figure 3.')
```

### NEEDS-HUMAN · e32-buying-seats (opinion, MIT–Anthropic trial)
> Claim: Buying seats sparks tinkering, not workflow redesign

Source ([primary-anthropic-social-science-rct](https://www.anthropic.com/research/social-science-rct)): "It showed that researchers randomly receiving AI access mainly used it to accelerate coding and analysis, but didn't otherwise substantially change how they worked."

Note: Editorial generalization beyond the studied intervention.

```python
def check(ctx):
    return ctx.need('anthropic', ctx.find('anthropic', r'didn.t otherwise substantially change how they worked'), 'Editorial generalization beyond the studied intervention.')
```

### NEEDS-HUMAN · e33-release-stands-out (opinion, Hono release)
> Claim: today's web framework news stands out

Note: Editorial judgment.

```python
def check(ctx):
    return ctx.need(None, None, 'Editorial judgment.')
```

### NEEDS-HUMAN · e39-json-commands (attribution, Hono release)
> Claim: prints JSON for routes, multi-step test batches, and simulated browser clicks

Note: drafted check rejected by the screen (imports, I/O or syntax); review by hand

```python
def check(ctx):
    return ctx.need(None, None, 'drafted check rejected by the screen (imports, I/O or syntax); review by hand')
```

### NEEDS-HUMAN · e50-same-pattern (comparison, Cohere Transcribe)
> Claim: We see the same pattern in Cohere's open-weight speech recognition launch on December 7th

Source ([primary-cohere-transcribe-2-open-asr](https://cohere.com/blog/transcribe-2)): "Today, we're releasing Cohere Transcribe 2 and Transcribe 2 Nano, two open-weight models that set a new standard for transcription accuracy and efficiency."

Note: The launch is factual; the asserted same pattern is an editorial analogy.

```python
def check(ctx):
    return ctx.need('cohere', ctx.find('cohere', r'releasing Cohere Transcribe 2 and Transcribe 2 Nano, two open-weight models'), 'The launch is factual; the asserted same pattern is an editorial analogy.')
```

### NEEDS-HUMAN · e60-nano-footprint (number, Cohere Transcribe)
> Claim: Nano runs under one gigabyte

Source ([primary-cohere-transcribe-2-simonw](https://simonwillison.net/2026/Dec/7/transcribe-2/)): "The full model is 4.32GB while the Nano model is just 933MB."

Note: 933 MB supports model size, not a sub-1 GB runtime memory requirement.

```python
def check(ctx):
    q = ctx.find('cohere2', r'The full model is 4\.32GB while the Nano model is just 933MB')
    return ctx.need('cohere2', q, '933 MB supports model size, not a sub-1 GB runtime memory requirement.')
```

### NEEDS-HUMAN · e68-model-scarcity (opinion, Workflow takeaway)
> Claim: Raw model capability is no longer the scarce part

Note: Broad editorial conclusion; the sources do not measure relative scarcity.

```python
def check(ctx):
    return ctx.need(None, None, 'Broad editorial conclusion; the sources do not measure relative scarcity.')
```

### NEEDS-HUMAN · e69-workflow-synthesis (opinion, Workflow takeaway)
> Claim: Real gains arrive when you reshape the workflow around what the tool struggles with, whether that means tackling non-coding bottlenecks in research or stripping away server ports and batch limits in software

Source ([primary-cohere-transcribe-2-simonw](https://simonwillison.net/2026/Dec/7/transcribe-2/)): "Live transcription isn't supported directly by the models, but Claude Opus 5.5 figured out we could detect small pauses in the audio and process everything from the starting point to that pause, then continually re-process the clip as it grows longer up to a cap of 20 seconds."

Note: Editorial synthesis; the transcription workaround still uses capped clips and does not remove batch processing.

```python
def check(ctx):
    return ctx.need('cohere2', ctx.find('cohere2', r'up to a cap of 20 seconds'), 'Editorial synthesis; the transcription workaround still uses capped clips and does not remove batch processing.')
```

### NEEDS-HUMAN · e70-tuesday-signoff (qualifier, Daily State of AI)
> Claim: the Daily State of AI for Tuesday

Note: No source sentence confirms the weekday of this episode.

```python
def check(ctx):
    return ctx.need(None, None, 'No source sentence confirms the weekday of this episode.')
```

### NEEDS-HUMAN · e71-tomorrow-signoff (qualifier, Daily State of AI)
> Claim: we will see you tomorrow

Note: A future scheduling promise is not verified by these sources.

```python
def check(ctx):
    return ctx.need(None, None, 'A future scheduling promise is not verified by these sources.')
```

### PASS · e02-story-count (number, Introduction)
> Claim: Today's big study and two developer releases

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-08/audit/sources/2026-12-08/scan-framing.txt)): "STORY: Anthropic RCT on 400 social scientists compares Claude Code access against early adopters … STORY: Cohere releases Apache 2.0 Transcribe 2 and Nano speech recognition models … STORY: Hono v5 ships half-size ESM framework and Hono CLI 1.0 built for coding agents"

Note: One study and two releases; big is editorial.

```python
def check(ctx):
    return ctx.require('framing', r'STORY: Anthropic RCT on 400 social scientists', r'STORY: Cohere releases Apache 2\.0 Transcribe 2 and Nano', r'STORY: Hono v5 ships half-size ESM framework', note='One study and two releases; big is editorial.')
```

### PASS · e06-trial-publication (attribution, MIT–Anthropic trial)
> Claim: On December 7th, MIT and Anthropic researchers published a six-month randomized controlled trial of quantitative social scientists

Source ([primary-anthropic-social-science-rct](https://www.anthropic.com/research/social-science-rct)): "PublishedDec 7, 2026"

Note: Attribution: framing (Anthropic (Lyttelton, Massenkoff, and Wilmers)): Preregistered randomized controlled trial by Anthropic and MIT researchers (400 treated, 560 control, 248 non-randomized early adopters); paper quality and effort scores rely on an automated Claude Opus 5.5 grader and have not been peer-reviewed. Duration: Here, we present the results of the trial, asking how access to Claude Code changed participants' research over the six months. Population: We recruited participants over email, targeting quantitative social scientists actively engaged in research.

```python
def check(ctx):
    q = ctx.find('anthropic', r'Published\s*Dec\s+7,\s+2026')
    f = ctx.find('framing', r'Preregistered randomized controlled trial by Anthropic and MIT researchers')
    d = ctx.find('anthropic', r'results of the trial.*over the six months')
    p = ctx.find('anthropic', r'targeting quantitative social scientists actively engaged in research')
    if q and f and d and p:
        return ctx.ok('anthropic', q, 'Attribution: ' + f + ' Duration: ' + d + ' Population: ' + p)
    return ctx.need('anthropic', q, 'Verify publication date, research team, duration, and population.')
```

### PASS · e07-trial-duration (number, MIT–Anthropic trial)
> Claim: six-month randomized controlled trial

Source ([primary-anthropic-social-science-rct](https://www.anthropic.com/research/social-science-rct)): "In March 2026, we launched a randomized controlled trial to study how these coding agents affect social science researchers' productivity. … We then surveyed them and a control group over the following six months."

```python
def check(ctx):
    return ctx.require('anthropic', r'launched a randomized controlled trial', r'surveyed them and a control group over the following six months')
```

### PASS · e08-baseline-sample (number, MIT–Anthropic trial)
> Claim: Out of twelve hundred eight qualified academics, two hundred forty-eight already used coding agents

Source ([primary-anthropic-social-science-rct](https://www.anthropic.com/research/social-science-rct)): "We recruited participants over email, targeting quantitative social scientists actively engaged in research. … In total, 1,208 respondents qualified for the study. … Of these, 248 were already using coding agents; we excluded these early adopters from random assignment but included them in follow-up surveys."

```python
def check(ctx):
    return ctx.require('anthropic', r'targeting quantitative social scientists actively engaged in research', r'1,208 respondents qualified for the study', r'Of these, 248 were already using coding agents')
```

### PASS · e09-random-assignment (attribution, MIT–Anthropic trial)
> Claim: From the rest, the team randomly gave four hundred researchers two months of free Claude Max access to run Claude Code, worth two hundred dollars, against five hundred sixty controls

Source ([primary-anthropic-social-science-rct](https://www.anthropic.com/research/social-science-rct)): "Of the remaining 960, we randomly assigned 400 to receive Claude Code and 560 to a control group. … In March 2026, we launched a randomized controlled trial in which we randomly assigned access to Claude Code (via two months of a free Claude Max account) to a subset of participants. … The treatment amounted to a relatively small subscription fee ($200 for the two months) that changed researchers' AI use and allowed them to initiate more research."

```python
def check(ctx):
    return ctx.require('anthropic', r'Of the remaining 960, we randomly assigned 400 to receive Claude Code and 560 to a control group', r'access to Claude Code \(via two months of a free Claude Max account\)', r'subscription fee \(\$200 for the two months\)')
```

### PASS · e10-treated-count (number, MIT–Anthropic trial)
> Claim: four hundred researchers

Source ([primary-anthropic-social-science-rct](https://www.anthropic.com/research/social-science-rct)): "Of the remaining 960, we randomly assigned 400 to receive Claude Code and 560 to a control group."

```python
def check(ctx):
    return ctx.require('anthropic', r'randomly assigned 400 to receive Claude Code')
```

### PASS · e11-free-duration (number, MIT–Anthropic trial)
> Claim: two months of free Claude Max access

Source ([primary-anthropic-social-science-rct](https://www.anthropic.com/research/social-science-rct)): "In March 2026, we launched a randomized controlled trial in which we randomly assigned access to Claude Code (via two months of a free Claude Max account) to a subset of participants."

```python
def check(ctx):
    return ctx.require('anthropic', r'two months of a free Claude Max account')
```

### PASS · e12-access-value (number, MIT–Anthropic trial)
> Claim: worth two hundred dollars

Source ([primary-anthropic-social-science-rct](https://www.anthropic.com/research/social-science-rct)): "The treatment amounted to a relatively small subscription fee ($200 for the two months) that changed researchers' AI use and allowed them to initiate more research."

```python
def check(ctx):
    return ctx.require('anthropic', r'subscription fee \(\$200 for the two months\)')
```

### PASS · e13-control-count (number, MIT–Anthropic trial)
> Claim: five hundred sixty controls

Source ([primary-anthropic-social-science-rct](https://www.anthropic.com/research/social-science-rct)): "Of the remaining 960, we randomly assigned 400 to receive Claude Code and 560 to a control group."

```python
def check(ctx):
    return ctx.require('anthropic', r'560 to a control group')
```

### PASS · e14-trial-adoption (number, MIT–Anthropic trial)
> Claim: During the free trial, coding agent use in the treated group hit eighty percent

Source ([primary-anthropic-social-science-rct](https://www.anthropic.com/research/social-science-rct)): "During the two months after we gave them free access to Claude Max, their coding agent use rose to 80%."

```python
def check(ctx):
    return ctx.require('anthropic', r'During the two months after we gave them free access to Claude Max, their coding agent use rose to 80%')
```

### PASS · e15-october-adoption (number, MIT–Anthropic trial)
> Claim: By October, forty-six percent remained regular users

Source ([primary-anthropic-social-science-rct](https://www.anthropic.com/research/social-science-rct)): "By October, months after their free trial ended, 46% of the treated group were regularly using coding agents."

```python
def check(ctx):
    return ctx.require('anthropic', r'By October, months after their free trial ended, 46% of the treated group were regularly using coding agents')
```

### PASS · e16-paid-adoption (comparison, MIT–Anthropic trial)
> Claim: thirty-one percent paid out of pocket versus fourteen percent of controls

Source ([primary-anthropic-social-science-rct](https://www.anthropic.com/research/social-science-rct)): "After their free months ended, 31% paid for Claude Max, compared with 14% of the control group."

```python
def check(ctx):
    return ctx.require('anthropic', r'After their free months ended, 31% paid for Claude Max, compared with 14% of the control group')
```

### PASS · e17-ai-use-by-task (comparison, MIT–Anthropic trial)
> Claim: Treated researchers used AI more for data cleaning, statistical coding, and robustness checks

Source ([primary-anthropic-social-science-rct](https://www.anthropic.com/research/social-science-rct)): "Their AI use did increase in some later stages of the research process: data cleaning; analysis and coding; robustness checks; and revising. … Compared with the control group, treated participants were 40% more likely to use AI for data cleaning (34% vs. 25%), 20% more likely for analysis (42% vs. 35%), and 40% more likely for running robustness checks (39% vs. 28%). Free Claude accounts changed researchers' work, particularly in the empirical core of implementing and reporting on research. However, treatment didn't push researchers into the use patterns of early adopters. Indeed, it is possible that the CLI and coding agent interface actually narrowed treated researchers' use of agentic AI to focus on coding, analysis, and data cleaning. Overall, treated participants used AI more similarly to the control group than to the early adopters. More and better research? To see whether access to Claude Code made researchers more productive, we asked them in the six-month survey how many papers they had started in the previous six months and how many they had posted publicly or submitted to a journal. Treated participants started 14% more empirical projects than control participants, but they didn't submit or post significantly more papers (Figure 5A). These estimates all control for baseline characteristics and baseline output for both treated and control groups. The experiment also allowed only six months for treated participants to complete papers accelerated by coding agents. So it's possible that these researchers will submit or post more papers in later periods. AI use and the quantity of research. Both panels show differences in outcomes at the six-month survey. Models and outcomes were preregistered. Models adjust for discipline, career stage, prior AI use, and the baseline value of each outcome. "Projects started" is the self-reported number of empirical projects started. "Papers out" is the number of journal submissions, resubmissions, and working papers posted. Early adopters were not randomized; their estimates compare them with the control group using the same model as the treated comparison. Error bars show 95% CIs. We also compared output between early adopters and the control group. Early adopters both started more empirical projects and submitted or posted more papers. The contrast in output between early adopters and treated researchers suggests that early adopters selected positively into coding agent use. However, in these comparisons we control for early adopters' baseline productivity (their output in the six months prior to the initial survey, mostly before they had started using coding agents themselves). So early adopters not only submitted or posted more papers than the control group, but also became more productive relative to that group. Note also that in our baseline survey, early adopters were starting more projects, but not yet submitting more papers. Are coding agent users churning out more low-quality projects, as one journal's study of AI-assisted writing suggests? In each survey, we asked participants to share a recent draft or working paper with us to assess whether coding agents affected the quality of research. An automated grader (Claude Opus 5.5) assessed both the quality of papers and the effort they would have taken without an LLM. For quality, we instructed the grader to rate papers on six dimensions and took their mean: the importance of the contribution, theoretical grounding, research design, data, the execution and robustness of the analysis, and the alignment of claims with evidence. For paper effort, we asked the grader to judge how much effort a competent team using pre-2023 tools would have needed to produce the paper, relative to published empirical papers in the same discipline. These are difficult concepts to measure, and our methods clearly can't capture some dimensions of quality. But the measures strongly predict correlates of quality and effort.2 When we validated the measures, the quality score predicted journal placement, department status, and career stage. Quality was lowest for PhD students and peaked mid-career. The effort measure increased with the number of coauthors and research assistants, the number of tables and figures, and the existence of replication packages. AI use and the quality of research. Both panels show differences in LLM-graded paper quality and effort at the six-month survey. Models and outcomes were preregistered. Models adjust for discipline, career stage, prior AI use, and the baseline value of each outcome. Early adopters were not randomized; their estimates compare them with the control group using the same model as the treated comparison. Error bars show 95% CIs. At six months, early adopters' papers scored higher than the control group's on both quality and effort, after accounting for their baseline paper scores. Treated participants, in contrast, produced papers that scored no better or worse than the control group's, suggesting that Claude Code access didn't substantially raise the quality or effort of the research they pursued. One possible explanation for this result is that social science research isn't constrained only by code but by other inputs into the process like developing ideas, designing research, and collecting data. To assess this, we asked participants which areas of research were a major constraint on producing more and better research-specifically, "How much does each of the following currently limit the quantity and quality of research you produce?" Figure 7 plots non-coding agent users' responses to those questions against how much more the treated participants and early adopters used AI for each step in the research process. Research bottlenecks and AI use. Plots array research steps based on how much of a constraint participants who didn't use coding agents said the step was to producing more or better research. The y-axis shows how much treated participants and early-adopter researchers used AI for the step relative to the control group. Error bars show 95% CIs. As Figure 4 showed, few researchers in the treated or control groups used AI to come up with ideas. But coming up with ideas wasn't a commonly reported bottleneck. About a third of control participants called data cleaning and coding a moderate or major constraint, and both treated participants and early adopters used AI substantially more for that task. However, some of the most common bottlenecks were finding and accessing suitable data and actually writing the paper. For these tasks, treated participants looked quite similar to controls in their AI use, while early adopters reported substantially more AI use. These patterns suggest that access to coding agents to accelerate coding and analysis may be insufficient to improve social science output. But patterns of use among early adopters suggest that more thoroughly molding a research workflow around AI, like using coding agents to categorize a substantial corpus of qualitative text or consolidate new public data, could deliver stronger gains. Researchers' views of the implications of AI How did exposure to coding agents change researchers' views of AI? We asked a suite of questions about what researchers predicted for the future. We didn't preregister most of these questions, so we treat the results as exploratory. Early adopters were more optimistic that AI would make social science better and make social scientists more productive (Figure 8). Treated participants were more optimistic than controls, on average, although the difference was small and marginally significant. Still, these patterns suggest that coding agent use is associated with greater positivity about AI's future impact. We also asked whether participants expected AI to be as good as the best researchers by 2030 for a variety of tasks. Researchers overwhelmingly expected AI to match the best humans in data analysis (89%), data gathering (73%), and writing (70%). Fewer expected AI capabilities to match humans in the full research cycle (36%) or in deriving breakthrough findings (29%). Early adopters were more optimistic across the areas we asked about; there was very little difference between treated and control groups. Taken together, the findings suggest that random exposure to coding agents-and by extension, use of AI-didn't change researchers' expectations of AI's capabilities. Researchers' predictions about AI and institutional change. Bars show each group's six-month mean, adjusted for discipline, career stage, and prior AI use (prior AI use is not adjusted for in the early-adopter comparison). Lines show 95% CIs. Stars mark differences from control: * p < 0.05, ** p < 0.01, *** p < 0.001. What other changes do researchers expect, for both collaborations in the field and the institutions through which they work? We predicted that exposure to coding agents would reduce researchers' interest in collaborative research, but we found little difference between the control and treated groups on whether they said they were likely to coauthor their next research project. Finally, we asked researchers how they expected AI to reshape their field as a whole. Most respondents expected that by 2030, AI would be used extensively in review and publication. They also anticipated that an increase in the volume of published research would fracture scholarly communities. However, across these predictions, there were few differences by coding agent exposure. Small differences did emerge when we asked about employment, promotion, and training. Treated participants were somewhat less likely to expect labor-replacing institutional changes, such as layoffs of tenured faculty and dropping coding and statistics classes from doctoral programs. Perhaps experience with prompting coding agents showed researchers that human input remained valuable for research output. Together, these results provide mixed evidence on how exposure to coding agents affects how researchers view AI and think about the future. Researchers with ambitious expectations about the trajectory of AI capabilities selected into early adoption of coding agents. But exposure to coding agents, at least in this sample, did little to change researchers' views relative to controls. Discussion This study evaluates the effect of coding agents on social scientists' research productivity. Early adoption of coding agents was associated with increased research output, and this research scored higher on an LLM-based quality measure. Randomly assigning access to coding agents increased AI use and the number of projects started, but it didn't increase the number of papers posted or submitted to journals over the course of six months, and it had no detectable impact on research quality compared with controls. Treated participants primarily increased AI use to do coding and robustness checks"

```python
def check(ctx):
    return ctx.require('anthropic', r'Their AI use did increase.*data cleaning; analysis and coding; robustness checks', r'Compared with the control group, treated participants were.*data cleaning.*analysis.*robustness checks')
```

### PASS · e18-project-increase (comparison, MIT–Anthropic trial)
> Claim: started fourteen percent more empirical projects

Source ([primary-anthropic-social-science-rct](https://www.anthropic.com/research/social-science-rct)): "Treated participants started 14% more empirical projects than control participants, but they didn't submit or post significantly more papers (Figure 5A)."

```python
def check(ctx):
    return ctx.require('anthropic', r'Treated participants started 14% more empirical projects than control participants')
```

### PASS · e21-automated-grader (comparison, MIT–Anthropic trial)
> Claim: an automated Claude Opus 5.5 grader scored their drafts no higher on quality or effort

Source ([primary-anthropic-social-science-rct](https://www.anthropic.com/research/social-science-rct)): "An automated grader (Claude Opus 5.5) assessed both the quality of papers and the effort they would have taken without an LLM. … Treated participants, in contrast, produced papers that scored no better or worse than the control group's, suggesting that Claude Code access didn't substantially raise the quality or effort of the research they pursued."

```python
def check(ctx):
    return ctx.require('anthropic', r'An automated grader \(Claude Opus 5\.5\) assessed both the quality of papers and the effort they would have taken without an LLM', r'Treated participants, in contrast, produced papers that scored no better or worse than the control group.s')
```

### PASS · e23-baseline-adjustment (qualifier, MIT–Anthropic trial)
> Claim: even after adjusting for prior output

Source ([primary-anthropic-social-science-rct](https://www.anthropic.com/research/social-science-rct)): "However, in these comparisons we control for early adopters' baseline productivity (their output in the six months prior to the initial survey, mostly before they had started using coding agents themselves)."

```python
def check(ctx):
    return ctx.require('anthropic', r'we control for early adopters. baseline productivity \(their output in the six months prior to the initial survey')
```

### PASS · e25-later-papers (qualifier, MIT–Anthropic trial)
> Claim: extra papers may still arrive later

Source ([primary-anthropic-social-science-rct](https://www.anthropic.com/research/social-science-rct)): "So it's possible that these researchers will submit or post more papers in later periods."

```python
def check(ctx):
    return ctx.require('anthropic', r'possible that these researchers will submit or post more papers in later periods')
```

### PASS · e27-reported-bottlenecks (attribution, MIT–Anthropic trial)
> Claim: researchers called finding data and writing prose their main bottlenecks, not coding

Source ([primary-anthropic-social-science-rct](https://www.anthropic.com/research/social-science-rct)): "Participants reported that data availability and writing, rather than coding and data management, were the key barriers to producing more and better research."

```python
def check(ctx):
    return ctx.require('anthropic', r'Participants reported that data availability and writing, rather than coding and data management, were the key barriers')
```

### PASS · e28-cli-task-scope (qualifier, MIT–Anthropic trial)
> Claim: the command-line tool stayed mostly inside coding and robustness checks rather than broader tasks like organizing qualitative text

Source ([primary-anthropic-social-science-rct](https://www.anthropic.com/research/social-science-rct)): "Treated participants primarily increased AI use to do coding and robustness checks, without pointing it toward other bottlenecks such as finding and accessing data. … But patterns of use among early adopters suggest that more thoroughly molding a research workflow around AI, like using coding agents to categorize a substantial corpus of qualitative text or consolidate new public data, could deliver stronger gains."

Note: This describes observed use, not a restriction on what the tool can do.

```python
def check(ctx):
    return ctx.require('anthropic', r'Treated participants primarily increased AI use to do coding and robustness checks', r'patterns of use among early adopters suggest.*categorize a substantial corpus of qualitative text', note='This describes observed use, not a restriction on what the tool can do.')
```

### PASS · e29-persistent-gaps (comparison, MIT–Anthropic trial)
> Claim: equal access did not close adoption gaps

Source ([primary-anthropic-social-science-rct](https://www.anthropic.com/research/social-science-rct)): "Gaps in coding agent use between disciplines narrowed somewhat in the treated group, particularly between economics and sociology, but meaningful gaps persisted-and in some cases increased."

```python
def check(ctx):
    return ctx.require('anthropic', r'in the treated group.*meaningful gaps persisted.and in some cases increased')
```

### PASS · e30-university-gap (comparison, MIT–Anthropic trial)
> Claim: Six months in, sixty-six percent of treated scholars at top twenty-five universities still used coding agents versus forty-one percent elsewhere

Source ([primary-anthropic-social-science-rct](https://www.anthropic.com/research/social-science-rct)): "For example, six months after receiving Claude access, 66% of researchers at top-25 institutions were using a coding agent, compared with 41% outside of the top 25."

```python
def check(ctx):
    return ctx.require('anthropic', r'six months after receiving Claude access, 66% of researchers at top-25 institutions were using a coding agent, compared with 41% outside of the top 25')
```

### PASS · e34-hono-release (attribution, Hono release)
> Claim: On December 8th, the Hono team released version five as an explicit agent-first framework

Source ([primary-hono-v5-agent-first-cli](https://github.com/honojs/hono/releases/tag/v5.0.0)): "yusukebe released this 08 Dec … Hono v5.0.0 is now available! … Smaller, and the first agent-first Hono."

```python
def check(ctx):
    return ctx.require('hono', r'yusukebe\s+released this\s+08 Dec', r'Hono v5\.0\.0 is now available', r'the first agent-first Hono')
```

### PASS · e37-cli-audience (qualifier, Hono release)
> Claim: a command-line runner built for coding agents

Source ([primary-hono-v5-agent-first-cli](https://github.com/honojs/hono/releases/tag/v5.0.0)): "Hono CLI is a command-line tool made for coding agents."

```python
def check(ctx):
    return ctx.require('hono', r'Hono CLI is a command-line tool made for coding agents')
```

### PASS · e38-direct-app-load (comparison, Hono release)
> Claim: Instead of booting a background dev server on a network port, Hono CLI loads the app directly

Source ([x-honojs](https://x.com/honojs/status/2130138379635560496)): "It loads your app directly, so no dev server and no port."

```python
def check(ctx):
    return ctx.require('honojs', r'It loads your app directly, so no dev server and no port')
```

### PASS · e40-benchmark-attribution (attribution, Hono release)
> Claim: In Hono's internal benchmarks

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-08/audit/sources/2026-12-08/scan-framing.txt)): "framing (GitHub (honojs/hono)): Official Hono v5.0.0 release notes by maintainer Yusuke Wada (yusukebe); Agent DX run counts and token savings are maintainer-reported, not independent benchmark replication."

```python
def check(ctx):
    return ctx.require('framing', r'Agent DX run counts and token savings are maintainer-reported')
```

### PASS · e41-replication-status (qualifier, Hono release)
> Claim: which have not been independently replicated

Source ([x-honojs](https://x.com/honojs/status/2130138379635560496)): "AFFILIATION NOTE (scan): Same-author thread continuation reporting internal Agent DX benchmarks by @honojs; not independently replicated."

```python
def check(ctx):
    return ctx.require('honojs', r'internal Agent DX benchmarks by @honojs; not independently replicated')
```

### PASS · e42-baseline-starts (number, Hono release)
> Claim: coding agents using standard setups started a dev server in all fifteen test runs

Source ([primary-hono-v5-agent-first-cli](https://github.com/honojs/hono/releases/tag/v5.0.0)): "We asked agents to add endpoints to a project made by create-hono for Cloudflare Workers. … Without Hono CLI, the agent started a dev server in 15 of 15 runs."

Note: Specific no-CLI Cloudflare Workers setup, not all standard setups.

```python
def check(ctx):
    return ctx.require('hono', r'project made by create-hono for Cloudflare Workers', r'Without Hono CLI, the agent started a dev server in 15 of 15 runs', note='Specific no-CLI Cloudflare Workers setup, not all standard setups.')
```

### PASS · e43-unfinished-runs (qualifier, Hono release)
> Claim: sometimes hanging forever

Source ([primary-hono-v5-agent-first-cli](https://github.com/honojs/hono/releases/tag/v5.0.0)): "Some runs never finished, because the server kept running."

```python
def check(ctx):
    return ctx.require('hono', r'Some runs never finished, because the server kept running')
```

### PASS · e44-baseline-server-stops (number, Hono release)
> Claim: in twenty-four of forty-four runs killed other projects' servers on the same machine

Source ([primary-hono-v5-agent-first-cli](https://github.com/honojs/hono/releases/tag/v5.0.0)): "Without Hono CLI, 24 of 44 runs stopped the dev servers of other projects on the machine with a command like pkill -f vite."

```python
def check(ctx):
    return ctx.require('hono', r'Without Hono CLI, 24 of 44 runs stopped the dev servers of other projects on the machine')
```

### PASS · e45-cli-server-starts (number, Hono release)
> Claim: With Hono's direct CLI, zero of fifteen started a server

Source ([primary-hono-v5-agent-first-cli](https://github.com/honojs/hono/releases/tag/v5.0.0)): "With Hono CLI and the skill, the agent started a server in 0 of 15 runs, and all runs passed."

Note: The tested configuration included the skill.

```python
def check(ctx):
    return ctx.require('hono', r'With Hono CLI and the skill, the agent started a server in 0 of 15 runs', note='The tested configuration included the skill.')
```

### PASS · e46-cli-tests-passed (number, Hono release)
> Claim: all fifteen passed

Source ([primary-hono-v5-agent-first-cli](https://github.com/honojs/hono/releases/tag/v5.0.0)): "With Hono CLI and the skill, the agent started a server in 0 of 15 runs, and all runs passed."

```python
def check(ctx):
    return ctx.require('hono', r'With Hono CLI and the skill, the agent started a server in 0 of 15 runs, and all runs passed')
```

### PASS · e47-cli-server-stops (number, Hono release)
> Claim: zero of eighty-four killed neighboring processes

Source ([primary-hono-v5-agent-first-cli](https://github.com/honojs/hono/releases/tag/v5.0.0)): "Without Hono CLI, 24 of 44 runs stopped the dev servers of other projects on the machine with a command like pkill -f vite. … With Hono CLI, it was 0 of 84 runs."

Note: Neighboring processes here means other projects’ dev servers, the measured outcome.

```python
def check(ctx):
    return ctx.require('hono', r'Without Hono CLI, 24 of 44 runs stopped the dev servers of other projects on the machine', r'With Hono CLI, it was 0 of 84 runs', note='Neighboring processes here means other projects’ dev servers, the measured outcome.')
```

### PASS · e51-cohere-launch-date (attribution, Cohere Transcribe)
> Claim: Cohere's open-weight speech recognition launch on December 7th

Source ([primary-cohere-transcribe-2-open-asr](https://cohere.com/blog/transcribe-2)): "Dec 07, 2026 … Today, we're releasing Cohere Transcribe 2 and Transcribe 2 Nano, two open-weight models that set a new standard for transcription accuracy and efficiency. … Cohere Transcribe 2: Open-Weight Speech Recognition | Cohere"

```python
def check(ctx):
    return ctx.require('cohere', r'Dec\s+0?7,\s+2026', r'Today, we.re releasing Cohere Transcribe 2 and Transcribe 2 Nano, two open-weight models', r'open-weight speech recognition')
```

### PASS · e52-model-launch-specs (attribution, Cohere Transcribe)
> Claim: Cohere shipped Transcribe 2, a two billion parameter model, alongside a four hundred fifty million parameter Nano variant under an Apache two point zero license

Source ([primary-cohere-transcribe-2-open-asr](https://cohere.com/blog/transcribe-2)): "Today, we're releasing Cohere Transcribe 2 and Transcribe 2 Nano, two open-weight models that set a new standard for transcription accuracy and efficiency. … 2B (Transcribe 2) … 450M (Transcribe 2 Nano) … Both models are released under Apache 2.0, with the flexibility to run them on-device, in your own cloud environment or Model Vault, or via OpenRouter for $0.000025 (Transcribe 2) and $0.00000833 (Transcribe 2 Nano) per second of audio."

```python
def check(ctx):
    return ctx.require('cohere', r'Today, we.re releasing Cohere Transcribe 2 and Transcribe 2 Nano', r'\b2B\s*\(Transcribe 2\)', r'\b450M\s*\(Transcribe 2 Nano\)', r'Both models are released under Apache 2\.0')
```

### PASS · e53-full-parameter-count (number, Cohere Transcribe)
> Claim: a two billion parameter model

Source ([primary-cohere-transcribe-2-open-asr](https://cohere.com/blog/transcribe-2)): "2B (Transcribe 2)"

```python
def check(ctx):
    return ctx.require('cohere', r'\b2B\s*\(Transcribe 2\)')
```

### PASS · e54-nano-parameter-count (number, Cohere Transcribe)
> Claim: a four hundred fifty million parameter Nano variant

Source ([primary-cohere-transcribe-2-open-asr](https://cohere.com/blog/transcribe-2)): "Meet Transcribe 2 Nano: a 450M-parameter option that brings rapid, accurate transcription to the edge."

```python
def check(ctx):
    return ctx.require('cohere', r'Transcribe 2 Nano: a 450M-parameter option')
```

### PASS · e55-apache-license (qualifier, Cohere Transcribe)
> Claim: under an Apache two point zero license

Source ([primary-cohere-transcribe-2-open-asr](https://cohere.com/blog/transcribe-2)): "Both models are released under Apache 2.0, with the flexibility to run them on-device, in your own cloud environment or Model Vault, or via OpenRouter for $0.000025 (Transcribe 2) and $0.00000833 (Transcribe 2 Nano) per second of audio."

```python
def check(ctx):
    return ctx.require('cohere', r'Both models are released under Apache 2\.0')
```

### PASS · e56-model-features (attribution, Cohere Transcribe)
> Claim: Both add word-level timestamps, automatic language detection, and clean or verbatim modes across fourteen languages

Source ([primary-cohere-transcribe-2-open-asr](https://cohere.com/blog/transcribe-2)): "Both models deliver significant throughput improvements and introduce several features requested by our community and enterprise partners: best-in-class word-level timestamps, automatic language detection and configurable verbatim and clean transcription modes. … trained on 14 languages:"

```python
def check(ctx):
    return ctx.require('cohere', r'Both models.*word-level timestamps, automatic language detection and configurable verbatim and clean transcription modes', r'trained on 14 languages|14 languages supported by Cohere Transcribe')
```

### PASS · e57-language-count (number, Cohere Transcribe)
> Claim: across fourteen languages

Source ([primary-cohere-transcribe-2-open-asr](https://cohere.com/blog/transcribe-2)): "FLEURS reflects the average across 14 languages supported by Cohere Transcribe 2."

```python
def check(ctx):
    return ctx.require('cohere', r'14 languages supported by Cohere Transcribe')
```

### PASS · e58-offline-throughput (comparison, Cohere Transcribe)
> Claim: offline throughput topping eight thousand seven hundred times real time on H200 hardware

Source ([primary-cohere-transcribe-2-open-asr](https://cohere.com/blog/transcribe-2)): "Batch-offline throughput … Transcribe 2 maintains the lowest English WER and runs at over 8,700× real time, more than 30× faster than the next most accurate model, Ishiki Labs' Ishiki-ASR-1.0. … Results measured on NVIDIA H200 GPUs."

```python
def check(ctx):
    return ctx.require('cohere', r'Batch-offline throughput', r'Transcribe 2 maintains the lowest English WER and runs at over 8,700× real time', r'Results measured on NVIDIA H200 GPUs')
```

### PASS · e59-english-far-field-lead (comparison, Cohere Transcribe)
> Claim: Transcribe 2 leads open models on English benchmarks and noisy far-field audio

Source ([primary-cohere-transcribe-2-open-asr](https://cohere.com/blog/transcribe-2)): "Transcribe 2 is now the highest-ranked open-weight model on the Hugging Face Open ASR Leaderboard, across both English and multilingual evaluation tracks. … On CHiME-6, natural multi-speaker conversations recorded with distant microphones, Transcribe 2 outperforms every model we evaluated, including commercial APIs. … Transcribe 2 takes the top spot on the Far-Field ASR Leaderboard, which evaluates speech recognition on audio captured at a distance from the speaker."

Note: Supported for the cited benchmarks, not every noisy-audio test.

```python
def check(ctx):
    return ctx.require('cohere', r'highest-ranked open-weight model.*across both English and multilingual evaluation tracks', r'On CHiME-6, natural multi-speaker conversations recorded with distant microphones, Transcribe 2 outperforms every model we evaluated', r'Transcribe 2 takes the top spot on the Far-Field ASR Leaderboard', note='Supported for the cited benchmarks, not every noisy-audio test.')
```

### PASS · e61-nano-english-api (comparison, Cohere Transcribe)
> Claim: edges out commercial APIs like ElevenLabs Scribe version three in English

Source ([primary-cohere-transcribe-2-open-asr](https://cohere.com/blog/transcribe-2)): "Transcribe 2 Nano also manages to outperform commercial APIs including ElevenLabs Scribe v3 and Mistral Voxtral Mini Transcribe 3 on English, with a WER of 5.22%."

```python
def check(ctx):
    return ctx.require('cohere', r'Transcribe 2 Nano also manages to outperform commercial APIs including ElevenLabs Scribe v3.*on English, with a WER of 5\.22%')
```

### PASS · e62-commercial-test-leads (comparison, Cohere Transcribe)
> Claim: Microsoft and ElevenLabs still lead on some European and code-switching tests

Source ([primary-cohere-transcribe-2-open-asr](https://cohere.com/blog/transcribe-2)): "On code-switching, common in multinational business settings, Transcribe 2 is the strongest open-weight model by a wide margin: it makes 64% fewer errors than NVIDIA Nemotron 3.5 Transcribe on SwitchLingua and trails only Microsoft MAI-Transcribe-2 on CS-FLEURS."

Note: The European table also puts ElevenLabs ahead on the six-language average: ElevenLabs Scribe v3 2.45 2.96 2.38 2.56 1.81 1.99 3.00 Cohere Transcribe 2 2.55

```python
def check(ctx):
    q = ctx.find('cohere', r'trails only Microsoft MAI-Transcribe-2 on CS-FLEURS')
    eu = ctx.find('cohere', r'ElevenLabs Scribe v3\s+2\.45\s+2\.96\s+2\.38\s+2\.56\s+1\.81\s+1\.99\s+3\.00\s+Cohere Transcribe 2\s+2\.55')
    if q and eu:
        return ctx.ok('cohere', q, 'The European table also puts ElevenLabs ahead on the six-language average: ' + eu)
    return ctx.need('cohere', q, 'Verify the European leaderboard rows and the intended scope of the comparison.')
```

### PASS · e63-no-native-streaming (qualifier, Cohere Transcribe)
> Claim: the models only process finished audio clips, not live streams

Source ([primary-cohere-transcribe-2-simonw](https://simonwillison.net/2026/Dec/7/transcribe-2/)): "Live transcription isn't supported directly by the models, but Claude Opus 5.5 figured out we could detect small pauses in the audio and process everything from the starting point to that pause, then continually re-process the clip as it grows longer up to a cap of 20 seconds."

Note: Each model invocation receives a clip; the recording as a whole need not end.

```python
def check(ctx):
    return ctx.require('cohere2', r'Live transcription isn.t supported directly by the models.*re-process the clip as it grows longer', note='Each model invocation receives a clip; the recording as a whole need not end.')
```

### PASS · e64-phone-remote-app (attribution, Willison transcription app)
> Claim: developer Simon Willison used Claude Code remotely from his phone to build a local web app

Source ([primary-cohere-transcribe-2-simonw](https://simonwillison.net/2026/Dec/7/transcribe-2/)): "Simon Willison's Weblog … I had Claude Opus 5.5 help build a web app for exercising the models which upgrades them to handle live transcription. … I read about the new models on my phone this morning, and since I have Claude Code Remote Control configured I kicked off a remote session on my MacBook Pro to have Claude install the model and figure out how to run it. … After some iteration-almost all of it through my phone, previewing the app via Tailscale-I had something that worked really well."

```python
def check(ctx):
    return ctx.require('cohere2', r'Simon Willison.s Weblog', r'I had Claude Opus 5\.5 help build a web app', r'on my phone.*Claude Code Remote Control configured.*remote session on my MacBook Pro', r'almost all of it through my phone')
```

### PASS · e65-pause-workaround (attribution, Willison transcription app)
> Claim: detects brief pauses and re-transcribes growing clips up to twenty seconds

Source ([primary-cohere-transcribe-2-simonw](https://simonwillison.net/2026/Dec/7/transcribe-2/)): "Live transcription isn't supported directly by the models, but Claude Opus 5.5 figured out we could detect small pauses in the audio and process everything from the starting point to that pause, then continually re-process the clip as it grows longer up to a cap of 20 seconds."

```python
def check(ctx):
    return ctx.require('cohere2', r'detect small pauses in the audio.*continually re-process the clip as it grows longer up to a cap of 20 seconds')
```

### PASS · e66-clip-cap (number, Willison transcription app)
> Claim: up to twenty seconds

Source ([primary-cohere-transcribe-2-simonw](https://simonwillison.net/2026/Dec/7/transcribe-2/)): "Live transcription isn't supported directly by the models, but Claude Opus 5.5 figured out we could detect small pauses in the audio and process everything from the starting point to that pause, then continually re-process the clip as it grows longer up to a cap of 20 seconds."

```python
def check(ctx):
    return ctx.require('cohere2', r're-process the clip as it grows longer up to a cap of 20 seconds')
```

### PASS · e67-live-word-updates (qualifier, Willison transcription app)
> Claim: updating words live as speech arrives

Source ([primary-cohere-transcribe-2-simonw](https://simonwillison.net/2026/Dec/7/transcribe-2/)): "The best feature is the live transcription mode, which displays results directly as you talk. … The UI occasionally has to replace a word-"ocean" becoming "oceonography" for example-when the extended audio clip reveals that the original guess was incorrect."

```python
def check(ctx):
    return ctx.require('cohere2', r'live transcription mode, which displays results directly as you talk', r'The UI occasionally has to replace a word.*when the extended audio clip reveals')
```

### PASS · oe1-trial-company-report (objection, MIT–Anthropic trial)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-08/audit/sources/2026-12-08/scan-framing.txt)): "framing (Anthropic (Lyttelton, Massenkoff, and Wilmers)): Preregistered randomized controlled trial by Anthropic and MIT researchers (400 treated, 560 control, 248 non-randomized early adopters); paper quality and effort scores rely on an automated Claude Opus 5.5 grader and have not been peer-reviewed."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'framing \(Anthropic.*Preregistered randomized controlled trial by Anthropic and MIT researchers')
    if not ctx.art_has(r'(?i)\b(?:company[- ]reported|first[- ]party|Anthropic(?: and MIT)? (?:researchers )?(?:reported|published)|MIT and Anthropic researchers published)\b'):
        return ctx.fail('framing', q, 'Identify this as a report from the study team, including Anthropic.')
    return ctx.ok('framing', q)
```

### PASS · oe3-early-adopter-selection (objection, MIT–Anthropic trial)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-08/audit/sources/2026-12-08/scan-framing.txt)): "framing (Anthropic (Lyttelton, Massenkoff, and Wilmers)): Preregistered randomized controlled trial by Anthropic and MIT researchers (400 treated, 560 control, 248 non-randomized early adopters); paper quality and effort scores rely on an automated Claude Opus 5.5 grader and have not been peer-reviewed."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'248 non-randomized early adopters')
    if not ctx.art_has(r'(?is)early adopters.{0,100}(?:sought out coding agents on their own|self-selected|were not randomized|adopted voluntarily)|(?:self-selected|non[- ]randomized) early adopters'):
        return ctx.fail('framing', q, 'Distinguish self-selected early adopters from the randomized groups.')
    return ctx.ok('framing', q)
```

### PASS · oe4-automated-scoring (objection, MIT–Anthropic trial)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-08/audit/sources/2026-12-08/scan-framing.txt)): "framing (Anthropic (Lyttelton, Massenkoff, and Wilmers)): Preregistered randomized controlled trial by Anthropic and MIT researchers (400 treated, 560 control, 248 non-randomized early adopters); paper quality and effort scores rely on an automated Claude Opus 5.5 grader and have not been peer-reviewed."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'paper quality and effort scores rely on an automated Claude Opus 5\.5 grader')
    if not ctx.art_has(r'(?is)automated Claude Opus (?:5\.5|five point five) grader.{0,100}quality.{0,30}effort'):
        return ctx.fail('framing', q, 'Attribute quality and effort scores to the automated Claude Opus 5.5 grader.')
    return ctx.ok('framing', q)
```

### PASS · oe5-hono-maintainer-report (objection, Hono release)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-08/audit/sources/2026-12-08/scan-framing.txt)): "framing (GitHub (honojs/hono)): Official Hono v5.0.0 release notes by maintainer Yusuke Wada (yusukebe); Agent DX run counts and token savings are maintainer-reported, not independent benchmark replication."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Agent DX run counts and token savings are maintainer-reported')
    if not ctx.art_has(r'(?i)Hono.s internal benchmarks|maintainer[- ]reported.{0,40}(?:benchmarks|Agent DX)|Hono.{0,30}reported.{0,30}its own benchmarks'):
        return ctx.fail('framing', q, 'Attribute the benchmark results to Hono maintainers.')
    return ctx.ok('framing', q)
```

### PASS · oe6-hono-replication (objection, Hono release)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-08/audit/sources/2026-12-08/scan-framing.txt)): "framing (GitHub (honojs/hono)): Official Hono v5.0.0 release notes by maintainer Yusuke Wada (yusukebe); Agent DX run counts and token savings are maintainer-reported, not independent benchmark replication."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'not independent benchmark replication')
    if not ctx.art_has(r'(?is)(?:Hono|Agent DX).{0,180}(?:not(?: yet)? (?:been )?independently replicated|no independent replication)'):
        return ctx.fail('framing', q, 'State that the Hono benchmark results were not independently replicated.')
    return ctx.ok('framing', q)
```

### PASS · oe9-willison-workaround (objection, Willison transcription app)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-08/audit/sources/2026-12-08/scan-framing.txt)): "framing (Simon Willison's Weblog): Independent developer hands-on report documenting local model sizes and a live-transcription workaround built with Claude Opus 5.5."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Independent developer hands-on report documenting local model sizes and a live-transcription workaround')
    if not ctx.art_has(r'(?is)Simon Willison.{0,240}(?:built|build).{0,240}(?:re-transcribes|re-processes|retranscribes|workaround)'):
        return ctx.fail('framing', q, 'Identify Willison’s hands-on app as a workaround, not native streaming or an independent benchmark audit.')
    return ctx.ok('framing', q)
```

## takeaways

### FAIL · ot2-trial-peer-review (objection, Claude Code trial)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-08/audit/sources/2026-12-08/scan-framing.txt)): "framing (Anthropic (Lyttelton, Massenkoff, and Wilmers)): Preregistered randomized controlled trial by Anthropic and MIT researchers (400 treated, 560 control, 248 non-randomized early adopters); paper quality and effort scores rely on an automated Claude Opus 5.5 grader and have not been peer-reviewed."

Note: State the lack of peer review.

```python
def check(ctx):
    q = ctx.find('framing', r'have not been peer-reviewed')
    if not ctx.art_has(r'(?i)\b(?:preprint|not(?: yet)? peer[- ]reviewed|has(?:n.t| not) been peer[- ]reviewed|have(?:n.t| not) been peer[- ]reviewed)\b'):
        return ctx.fail('framing', q, 'State the lack of peer review.')
    return ctx.ok('framing', q)
```

### FAIL · t09-paper-postings (comparison, Claude Code trial)
> Claim: posted no more papers

Source ([primary-anthropic-social-science-rct](https://www.anthropic.com/research/social-science-rct)): "Treated participants started 14% more empirical projects than control participants, but they didn't submit or post significantly more papers (Figure 5A)."

Note: No significant increase in submissions or postings is not a literal no-increase result for postings.

```python
def check(ctx):
    return ctx.support_or_contradict('anthropic', r'treated participants posted exactly as many papers as control participants', r'didn.t submit or post significantly more papers', 'No significant increase in submissions or postings is not a literal no-increase result for postings.')
```

### FAIL · t12-bottleneck-causality (qualifier, Claude Code trial)
> Claim: because data access and writing remained the main bottlenecks

Source ([primary-anthropic-social-science-rct](https://www.anthropic.com/research/social-science-rct)): "These null results on research quality and papers submitted or posted could reflect the limited range of research tasks the treated researchers applied coding agents to."

Note: The source offers a possible explanation and reports perceived bottlenecks; it does not establish causality.

```python
def check(ctx):
    q = ctx.find('anthropic', r'These null results.*could reflect the limited range of research tasks')
    if q:
        return ctx.fail('anthropic', q, 'The source offers a possible explanation and reports perceived bottlenecks; it does not establish causality.')
    return ctx.need('anthropic', None, 'Verify whether the causal explanation was tested.')
```

### PASS · ot1-trial-company-report (objection, Claude Code trial)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-08/audit/sources/2026-12-08/scan-framing.txt)): "framing (Anthropic (Lyttelton, Massenkoff, and Wilmers)): Preregistered randomized controlled trial by Anthropic and MIT researchers (400 treated, 560 control, 248 non-randomized early adopters); paper quality and effort scores rely on an automated Claude Opus 5.5 grader and have not been peer-reviewed."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'framing \(Anthropic.*Preregistered randomized controlled trial by Anthropic and MIT researchers')
    if not ctx.art_has(r'(?i)company[- ]reported|first[- ]party|MIT and Anthropic randomized trial|(?:MIT and Anthropic|Anthropic and MIT) (?:researchers )?(?:reported|published)'):
        return ctx.fail('framing', q, 'Identify the report as coming from the study team, including Anthropic.')
    return ctx.ok('framing', q)
```

### PASS · ot3-automated-quality (objection, Claude Code trial)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-08/audit/sources/2026-12-08/scan-framing.txt)): "framing (Anthropic (Lyttelton, Massenkoff, and Wilmers)): Preregistered randomized controlled trial by Anthropic and MIT researchers (400 treated, 560 control, 248 non-randomized early adopters); paper quality and effort scores rely on an automated Claude Opus 5.5 grader and have not been peer-reviewed."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'paper quality and effort scores rely on an automated Claude Opus 5\.5 grader')
    if not ctx.art_has(r'(?i)automated quality ratings|automated (?:Claude Opus (?:5\.5|five point five)|LLM|AI) grad(?:er|ing)|(?:quality|drafts|papers).{0,50}(?:rated|graded|scored) by Claude Opus (?:5\.5|five point five)'):
        return ctx.fail('framing', q, 'Qualify the reported quality comparison as automated grading.')
    return ctx.ok('framing', q)
```

### PASS · ot4-hono-maintainer-report (objection, Hono v5 release)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-08/audit/sources/2026-12-08/scan-framing.txt)): "framing (GitHub (honojs/hono)): Official Hono v5.0.0 release notes by maintainer Yusuke Wada (yusukebe); Agent DX run counts and token savings are maintainer-reported, not independent benchmark replication."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Agent DX run counts and token savings are maintainer-reported')
    if not ctx.art_has(r'(?i)Hono.s internal benchmarks|maintainer[- ]reported.{0,40}(?:benchmarks|Agent DX)|Hono.{0,30}reported.{0,30}its own benchmarks'):
        return ctx.fail('framing', q, 'Attribute the benchmark results to Hono maintainers.')
    return ctx.ok('framing', q)
```

### PASS · ot5-hono-replication (objection, Hono v5 release)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-08/audit/sources/2026-12-08/scan-framing.txt)): "framing (GitHub (honojs/hono)): Official Hono v5.0.0 release notes by maintainer Yusuke Wada (yusukebe); Agent DX run counts and token savings are maintainer-reported, not independent benchmark replication."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'not independent benchmark replication')
    if not ctx.art_has(r'(?is)(?:Hono|Agent DX).{0,180}(?:not(?: yet)? (?:been )?independently replicated|no independent replication)'):
        return ctx.fail('framing', q, 'State that the Hono benchmark results were not independently replicated.')
    return ctx.ok('framing', q)
```

### PASS · t01-trial-duration (number, Claude Code trial)
> Claim: six-month

Source ([primary-anthropic-social-science-rct](https://www.anthropic.com/research/social-science-rct)): "We then surveyed them and a control group over the following six months."

```python
def check(ctx):
    return ctx.require('anthropic', r'surveyed them and a control group over the following six months')
```

### PASS · t02-trial-team (attribution, Claude Code trial)
> Claim: MIT and Anthropic randomized trial

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-08/audit/sources/2026-12-08/scan-framing.txt)): "framing (Anthropic (Lyttelton, Massenkoff, and Wilmers)): Preregistered randomized controlled trial by Anthropic and MIT researchers (400 treated, 560 control, 248 non-randomized early adopters); paper quality and effort scores rely on an automated Claude Opus 5.5 grader and have not been peer-reviewed."

```python
def check(ctx):
    return ctx.require('framing', r'Preregistered randomized controlled trial by Anthropic and MIT researchers')
```

### PASS · t03-randomization (qualifier, Claude Code trial)
> Claim: randomized trial

Source ([primary-anthropic-social-science-rct](https://www.anthropic.com/research/social-science-rct)): "In March 2026, we launched a randomized controlled trial in which we randomly assigned access to Claude Code (via two months of a free Claude Max account) to a subset of participants."

```python
def check(ctx):
    return ctx.require('anthropic', r'launched a randomized controlled trial in which we randomly assigned access to Claude Code')
```

### PASS · t04-treated-scientists (number, Claude Code trial)
> Claim: 400 social scientists

Source ([primary-anthropic-social-science-rct](https://www.anthropic.com/research/social-science-rct)): "At baseline, we treated 400 social scientists, compared with 560 control respondents and 248 early adopters."

```python
def check(ctx):
    return ctx.require('anthropic', r'At baseline, we treated 400 social scientists')
```

### PASS · t05-free-access-recipients (attribution, Claude Code trial)
> Claim: social scientists given free Claude Code access

Source ([primary-anthropic-social-science-rct](https://www.anthropic.com/research/social-science-rct)): "We recruited participants over email, targeting quantitative social scientists actively engaged in research. … In March 2026, we launched a randomized controlled trial in which we randomly assigned access to Claude Code (via two months of a free Claude Max account) to a subset of participants."

```python
def check(ctx):
    return ctx.require('anthropic', r'targeting quantitative social scientists actively engaged in research', r'randomly assigned access to Claude Code \(via two months of a free Claude Max account\)')
```

### PASS · t06-free-access (qualifier, Claude Code trial)
> Claim: free Claude Code access

Source ([primary-anthropic-social-science-rct](https://www.anthropic.com/research/social-science-rct)): "In March 2026, we launched a randomized controlled trial in which we randomly assigned access to Claude Code (via two months of a free Claude Max account) to a subset of participants."

```python
def check(ctx):
    return ctx.require('anthropic', r'access to Claude Code \(via two months of a free Claude Max account\)')
```

### PASS · t07-project-comparator (comparison, Claude Code trial)
> Claim: researchers started 14 percent more empirical projects

Source ([primary-anthropic-social-science-rct](https://www.anthropic.com/research/social-science-rct)): "Treated participants started 14% more empirical projects than control participants, but they didn't submit or post significantly more papers (Figure 5A)."

```python
def check(ctx):
    return ctx.require('anthropic', r'Treated participants started 14% more empirical projects than control participants')
```

### PASS · t08-project-percentage (number, Claude Code trial)
> Claim: 14 percent more empirical projects

Source ([primary-anthropic-social-science-rct](https://www.anthropic.com/research/social-science-rct)): "Treated participants started 14% more empirical projects than control participants, but they didn't submit or post significantly more papers (Figure 5A)."

```python
def check(ctx):
    return ctx.require('anthropic', r'started 14% more empirical projects than control participants')
```

### PASS · t10-quality-comparison (comparison, Claude Code trial)
> Claim: scored no higher on automated quality ratings

Source ([primary-anthropic-social-science-rct](https://www.anthropic.com/research/social-science-rct)): "An automated grader (Claude Opus 5.5) assessed both the quality of papers and the effort they would have taken without an LLM. … Treated participants, in contrast, produced papers that scored no better or worse than the control group's, suggesting that Claude Code access didn't substantially raise the quality or effort of the research they pursued."

```python
def check(ctx):
    return ctx.require('anthropic', r'An automated grader \(Claude Opus 5\.5\) assessed both the quality of papers', r'Treated participants, in contrast, produced papers that scored no better or worse than the control group.s')
```

### PASS · t11-quality-ratings (qualifier, Claude Code trial)
> Claim: automated quality ratings

Source ([primary-anthropic-social-science-rct](https://www.anthropic.com/research/social-science-rct)): "An automated grader (Claude Opus 5.5) assessed both the quality of papers and the effort they would have taken without an LLM."

```python
def check(ctx):
    return ctx.require('anthropic', r'An automated grader \(Claude Opus 5\.5\) assessed both the quality of papers')
```

### PASS · t13-install-size-comparison (comparison, Hono v5 release)
> Claim: Hono v5 cut its install size by 46 percent

Source ([primary-hono-v5-agent-first-cli](https://github.com/honojs/hono/releases/tag/v5.0.0)): "The hono package is about half the size of v4. … Install size 1.32 MB 0.71 MB -46%"

```python
def check(ctx):
    return ctx.require('hono', r'The hono package is about half the size of v4', r'Install size\s+1\.32 MB\s+0\.71 MB\s+-46%')
```

### PASS · t14-install-size-percentage (number, Hono v5 release)
> Claim: 46 percent

Source ([primary-hono-v5-agent-first-cli](https://github.com/honojs/hono/releases/tag/v5.0.0)): "Install size 1.32 MB 0.71 MB -46%"

```python
def check(ctx):
    return ctx.require('hono', r'Install size\s+1\.32 MB\s+0\.71 MB\s+-46%')
```

### PASS · t15-cli-release (attribution, Hono v5 release)
> Claim: shipped a server-free CLI for coding agents

Source ([primary-hono-v5-agent-first-cli](https://github.com/honojs/hono/releases/tag/v5.0.0)): "With v5 we release the tools that help an agent do it well: Hono CLI 1.0, the new starter templates and the Hono skills. … Hono CLI is a command-line tool made for coding agents. … It loads your Hono app directly, so an agent can check the app without starting a server."

```python
def check(ctx):
    return ctx.require('hono', r'With v5 we release the tools.*Hono CLI 1\.0', r'Hono CLI is a command-line tool made for coding agents', r'It loads your Hono app directly, so an agent can check the app without starting a server')
```

### PASS · t16-server-free-cli (qualifier, Hono v5 release)
> Claim: server-free CLI for coding agents

Source ([primary-hono-v5-agent-first-cli](https://github.com/honojs/hono/releases/tag/v5.0.0)): "Hono CLI is a command-line tool made for coding agents. … It loads your Hono app directly, so an agent can check the app without starting a server."

```python
def check(ctx):
    return ctx.require('hono', r'Hono CLI is a command-line tool made for coding agents', r'It loads your Hono app directly, so an agent can check the app without starting a server')
```

### PASS · t17-internal-benchmarks (attribution, Hono v5 release)
> Claim: Hono's internal benchmarks

Source ([x-honojs](https://x.com/honojs/status/2130138379635560496)): "AFFILIATION NOTE (scan): Same-author thread continuation reporting internal Agent DX benchmarks by @honojs; not independently replicated."

```python
def check(ctx):
    return ctx.require('honojs', r'internal Agent DX benchmarks by @honojs')
```

### PASS · t18-replication-status (qualifier, Hono v5 release)
> Claim: not independently replicated

Source ([x-honojs](https://x.com/honojs/status/2130138379635560496)): "AFFILIATION NOTE (scan): Same-author thread continuation reporting internal Agent DX benchmarks by @honojs; not independently replicated."

```python
def check(ctx):
    return ctx.require('honojs', r'internal Agent DX benchmarks by @honojs; not independently replicated')
```

### PASS · t19-passed-test-count (number, Hono v5 release)
> Claim: passed all 15 test runs without starting a server

Source ([primary-hono-v5-agent-first-cli](https://github.com/honojs/hono/releases/tag/v5.0.0)): "With Hono CLI and the skill, the agent started a server in 0 of 15 runs, and all runs passed."

Note: The tested configuration included the skill.

```python
def check(ctx):
    return ctx.require('hono', r'With Hono CLI and the skill, the agent started a server in 0 of 15 runs, and all runs passed', note='The tested configuration included the skill.')
```

### PASS · t20-no-server-start (qualifier, Hono v5 release)
> Claim: without starting a server

Source ([primary-hono-v5-agent-first-cli](https://github.com/honojs/hono/releases/tag/v5.0.0)): "With Hono CLI and the skill, the agent started a server in 0 of 15 runs, and all runs passed."

```python
def check(ctx):
    return ctx.require('hono', r'With Hono CLI and the skill, the agent started a server in 0 of 15 runs')
```

### PASS · t21-neighboring-server-kills (comparison, Hono v5 release)
> Claim: eliminated neighboring server kills across 84 runs

Source ([primary-hono-v5-agent-first-cli](https://github.com/honojs/hono/releases/tag/v5.0.0)): "Without Hono CLI, 24 of 44 runs stopped the dev servers of other projects on the machine with a command like pkill -f vite. … With Hono CLI, it was 0 of 84 runs."

Note: Zero observed in the tested runs, not a universal guarantee.

```python
def check(ctx):
    return ctx.require('hono', r'Without Hono CLI, 24 of 44 runs stopped the dev servers of other projects on the machine', r'With Hono CLI, it was 0 of 84 runs', note='Zero observed in the tested runs, not a universal guarantee.')
```

### PASS · t22-server-kill-run-count (number, Hono v5 release)
> Claim: 84 runs

Source ([primary-hono-v5-agent-first-cli](https://github.com/honojs/hono/releases/tag/v5.0.0)): "With Hono CLI, it was 0 of 84 runs."

```python
def check(ctx):
    return ctx.require('hono', r'With Hono CLI, it was 0 of 84 runs')
```

### PASS · tc01-citation (citation, takeaway 1)

Note: Takeaway 1 cites https://www.anthropic.com/research/social-science-rct, which is listed in the episode sources.json.

```python
def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 1 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 1 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))
```

### PASS · tc02-citation (citation, takeaway 2)

Note: Takeaway 2 cites https://github.com/honojs/hono/releases/tag/v5.0.0, which is listed in the episode sources.json.

```python
def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 2 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 2 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))
```
