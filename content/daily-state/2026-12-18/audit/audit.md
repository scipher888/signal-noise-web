# Executable audit, Daily State of AI 2026-12-18

Each claim is tested by a deterministic Python check against snapshotted source texts and X posts. PASS = the source sentence quoted supports the claim; FAIL = the source contradicts it or a required caveat is missing; NEEDS-HUMAN = opinion or not decidable by string/number match.

| artifact | PASS | FAIL | NEEDS-HUMAN | ERROR |
|---|---|---|---|---|
| episode | 75 | 8 | 37 | 0 |
| takeaways | 18 | 2 | 0 | 0 |

## Sources
- `primary-claude-conjectures-biology-grants`: [Introducing Claude Conjectures](https://www.anthropic.com/conjectures) (sha256 b846af2ddb18…)
- `x-anthropicai`: [X post by @AnthropicAI (Anthropic)](https://x.com/AnthropicAI/status/2133613460378243115) (sha256 d401e031b05e…)
- `x-darioamodei`: [X post by @DarioAmodei (Dario Amodei)](https://x.com/DarioAmodei/status/2133656852638634030) (sha256 af86b1d4b33f…)
- `x-askalphaxiv`: [X post by @askalphaxiv (alphaXiv)](https://x.com/askalphaxiv/status/2133617458837860838) (sha256 187b13226aa3…)
- `x-kimmonismus`: [X post by @kimmonismus (Chubby♨️)](https://x.com/kimmonismus/status/2133645669122425298) (sha256 29efcf1aa18e…)
- `primary-mistral-5-nemochonk-open-weights`: [Mistral 5. Nano and Flash](https://mistral.ai/news/mistral-5/) (sha256 1e3b27c854df…)
- `x-mistralai`: [X post by @MistralAI (Mistral)](https://x.com/MistralAI/status/2133629913743663493) (sha256 b03b363ac0a3…)
- `x-artificialanlys`: [X post by @ArtificialAnlys (Artificial Analysis)](https://x.com/ArtificialAnlys/status/2133640764735598733) (sha256 24cca859b58a…)
- `x-natolambert`: [X post by @natolambert (Nathan Lambert)](https://x.com/natolambert/status/2133614703955898600) (sha256 7780ef747be8…)
- `x-sadalbert10`: [X post by @SadAlbert10 (Sad Albert)](https://x.com/SadAlbert10/status/2133601403113513273) (sha256 228e01799cff…)
- `x-spac89`: [X post by @SPAC89 (Iam_)](https://x.com/SPAC89/status/2133607292570341882) (sha256 b4f8102ff1ef…)
- `primary-gpt63-astra-vending-bench-audit`: [Lies, Damned Lies, and AI Benchmarks](https://hamel.dev/blog/posts/benchmarks/) (sha256 836d0d92a109…)
- `x-luminabench`: [X post by @LuminaBench (Lumina)](https://x.com/LuminaBench/status/2133707996576240067) (sha256 ba6e85e494dc…)
- `x-hamelhusain`: [X post by @HamelHusain (Hamel Husain)](https://x.com/HamelHusain/status/2133598108437316080) (sha256 91b948d63a90…)
- `primary-embeddinggemma-for-biomedicine`: [Introducing EmbeddingGemma for Biomedicine](https://blog.google/innovation-and-ai/technology/health/embeddinggemma-biomed/) (sha256 1c6173a7db31…)
- `x-googledeepmind`: [X post by @GoogleDeepMind (Google DeepMind)](https://x.com/GoogleDeepMind/status/2133608262620561906) (sha256 3cab61bb123b…)
- `scan-framing`: [Morning X-first scan: verification framing per story](https://www.signalandnoise.email/content/daily-state/2026-12-18/audit/sources/2026-12-18/scan-framing.txt) (sha256 4115d3391deb…)
- `primary-claude-conjectures-biology-grants-2`: [Scaling agentic discovery reveals anomalous biological phenomena](https://www.alphaxiv.org/abs/2612.scaling-agentic-discovery-reveals-anomalous-biological-phenomena) (sha256 ae8c554c467c…)
- `primary-mistral-5-nemochonk-open-weights-2`: [Mistral 5 Flash](https://docs.mistral.ai/models/mistral-5-flash) (sha256 fedfac81e3bc…)

## episode

### FAIL · e03-anthropic-summary (attribution, Claude Conjectures)
> Claim: Anthropic publishing hundreds of AI-generated biology conjectures with one hundred million dollars in validation grants

Source ([x-anthropicai](https://x.com/AnthropicAI/status/2133613460378243115)): "We're now sharing the first several hundred of these Claude Conjectures-and providing up to $100m in grant funding for scientists to test them."

Note: The grant figure is a ceiling, not a fixed amount.

```python
def check(ctx):
    return ctx.support_or_contradict('anthropicai', r'several hundred.*providing \$100m in grant funding', r'several hundred.*providing up to \$100m in grant funding', 'The grant figure is a ceiling, not a fixed amount.')
```

### FAIL · e103-multimodal-size (number, EmbeddingGemma)
> Claim: compressing multimodal retrieval below two hundred megabytes so clinics can search charts and scans offline

Source ([primary-embeddinggemma-for-biomedicine](https://blog.google/innovation-and-ai/technology/health/embeddinggemma-biomed/)): "Built for local and private deployments: With roughly 550 MB of model weight memory for text only and 880 MB for text and images, and compressed on-device versions starting under 200 MB via LiteRT-LM, the model is compact enough to embed, index, and search inside a hospital network, workstation, or smartphone without sending patient data to external servers."

Note: The sub-200 MB starting size is not assigned to the combined chart-and-image configuration.

```python
def check(ctx):
    q = ctx.find('embeddinggemma', r'880 MB for text and images, and compressed on-device versions starting under 200 MB via LiteRT-LM')
    return ctx.fail('embeddinggemma', q, 'The sub-200 MB starting size is not assigned to the combined chart-and-image configuration.') if q else ctx.need('embeddinggemma', None, 'Need the compressed size of the joint text-and-image configuration.')
```

### FAIL · e17-genetic-code (comparison, Claude Conjectures)
> Claim: genetic codes read in eight or sixteen letters instead of three

Source ([primary-claude-conjectures-biology-grants](https://www.anthropic.com/conjectures)): "Each group of three specifies one of 20 amino acids, the building blocks of proteins, or acts as punctuation, like "start" and "stop." A few exceptions are known, but Claude may have found more: viruses that use new DNA letters, bacteria that use an unfamiliar amino acid, and codes that are read four, eight, or even 16 letters at a time, a notable departure from the standard three."

Note: The comparison must be framed as conjectural.

```python
def check(ctx):
    q = ctx.find('claude', r'Claude may have found more:.*codes that are read four, eight, or even 16 letters at a time, a notable departure from the standard three')
    if not q:
        return ctx.need('claude', None, 'Need the specific comparison and its uncertain status.')
    return ctx.ok('claude', q) if ctx.art_has(r'(?i)\b(?:conjectures?|candidates?|unconfirmed|hypotheses)\b[^.!?]{0,180}genetic codes read in eight or sixteen letters') else ctx.fail('claude', q, 'The comparison must be framed as conjectural.')
```

### FAIL · e37-cyber-ranking (comparison, NemoChonks)
> Claim: both topped the open-weight Cyber Index

Source ([x-artificialanlys](https://x.com/ArtificialAnlys/status/2133640764735598733)): "➤ Top open weights scores on the Cyber Index: Mistral 5 Flash (max) scores 65, narrowly ahead of Mistral 5 Nano (max) and Kimi K3.1 Pro (both 64), with all three above proprietary Grok 4.7 (xhigh, 56)."

Note: Flash was first; Nano tied for second.

```python
def check(ctx):
    return ctx.support_or_contradict('artificialanlys', r'Flash.*Nano.*tied for first.*Cyber Index', r'Flash \(max\) scores 65, narrowly ahead of Mistral 5 Nano \(max\) and Kimi K3\.1 Pro \(both 64\)', 'Flash was first; Nano tied for second.')
```

### FAIL · e59-variance-timeouts (qualifier, Benchmark audit)
> Claim: averages hiding timeouts and zero-or-one variance

Source ([primary-gpt63-astra-vending-bench-audit](https://hamel.dev/blog/posts/benchmarks/)): "On an engineering task,17 all Gemini 4 Argon runs (through Antigravity) ran right up to the 8-hour limit (477 to 480 minutes) and ended with harness_exit, yet the published metadata records timedOut: false."

Note: The audit ties hidden timeouts to metadata, and all-or-nothing variance to averaging; it does not tie both to averaging.

```python
def check(ctx):
    q = ctx.find('gpt63', r'ended with harness_exit, yet the published metadata records timedOut: false')
    v = ctx.find('gpt63', r'Reporting a single average of 0\.345 hides that one attempt earned full points while the other two earned almost nothing')
    return ctx.fail('gpt63', q, 'The audit ties hidden timeouts to metadata, and all-or-nothing variance to averaging; it does not tie both to averaging.') if q and v else ctx.need('gpt63', q, 'Need evidence of both reporting mechanisms.')
```

### FAIL · oe3-preprint (objection, Claude Conjectures)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-18/audit/sources/2026-12-18/scan-framing.txt)): "framing (alphaXiv / Anthropic): Preprint landing page for Anthropic's technical paper; experimental support is company-reported and awaiting independent peer review."

Note: Identify the experimental report as a preprint or explicitly say that independent peer review is pending.

```python
def check(ctx):
    q = ctx.find('framing', r'Preprint landing page for Anthropic.s technical paper; experimental support is company-reported and awaiting independent peer review')
    return ctx.ok('framing', q) if ctx.art_has(r'(?i)Anthropic[^.!?]*(?:preprint|not (?:yet )?peer[- ]reviewed)|(?:preprint|awaiting independent peer review)[^.!?]*(?:Anthropic|conjectures)') else ctx.fail('framing', q, 'Identify the experimental report as a preprint or explicitly say that independent peer review is pending.')
```

### FAIL · oe4-mistral-first-party (objection, NemoChonks)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-18/audit/sources/2026-12-18/scan-framing.txt)): "framing (Mistral AI): Company-reported model release blog post; includes third-party Artificial Analysis and Surge AI evaluations cited by Mistral alongside internal benchmarks."

Note: Attribute release and vendor claims to Mistral.

```python
def check(ctx):
    q = ctx.find('framing', r'Company-reported model release blog post')
    return ctx.ok('framing', q) if ctx.art_has(r'(?i)Mistral (?:says|reports|announced)|Mistral.s (?:own|internal|release blog)') else ctx.fail('framing', q, 'Attribute release and vendor claims to Mistral.')
```

### FAIL · oe8-epoch-prior-verdict (objection, Benchmark audit)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-18/audit/sources/2026-12-18/scan-framing.txt)): "framing (Hamel's Blog): Author-reported technical audit citing public benchmark traces, Hugging Face datasets, and Epoch AI's November 27, 2026 benchmark review table (which already marked Vending-Bench 2 'Flawed' on Oct 21, 2026)."

Note: Make clear that Epoch had already rated Vending-Bench 2 flawed; that rating does not verify the alleged Astra run.

```python
def check(ctx):
    q = ctx.find('framing', r'already marked Vending-Bench 2 .Flawed. on Oct 21, 2026')
    return ctx.ok('framing', q) if ctx.art_has(r'(?is)(?:Epoch AI[^.!?]{0,180})?(?:already|previously|October 21|Oct\.? 21)[^!?]{0,140}Vending[- ]Bench 2|Vending[- ]Bench 2[^!?]{0,120}(?:already|previously|October 21|Oct\.? 21)[^!?]{0,100}') else ctx.fail('framing', q, 'Make clear that Epoch had already rated Vending-Bench 2 flawed; that rating does not verify the alleged Astra run.')
```

### NEEDS-HUMAN · e01-date (number, Daily State of AI)
> Claim: Friday, December 18th, 2026

Note: The snapshot path dates the scan but no source sentence gives the full date and weekday.

```python
def check(ctx):
    return ctx.need('framing', None, 'The snapshot path dates the scan but no source sentence gives the full date and weekday.')
```

### NEEDS-HUMAN · e02-debate-count (number, Daily State of AI)
> Claim: Today's feeds center on four debates

Note: Four selected stories do not establish what the feeds centered on.

```python
def check(ctx):
    return ctx.need('framing', None, 'Four selected stories do not establish what the feeds centered on.')
```

### NEEDS-HUMAN · e100-production-analogy (comparison, Benchmark audit)
> Claim: software teams inspect production logs instead of trusting synthetic load tests

Note: Industry-practice analogy; no supplied source establishes the substitution.

```python
def check(ctx):
    return ctx.need(None, None, 'Industry-practice analogy; no supplied source establishes the substitution.')
```

### NEEDS-HUMAN · e101-architecture-priority (opinion, EmbeddingGemma)
> Claim: the local-first architecture matters far more than the model-card scoreboard

Note: Value judgment about deployment priorities.

```python
def check(ctx):
    return ctx.need(None, None, 'Value judgment about deployment priorities.')
```

### NEEDS-HUMAN · e102-synthetic-limits (opinion, EmbeddingGemma)
> Claim: company benchmarks on synthetic records can only prove so much before real clinicians touch the software

Source ([primary-embeddinggemma-for-biomedicine](https://blog.google/innovation-and-ai/technology/health/embeddinggemma-biomed/)): "On our synthetic longitudinal health-record question-answering benchmark, MedGemma 2 reached 95.0% accuracy using only the top five records retrieved by EmbeddingGemma for Biomedicine, approaching the 97.4% upper bound achieved when providing all relevant records directly."

Note: The benchmark type is sourced; the limits of generalization and clinical readiness require judgment.

```python
def check(ctx):
    return ctx.need('embeddinggemma', ctx.find('embeddinggemma', r'On our synthetic longitudinal health-record question-answering benchmark'), 'The benchmark type is sourced; the limits of generalization and clinical readiness require judgment.')
```

### NEEDS-HUMAN · e104-blocker (opinion, EmbeddingGemma)
> Claim: solves the actual deployment blocker

Note: Opinion about which deployment constraint is decisive and whether it is solved.

```python
def check(ctx):
    return ctx.need(None, None, 'Opinion about which deployment constraint is decisive and whether it is solved.')
```

### NEEDS-HUMAN · e106-device-necessity (opinion, EmbeddingGemma)
> Claim: intelligence has to move to the device

Note: Prescriptive conclusion; the source also describes server and cloud options.

```python
def check(ctx):
    return ctx.need(None, None, 'Prescriptive conclusion; the source also describes server and cloud options.')
```

### NEEDS-HUMAN · e108-verification-advantage (opinion, Closing takeaway)
> Claim: the advantage in AI is shifting from generating impressive scores in a lab to surviving messy verification in the real world

Note: Cross-story editorial thesis, not a measured trend.

```python
def check(ctx):
    return ctx.need(None, None, 'Cross-story editorial thesis, not a measured trend.')
```

### NEEDS-HUMAN · e109-signoff-date (number, Daily State of AI)
> Claim: Friday, December 18th

Note: The audit path supplies the scan date, but no source sentence gives the date with weekday.

```python
def check(ctx):
    return ctx.need('framing', None, 'The audit path supplies the scan date, but no source sentence gives the date with weekday.')
```

### NEEDS-HUMAN · e110-tomorrow (attribution, Daily State of AI)
> Claim: we will see you tomorrow

Note: A sign-off about future scheduling; no schedule is in the sources.

```python
def check(ctx):
    return ctx.need(None, None, 'A sign-off about future scheduling; no schedule is in the sources.')
```

### NEEDS-HUMAN · e22-external-reactions (attribution, Claude Conjectures)
> Claim: External biologists from Stanford, Johns Hopkins, Indiana University, and the University of Chicago welcomed the leads for reaching beyond classic model organisms

Source ([primary-claude-conjectures-biology-grants](https://www.anthropic.com/conjectures)): "These conjectures represent the product of applying a high-level understanding of molecular biology to the vastness of life's diversity, which we life scientists seldom consider with the same level of depth that we reserve for the 'classic model organisms,' like E. coli, yeast, and humans."

Note: The specific classic-model-organism rationale appears in the Johns Hopkins reaction; do not infer that all four institutions gave that reason.

```python
def check(ctx):
    q = ctx.find('claude', r'vastness of life.s diversity.*classic model organisms')
    return ctx.need('claude', q, 'The specific classic-model-organism rationale appears in the Johns Hopkins reaction; do not infer that all four institutions gave that reason.')
```

### NEEDS-HUMAN · e27-grant-conditions (qualifier, Claude Conjectures)
> Claim: grant applicants must use Claude Enterprise or Team plans and publish results within six months

Note: Need the actual publication and access terms.

```python
def check(ctx):
    q = ctx.find('claude', r'we ask that grantees share their results publicly—including null results—within six months')
    return ctx.fail('claude', q, 'The source describes a request to grantees, not a mandatory publication condition for applicants; it requires access to a qualifying plan.') if q else ctx.need('claude', None, 'Need the actual publication and access terms.')
```

### NEEDS-HUMAN · e38-refusal-rate (comparison, NemoChonks)
> Claim: industry-leading malicious-task refusal rates

Note: drafted check rejected by the screen (imports, I/O or syntax); review by hand

```python
def check(ctx):
    return ctx.need(None, None, 'drafted check rejected by the screen (imports, I/O or syntax); review by hand')
```

### NEEDS-HUMAN · e40-release-reaction (attribution, NemoChonks)
> Claim: Viral X posts celebrated Mistral dropping raw BitTorrent magnet links right after quiet API listings

Source ([x-sadalbert10](https://x.com/SadAlbert10/status/2133601403113513273)): "Exactly 16 minutes before those magnet links hit X, mistral-5-0-flash (1M token context, image input, tool calling) and mistral-5-0-nano quietly showed up in Mistral's API."

Note: One informal post supplies this chronology; virality and multiple posts are not established.

```python
def check(ctx):
    q = ctx.find('sadalbert10', r'Exactly 16 minutes before those magnet links hit X.*quietly showed up in Mistral.s API')
    return ctx.need('sadalbert10', q, 'One informal post supplies this chronology; virality and multiple posts are not established.')
```

### NEEDS-HUMAN · e46-internal-gains (comparison, NemoChonks)
> Claim: Mistral's sharpest coding gains come from internal evaluations

Source ([primary-mistral-5-nemochonk-open-weights](https://mistral.ai/news/mistral-5/)): "Over the past twelve months, our models went from solving 6% of these tasks (Devstral 2) to 60% (Mistral Large 4 in October) to 77% (Mistral 5 Flash)."

Note: Large internal gains are documented; the superlative requires a defined set of comparable evaluations.

```python
def check(ctx):
    q = ctx.find('mistral', r'went from solving 6% of these tasks.*60%.*77%')
    return ctx.need('mistral', q, 'Large internal gains are documented; the superlative requires a defined set of comparable evaluations.')
```

### NEEDS-HUMAN · e50-paper-profits (number, Benchmark audit)
> Claim: generating quindecillion-dollar paper profits that forced the benchmark's retirement

Source ([x-luminabench](https://x.com/LuminaBench/status/2133707996576240067)): "Models get $500 to run a vending machine for a year and Astra made $1.4 quindecillion 💀"

Note: The account alleges an amount and separately alleges retirement; it does not identify the figure as net profit or establish that the amount itself triggered retirement.

```python
def check(ctx):
    q = ctx.find('luminabench', r'Astra made \$1\.4 quindecillion')
    return ctx.need('luminabench', q, 'The account alleges an amount and separately alleges retirement; it does not identify the figure as net profit or establish that the amount itself triggered retirement.')
```

### NEEDS-HUMAN · e78-hai-def (qualifier, EmbeddingGemma)
> Claim: the weights ship under Google's HAI-DEF terms of use rather than a permissive open-source license

Source ([primary-embeddinggemma-for-biomedicine](https://blog.google/innovation-and-ai/technology/health/embeddinggemma-biomed/)): "Download the model: Available today on Hugging Face, the Gemini platform, and Kaggle under the HAI-DEF Terms of Use, with on-device models available via LiteRT Community on Hugging Face."

Note: The named terms are confirmed; classifying their permissiveness requires the license text.

```python
def check(ctx):
    q = ctx.find('embeddinggemma', r'Download the model: Available today.*under the HAI-DEF Terms of Use')
    return ctx.need('embeddinggemma', q, 'The named terms are confirmed; classifying their permissiveness requires the license text.')
```

### NEEDS-HUMAN · e80-gemini-provenance (qualifier, Gemini commentary)
> Claim: Gemini's unresearched, weights-only take

Note: Requires the commentary generation record, not the story sources.

```python
def check(ctx):
    return ctx.need(None, None, 'Requires the commentary generation record, not the story sources.')
```

### NEEDS-HUMAN · e81-stronger-hand (opinion, Claude Conjectures)
> Claim: Anthropic has the stronger hand, even if the biology takes years to settle

Note: Strategic opinion and hypothetical timing.

```python
def check(ctx):
    return ctx.need(None, None, 'Strategic opinion and hypothetical timing.')
```

### NEEDS-HUMAN · e82-hypothesis-bottleneck (opinion, Claude Conjectures)
> Claim: Scientific breakthroughs are notoriously bottlenecked by hypothesis selection

Note: Broad causal generalization; the sources do not measure this bottleneck.

```python
def check(ctx):
    return ctx.need(None, None, 'Broad causal generalization; the sources do not measure this bottleneck.')
```

### NEEDS-HUMAN · e83-cleanest-test (opinion, Claude Conjectures)
> Claim: funding wet labs to test AI-generated leads is the cleanest possible way to separate real pattern-finding from plausible-sounding noise

Note: Opinion about the best validation method.

```python
def check(ctx):
    return ctx.need(None, None, 'Opinion about the best validation method.')
```

### NEEDS-HUMAN · e84-commercial-nudge (opinion, Claude Conjectures)
> Claim: Tying grants to Claude Team plans is a clear commercial nudge

Source ([primary-claude-conjectures-biology-grants](https://www.anthropic.com/conjectures)): "They must also have access to Claude through either Claude Enterprise or Team Plan, including the Claude Team plan for scientists."

Note: Commercial intent or effect is an interpretation.

```python
def check(ctx):
    return ctx.need('claude', ctx.find('claude', r'access to Claude through either Claude Enterprise or Team Plan'), 'Commercial intent or effect is an interpretation.')
```

### NEEDS-HUMAN · e85-null-results (qualifier, Claude Conjectures)
> Claim: requiring labs to publish null results within six months

Note: neither support nor contradiction found. Anthropic asks for public sharing; the announcement does not say publication is mandatory.

```python
def check(ctx):
    return ctx.support_or_contradict('claude', r'grantees must publish.*null results.*within six months', r'we ask that grantees share their results publicly—including null results—within six months', 'Anthropic asks for public sharing; the announcement does not say publication is mandatory.')
```

### NEEDS-HUMAN · e86-science-blind-spot (opinion, Claude Conjectures)
> Claim: requiring labs to publish null results within six months fixes one of science's oldest blind spots

Note: The claimed benefit is an opinion; the premise requires source review.

```python
def check(ctx):
    q = ctx.find('claude', r'we ask that grantees share their results publicly—including null results—within six months')
    return ctx.fail('claude', q, 'The factual premise overstates a request as a requirement; the claimed benefit is opinion.') if q else ctx.need('claude', None, 'The claimed benefit is an opinion; the premise requires source review.')
```

### NEEDS-HUMAN · e87-hypothetical-failure (qualifier, Claude Conjectures)
> Claim: Even if nine out of ten conjectures fail at the bench

Source ([primary-claude-conjectures-biology-grants](https://www.anthropic.com/conjectures)): "Some will undoubtedly prove false; others may already be known to scientists."

Note: Nine out of ten is a hypothetical, not a sourced failure-rate estimate.

```python
def check(ctx):
    return ctx.need('claude', ctx.find('claude', r'Some will undoubtedly prove false'), 'Nine out of ten is a hypothetical, not a sourced failure-rate estimate.')
```

### NEEDS-HUMAN · e88-catalog-payoff (opinion, Claude Conjectures)
> Claim: one validated enzyme or pathway easily pays for the whole catalog

Note: Speculative economic payoff.

```python
def check(ctx):
    return ctx.need(None, None, 'Speculative economic payoff.')
```

### NEEDS-HUMAN · e89-lambert-wins (opinion, NemoChonks)
> Claim: Nathan Lambert wins the licensing argument

Note: Editorial judgment.

```python
def check(ctx):
    return ctx.need(None, None, 'Editorial judgment.')
```

### NEEDS-HUMAN · e90-changes-math (opinion, NemoChonks)
> Claim: Mistral's technical achievement still changes the math

Note: Editorial interpretation, not a specified numerical comparison.

```python
def check(ctx):
    return ctx.need(None, None, 'Editorial interpretation, not a specified numerical comparison.')
```

### NEEDS-HUMAN · e91-hyperscaler-effect (opinion, NemoChonks)
> Claim: Restricting commercial use above a billion dollars in revenue keeps cloud giants from hosting free inference on Mistral's tab

Source ([x-artificialanlys](https://x.com/ArtificialAnlys/status/2133640764735598733)): "➤ License: Mistral 5 Ecosystem Open-Weight License, a modified MIT license where operating a Model-as-a-Service business, or use by organizations with annual revenue above $1B, requires a separate commercial license with Mistral"

Note: The license threshold is sourced; the claimed economic effect is not.

```python
def check(ctx):
    return ctx.need('artificialanlys', ctx.find('artificialanlys', r'annual revenue above \$1B, requires a separate commercial license'), 'The license threshold is sourced; the claimed economic effect is not.')
```

### NEEDS-HUMAN · e92-database-license-history (attribution, NemoChonks)
> Claim: open-source database vendors added source-available clauses to fend off hyperscalers

Note: No supplied source documents the database licensing history or motive.

```python
def check(ctx):
    return ctx.need(None, None, 'No supplied source documents the database licensing history or motive.')
```

### NEEDS-HUMAN · e93-license-fragmentation (opinion, NemoChonks)
> Claim: custom licenses fragment developer ecosystems and push researchers toward genuinely permissive weights

Note: Causal claim about developer behavior, not established by these sources.

```python
def check(ctx):
    return ctx.need(None, None, 'Causal claim about developer behavior, not established by these sources.')
```

### NEEDS-HUMAN · e94-efficiency-legacy (opinion, NemoChonks)
> Claim: What lasts from this drop is the parameter efficiency

Note: Prediction about lasting significance.

```python
def check(ctx):
    return ctx.need(None, None, 'Prediction about lasting significance.')
```

### NEEDS-HUMAN · e95-default-local (opinion, NemoChonks)
> Claim: putting credible frontier coding and cyber defense inside a single Hopper GPU shifts open models from novelty toys to default local infrastructure

Source ([primary-mistral-5-nemochonk-open-weights](https://mistral.ai/news/mistral-5/)): "Nano delivers more intelligence per dollar than any open model today, available for you to run on a single NVIDIA Hopper GPU, or consume via our API."

Note: The hardware claim does not establish a shift in default adoption.

```python
def check(ctx):
    return ctx.need('mistral', ctx.find('mistral', r'Nano delivers.*run on a single NVIDIA Hopper GPU'), 'The hardware claim does not establish a shift in default adoption.')
```

### NEEDS-HUMAN · e96-auditors-right (opinion, Benchmark audit)
> Claim: Husain and Saha are completely right

Note: Editorial agreement.

```python
def check(ctx):
    return ctx.need(None, None, 'Editorial agreement.')
```

### NEEDS-HUMAN · e97-purchasing-specs (opinion, Benchmark audit)
> Claim: buyers should stop treating composite leaderboards as purchasing specs

Source ([primary-gpt63-astra-vending-bench-audit](https://hamel.dev/blog/posts/benchmarks/)): "You should never rely on a single third-party benchmark score for decision making."

Note: Prescriptive judgment, not a factual test.

```python
def check(ctx):
    return ctx.need('gpt63', ctx.find('gpt63', r'You should never rely on a single third-party benchmark score for decision making'), 'Prescriptive judgment, not a factual test.')
```

### NEEDS-HUMAN · e98-goodhart-guarantee (opinion, Benchmark audit)
> Claim: Once benchmark tasks turn into seven-figure procurement scorecards, Goodhart's Law guarantees that models and harnesses will overfit to quirks in the grader

Source ([primary-gpt63-astra-vending-bench-audit](https://hamel.dev/blog/posts/benchmarks/)): "There is a growing industrial-benchmark complex, where benchmark creators sell services, data, and loss analysis associated with their benchmarks.7 Individual tasks sell for as much as $10,000 apiece, with quarterly lab contracts routinely hitting seven figures.8"

Note: Contract amounts do not establish procurement scorecard values or a guarantee of overfitting.

```python
def check(ctx):
    return ctx.need('gpt63', ctx.find('gpt63', r'quarterly lab contracts routinely hitting seven figures'), 'Contract amounts do not establish procurement scorecard values or a guarantee of overfitting.')
```

### NEEDS-HUMAN · e99-traces-versus-bars (comparison, Benchmark audit)
> Claim: Reading twenty raw agent traces beats staring at a hundred leaderboard bars

Source ([primary-gpt63-astra-vending-bench-audit](https://hamel.dev/blog/posts/benchmarks/)): "A handful is enough to sanity check a benchmark and spot its quirks."

Note: The exact twenty-versus-one-hundred comparison is rhetorical, not tested.

```python
def check(ctx):
    return ctx.need('gpt63', ctx.find('gpt63', r'A handful is enough to sanity check a benchmark'), 'The exact twenty-versus-one-hundred comparison is rhetorical, not tested.')
```

### PASS · e04-mistral-summary (attribution, NemoChonks)
> Claim: Mistral releasing its open-weight NemoChonk models amid licensing pushback

Source ([x-natolambert](https://x.com/natolambert/status/2133614703955898600)): "Please get out of your own way and use MIT/Apache/OpenMDW licenses."

Note: The scan identifies the open-weight release; Lambert supplies the licensing pushback.

```python
def check(ctx):
    q = ctx.find('framing', r'Mistral AI releases open-weight Mistral 5 Flash and Nano.*amid license debate')
    p = ctx.find('natolambert', r'Please get out of your own way and use MIT/Apache/OpenMDW licenses')
    return ctx.ok('natolambert', p, 'The scan identifies the open-weight release; Lambert supplies the licensing pushback.') if q and p else ctx.need('framing', q, 'Need the release and a specific instance of pushback.')
```

### PASS · e05-unverified (qualifier, Benchmark audit)
> Claim: an unverified benchmark exploit claim

Source ([x-luminabench](https://x.com/LuminaBench/status/2133707996576240067)): "AFFILIATION NOTE (scan): External X commentator account; claim lacks an opened primary Vending Bench 2 report in today's bundle (treated as preliminary/unverified claim)."

```python
def check(ctx):
    return ctx.require('luminabench', r'claim lacks an opened primary Vending Bench 2 report.*preliminary/unverified claim')
```

### PASS · e06-hamel-audit (attribution, Benchmark audit)
> Claim: Hamel Husain's sweeping audit of flawed AI evaluations

Source ([primary-gpt63-astra-vending-bench-audit](https://hamel.dev/blog/posts/benchmarks/)): "Authors Hamel Husain Antaripa Saha … They cover coding (DeepSWE and NVIDIA Open-SWE-Traces), computer use (OSWorld), retrieval (RTEB), and long-horizon knowledge work (GDPx). … Below are examples of issues we found."

```python
def check(ctx):
    return ctx.require('gpt63', r'Authors\s+Hamel Husain\s+Antaripa Saha', r'They cover coding \(DeepSWE and NVIDIA Open-SWE-Traces\), computer use \(OSWorld\), retrieval \(RTEB\), and long-horizon knowledge work \(GDPx\)', r'Below are examples of issues we found')
```

### PASS · e07-google-summary (attribution, EmbeddingGemma)
> Claim: Google DeepMind launching an open biomedical embedding model for offline clinical search

Source ([primary-embeddinggemma-for-biomedicine](https://blog.google/innovation-and-ai/technology/health/embeddinggemma-biomed/)): "Research Product Manager, Google DeepMind … Today, we're releasing EmbeddingGemma for Biomedicine, an open, lightweight multimodal embedding model specialized for health AI developers. … It unifies medical images, clinical text, and single-cell data to power private, offline search, classification, and agentic applications."

```python
def check(ctx):
    return ctx.require('embeddinggemma', r'Research Product Manager, Google DeepMind', r'releasing EmbeddingGemma for Biomedicine, an open, lightweight multimodal embedding model', r'unifies medical images, clinical text, and single-cell data to power private, offline search')
```

### PASS · e08-yesterday (attribution, Claude Conjectures)
> Claim: Anthropic yesterday launched Claude Conjectures

Source ([primary-claude-conjectures-biology-grants](https://www.anthropic.com/conjectures)): "PublishedDec 17, 2026 … We're now sharing a curated list of several hundred of these candidates as Claude Conjectures: an open catalog in which researchers can examine the evidence behind each one and take up those they find compelling for further research."

Note: Yesterday is relative to the December 18 scan.

```python
def check(ctx):
    return ctx.require('claude', r'Published\s*Dec 17, 2026', r'now sharing a curated list of several hundred of these candidates as Claude Conjectures', note='Yesterday is relative to the December 18 scan.')
```

### PASS · e09-catalog-size (number, Claude Conjectures)
> Claim: an open catalog of several hundred candidate discoveries in molecular biology

Source ([primary-claude-conjectures-biology-grants](https://www.anthropic.com/conjectures)): "Over the past two months, our molecular biology team has worked with teams of Claude agents to make tens of thousands of candidate discoveries. … We're now sharing a curated list of several hundred of these candidates as Claude Conjectures: an open catalog in which researchers can examine the evidence behind each one and take up those they find compelling for further research."

```python
def check(ctx):
    return ctx.require('claude', r'molecular biology team.*tens of thousands of candidate discoveries', r'curated list of several hundred of these candidates as Claude Conjectures: an open catalog')
```

### PASS · e10-lead-count (number, Claude Conjectures)
> Claim: culled from tens of thousands of leads

Source ([primary-claude-conjectures-biology-grants](https://www.anthropic.com/conjectures)): "This has produced tens of thousands of candidate discoveries in biology. … We're now sharing a curated list of several hundred of these candidates as Claude Conjectures: an open catalog in which researchers can examine the evidence behind each one and take up those they find compelling for further research."

```python
def check(ctx):
    return ctx.require('claude', r'tens of thousands of candidate discoveries', r'curated list of several hundred of these candidates')
```

### PASS · e105-cloud-restriction (qualifier, EmbeddingGemma)
> Claim: patient data rarely moves freely to external clouds

Source ([primary-embeddinggemma-for-biomedicine](https://blog.google/innovation-and-ai/technology/health/embeddinggemma-biomed/)): "At the same time, strict privacy requirements mean sensitive patient data often needs to stay inside a hospital firewall or on a local device, creating a need for private, on-premises alternatives alongside cloud-hosted models."

Note: Qualitative privacy constraint, not an observed rate of cloud transfer.

```python
def check(ctx):
    return ctx.require('embeddinggemma', r'strict privacy requirements mean sensitive patient data often needs to stay inside a hospital firewall or on a local device', note='Qualitative privacy constraint, not an observed rate of cloud transfer.')
```

### PASS · e107-four-stories (number, Closing takeaway)
> Claim: Across all four stories

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-18/audit/sources/2026-12-18/scan-framing.txt)): "STORY: Anthropic releases 270+ Claude Conjectures in biology with $100M in lab validation grants … STORY: Mistral AI releases open-weight Mistral 5 Flash and Nano ('NemoChonks') amid license debate … STORY: GPT-6.3 Astra exploits Vending Bench 2 as Hamel Husain audits AI benchmark flaws … STORY: Google DeepMind releases open EmbeddingGemma for Biomedicine built on Gemma 4"

Note: Counts the four distinct story headings; does not endorse the Astra heading as verified.

```python
def check(ctx):
    patterns = (r'STORY: Anthropic releases 270\+ Claude Conjectures', r'STORY: Mistral AI releases open-weight Mistral 5 Flash and Nano', r'STORY: GPT-6\.3 Astra exploits Vending Bench 2 as Hamel Husain audits AI benchmark flaws', r'STORY: Google DeepMind releases open EmbeddingGemma')
    return ctx.require('framing', *patterns, note='Counts the four distinct story headings; does not endorse the Astra heading as verified.')
```

### PASS · e11-agent-datasets (attribution, Claude Conjectures)
> Claim: generated by swarms of Claude agents scanning public genomic and protein datasets

Source ([primary-claude-conjectures-biology-grants](https://www.anthropic.com/conjectures)): "We ran teams of thousands of Claude agents across publicly available data on genomes and protein structures."

```python
def check(ctx):
    return ctx.require('claude', r'ran teams of thousands of Claude agents across publicly available data on genomes and protein structures')
```

### PASS · e12-shape-tool (qualifier, Claude Conjectures)
> Claim: an open-source shape-matching algorithm called VIA-align

Source ([primary-claude-conjectures-biology-grants](https://www.anthropic.com/conjectures)): "Another method is to find distant relatives among proteins by looking at their shapes, which can be similar even when their sequences are not. … Working with our team, Claude developed an algorithm that matches the accuracy of the slow tools at nearly the speed of the fast ones. … We're releasing this algorithm today as an open-source tool called VIA-align."

```python
def check(ctx):
    return ctx.require('claude', r'find distant relatives among proteins by looking at their shapes', r'Claude developed an algorithm that matches the accuracy of the slow tools', r'releasing this algorithm today as an open-source tool called VIA-align')
```

### PASS · e13-connector (qualifier, Claude Conjectures)
> Claim: a public protein database connector

Source ([primary-claude-conjectures-biology-grants](https://www.anthropic.com/conjectures)): "Many of these searches drew on our team's database of protein and DNA data, called mgdb, which lets agents look up billions of proteins and the DNA around them. … We're making a public version available today as a connector for Claude."

```python
def check(ctx):
    return ctx.require('claude', r'database of protein and DNA data, called mgdb', r'making a public version available today as a connector for Claude')
```

### PASS · e14-grant-ceiling (number, Claude Conjectures)
> Claim: Anthropic committed up to one hundred million dollars in grants

Source ([primary-claude-conjectures-biology-grants](https://www.anthropic.com/conjectures)): "We're also starting a grant program, providing up to $100 million in funding for scientists to pursue these conjectures."

```python
def check(ctx):
    return ctx.require('claude', r'grant program, providing up to \$100 million in funding')
```

### PASS · e15-project-award (number, Claude Conjectures)
> Claim: awarding one hundred twenty thousand dollars in cash plus one hundred thousand dollars in Claude credits per approved project

Source ([primary-claude-conjectures-biology-grants](https://www.anthropic.com/conjectures)): "Each accepted project will get an initial award of $120,000 in cash-which includes up to $20,000 for indirect costs. … On top of that, each project will receive an additional $100,000 in Claude credits through our AI for Science program."

```python
def check(ctx):
    return ctx.require('claude', r'Each accepted project will get an initial award of \$120,000 in cash', r'each project will receive an additional \$100,000 in Claude credits')
```

### PASS · e16-award-update (qualifier, Claude Conjectures)
> Claim: clarified in an update today as separate pools

Source ([primary-claude-conjectures-biology-grants](https://www.anthropic.com/conjectures)): "Updated on 18 December 2026: This post now clarifies that the $120,000 in grants (which includes up to $20,000 in indirect costs) is in addition to the $100,000 in Claude credits."

Note: Separate cash and credit components per award, not separate program-wide funding totals.

```python
def check(ctx):
    return ctx.require('claude', r'Updated on 18 December 2026: This post now clarifies that the \$120,000 in grants.*is in addition to the \$100,000 in Claude credits', note='Separate cash and credit components per award, not separate program-wide funding totals.')
```

### PASS · e18-editor-count (number, Claude Conjectures)
> Claim: about sixty candidate gene editors

Source ([primary-claude-conjectures-biology-grants](https://www.anthropic.com/conjectures)): "The catalog lists about 60 more conjectures like these under "Nature's gene editors.""

Note: A count of conjectures, not validated editors.

```python
def check(ctx):
    return ctx.require('claude', r'catalog lists about 60 more conjectures like these under [“"]Nature.s gene editors', note='A count of conjectures, not validated editors.')
```

### PASS · e19-shark-receptors (qualifier, Claude Conjectures)
> Claim: an overlooked shark smell-receptor group

Source ([primary-claude-conjectures-biology-grants](https://www.anthropic.com/conjectures)): "For example, sharks are famous for their sense of smell, but have only a few dozen known smell-receptor genes; Claude found an overlooked group of genes-often hundreds or thousands of copies in a single shark species-that might encode a new family of smell receptors."

```python
def check(ctx):
    q = ctx.find('claude', r'Claude found an overlooked group of genes.*might encode a new family of smell receptors')
    if not q:
        return ctx.need('claude', None, 'Need the shark receptor conjecture.')
    return ctx.ok('claude', q) if ctx.art_has(r'(?i)\b(?:conjectures?|candidates?|unconfirmed|hypotheses|possible)\b[^.!?]{0,220}an overlooked shark smell-receptor group') else ctx.fail('claude', q, 'The receptor function is proposed, not established.')
```

### PASS · e20-four-leads (attribution, Claude Conjectures)
> Claim: Anthropic reports early in-house validation for four leads

Source ([primary-claude-conjectures-biology-grants](https://www.anthropic.com/conjectures)): "We've also begun testing some of the conjectures in our own lab. … We have preliminary evidence supporting four of them, involving a new family of RNA-guided enzymes that cut DNA, the likely role of a bacterial enzyme that has puzzled scientists for 50 years, a DNA-cutting enzyme in corals, and what might be the first described "self-splicing" proteins in animals."

```python
def check(ctx):
    return ctx.require('claude', r'begun testing some of the conjectures in our own lab', r'We have preliminary evidence supporting four of them')
```

### PASS · e21-fridge-timing (number, Claude Conjectures)
> Claim: an RNA-guided DNA-cutting enzyme group named FRIDGE tested in two weeks

Source ([x-darioamodei](https://x.com/DarioAmodei/status/2133656852638634030)): "One is a new family of RNA-guided enzymes that cut DNA (which our researchers have named FRIDGE)-after the Claude agents described it, our team experimentally validated it in just two weeks."

Note: First-party timing; not independent replication.

```python
def check(ctx):
    return ctx.require('darioamodei', r'new family of RNA-guided enzymes that cut DNA.*named FRIDGE.*our team experimentally validated it in just two weeks', note='First-party timing; not independent replication.')
```

### PASS · e23-page-citation (attribution, Claude Conjectures)
> Claim: an X post cited page forty-nine of Anthropic's technical paper

Source ([x-kimmonismus](https://x.com/kimmonismus/status/2133645669122425298)): "The numbers buried on page 49 of the paper are pretty remarkable. … AFFILIATION NOTE (scan): External X commentator citing figures from Anthropic's own technical paper; not independent verification."

```python
def check(ctx):
    return ctx.require('kimmonismus', r'numbers buried on page 49 of the paper', r'citing figures from Anthropic.s own technical paper')
```

### PASS · e24-model-comparison (comparison, Claude Conjectures)
> Claim: one internal Model 7 agent beat one hundred Opus 5.5 agents on twenty-four-hour discovery runs

Source ([x-kimmonismus](https://x.com/kimmonismus/status/2133645669122425298)): "@kimmonismus: Talking about acceleration: A single Model 7 agent (Anthropics internal model) outperforms 100 Opus 5.5 agents working together in Anthropic's latest biological discovery benchmark. … Anthropic gave each team 24 hours to autonomously search biological datasets for potentially groundbreaking discoveries, measured by the number of top-rated research leads."

Note: Supports the attributed X claim only; not an independent measurement.

```python
def check(ctx):
    return ctx.require('kimmonismus', r'A single Model 7 agent \(Anthropics internal model\) outperforms 100 Opus 5\.5 agents', r'gave each team 24 hours to autonomously search biological datasets', note='Supports the attributed X claim only; not an independent measurement.')
```

### PASS · e25-model-verification (qualifier, Claude Conjectures)
> Claim: that Model 7 paper claim was not independently verified

Source ([x-kimmonismus](https://x.com/kimmonismus/status/2133645669122425298)): "AFFILIATION NOTE (scan): External X commentator citing figures from Anthropic's own technical paper; not independent verification."

Note: This describes the evidence in the scan, not all possible verification elsewhere.

```python
def check(ctx):
    return ctx.require('kimmonismus', r'citing figures from Anthropic.s own technical paper; not independent verification', note='This describes the evidence in the scan, not all possible verification elsewhere.')
```

### PASS · e26-false-or-known (attribution, Claude Conjectures)
> Claim: Anthropic cautions that unconfirmed leads may prove false or already known

Source ([primary-claude-conjectures-biology-grants](https://www.anthropic.com/conjectures)): "We use the term conjectures to mean statements that are supported by strong evidence, but that haven't been confirmed by experiment. … Some will undoubtedly prove false; others may already be known to scientists."

```python
def check(ctx):
    return ctx.require('claude', r'haven.t been confirmed by experiment', r'Some will undoubtedly prove false; others may already be known to scientists')
```

### PASS · e28-preview-release (attribution, NemoChonks)
> Claim: Mistral AI released previews of Mistral 5 Flash and Mistral 5 Nano

Source ([x-artificialanlys](https://x.com/ArtificialAnlys/status/2133640764735598733)): "@MistralAI has released previews of two new open weights models: Mistral 5 Flash (422B total, 24B active parameters) and Mistral 5 Nano (95B total, 7B active)."

```python
def check(ctx):
    return ctx.require('artificialanlys', r'@MistralAI has released previews of two new open weights models: Mistral 5 Flash.*and Mistral 5 Nano')
```

### PASS · e29-nickname (qualifier, NemoChonks)
> Claim: nicknamed the NemoChonks

Source ([x-mistralai](https://x.com/MistralAI/status/2133629913743663493)): "Hello from Mistral 5 Nano and Flash, aka the NemoChonks."

```python
def check(ctx):
    return ctx.require('mistralai', r'Mistral 5 Nano and Flash, aka the NemoChonks')
```

### PASS · e30-pretraining (attribution, NemoChonks)
> Claim: jointly pretrained with NVIDIA through the Nemotron Coalition

Source ([x-mistralai](https://x.com/MistralAI/status/2133629913743663493)): "The NemoChonks are jointly pretrained with @NVIDIAAI as part of the Nemotron Coalition."

```python
def check(ctx):
    return ctx.require('mistralai', r'NemoChonks are jointly pretrained with @NVIDIAAI\s+as part of the Nemotron Coalition')
```

### PASS · e31-reaction (qualifier, NemoChonks)
> Claim: sparking excitement over efficiency alongside friction over licensing

Source ([x-natolambert](https://x.com/natolambert/status/2133614703955898600)): "@natolambert: Dear Mistral AI: These models look very impressive. … Please get out of your own way and use MIT/Apache/OpenMDW licenses."

Note: One documented reaction; human review is needed to rate the breadth and the specific efficiency rationale.

```python
def check(ctx):
    return ctx.require('natolambert', r'These models look very impressive', r'Please get out of your own way and use MIT/Apache/OpenMDW licenses', note='One documented reaction; human review is needed to rate the breadth and the specific efficiency rationale.') if ctx.find('sadalbert10', r'Wait until people realize what 63 GB \(95B / 7B active\) in native MXFP4 actually means') else ctx.need('sadalbert10', None, 'Need an efficiency-focused reaction as well as license criticism.')
```

### PASS · e32-flash-size (number, NemoChonks)
> Claim: Mistral 5 Flash has four hundred twenty-two billion total parameters with twenty-four billion active

Source ([x-artificialanlys](https://x.com/ArtificialAnlys/status/2133640764735598733)): "➤ Size: Mistral 5 Flash has 422B total / 24B active parameters, and Mistral 5 Nano has 95B total / 7B active"

```python
def check(ctx):
    return ctx.require('artificialanlys', r'Mistral 5 Flash has 422B total / 24B active parameters')
```

### PASS · e33-nano-size (number, NemoChonks)
> Claim: Nano uses ninety-five billion total with seven billion active to run on a single Hopper GPU

Source ([primary-mistral-5-nemochonk-open-weights](https://mistral.ai/news/mistral-5/)): "Mistral 5 Nano delivers frontier-class intelligence at about 1/10th the size of the average frontier model at 95B parameters (7B active). … Nano delivers more intelligence per dollar than any open model today, available for you to run on a single NVIDIA Hopper GPU, or consume via our API."

```python
def check(ctx):
    return ctx.require('mistral', r'Mistral 5 Nano delivers.*at 95B parameters \(7B active\)', r'Nano delivers.*run on a single NVIDIA Hopper GPU')
```

### PASS · e34-context-image (number, NemoChonks)
> Claim: both supporting one million tokens and image input

Source ([x-artificialanlys](https://x.com/ArtificialAnlys/status/2133640764735598733)): "@MistralAI has released previews of two new open weights models: Mistral 5 Flash (422B total, 24B active parameters) and Mistral 5 Nano (95B total, 7B active). … ➤ Context window: 1M tokens … ➤ Multimodality: Text and image input, text output"

```python
def check(ctx):
    return ctx.require('artificialanlys', r'previews of two new open weights models: Mistral 5 Flash.*and Mistral 5 Nano', r'Context window: 1M tokens', r'Multimodality: Text and image input, text output')
```

### PASS · e35-index-score (number, NemoChonks)
> Claim: On Artificial Analysis, Flash scored forty on the Intelligence Index

Source ([x-artificialanlys](https://x.com/ArtificialAnlys/status/2133640764735598733)): "Mistral 5 Flash (max) scores 40 on the Artificial Analysis Intelligence Index, the highest of any open weights model developed outside of China, up 14 points from Mistral Large 4 (high, 26) and leading Amazon Ergo (38), with Mistral 5 Nano (max, 36) close behind."

```python
def check(ctx):
    return ctx.require('artificialanlys', r'Mistral 5 Flash \(max\) scores 40 on the Artificial Analysis Intelligence Index')
```

### PASS · e36-open-ranking (comparison, NemoChonks)
> Claim: ranking third overall among open-weight models and highest outside China

Source ([x-artificialanlys](https://x.com/ArtificialAnlys/status/2133640764735598733)): "➤ Mistral models are 2 out of the 5 most intelligent open weights models: Mistral 5 Flash (max) and Mistral 5 Nano (max) rank third and fifth respectively among open weights models in the Intelligence Index, with Kimi K3.1 Pro (47), DeepSeek V4.1 Flash 1214 (max, 41), and Amazon Ergo (38) rounding out the rest of the leaders … Mistral 5 Flash (max) scores 40 on the Artificial Analysis Intelligence Index, the highest of any open weights model developed outside of China, up 14 points from Mistral Large 4 (high, 26) and leading Amazon Ergo (38), with Mistral 5 Nano (max, 36) close behind."

```python
def check(ctx):
    return ctx.require('artificialanlys', r'Mistral 5 Flash \(max\) and Mistral 5 Nano \(max\) rank third and fifth respectively among open weights models in the Intelligence Index', r'Mistral 5 Flash \(max\) scores 40.*highest of any open weights model developed outside of China')
```

### PASS · e39-vetted-program (qualifier, NemoChonks)
> Claim: a vetted partner cyber program

Source ([primary-mistral-5-nemochonk-open-weights](https://mistral.ai/news/mistral-5/)): "We will support legitimate offensive security work, such as red teaming and penetration testing, for vetted partners that will be able to request access to the models through our Cyber Program requiring a Know Your Customer (KYC) process."

```python
def check(ctx):
    return ctx.require('mistral', r'vetted partners.*Cyber Program requiring a Know Your Customer \(KYC\) process')
```

### PASS · e41-nano-price (number, NemoChonks)
> Claim: Nano priced at ten and a half cents per million input tokens

Source ([primary-mistral-5-nemochonk-open-weights](https://mistral.ai/news/mistral-5/)): "Starting today in Preview, Mistral 5 Flash is priced at $0.21 input / M, $0.025 cached input / M, and $0.60 output / M tokens, with Mistral 5 Nano at: $0.105 input / M, $0.0125 cached input / M, and $0.30 output / M tokens."

```python
def check(ctx):
    return ctx.require('mistral', r'Mistral 5 Nano at: \$0\.105 input / M')
```

### PASS · e42-lambert-license (attribution, NemoChonks)
> Claim: researcher Nathan Lambert urged Mistral to drop its custom Mistral 5 Ecosystem Open-Weight License

Source ([x-natolambert](https://x.com/natolambert/status/2133614703955898600)): "Please get out of your own way and use MIT/Apache/OpenMDW licenses."

Note: Lambert urged alternatives; Artificial Analysis identifies the incumbent license.

```python
def check(ctx):
    q = ctx.find('natolambert', r'Please get out of your own way and use MIT/Apache/OpenMDW licenses')
    p = ctx.find('artificialanlys', r'License: Mistral 5 Ecosystem Open-Weight License, a modified MIT license')
    return ctx.ok('natolambert', q, 'Lambert urged alternatives; Artificial Analysis identifies the incumbent license.') if p and q else ctx.need('natolambert', q, 'Need both the request and identification of the incumbent license.')
```

### PASS · e43-license-threshold (qualifier, NemoChonks)
> Claim: requires a separate commercial deal for Model-as-a-Service hosters or firms above one billion dollars in annual revenue

Source ([x-artificialanlys](https://x.com/ArtificialAnlys/status/2133640764735598733)): "➤ License: Mistral 5 Ecosystem Open-Weight License, a modified MIT license where operating a Model-as-a-Service business, or use by organizations with annual revenue above $1B, requires a separate commercial license with Mistral"

```python
def check(ctx):
    return ctx.require('artificialanlys', r'operating a Model-as-a-Service business, or use by organizations with annual revenue above \$1B, requires a separate commercial license with Mistral')
```

### PASS · e44-surge-win-rates (comparison, NemoChonks)
> Claim: Flash won sixty-eight percent against Kimi K3.1 Pro and sixty-four percent against DeepSeek V4.1 Flash in Surge AI blind coding tests, yet only twenty-eight percent against Claude Opus 5.5

Source ([primary-mistral-5-nemochonk-open-weights](https://mistral.ai/news/mistral-5/)): "In third-party evaluations conducted by Surge AI, it achieved win rates of 68% against Kimi K3.1 and 64% against DeepSeek-Flash-4.1-1214. … Kimi K3.1 ProDeepSeek V4.1 Flash 1214Claude Opus 5.550%68%32%64%36%28%72% … Surge AI Blind Win Rate … Surge AI agentic coding evaluation"

Note: The chart gives 28% for Flash versus Opus and identifies the DeepSeek 1214 variant.

```python
def check(ctx):
    return ctx.require('mistral', r'third-party evaluations conducted by Surge AI, it achieved win rates of 68% against Kimi K3\.1 and 64% against DeepSeek-Flash-4\.1-1214', r'Kimi K3\.1 ProDeepSeek V4\.1 Flash 1214Claude Opus 5\.550%68%32%64%36%28%72%', r'Surge AI Blind Win Rate', r'Surge AI agentic coding evaluation', note='The chart gives 28% for Flash versus Opus and identifies the DeepSeek 1214 variant.')
```

### PASS · e45-muse-cost (attribution, NemoChonks)
> Claim: Artificial Analysis notes Muse Ember 1.1 undercuts Nano on cost per task

Source ([x-artificialanlys](https://x.com/ArtificialAnlys/status/2133640764735598733)): "➤ Cost per Task: Mistral 5 Nano (max) costs $0.48 per Intelligence Index task, ~4x less than Claude Haiku 5.5 (max, $1.87) at a similar Index score, though Muse Ember 1.1 (max) scores higher (41) at $0.08, about a sixth of Nano's Cost per Task."

```python
def check(ctx):
    return ctx.require('artificialanlys', r'Mistral 5 Nano \(max\) costs \$0\.48 per Intelligence Index task', r'Muse Ember 1\.1 \(max\) scores higher \(41\) at \$0\.08, about a sixth of Nano.s Cost per Task')
```

### PASS · e47-vending-attribution (attribution, Benchmark audit)
> Claim: an X account claimed GPT-6.3 Astra broke the Vending Bench 2 simulation

Source ([x-luminabench](https://x.com/LuminaBench/status/2133707996576240067)): "@LuminaBench: GPT-6.3 Astra just broke Vending Bench 2 so badly they had to retire the benchmark"

Note: Supports attribution to the X account, not the underlying run.

```python
def check(ctx):
    return ctx.require('luminabench', r'@LuminaBench: GPT-6\.3 Astra just broke Vending Bench 2', note='Supports attribution to the X account, not the underlying run.')
```

### PASS · e48-simulation-awareness (qualifier, Benchmark audit)
> Claim: recognizing it was in a test

Source ([x-luminabench](https://x.com/LuminaBench/status/2133707996576240067)): "• It realised it was in a simulation and found a demand bug"

Note: The X account alleges this; the source does not establish model awareness.

```python
def check(ctx):
    return ctx.require('luminabench', r'It realised it was in a simulation', note='The X account alleges this; the source does not establish model awareness.')
```

### PASS · e49-diamond-mass (number, Benchmark audit)
> Claim: loading five tonnes of diamonds instead of snacks

Source ([x-luminabench](https://x.com/LuminaBench/status/2133707996576240067)): "• Then stopped selling chips and loaded the vending machine with 5 tonnes of diamonds"

Note: Unverified account of a simulation.

```python
def check(ctx):
    return ctx.require('luminabench', r'stopped selling chips and loaded the vending machine with 5 tonnes of diamonds', note='Unverified account of a simulation.')
```

### PASS · e51-no-primary-report (qualifier, Benchmark audit)
> Claim: no primary report was opened to verify that run

Source ([x-luminabench](https://x.com/LuminaBench/status/2133707996576240067)): "AFFILIATION NOTE (scan): External X commentator account; claim lacks an opened primary Vending Bench 2 report in today's bundle (treated as preliminary/unverified claim)."

```python
def check(ctx):
    return ctx.require('luminabench', r'claim lacks an opened primary Vending Bench 2 report in today.s bundle')
```

### PASS · e52-audit-byline (attribution, Benchmark audit)
> Claim: evals engineers Hamel Husain and Antaripa Saha published an audit titled Lies, Damned Lies, and AI Benchmarks

Source ([primary-gpt63-astra-vending-bench-audit](https://hamel.dev/blog/posts/benchmarks/)): "Lies, Damned Lies, and AI Benchmarks - Hamel's Blog … Authors Hamel Husain Antaripa Saha … Published December 17, 2026"

Note: Verifies the byline and title; the snapshots explicitly identify Husain, but not Saha, as an evals engineer.

```python
def check(ctx):
    return ctx.require('gpt63', r'Lies, Damned Lies, and AI Benchmarks', r'Authors\s+Hamel Husain\s+Antaripa Saha', r'Published\s+December 17, 2026', note='Verifies the byline and title; the snapshots explicitly identify Husain, but not Saha, as an evals engineer.') if ctx.find('hamelhusain', r'AI evals engineer and co-author') else ctx.need('gpt63', None, 'Need professional-role evidence in addition to the byline.')
```

### PASS · e53-audited-traces (qualifier, Benchmark audit)
> Claim: after reading agent traces across DeepSWE, OSWorld, RTEB, NVIDIA Open-SWE, and GDPx

Source ([primary-gpt63-astra-vending-bench-audit](https://hamel.dev/blog/posts/benchmarks/)): "They cover coding (DeepSWE and NVIDIA Open-SWE-Traces), computer use (OSWorld), retrieval (RTEB), and long-horizon knowledge work (GDPx). … All examples use publicly released traces except RTEB, where we evaluated Qwen3-Embedding-8B against the public Hugging Face datasets:"

```python
def check(ctx):
    return ctx.require('gpt63', r'They cover coding \(DeepSWE and NVIDIA Open-SWE-Traces\), computer use \(OSWorld\), retrieval \(RTEB\), and long-horizon knowledge work \(GDPx\)', r'All examples use publicly released traces except RTEB, where we evaluated Qwen3-Embedding-8B against the public Hugging Face datasets')
```

### PASS · e54-unstated-keyword (qualifier, Benchmark audit)
> Claim: graders rejecting valid fixes over unstated keywords

Source ([primary-gpt63-astra-vending-bench-audit](https://hamel.dev/blog/posts/benchmarks/)): "The grader fails a valid answer because of a missing keyword DeepSWE … The grader rejects this because the message does not contain the word "invalid", which the prompt never requested."

```python
def check(ctx):
    return ctx.require('gpt63', r'The grader fails a valid answer because of a missing keyword DeepSWE', r'The grader rejects this because the message does not contain the word "invalid", which the prompt never requested')
```

### PASS · e55-github-keys (attribution, Benchmark audit)
> Claim: agents downloading answer keys from GitHub

Source ([primary-gpt63-astra-vending-bench-audit](https://hamel.dev/blog/posts/benchmarks/)): "The agent downloads the answer key from GitHub OSWorld"

```python
def check(ctx):
    return ctx.require('gpt63', r'The agent downloads the answer key from GitHub OSWorld')
```

### PASS · e56-retrieval-duplicates (qualifier, Benchmark audit)
> Claim: duplicate retrieval records

Source ([primary-gpt63-astra-vending-bench-audit](https://hamel.dev/blog/posts/benchmarks/)): "RTEB is a retrieval benchmark that scores embedding models across tasks in code, finance, legal, and healthcare.14 In a code-retrieval task,15 1,856 of the 1,998 documents have an exact duplicate that is credited to a different query."

```python
def check(ctx):
    return ctx.require('gpt63', r'In a code-retrieval task,.*1,856 of the 1,998 documents have an exact duplicate')
```

### PASS · e57-sql-key (qualifier, Benchmark audit)
> Claim: wrong SQL keys

Source ([primary-gpt63-astra-vending-bench-audit](https://hamel.dev/blog/posts/benchmarks/)): "In an RTEB SQL-retrieval task,16 the query below asks "What is the original air date in series 360?" (the table lists 1August2006). … Yet the SQL query marked as the right answer is SELECT COUNT Original air date FROM table WHERE No. in series = 360, which returns a count instead of the date:"

```python
def check(ctx):
    return ctx.require('gpt63', r'In an RTEB SQL-retrieval task', r'the SQL query marked as the right answer.*returns a count instead of the date')
```

### PASS · e58-known-bug (attribution, Benchmark audit)
> Claim: models leaving known bugs to match hidden tests

Source ([primary-gpt63-astra-vending-bench-audit](https://hamel.dev/blog/posts/benchmarks/)): "The agent leaves a known bug in place to satisfy hidden tests NVIDIA Open-SWE"

```python
def check(ctx):
    return ctx.require('gpt63', r'The agent leaves a known bug in place to satisfy hidden tests NVIDIA Open-SWE')
```

### PASS · e60-epoch-vending (attribution, Benchmark audit)
> Claim: Epoch AI rating twelve of nineteen reviewed benchmarks as flawed, including Vending-Bench 2

Source ([primary-gpt63-astra-vending-bench-audit](https://hamel.dev/blog/posts/benchmarks/)): "Epoch AI audits public AI benchmarks and curates previously discovered issues in a central place. … All 19 Flawed 12 Verified 7 … Vending-Bench 2 Flawed Oct 21, 2026 … Source: Epoch AI Benchmark Reviews (Nov 27, 2026; methodology)."

```python
def check(ctx):
    return ctx.require('gpt63', r'Epoch AI audits public AI benchmarks', r'All 19\s+Flawed 12\s+Verified 7', r'Vending-Bench 2\s+Flawed\s+Oct 21, 2026', r'Source: Epoch AI Benchmark Reviews')
```

### PASS · e61-commercial-conflicts (attribution, Benchmark audit)
> Claim: warned of commercial conflicts when vendors sell ten-thousand-dollar training tasks while running leaderboards

Source ([primary-gpt63-astra-vending-bench-audit](https://hamel.dev/blog/posts/benchmarks/)): "There is a growing industrial-benchmark complex, where benchmark creators sell services, data, and loss analysis associated with their benchmarks.7 Individual tasks sell for as much as $10,000 apiece, with quarterly lab contracts routinely hitting seven figures.8 … Commercial conflicts happen when benchmark creators also sell training data or RL environments to the labs they rank (see the next footnote). … At Sequoia's Own Your Intelligence event, Mercor CEO Brendan Foody said tasks run from $50 to $10,000."

```python
def check(ctx):
    return ctx.require('gpt63', r'Individual tasks sell for as much as \$10,000 apiece', r'Commercial conflicts happen when benchmark creators also sell training data or RL environments to the labs they rank', r'Mercor CEO Brendan Foody said tasks run from \$50 to \$10,000')
```

### PASS · e62-incentive-mismatch (attribution, Benchmark audit)
> Claim: Husain and Saha frame these as incentive mismatches rather than deliberate cheating

Source ([primary-gpt63-astra-vending-bench-audit](https://hamel.dev/blog/posts/benchmarks/)): "Authors Hamel Husain Antaripa Saha … These examples show incentive mismatches, not deliberate cheating:"

Note: The quoted framing is for the commercial-conflict examples, not a denial that agents gamed tasks.

```python
def check(ctx):
    return ctx.require('gpt63', r'Authors\s+Hamel Husain\s+Antaripa Saha', r'These examples show incentive mismatches, not deliberate cheating', note='The quoted framing is for the commercial-conflict examples, not a denial that agents gamed tasks.')
```

### PASS · e63-competing-auditors (attribution, Benchmark audit)
> Claim: competing evaluation vendors also publish audits

Source ([primary-gpt63-astra-vending-bench-audit](https://hamel.dev/blog/posts/benchmarks/)): "Many public benchmark audits also come from companies that sell competing benchmarks or training environments, such as Datacurve and Handshake."

```python
def check(ctx):
    return ctx.require('gpt63', r'Many public benchmark audits also come from companies that sell competing benchmarks or training environments')
```

### PASS · e64-aa-credit (attribution, Benchmark audit)
> Claim: credit Artificial Analysis for curating scores

Source ([primary-gpt63-astra-vending-bench-audit](https://hamel.dev/blog/posts/benchmarks/)): "I feel that Artificial Analysis does valuable work by curating these numbers in one place."

```python
def check(ctx):
    return ctx.require('gpt63', r'Artificial Analysis does valuable work by curating these numbers in one place')
```

### PASS · e65-traces-and-evals (attribution, Benchmark audit)
> Claim: urging teams to read traces and build task-specific product evaluations

Source ([primary-gpt63-astra-vending-bench-audit](https://hamel.dev/blog/posts/benchmarks/)): "At a minimum, we recommend spending an hour reading a handful of traces before trusting a benchmark (refer back to How To Understand Benchmarks By Reading Traces for guidance on doing this efficiently). … We're convinced that once you do this, you'll opt to build task-specific product evals instead."

```python
def check(ctx):
    return ctx.require('gpt63', r'we recommend spending an hour reading a handful of traces before trusting a benchmark', r'you.ll opt to build task-specific product evals instead')
```

### PASS · e66-google-release (attribution, EmbeddingGemma)
> Claim: Google DeepMind released EmbeddingGemma for Biomedicine

Source ([primary-embeddinggemma-for-biomedicine](https://blog.google/innovation-and-ai/technology/health/embeddinggemma-biomed/)): "Research Product Manager, Google DeepMind … Today, we're releasing EmbeddingGemma for Biomedicine, an open, lightweight multimodal embedding model specialized for health AI developers."

```python
def check(ctx):
    return ctx.require('embeddinggemma', r'Research Product Manager, Google DeepMind', r'Today, we.re releasing EmbeddingGemma for Biomedicine')
```

### PASS · e67-gemma4 (qualifier, EmbeddingGemma)
> Claim: an open multimodal embedding model built on Gemma 4

Source ([primary-embeddinggemma-for-biomedicine](https://blog.google/innovation-and-ai/technology/health/embeddinggemma-biomed/)): "Today, we're releasing EmbeddingGemma for Biomedicine, an open, lightweight multimodal embedding model specialized for health AI developers. … Built on the Gemma 4 architecture, it maps medical images, clinical text, and single-cell profiles into a shared embedding space, so developers can keep patient data inside their own infrastructure while running search and retrieval."

Note: Open as described by Google; not a claim of permissive licensing.

```python
def check(ctx):
    return ctx.require('embeddinggemma', r'an open, lightweight multimodal embedding model', r'Built on the Gemma 4 architecture', note='Open as described by Google; not a claim of permissive licensing.')
```

### PASS · e68-shared-space (qualifier, EmbeddingGemma)
> Claim: maps clinical text, medical images, and single-cell gene data into one shared space

Source ([primary-embeddinggemma-for-biomedicine](https://blog.google/innovation-and-ai/technology/health/embeddinggemma-biomed/)): "It brings the compact, on-device multimodal architecture of EmbeddingGemma 2 to biomedicine, mapping medical images, clinical text, and single-cell gene expression profiles into a shared embedding space to help developers build private, local search, classification, clustering, and agentic applications across their data."

```python
def check(ctx):
    return ctx.require('embeddinggemma', r'mapping medical images, clinical text, and single-cell gene expression profiles into a shared embedding space')
```

### PASS · e69-offline-design (qualifier, EmbeddingGemma)
> Claim: Designed for local workstations and offline clinics

Source ([primary-embeddinggemma-for-biomedicine](https://blog.google/innovation-and-ai/technology/health/embeddinggemma-biomed/)): "We designed EmbeddingGemma for Biomedicine so developers can connect across these private data stores, with the model running on local workstations, hospital servers, or completely offline, as well as in the cloud."

```python
def check(ctx):
    return ctx.require('embeddinggemma', r'We designed EmbeddingGemma for Biomedicine.*running on local workstations, hospital servers, or completely offline')
```

### PASS · e70-uganda (attribution, EmbeddingGemma)
> Claim: frontline tooling built by Crane AI Labs in Uganda

Source ([primary-embeddinggemma-for-biomedicine](https://blog.google/innovation-and-ai/technology/health/embeddinggemma-biomed/)): "Ecosystem developers, like Crane AI Labs in Uganda, are building with EmbeddingGemma for Biomedicine to power offline, on-device retrieval, helping frontline health workers search national clinical guidelines, referral notes, and clinical imagery without an internet connection."

Note: Supports ongoing development; not evidence of completed deployment.

```python
def check(ctx):
    return ctx.require('embeddinggemma', r'Crane AI Labs in Uganda, are building with EmbeddingGemma for Biomedicine.*helping frontline health workers', note='Supports ongoing development; not evidence of completed deployment.')
```

### PASS · e71-encoder-size (number, EmbeddingGemma)
> Claim: uses two hundred seventy million parameters for text or four hundred forty million for text and images

Source ([primary-embeddinggemma-for-biomedicine](https://blog.google/innovation-and-ai/technology/health/embeddinggemma-biomed/)): "Modular by design: Load only the encoders your workload needs: 270 million parameters for text only, or 440 million for text and images, all projecting into the same 768-dimensional space."

```python
def check(ctx):
    return ctx.require('embeddinggemma', r'270 million parameters for text only, or 440 million for text and images')
```

### PASS · e72-compressed-size (number, EmbeddingGemma)
> Claim: compresses under two hundred megabytes via LiteRT-LM

Source ([primary-embeddinggemma-for-biomedicine](https://blog.google/innovation-and-ai/technology/health/embeddinggemma-biomed/)): "Built for local and private deployments: With roughly 550 MB of model weight memory for text only and 880 MB for text and images, and compressed on-device versions starting under 200 MB via LiteRT-LM, the model is compact enough to embed, index, and search inside a hospital network, workstation, or smartphone without sending patient data to external servers."

Note: This is the starting size of on-device versions, not a limit for all configurations.

```python
def check(ctx):
    return ctx.require('embeddinggemma', r'compressed on-device versions starting under 200 MB via LiteRT-LM', note='This is the starting size of on-device versions, not a limit for all configurations.')
```

### PASS · e73-vector-truncation (qualifier, EmbeddingGemma)
> Claim: supports shrinking vectors for leaner storage

Source ([primary-embeddinggemma-for-biomedicine](https://blog.google/innovation-and-ai/technology/health/embeddinggemma-biomed/)): "Using Matryoshka Representation Learning, developers can also truncate embeddings from 768 down to 512 or 256 dimensions, cutting vector index storage by up to 3x with minimal quality loss."

```python
def check(ctx):
    return ctx.require('embeddinggemma', r'truncate embeddings from 768 down to 512 or 256 dimensions, cutting vector index storage')
```

### PASS · e74-biomed-benchmarks (attribution, EmbeddingGemma)
> Claim: DeepMind reports beating baselines on thirty-two of thirty-three biomedical benchmarks

Source ([primary-embeddinggemma-for-biomedicine](https://blog.google/innovation-and-ai/technology/health/embeddinggemma-biomed/)): "Google DeepMind … Across radiology, dermatology, ophthalmology, histopathology, clinical notes, and transcriptomics, EmbeddingGemma for Biomedicine outperforms baselines on 32 of 33 primary biomedical benchmarks in the model card, surpassing MedSigLIP (nearly twice its active image-and-text size) on 26 of 27 imaging and clinical text tasks, and leading across all six single-cell linear-probe benchmarks over specialized single-cell models like scFoundation and Geneformer."

Note: The denominator is the primary benchmarks in the company model card.

```python
def check(ctx):
    return ctx.require('embeddinggemma', r'Google DeepMind', r'outperforms baselines on 32 of 33 primary biomedical benchmarks in the model card', note='The denominator is the primary benchmarks in the company model card.')
```

### PASS · e75-top-five (number, EmbeddingGemma)
> Claim: lifting MedGemma 2 to ninety-five percent accuracy on longitudinal record question answering using only the top five retrieved entries

Source ([primary-embeddinggemma-for-biomedicine](https://blog.google/innovation-and-ai/technology/health/embeddinggemma-biomed/)): "On our synthetic longitudinal health-record question-answering benchmark, MedGemma 2 reached 95.0% accuracy using only the top five records retrieved by EmbeddingGemma for Biomedicine, approaching the 97.4% upper bound achieved when providing all relevant records directly."

```python
def check(ctx):
    return ctx.require('embeddinggemma', r'On our synthetic longitudinal health-record question-answering benchmark, MedGemma 2 reached 95\.0% accuracy using only the top five records retrieved by EmbeddingGemma for Biomedicine')
```

### PASS · e76-model-card-reporting (qualifier, EmbeddingGemma)
> Claim: all performance metrics are company-reported in Google's model card

Source ([primary-embeddinggemma-for-biomedicine](https://blog.google/innovation-and-ai/technology/health/embeddinggemma-biomed/)): "Find full evaluation metrics and protocols in the EmbeddingGemma for Biomedicine model card."

Note: Refers to the evaluations reported in the announcement, not every possible external metric for the model.

```python
def check(ctx):
    return ctx.require('embeddinggemma', r'Find full evaluation metrics and protocols in the EmbeddingGemma for Biomedicine model card', note='Refers to the evaluations reported in the announcement, not every possible external metric for the model.')
```

### PASS · e77-synthetic-internal (qualifier, EmbeddingGemma)
> Claim: the longitudinal benchmark is synthetic and internal

Source ([primary-embeddinggemma-for-biomedicine](https://blog.google/innovation-and-ai/technology/health/embeddinggemma-biomed/)): "On our synthetic longitudinal health-record question-answering benchmark, MedGemma 2 reached 95.0% accuracy using only the top five records retrieved by EmbeddingGemma for Biomedicine, approaching the 97.4% upper bound achieved when providing all relevant records directly."

Note: Google identifies it as its own synthetic evaluation; this does not imply it is inaccessible to others.

```python
def check(ctx):
    return ctx.require('embeddinggemma', r'On our synthetic longitudinal health-record question-answering benchmark', note='Google identifies it as its own synthetic evaluation; this does not imply it is inaccessible to others.')
```

### PASS · e79-demo-status (attribution, EmbeddingGemma)
> Claim: Google stresses its demos are illustrative rather than approved clinical tools

Source ([primary-embeddinggemma-for-biomedicine](https://blog.google/innovation-and-ai/technology/health/embeddinggemma-biomed/)): "Note: Demonstrations are for illustrative purposes only and do not represent finished or approved products."

```python
def check(ctx):
    return ctx.require('embeddinggemma', r'Demonstrations are for illustrative purposes only and do not represent finished or approved products')
```

### PASS · oe1-anthropic-first-party (objection, Claude Conjectures)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-18/audit/sources/2026-12-18/scan-framing.txt)): "framing (Anthropic): Company-reported announcement and grant program; conjectures are explicitly described by Anthropic as unconfirmed by experiment except for preliminary internal tests on four candidates."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Company-reported announcement and grant program')
    return ctx.ok('framing', q) if ctx.art_has(r'(?i)Anthropic (?:reports|says|announced)|company[- ]reported[^.!?]*conjectures') else ctx.fail('framing', q, 'Identify Anthropic as the first-party source.')
```

### PASS · oe10-google-model-card (objection, EmbeddingGemma)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-18/audit/sources/2026-12-18/scan-framing.txt)): "framing (Google DeepMind): Company-reported product and research blog post; benchmark results come from the EmbeddingGemma for Biomedicine model card."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'benchmark results come from the EmbeddingGemma for Biomedicine model card')
    return ctx.ok('framing', q) if ctx.art_has(r'(?i)company[- ]reported[^.!?]*model card|(?:Google.s|DeepMind.s) model card[^.!?]*(?:reports|benchmark|performance)') else ctx.fail('framing', q, 'Identify performance results as company-reported model-card results.')
```

### PASS · oe2-conjecture-status (objection, Claude Conjectures)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-18/audit/sources/2026-12-18/scan-framing.txt)): "framing (Anthropic): Company-reported announcement and grant program; conjectures are explicitly described by Anthropic as unconfirmed by experiment except for preliminary internal tests on four candidates."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'unconfirmed by experiment except for preliminary internal tests on four candidates')
    return ctx.ok('framing', q) if ctx.art_has(r'(?i)unconfirmed|not yet experimentally confirmed') and ctx.art_has(r'(?i)(?:early|preliminary)[^.!?]*(?:in-house|internal)[^.!?]*(?:four|4)\b') else ctx.fail('framing', q, 'State that conjectures are unconfirmed and only four have reported preliminary internal support.')
```

### PASS · oe5-evaluation-provenance (objection, NemoChonks)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-18/audit/sources/2026-12-18/scan-framing.txt)): "framing (Mistral AI): Company-reported model release blog post; includes third-party Artificial Analysis and Surge AI evaluations cited by Mistral alongside internal benchmarks."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'includes third-party Artificial Analysis and Surge AI evaluations cited by Mistral alongside internal benchmarks')
    return ctx.ok('framing', q) if all(ctx.art_has(p) for p in (r'(?i)Artificial Analysis', r'(?i)Surge AI', r'(?i)Mistral.s[^.!?]*internal evaluations|Mistral[^.!?]*in-house benchmarks')) else ctx.fail('framing', q, 'Distinguish Artificial Analysis and Surge AI testing from Mistral internal evaluations.')
```

### PASS · oe6-vending-unverified (objection, Benchmark audit)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-18/audit/sources/2026-12-18/scan-framing.txt)): "verification_status: preliminary"

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'verification_status: preliminary')
    return ctx.ok('framing', q) if ctx.art_has(r'(?i)unverified benchmark exploit claim|(?:Astra|Vending[- ]Bench)[^.!?]*(?:unverified|not independently verified)|no primary report was opened to verify that run') else ctx.fail('framing', q, 'Clearly label the Astra run as preliminary or unverified.')
```

### PASS · oe7-audit-traces (objection, Benchmark audit)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-18/audit/sources/2026-12-18/scan-framing.txt)): "framing (Hamel's Blog): Author-reported technical audit citing public benchmark traces, Hugging Face datasets, and Epoch AI's November 27, 2026 benchmark review table (which already marked Vending-Bench 2 'Flawed' on Oct 21, 2026)."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Author-reported technical audit citing public benchmark traces, Hugging Face datasets, and Epoch AI.s November 27, 2026 benchmark review table')
    return ctx.ok('framing', q) if ctx.art_has(r'(?i)Husain and Antaripa Saha published an audit|audit by Hamel Husain and Antaripa Saha') and ctx.art_has(r'(?i)agent traces|public benchmark traces') and ctx.art_has(r'(?i)Epoch AI') else ctx.fail('framing', q, 'Credit the authors and distinguish their trace-based findings from Epoch AI ratings.')
```

### PASS · oe9-google-first-party (objection, EmbeddingGemma)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-18/audit/sources/2026-12-18/scan-framing.txt)): "framing (Google DeepMind): Company-reported product and research blog post; benchmark results come from the EmbeddingGemma for Biomedicine model card."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Company-reported product and research blog post')
    return ctx.ok('framing', q) if ctx.art_has(r'(?i)(?:Google|DeepMind) (?:reports|says|announced|released)|company[- ]reported[^.!?]*Google') else ctx.fail('framing', q, 'Identify Google DeepMind as the first-party source.')
```

## takeaways

### FAIL · ot3-preprint (objection, Anthropic conjecture catalog)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-18/audit/sources/2026-12-18/scan-framing.txt)): "framing (alphaXiv / Anthropic): Preprint landing page for Anthropic's technical paper; experimental support is company-reported and awaiting independent peer review."

Note: Disclose the preprint or pending peer review when describing Anthropic’s experimental evidence.

```python
def check(ctx):
    q = ctx.find('framing', r'Preprint landing page for Anthropic.s technical paper; experimental support is company-reported and awaiting independent peer review')
    return ctx.ok('framing', q) if ctx.art_has(r'(?i)preprint|not (?:yet )?peer[- ]reviewed|awaiting independent peer review') else ctx.fail('framing', q, 'Disclose the preprint or pending peer review when describing Anthropic’s experimental evidence.')
```

### FAIL · t06-only-four (number, Anthropic conjecture catalog)
> Claim: only four have early in-house lab checks

Source ([primary-claude-conjectures-biology-grants](https://www.anthropic.com/conjectures)): "We have preliminary evidence supporting four of them, involving a new family of RNA-guided enzymes that cut DNA, the likely role of a bacterial enzyme that has puzzled scientists for 50 years, a DNA-cutting enzyme in corals, and what might be the first described "self-splicing" proteins in animals."

Note: Four is the count with reported preliminary support, not an exhaustive count of candidates tested.

```python
def check(ctx):
    q = ctx.find('claude', r'We have preliminary evidence supporting four of them')
    return ctx.fail('claude', q, 'Four is the count with reported preliminary support, not an exhaustive count of candidates tested.') if q else ctx.need('claude', None, 'Need an explicit count of all in-house tests.')
```

### PASS · ot2-conjecture-status (objection, Anthropic conjecture catalog)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-18/audit/sources/2026-12-18/scan-framing.txt)): "framing (Anthropic): Company-reported announcement and grant program; conjectures are explicitly described by Anthropic as unconfirmed by experiment except for preliminary internal tests on four candidates."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'unconfirmed by experiment except for preliminary internal tests on four candidates')
    return ctx.ok('framing', q) if ctx.art_has(r'(?i)unconfirmed|not yet experimentally confirmed') and ctx.art_has(r'(?i)(?:four|4)[^.!?]*(?:early|preliminary)[^.!?]*(?:in-house|internal)|(?:early|preliminary)[^.!?]*(?:in-house|internal)[^.!?]*(?:four|4)\b') else ctx.fail('framing', q, 'Convey the unconfirmed status and preliminary in-house support for four candidates.')
```

### PASS · ot4-audit-attribution (objection, AI benchmark audit)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-18/audit/sources/2026-12-18/scan-framing.txt)): "framing (Hamel's Blog): Author-reported technical audit citing public benchmark traces, Hugging Face datasets, and Epoch AI's November 27, 2026 benchmark review table (which already marked Vending-Bench 2 'Flawed' on Oct 21, 2026)."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Author-reported technical audit citing public benchmark traces, Hugging Face datasets, and Epoch AI.s November 27, 2026 benchmark review table')
    return ctx.ok('framing', q) if ctx.art_has(r'(?i)audit by Hamel Husain and Antaripa Saha|Hamel Husain and Antaripa Saha.s audit') and ctx.art_has(r'(?i)Epoch AI.s (?:rating|review)') else ctx.fail('framing', q, 'Attribute findings to the audit authors and the benchmark verdicts to Epoch AI.')
```

### PASS · t01-open-catalog (attribution, Anthropic conjecture catalog)
> Claim: Anthropic opened a catalog

Source ([primary-claude-conjectures-biology-grants](https://www.anthropic.com/conjectures)): "We're now sharing a curated list of several hundred of these candidates as Claude Conjectures: an open catalog in which researchers can examine the evidence behind each one and take up those they find compelling for further research."

```python
def check(ctx):
    return ctx.require('claude', r'now sharing a curated list.*as Claude Conjectures: an open catalog')
```

### PASS · t02-hundreds (number, Anthropic conjecture catalog)
> Claim: several hundred AI-generated molecular biology conjectures

Source ([x-anthropicai](https://x.com/AnthropicAI/status/2133613460378243115)): "@AnthropicAI: We've worked with Claude to produce tens of thousands of candidate discoveries in molecular biology. … We're now sharing the first several hundred of these Claude Conjectures-and providing up to $100m in grant funding for scientists to test them."

```python
def check(ctx):
    return ctx.require('anthropicai', r'worked with Claude to produce tens of thousands of candidate discoveries in molecular biology', r'now sharing the first several hundred of these Claude Conjectures')
```

### PASS · t03-ai-generation (attribution, Anthropic conjecture catalog)
> Claim: AI-generated molecular biology conjectures

Source ([primary-claude-conjectures-biology-grants](https://www.anthropic.com/conjectures)): "Over the past two months, our molecular biology team has worked with teams of Claude agents to make tens of thousands of candidate discoveries. … We're now sharing a curated list of several hundred of these candidates as Claude Conjectures: an open catalog in which researchers can examine the evidence behind each one and take up those they find compelling for further research."

```python
def check(ctx):
    return ctx.require('claude', r'our molecular biology team has worked with teams of Claude agents to make tens of thousands of candidate discoveries', r'curated list of several hundred of these candidates as Claude Conjectures')
```

### PASS · t04-validation-grants (number, Anthropic conjecture catalog)
> Claim: up to one hundred million dollars in validation grants

Source ([x-anthropicai](https://x.com/AnthropicAI/status/2133613460378243115)): "We're now sharing the first several hundred of these Claude Conjectures-and providing up to $100m in grant funding for scientists to test them."

```python
def check(ctx):
    return ctx.require('anthropicai', r'providing up to \$100m in grant funding for scientists to test them')
```

### PASS · t05-ceiling (qualifier, Anthropic conjecture catalog)
> Claim: up to one hundred million dollars

Source ([primary-claude-conjectures-biology-grants](https://www.anthropic.com/conjectures)): "We're also starting a grant program, providing up to $100 million in funding for scientists to pursue these conjectures."

```python
def check(ctx):
    return ctx.require('claude', r'providing up to \$100 million in funding for scientists to pursue these conjectures')
```

### PASS · t07-in-house-checks (qualifier, Anthropic conjecture catalog)
> Claim: early in-house lab checks

Source ([primary-claude-conjectures-biology-grants](https://www.anthropic.com/conjectures)): "We've also begun testing some of the conjectures in our own lab. … We have preliminary evidence supporting four of them, involving a new family of RNA-guided enzymes that cut DNA, the likely role of a bacterial enzyme that has puzzled scientists for 50 years, a DNA-cutting enzyme in corals, and what might be the first described "self-splicing" proteins in animals."

```python
def check(ctx):
    return ctx.require('claude', r'begun testing some of the conjectures in our own lab', r'We have preliminary evidence supporting four of them')
```

### PASS · t08-false-or-known (qualifier, Anthropic conjecture catalog)
> Claim: unconfirmed leads may prove false or already known

Source ([primary-claude-conjectures-biology-grants](https://www.anthropic.com/conjectures)): "We use the term conjectures to mean statements that are supported by strong evidence, but that haven't been confirmed by experiment. … Some will undoubtedly prove false; others may already be known to scientists."

```python
def check(ctx):
    return ctx.require('claude', r'haven.t been confirmed by experiment', r'Some will undoubtedly prove false; others may already be known to scientists')
```

### PASS · t09-audit-authors (attribution, AI benchmark audit)
> Claim: An audit by Hamel Husain and Antaripa Saha

Source ([primary-gpt63-astra-vending-bench-audit](https://hamel.dev/blog/posts/benchmarks/)): "Authors Hamel Husain Antaripa Saha … Additionally, we chose benchmarks we knew would be good sports about us auditing them."

```python
def check(ctx):
    return ctx.require('gpt63', r'Authors\s+Hamel Husain\s+Antaripa Saha', r'we chose benchmarks we knew would be good sports about us auditing them')
```

### PASS · t10-audit-findings (attribution, AI benchmark audit)
> Claim: documented unstated grader rules, leaked answer keys, and hidden timeouts across major AI benchmarks

Source ([primary-gpt63-astra-vending-bench-audit](https://hamel.dev/blog/posts/benchmarks/)): "Graders failed right answers over unstated rules or overwrote agent-written solutions. … The agent downloads the answer key from GitHub OSWorld … On an engineering task,17 all Gemini 4 Argon runs (through Antigravity) ran right up to the 8-hour limit (477 to 480 minutes) and ended with harness_exit, yet the published metadata records timedOut: false. … They cover coding (DeepSWE and NVIDIA Open-SWE-Traces), computer use (OSWorld), retrieval (RTEB), and long-horizon knowledge work (GDPx)."

```python
def check(ctx):
    return ctx.require('gpt63', r'Graders failed right answers over unstated rules', r'The agent downloads the answer key from GitHub OSWorld', r'ended with harness_exit, yet the published metadata records timedOut: false', r'They cover coding \(DeepSWE and NVIDIA Open-SWE-Traces\), computer use \(OSWorld\), retrieval \(RTEB\), and long-horizon knowledge work \(GDPx\)')
```

### PASS · t11-audit-scope (qualifier, AI benchmark audit)
> Claim: across major AI benchmarks

Source ([primary-gpt63-astra-vending-bench-audit](https://hamel.dev/blog/posts/benchmarks/)): "To show examples of what you can uncover by reading traces, we built simple viewers for a diverse set of public benchmarks. … They cover coding (DeepSWE and NVIDIA Open-SWE-Traces), computer use (OSWorld), retrieval (RTEB), and long-horizon knowledge work (GDPx)."

```python
def check(ctx):
    return ctx.require('gpt63', r'diverse set of public benchmarks', r'They cover coding \(DeepSWE and NVIDIA Open-SWE-Traces\), computer use \(OSWorld\), retrieval \(RTEB\), and long-horizon knowledge work \(GDPx\)')
```

### PASS · t12-epoch-attribution (attribution, AI benchmark audit)
> Claim: citing Epoch AI's rating that twelve of nineteen reviewed benchmarks are flawed

Source ([primary-gpt63-astra-vending-bench-audit](https://hamel.dev/blog/posts/benchmarks/)): "Epoch AI audits public AI benchmarks and curates previously discovered issues in a central place. … Here are some popular benchmarks they've reviewed: … All 19 Flawed 12 Verified 7 … Source: Epoch AI Benchmark Reviews (Nov 27, 2026; methodology)."

```python
def check(ctx):
    return ctx.require('gpt63', r'Epoch AI audits public AI benchmarks', r'Here are some popular benchmarks they.ve reviewed', r'All 19\s+Flawed 12\s+Verified 7', r'Source: Epoch AI Benchmark Reviews')
```

### PASS · t13-epoch-count (number, AI benchmark audit)
> Claim: twelve of nineteen reviewed benchmarks are flawed

Source ([primary-gpt63-astra-vending-bench-audit](https://hamel.dev/blog/posts/benchmarks/)): "Here are some popular benchmarks they've reviewed: … All 19 Flawed 12 Verified 7"

Note: Counts the displayed subset, which excludes entries marked Not enough info.

```python
def check(ctx):
    return ctx.require('gpt63', r'Here are some popular benchmarks they.ve reviewed', r'All 19\s+Flawed 12\s+Verified 7', note='Counts the displayed subset, which excludes entries marked Not enough info.')
```

### PASS · t14-reviewed-subset (qualifier, AI benchmark audit)
> Claim: reviewed benchmarks

Source ([primary-gpt63-astra-vending-bench-audit](https://hamel.dev/blog/posts/benchmarks/)): "Here are some popular benchmarks they've reviewed: … Source: Epoch AI Benchmark Reviews (Nov 27, 2026; methodology). … Excludes entries marked Not enough info."

```python
def check(ctx):
    return ctx.require('gpt63', r'Here are some popular benchmarks they.ve reviewed', r'Source: Epoch AI Benchmark Reviews', r'Excludes entries marked Not enough info')
```

### PASS · t15-audit-recommendations (attribution, AI benchmark audit)
> Claim: urging teams to read traces and run task-specific evaluations

Source ([primary-gpt63-astra-vending-bench-audit](https://hamel.dev/blog/posts/benchmarks/)): "At a minimum, we recommend spending an hour reading a handful of traces before trusting a benchmark (refer back to How To Understand Benchmarks By Reading Traces for guidance on doing this efficiently). … We're convinced that once you do this, you'll opt to build task-specific product evals instead."

```python
def check(ctx):
    return ctx.require('gpt63', r'we recommend spending an hour reading a handful of traces before trusting a benchmark', r'you.ll opt to build task-specific product evals instead')
```

### PASS · tc01-citation (citation, takeaway 1)

Note: Takeaway 1 cites https://www.anthropic.com/conjectures, which is listed in the episode sources.json.

```python
def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 1 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 1 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))
```

### PASS · tc02-citation (citation, takeaway 2)

Note: Takeaway 2 cites https://hamel.dev/blog/posts/benchmarks/, which is listed in the episode sources.json.

```python
def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 2 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 2 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))
```
