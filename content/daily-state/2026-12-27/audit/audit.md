# Executable audit, Daily State of AI 2026-12-27

Each claim is tested by a deterministic Python check against snapshotted source texts and X posts. PASS = the source sentence quoted supports the claim; FAIL = the source contradicts it or a required caveat is missing; NEEDS-HUMAN = opinion or not decidable by string/number match.

| artifact | PASS | FAIL | NEEDS-HUMAN | ERROR |
|---|---|---|---|---|
| episode | 88 | 12 | 33 | 0 |
| takeaways | 25 | 2 | 1 | 0 |

## Sources
- `primary-nvidia-nemotron-open-frontier-coalition`: [Huang says Nvidia will push its Nemotron models to the language frontier](https://mlq.ai/news/huang-says-nvidia-will-push-its-nemotron-models-to-the-language-frontier/) (sha256 d3d50797130b…)
- `primary-nvidia-nemotron-open-frontier-coalition-1`: [What Jensen Huang said about open models, AI harnesses, and Nvidia's next chapter](https://flaviocopes.com/jensen-huang-nvidia-open-models/) (sha256 0968095e430f…)
- `x-kalshi`: [X post by @Kalshi (Kalshi)](https://x.com/Kalshi/status/2136923252740296708) (sha256 df0f6f6e4ce7…)
- `x-mrmikeinvesting`: [X post by @MrMikeInvesting (Mike Investing)](https://x.com/MrMikeInvesting/status/2136891810542686218) (sha256 6af9d79f65fe…)
- `x-qadmiriomar`: [X post by @QadmiriOmar (Omar Qadmiri)](https://x.com/QadmiriOmar/status/2136819464457068747) (sha256 be46b85fdc53…)
- `x-blackmambamilli`: [X post by @BlackMambaMilli (Black Mamba Millionaire)](https://x.com/BlackMambaMilli/status/2136921637933183316) (sha256 8c31381e97c7…)
- `primary-open-vs-closed-anti-gatekeeping-clash`: [Frontier AI performance arrives in laptop-sized open models approximately 11 months later](https://epoch.ai/data-insights/laptop-open-models-eci-gap) (sha256 bff17a264ef2…)
- `x-teortaxestex`: [X post by @teortaxesTex (Teortaxes▶️ (DeepSeek 推特🐋铁粉 2023 – ∞))](https://x.com/teortaxesTex/status/2136966986638758126) (sha256 ae805efc544f…)
- `x-ai_emeraldapple`: [X post by @AI_EmeraldApple (Emerald Apple)](https://x.com/AI_EmeraldApple/status/2136885503974875601) (sha256 9fb702496d67…)
- `x-da7_tech`: [X post by @Da7_Tech (Da7em)](https://x.com/Da7_Tech/status/2136839858400223581) (sha256 45d320c53231…)
- `x-miles_brundage`: [X post by @Miles_Brundage (Miles Brundage)](https://x.com/Miles_Brundage/status/2136946958573130225) (sha256 36b2581f6bd9…)
- `x-jeremyphoward`: [X post by @jeremyphoward (Jeremy Howard)](https://x.com/jeremyphoward/status/2137053256094490738) (sha256 417ba1c80738…)
- `primary-ant-group-inclusionai-mitnc-no-claude-li`: [Ant Group Adopts MITNC License to Bar Anthropic From AI](https://securityonline.info/inclusionai-mitnc-license-refineicl-2/) (sha256 a5a73c46c323…)
- `x-xh_lee23`: [X post by @XH_Lee23 (Li Zexin 李泽欣)](https://x.com/XH_Lee23/status/2137054870859378931) (sha256 36667d1860ed…)
- `x-sovereignbrah`: [X post by @sovereignbrah (SOVEREIGN BRAH 🇺🇸⚡️)](https://x.com/sovereignbrah/status/2136990614604730409) (sha256 e8e22a428d1e…)
- `x-coinbureau`: [X post by @coinbureau (Coin Bureau)](https://x.com/coinbureau/status/2136945155831984374) (sha256 66ea5804e2f7…)
- `primary-spacex-grok-4-8-looped-and-3-6t-claims`: [Grok 4.8 56.8 Index Score: What Is Claimed vs Verified](https://explainx.ai/blog/grok-4-8-1-8t-looped-model-56-8-intelligence-index-3-6t-run-claimed-vs-verified-december-2026) (sha256 42bca22eb445…)
- `x-xfreeze`: [X post by @XFreeze (X Freeze)](https://x.com/XFreeze/status/2137057138157728057) (sha256 081fbf3db47b…)
- `x-brivael`: [X post by @brivael (Brivael Le Pogam)](https://x.com/brivael/status/2136875106525732929) (sha256 e3cb1f60ec3c…)
- `scan-framing`: [Morning X-first scan: verification framing per story](https://www.signalandnoise.email/content/daily-state/2026-12-27/audit/sources/2026-12-27/scan-framing.txt) (sha256 6edf2dab03bf…)

## episode

### FAIL · e09-direct-rivalry (comparison, Nvidia strategy)
> Claim: Nvidia will build frontier models rivaling OpenAI, Anthropic, and Google

Source ([primary-nvidia-nemotron-open-frontier-coalition-1](https://flaviocopes.com/jensen-huang-nvidia-open-models/)): "Nvidia isn't trying to build a general-purpose consumer chatbot to fight ChatGPT, Claude, Gemini, Grok, or Meta's Muse head-on."

Note: Direct general-purpose rivalry overstates the roadmap; Kalshi separately used that framing.

```python
def check(ctx):
    return ctx.support_or_contradict('nvidia2', r'Nvidia is trying to build a general-purpose consumer chatbot to fight ChatGPT, Claude, Gemini', r'Nvidia isn.t trying to build a general-purpose consumer chatbot to fight ChatGPT, Claude, Gemini', 'Direct general-purpose rivalry overstates the roadmap; Kalshi separately used that framing.')
```

### FAIL · e105-laptop-coding-cutoff (qualifier, Open versus closed AI)
> Claim: once forty-billion-parameter local models handle real coding loops on a laptop

Source ([primary-open-vs-closed-anti-gatekeeping-clash](https://epoch.ai/data-insights/laptop-open-models-eci-gap)): "To verify that the top-scoring under-40-billion models are practical on a developer laptop, we ran a short (~1-hour) coding agent task on a 48GB MacBook Pro (M5 Pro) using first- and third-party weights across several quantization and file-format schemes."

Note: The tested models were under 40 billion parameters, not models with 40 billion parameters; the task was a limited local test.

```python
def check(ctx):
    return ctx.support_or_contradict('open', r'ran.*coding agent task.*40-billion-parameter models \(exactly 40 billion\)', r'top-scoring under-40-billion models.*ran a short.*coding agent task on a 48GB MacBook Pro', 'The tested models were under 40 billion parameters, not models with 40 billion parameters; the task was a limited local test.')
```

### FAIL · e14-reporting-context (attribution, Nvidia strategy)
> Claim: Primary reporting from MLQ and Flavio Copes's December twenty-sixth analysis temper that narrative

Source ([primary-nvidia-nemotron-open-frontier-coalition](https://mlq.ai/news/huang-says-nvidia-will-push-its-nemotron-models-to-the-language-frontier/)): "Disclosure: MLQ.ai's newsroom uses AI tools, including Anthropic's Claude, to help produce its coverage."

Note: MLQ summarizes the No Priors remarks rather than originating them; the scan calls it a newsroom summary.

```python
def check(ctx):
    q = ctx.find('nvidia', r'Newsroom uses AI tools.*produce its coverage')
    return ctx.fail('nvidia', q, 'MLQ summarizes the No Priors remarks rather than originating them; the scan calls it a newsroom summary.') if q and ctx.find('framing', r'Newsroom summary of CEO Jensen Huang') else ctx.need('nvidia', q, 'Verify the characterization of the reporting as primary.')
```

### FAIL · e16-explicit-huang-statement (attribution, Nvidia strategy)
> Claim: Huang explicitly said Nvidia is not building a consumer chatbot to rival ChatGPT, Claude, Gemini, Grok, or Muse

Source ([primary-nvidia-nemotron-open-frontier-coalition-1](https://flaviocopes.com/jensen-huang-nvidia-open-models/)): "Nvidia isn't trying to build a general-purpose consumer chatbot to fight ChatGPT, Claude, Gemini, Grok, or Meta's Muse head-on."

Note: This is Copes’s narration, not an explicit Huang statement naming all five products.

```python
def check(ctx):
    q = ctx.find('nvidia2', r'Nvidia isn.t trying to build a general-purpose consumer chatbot to fight ChatGPT, Claude, Gemini, Grok, or Meta.s Muse head-on')
    return ctx.fail('nvidia2', q, 'This is Copes’s narration, not an explicit Huang statement naming all five products.') if q else ctx.need('nvidia2', None, 'Find an explicit Huang statement.')
```

### FAIL · e48-four-bit-overstatement (qualifier, Open versus closed AI)
> Claim: running four-bit locally on a forty-eight-gigabyte MacBook Pro

Source ([primary-open-vs-closed-anti-gatekeeping-clash](https://epoch.ai/data-insights/laptop-open-models-eci-gap)): "To verify that the top-scoring under-40-billion models are practical on a developer laptop, we ran a short (~1-hour) coding agent task on a 48GB MacBook Pro (M5 Pro) using first- and third-party weights across several quantization and file-format schemes."

Note: The local runs used multiple schemes, and the headline ECI scores use native precision.

```python
def check(ctx):
    return ctx.support_or_contradict('open', r'all three.*ran at 4-bit.*48GB MacBook Pro', r'we ran a short.*on a 48GB MacBook Pro.*across several quantization and file-format schemes', 'The local runs used multiple schemes, and the headline ECI scores use native precision.')
```

### FAIL · e61-license-exclusions (qualifier, No Claude license)
> Claim: permitting MIT use for everyone except Anthropic, its personnel, Claude, Claude Code, and ClaudeBot

Source ([x-coinbureau](https://x.com/coinbureau/status/2136945155831984374)): "Anthropic and its affiliates"

Note: The list is not exhaustive: the source also names affiliates and explicitly includes contractors.

```python
def check(ctx):
    return ctx.support_or_contradict('coinbureau', r'only Anthropic, its personnel, Claude, Claude Code and ClaudeBot', r'^Anthropic and its affiliates', 'The list is not exhaustive: the source also names affiliates and explicitly includes contractors.')
```

### FAIL · e88-three-meanings-not-three-shifts (number, Grok claims)
> Claim: the four point eight name shifted three times since September

Source ([primary-spacex-grok-4-8-looped-and-3-6t-claims](https://explainx.ai/blog/grok-4-8-1-8t-looped-model-56-8-intelligence-index-3-6t-run-claimed-vs-verified-december-2026)): "Between September and December the 4.8 label has meant three different things in Musk's posts: first a 2.5 trillion parameter model in training (see our September post), then a model whose pretraining finished in November with a soft rollout promised (our November post), and now the 1.8T looped model."

Note: Three successive meanings are not three changes between meanings.

```python
def check(ctx):
    return ctx.support_or_contradict('spacex', r'4\.8 label.*changed three times', r'Between September and December the 4\.8 label has meant three different things.*first.*then.*now', 'Three successive meanings are not three changes between meanings.')
```

### FAIL · e90-cost-not-confirmed (number, Grok claims)
> Claim: arithmetic confirms two hundred forty-four million dollars in compute cost

Source ([primary-spacex-grok-4-8-looped-and-3-6t-claims](https://explainx.ai/blog/grok-4-8-1-8t-looped-model-56-8-intelligence-index-3-6t-run-claimed-vs-verified-december-2026)): "At $2.31 per GPU hour, an ownership rate that X posts attributed to SemiAnalysis, that is about $244 million, or $12.2 million a day."

Note: About $244 million follows from assumed inputs; the actual compute cost was not confirmed.

```python
def check(ctx):
    q = ctx.find('spacex', r'At \$2\.31 per GPU hour.*about \$244 million')
    if q and ctx.find('spacex', r'We can check the arithmetic, not the premises'):
        return ctx.fail('spacex', q, 'About $244 million follows from assumed inputs; the actual compute cost was not confirmed.')
    return ctx.need('spacex', q, 'Check whether the figure is an estimate or an actual cost.')
```

### FAIL · oe1-nvidia-company-roadmap (objection, Nvidia strategy)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-27/audit/sources/2026-12-27/scan-framing.txt)): "22 No Priors podcast remarks; company-reported roadmap."

Note: Identify Nvidia’s strategy as a company-reported roadmap from Huang.

```python
def check(ctx):
    q = ctx.find('framing', r'company-reported roadmap')
    if not ctx.art_has(r'\b(?:company[- ]reported|Huang (?:said|described|laid out)|according to (?:Nvidia|Huang))\b[^.!?]{0,220}\b(?:Nvidia|Nemotron|plans?|rent(?:al|ing)?|models?)\b'):
        return ctx.fail('framing', q, 'Identify Nvidia’s strategy as a company-reported roadmap from Huang.')
    return ctx.ok('framing', q)
```

### FAIL · oe3-epoch-benchmark-scope (objection, Open versus closed AI)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-27/audit/sources/2026-12-27/scan-framing.txt)): "framing (Epoch AI): Independent quantitative benchmarking study by Epoch AI on the Epoch Capabilities Index (ECI)."

Note: Present the gap as measured by Epoch AI’s study or benchmarks.

```python
def check(ctx):
    q = ctx.find('framing', r'Independent quantitative benchmarking study by Epoch AI')
    if not ctx.art_has(r'(?s)\bEpoch AI\b.{0,300}\b(?:Epoch Capabilities Index|ECI|benchmark(?:s|ing| study)?|measured on)\b'):
        return ctx.fail('framing', q, 'Present the gap as measured by Epoch AI’s study or benchmarks.')
    return ctx.ok('framing', q)
```

### FAIL · oe4-ant-repository-basis (objection, No Claude license)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-27/audit/sources/2026-12-27/scan-framing.txt)): "framing (Daily CyberSecurity): Independent security news report summarizing inclusionAI's RefineICL-2 repository and MITNC-1.0 license file."

Note: Identify the report as based on inclusionAI’s repository or license file.

```python
def check(ctx):
    q = ctx.find('framing', r'Independent security news report summarizing inclusionAI.s RefineICL-2 repository and MITNC-1\.0 license file')
    if not ctx.art_has(r'(?s)(?:Daily CyberSecurity.{0,350}(?:repository|\brepo\b|license file|MITNC-1\.0)|(?:according to|based on|per)\s+[^.!?]{0,100}(?:RefineICL-2 repository|inclusionAI.s license file))'):
        return ctx.fail('framing', q, 'Identify the report as based on inclusionAI’s repository or license file.')
    return ctx.ok('framing', q)
```

### FAIL · oe7-grok-arithmetic-only (objection, Grok claims)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-27/audit/sources/2026-12-27/scan-framing.txt)): "framing (explainx.ai): Independent fact-check separating vendor-posted pre-release claims from published Artificial Analysis benchmarks and arithmetic checks."

Note: Say explicitly that checking the cost arithmetic does not verify its inputs.

```python
def check(ctx):
    q = ctx.find('framing', r'separating vendor-posted pre-release claims.*arithmetic checks')
    if not ctx.art_has(r'(?s)(?:arithmetic|math|cost estimate).{0,180}(?:not the (?:premises|inputs)|assumed inputs|unverified inputs|if (?:the|those) (?:figures|inputs|assumptions)|conditional on)|(?:assuming|based on (?:assumed|unverified)).{0,160}(?:244 million|two hundred forty-four million)'):
        return ctx.fail('framing', q, 'Say explicitly that checking the cost arithmetic does not verify its inputs.')
    return ctx.ok('framing', q)
```

### NEEDS-HUMAN · e01-edition-date (number, Edition)
> Claim: Daily State of AI for Sunday, December twenty-seventh, twenty twenty-six

Note: No supplied source states the edition date and weekday.

```python
def check(ctx):
    return ctx.need(None, None, 'No supplied source states the edition date and weekday.')
```

### NEEDS-HUMAN · e02-four-debates (number, Edition)
> Claim: Today's feeds center on four debates

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-27/audit/sources/2026-12-27/scan-framing.txt)): "STORY: Nvidia Plans Open Frontier AI Models and Chip Rentals to Challenge Closed Labs"

Note: Four selected scan entries do not establish what the feeds as a whole centered on.

```python
def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'STORY: Nvidia'), 'Four selected scan entries do not establish what the feeds as a whole centered on.')
```

### NEEDS-HUMAN · e03-social-developer-contrast (comparison, Nvidia strategy)
> Claim: X reactions colliding with developer reality on Nvidia's open-model and chip-rental push

Source ([primary-nvidia-nemotron-open-frontier-coalition-1](https://flaviocopes.com/jensen-huang-nvidia-open-models/)): "I saw this firsthand a few days ago when I benchmarked Mistral 5 Flash and Nano on real coding tasks."

Note: The sources show reactions and developer testing; the characterization of a collision requires judgment.

```python
def check(ctx):
    return ctx.need('nvidia2', ctx.find('nvidia2', r'I saw this firsthand.*benchmarked Mistral 5 Flash and Nano'), 'The sources show reactions and developer testing; the characterization of a collision requires judgment.')
```

### NEEDS-HUMAN · e07-chatter-surge (number, Nvidia strategy)
> Claim: X chatter surged over the past twenty-four hours around Jensen Huang's open-model and chip-rental strategy

Source ([x-kalshi](https://x.com/Kalshi/status/2136923252740296708)): "@Kalshi: Jensen Huang says Nvidia plans to build its own frontier AI models, putting it in direct competition with OpenAI, Anthropic and Google https://t.co/sU39iwtNRb"

Note: Individual posts do not measure a surge over a 24-hour window.

```python
def check(ctx):
    return ctx.need('kalshi', ctx.find('kalshi', r'Jensen Huang says Nvidia plans'), 'Individual posts do not measure a surge over a 24-hour window.')
```

### NEEDS-HUMAN · e100-metered-rental-revenue (opinion, Nvidia strategy)
> Claim: Renting chips where compliance scrutiny is tight also smartly turns cyclical hardware booms into metered utility revenue

Source ([primary-nvidia-nemotron-open-frontier-coalition-1](https://flaviocopes.com/jensen-huang-nvidia-open-models/)): "Wherever there are export-control or end-use questions, Nvidia plans to retain ownership of the hardware and rent it instead."

Note: The plan is sourced; whether it is smart or will behave like utility revenue is a judgment.

```python
def check(ctx):
    return ctx.need('nvidia2', ctx.find('nvidia2', r'Wherever there are export-control or end-use questions.*rent it instead'), 'The plan is sourced; whether it is smart or will behave like utility revenue is a judgment.')
```

### NEEDS-HUMAN · e101-safety-boundary-view (opinion, Open versus closed AI)
> Claim: I am genuinely split on the long-run safety boundary

Note: First-person judgment is not independently verifiable.

```python
def check(ctx):
    return ctx.need(None, None, 'First-person judgment is not independently verifiable.')
```

### NEEDS-HUMAN · e102-misuse-defense-scaling (comparison, Open versus closed AI)
> Claim: the hinge is whether biological and cyber misuse scales faster than cheap open defense

Source ([x-teortaxestex](https://x.com/teortaxesTex/status/2136966986638758126)): "We'll also have to consider biorisks."

Note: No comparative scaling evidence or agreed decision criterion is supplied.

```python
def check(ctx):
    return ctx.need('teortaxestex', ctx.find('teortaxestex', r'Well also have to consider biorisks|We.ll also have to consider biorisks'), 'No comparative scaling evidence or agreed decision criterion is supplied.')
```

### NEEDS-HUMAN · e103-sharper-open-case (opinion, Open versus closed AI)
> Claim: On today's product friction, however, the open-weight critics have the sharper case

Source ([x-ai_emeraldapple](https://x.com/AI_EmeraldApple/status/2136885503974875601)): "Because he advocates for anti-gatekeeping, where paternalistic safety and refusals degrade the AI that the masses are allowed to use, vs. the models that the closed institutions execute."

Note: Which case is sharper is editorial judgment.

```python
def check(ctx):
    return ctx.need('ai_emeraldapple', ctx.find('ai_emeraldapple', r'paternalistic safety and refusals'), 'Which case is sharper is editorial judgment.')
```

### NEEDS-HUMAN · e104-builder-trust (opinion, Open versus closed AI)
> Claim: Paternalistic refusals and asymmetric lockouts erode builder trust quickly

Source ([x-ai_emeraldapple](https://x.com/AI_EmeraldApple/status/2136885503974875601)): "Because he advocates for anti-gatekeeping, where paternalistic safety and refusals degrade the AI that the masses are allowed to use, vs. the models that the closed institutions execute."

Note: The sources do not measure a change in builder trust or its speed.

```python
def check(ctx):
    return ctx.need('ai_emeraldapple', ctx.find('ai_emeraldapple', r'paternalistic safety and refusals degrade'), 'The sources do not measure a change in builder trust or its speed.')
```

### NEEDS-HUMAN · e106-local-adoption-causation (opinion, Open versus closed AI)
> Claim: heavy closed-API friction drives developers straight to local weights

Source ([primary-open-vs-closed-anti-gatekeeping-clash](https://epoch.ai/data-insights/laptop-open-models-eci-gap)): "Motivated users can now run agents that complete coding tasks and other advanced reasoning workflows at a capability level available only on cloud-hosted large language models (LLMs) this time last year - without connecting to an API provider."

Note: Local capability does not establish the claimed adoption behavior or cause.

```python
def check(ctx):
    return ctx.need('open', ctx.find('open', r'Motivated users can now run agents'), 'Local capability does not establish the claimed adoption behavior or cause.')
```

### NEEDS-HUMAN · e107-risk-and-frontier-lead (opinion, Open versus closed AI)
> Claim: laughing off catastrophic scaling risks as science fiction ignores why frontier labs remain ahead

Source ([x-teortaxestex](https://x.com/teortaxesTex/status/2136966986638758126)): "Mensch was calling AGI a marketing move as late as in 2025, Huang got unironically vicious when ridiculing the "science fiction" aspect of the question."

Note: The link between risk views and the performance lead is an interpretation.

```python
def check(ctx):
    return ctx.need('teortaxestex', ctx.find('teortaxestex', r'Huang got unironically vicious when ridiculing'), 'The link between risk views and the performance lead is an interpretation.')
```

### NEEDS-HUMAN · e109-backlash-understandable (opinion, No Claude license)
> Claim: the backlash is completely understandable

Source ([primary-ant-group-inclusionai-mitnc-no-claude-li](https://securityonline.info/inclusionai-mitnc-license-refineicl-2/)): "However, the move sparked swift anger among independent coders and scientists."

Note: The reaction is reported; its reasonableness is editorial judgment.

```python
def check(ctx):
    return ctx.need('ant', ctx.find('ant', r'the move sparked swift anger'), 'The reaction is reported; its reasonableness is editorial judgment.')
```

### NEEDS-HUMAN · e110-license-mistake (opinion, No Claude license)
> Claim: the license itself is a mistake

Source ([primary-ant-group-inclusionai-mitnc-no-claude-li](https://securityonline.info/inclusionai-mitnc-license-refineicl-2/)): "Yet it firmly forbids any firm or person tied to Anthropic from using the project or its assets."

Note: Whether the license is a mistake is a value judgment.

```python
def check(ctx):
    return ctx.need('ant', ctx.find('ant', r'it firmly forbids any firm or person tied to Anthropic'), 'Whether the license is a mistake is a value judgment.')
```

### NEEDS-HUMAN · e111-retaliation-view (opinion, No Claude license)
> Claim: Anthropic invited retaliation

Source ([primary-ant-group-inclusionai-mitnc-no-claude-li](https://securityonline.info/inclusionai-mitnc-license-refineicl-2/)): "In response, developers crafted the MITNC license to push back against that divide."

Note: The response is reported; whether Anthropic invited it is an editorial judgment.

```python
def check(ctx):
    return ctx.need('ant', ctx.find('ant', r'In response, developers crafted the MITNC license'), 'The response is reported; whether Anthropic invited it is an editorial judgment.')
```

### NEEDS-HUMAN · e114-license-wars-analogy (comparison, No Claude license)
> Claim: baking named-company exclusions into permissive licenses repeats the source-available license wars of earlier software eras

Source ([primary-ant-group-inclusionai-mitnc-no-claude-li](https://securityonline.info/inclusionai-mitnc-license-refineicl-2/)): "Built on the permissive style of the MIT license, the terms add one sharp twist."

Note: No source on the historical licensing disputes or their comparability is supplied.

```python
def check(ctx):
    return ctx.need('ant', ctx.find('ant', r'Built on the permissive style of the MIT license'), 'No source on the historical licensing disputes or their comparability is supplied.')
```

### NEEDS-HUMAN · e115-historical-effects (qualifier, No Claude license)
> Claim: mostly splintered shared infrastructure without slowing down well-funded incumbents

Note: No supplied evidence measures the historical effects on shared infrastructure or incumbents.

```python
def check(ctx):
    return ctx.need(None, None, 'No supplied evidence measures the historical effects on shared infrastructure or incumbents.')
```

### NEEDS-HUMAN · e116-skepticism-view (opinion, Grok claims)
> Claim: skepticism wins easily until a public API exists

Source ([primary-spacex-grok-4-8-looped-and-3-6t-claims](https://explainx.ai/blog/grok-4-8-1-8t-looped-model-56-8-intelligence-index-3-6t-run-claimed-vs-verified-december-2026)): "Until one exists, a public score cannot be rechecked."

Note: The API caveat is sourced; the verdict is editorial.

```python
def check(ctx):
    return ctx.need('spacex', ctx.find('spacex', r'Until one exists, a public score cannot be rechecked'), 'The API caveat is sourced; the verdict is editorial.')
```

### NEEDS-HUMAN · e118-real-world-quality-view (opinion, Grok claims)
> Claim: Self-reported charts on shifting pre-release checkpoints tell builders almost nothing about real-world quality

Source ([primary-spacex-grok-4-8-looped-and-3-6t-claims](https://explainx.ai/blog/grok-4-8-1-8t-looped-model-56-8-intelligence-index-3-6t-run-claimed-vs-verified-december-2026)): "If you saw "Grok 4.8 jumps to 6th place" in a feed, the accurate version is narrower: a pre-release candidate scored 56.8 on a chart posted by its maker, and a beta is only promised."

Note: How informative the chart is for real-world work requires judgment.

```python
def check(ctx):
    return ctx.need('spacex', ctx.find('spacex', r'a pre-release candidate scored 56\.8 on a chart posted by its maker'), 'How informative the chart is for real-world work requires judgment.')
```

### NEEDS-HUMAN · e122-only-scoreboard (opinion, Grok claims)
> Claim: Independent evaluation on live endpoints is the only scoreboard that counts

Source ([primary-spacex-grok-4-8-looped-and-3-6t-claims](https://explainx.ai/blog/grok-4-8-1-8t-looped-model-56-8-intelligence-index-3-6t-run-claimed-vs-verified-december-2026)): "When a beta appears, check three things: the API listing and price, an independent index entry, and whether "looped" raises latency."

Note: Only scoreboard that counts is an editorial standard.

```python
def check(ctx):
    return ctx.need('spacex', ctx.find('spacex', r'When a beta appears, check three things'), 'Only scoreboard that counts is an editorial standard.')
```

### NEEDS-HUMAN · e123-weights-not-enough (opinion, AI industry outlook)
> Claim: these four debates show that raw model weights no longer decide the race on their own

Source ([primary-nvidia-nemotron-open-frontier-coalition-1](https://flaviocopes.com/jensen-huang-nvidia-open-models/)): "A raw model answering a single prompt in a chat box behaves very differently from the same weights running inside a loop that can read files, run tests, check compiler errors, and try again."

Note: Industry-wide conclusion requires editorial judgment.

```python
def check(ctx):
    return ctx.need('nvidia2', ctx.find('nvidia2', r'A raw model answering a single prompt'), 'Industry-wide conclusion requires editorial judgment.')
```

### NEEDS-HUMAN · e124-surrounding-machinery (opinion, AI industry outlook)
> Claim: Advantage now sits in the surrounding machinery, from test harnesses and local runtimes to licensing terms and independent verification

Source ([primary-nvidia-nemotron-open-frontier-coalition-1](https://flaviocopes.com/jensen-huang-nvidia-open-models/)): "The harness changed what it had to do on each step: instead of holding an entire app in its head during one turn, Nano only had to read a file, make a small edit, run the test suite, and react to real feedback."

Note: The sources give examples, not a comparative test of this industry-wide thesis.

```python
def check(ctx):
    return ctx.need('nvidia2', ctx.find('nvidia2', r'The harness changed what it had to do'), 'The sources give examples, not a comparative test of this industry-wide thesis.')
```

### NEEDS-HUMAN · e125-edition-signoff-date (number, Edition)
> Claim: Daily State of AI for Sunday, December twenty-seventh

Note: No supplied source explicitly dates this edition and gives its weekday.

```python
def check(ctx):
    return ctx.need(None, None, 'No supplied source explicitly dates this edition and gives its weekday.')
```

### NEEDS-HUMAN · e126-tomorrow-signoff (attribution, Edition)
> Claim: we will see you tomorrow

Note: No publication schedule is supplied; this is a sign-off.

```python
def check(ctx):
    return ctx.need(None, None, 'No publication schedule is supplied; this is a sign-off.')
```

### NEEDS-HUMAN · e32-viral-essay-causation (attribution, Open versus closed AI)
> Claim: a fierce clash over open versus closed AI erupted after Teortaxes published a viral essay criticizing Anthropic staffer Michael Graczyk

Source ([x-teortaxestex](https://x.com/teortaxesTex/status/2136966986638758126)): "AFFILIATION NOTE (scan): Independent AI commentator; high-bookmark essay responding to Anthropic staffer @mgrczyk."

Note: The note identifies a response essay, but does not establish virality or when the wider clash began.

```python
def check(ctx):
    return ctx.need('teortaxestex', ctx.find('teortaxestex', r'high-bookmark essay responding to Anthropic staffer @mgrczyk'), 'The note identifies a response essay, but does not establish virality or when the wider clash began.')
```

### NEEDS-HUMAN · e34-participants-and-report (attribution, Open versus closed AI)
> Claim: joined by Emerald Apple, Da7em, Miles Brundage, and Jeremy Howard, plus an Epoch AI report

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-27/audit/sources/2026-12-27/scan-framing.txt)): "framing (Epoch AI): Independent quantitative benchmarking study by Epoch AI on the Epoch Capabilities Index (ECI)."

Note: Separate posts and an independent study do not establish participation in the same exchange.

```python
def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'Independent quantitative benchmarking study by Epoch AI'), 'Separate posts and an independent study do not establish participation in the same exchange.')
```

### NEEDS-HUMAN · e62-reciprocity-view (attribution, No Claude license)
> Claim: Supporters call it fair reciprocity

Source ([x-coinbureau](https://x.com/coinbureau/status/2136945155831984374)): "Now the ban goes both ways."

Note: The relay describes reciprocity but does not attribute a fairness judgment to supporters.

```python
def check(ctx):
    return ctx.need('coinbureau', ctx.find('coinbureau', r'Now the ban goes both ways'), 'The relay describes reciprocity but does not attribute a fairness judgment to supporters.')
```

### NEEDS-HUMAN · e67-permissive-norms (comparison, No Claude license)
> Claim: MITNC's company blacklist breaks permissive licensing norms

Source ([primary-ant-group-inclusionai-mitnc-no-claude-li](https://securityonline.info/inclusionai-mitnc-license-refineicl-2/)): "Yet it firmly forbids any firm or person tied to Anthropic from using the project or its assets."

Note: The exclusion is documented; classifying it against permissive licensing norms requires a standard or legal judgment.

```python
def check(ctx):
    return ctx.need('ant', ctx.find('ant', r'it firmly forbids any firm or person tied to Anthropic'), 'The exclusion is documented; classifying it against permissive licensing norms requires a standard or legal judgment.')
```

### NEEDS-HUMAN · e92-gemini-provenance (qualifier, Gemini commentary)
> Claim: Gemini's unresearched, weights-only take

Note: No generation record or tool-use trace is supplied.

```python
def check(ctx):
    return ctx.need(None, None, 'No generation record or tool-use trace is supplied.')
```

### NEEDS-HUMAN · e93-developer-versus-hype (opinion, Nvidia strategy)
> Claim: the developer nuance wins cleanly over the BlackBerry hype on X

Source ([x-blackmambamilli](https://x.com/BlackMambaMilli/status/2136921637933183316)): "@BlackMambaMilli: If $NVDA goes full open source, OpenAI and Anthropic just became the next BlackBerry"

Note: Which interpretation wins is an editorial judgment.

```python
def check(ctx):
    return ctx.need('blackmambamilli', ctx.find('blackmambamilli', r'next BlackBerry'), 'Which interpretation wins is an editorial judgment.')
```

### NEEDS-HUMAN · e95-commoditizing-complement (opinion, Nvidia strategy)
> Claim: it is commoditizing its complement

Source ([primary-nvidia-nemotron-open-frontier-coalition-1](https://flaviocopes.com/jensen-huang-nvidia-open-models/)): "Nvidia wants a diverse computing ecosystem where every company can run its own models, because a world dominated by two or three closed API providers shrinks the market for everyone else."

Note: This is an economic interpretation of the strategy.

```python
def check(ctx):
    return ctx.need('nvidia2', ctx.find('nvidia2', r'Nvidia wants a diverse computing ecosystem'), 'This is an economic interpretation of the strategy.')
```

### NEEDS-HUMAN · e96-platform-history-analogy (comparison, Nvidia strategy)
> Claim: much as hardware and platform giants have funded open software for decades to expand underlying compute demand

Source ([primary-nvidia-nemotron-open-frontier-coalition-1](https://flaviocopes.com/jensen-huang-nvidia-open-models/)): "Nvidia wants a diverse computing ecosystem where every company can run its own models, because a world dominated by two or three closed API providers shrinks the market for everyone else."

Note: The historical comparison, duration, and motives are not established by the supplied sources.

```python
def check(ctx):
    return ctx.need('nvidia2', ctx.find('nvidia2', r'Nvidia wants a diverse computing ecosystem'), 'The historical comparison, duration, and motives are not established by the supplied sources.')
```

### NEEDS-HUMAN · e97-specialized-model-value (opinion, Nvidia strategy)
> Claim: Funding near-frontier bases like Nemotron four lets partners build cheap specialized models that shine inside strict test harnesses and continuous cyber defense

Source ([primary-nvidia-nemotron-open-frontier-coalition-1](https://flaviocopes.com/jensen-huang-nvidia-open-models/)): "Put a near-frontier open model inside a security harness with access to scanners and logs, and it handles most of that defensive load for pennies."

Note: The general performance and cost assessment goes beyond the reported coding example.

```python
def check(ctx):
    return ctx.need('nvidia2', ctx.find('nvidia2', r'Put a near-frontier open model inside a security harness'), 'The general performance and cost assessment goes beyond the reported coding example.')
```

### NEEDS-HUMAN · e98-token-volume (opinion, Nvidia strategy)
> Claim: driving massive token volume on Nvidia silicon

Source ([primary-nvidia-nemotron-open-frontier-coalition-1](https://flaviocopes.com/jensen-huang-nvidia-open-models/)): "Once your workload moves from occasional human prompts to high-volume background loops, per-token pricing decides what you can afford to build."

Note: The source does not measure token volume attributable to Nvidia hardware.

```python
def check(ctx):
    return ctx.need('nvidia2', ctx.find('nvidia2', r'high-volume background loops'), 'The source does not measure token volume attributable to Nvidia hardware.')
```

### PASS · e04-gatekeeping-clash (comparison, Open versus closed AI)
> Claim: an anti-gatekeeping clash between open-weight advocates and closed labs

Source ([x-ai_emeraldapple](https://x.com/AI_EmeraldApple/status/2136885503974875601)): "Because he advocates for anti-gatekeeping, where paternalistic safety and refusals degrade the AI that the masses are allowed to use, vs. the models that the closed institutions execute. … Meanwhile, Anthropic and OpenAI are trying to sprint towards regulatory capture under the guise of safety, acting as if they are the guardians of the future with their "constitutional AI" that treats its users like the rabble that need to be controlled."

```python
def check(ctx):
    return ctx.require('ai_emeraldapple', r'advocates for anti-gatekeeping.*refusals degrade.*closed institutions', r'Anthropic and OpenAI are trying to sprint towards regulatory capture')
```

### PASS · e05-ant-license (attribution, No Claude license)
> Claim: Ant Group adopting a No Claude license

Source ([primary-ant-group-inclusionai-mitnc-no-claude-li](https://securityonline.info/inclusionai-mitnc-license-refineicl-2/)): "Ant Group's frontier AI team, inclusionAI, has adopted the MITNC license for its newest open-source model. … Specifically, they bar Anthropic and its linked firms from using the project or its files."

```python
def check(ctx):
    return ctx.require('ant', r'Ant Group.s frontier AI team, inclusionAI, has adopted the MITNC license', r'bar Anthropic and its linked firms')
```

### PASS · e06-grok-unverified (qualifier, Grok claims)
> Claim: SpaceX's unverified claims for a looped Grok four point eight

Source ([primary-spacex-grok-4-8-looped-and-3-6t-claims](https://explainx.ai/blog/grok-4-8-1-8t-looped-model-56-8-intelligence-index-3-6t-run-claimed-vs-verified-december-2026)): "Elon Musk says Grok 4.8 will now be a 1.8 trillion parameter looped model, and a chart he posted reportedly scores it 56.8 on the Artificial Analysis Intelligence Index. … But the model is not public, the chart is Musk's own, and he says it is out of date."

```python
def check(ctx):
    return ctx.require('spacex', r'Elon Musk says Grok 4\.8 will now be a 1\.8 trillion parameter looped model', r'the model is not public, the chart is Musk.s own')
```

### PASS · e08-kalshi-framing (attribution, Nvidia strategy)
> Claim: Kalshi highlighted Huang's framing that Nvidia will build frontier models rivaling OpenAI, Anthropic, and Google

Source ([x-kalshi](https://x.com/Kalshi/status/2136923252740296708)): "@Kalshi: Jensen Huang says Nvidia plans to build its own frontier AI models, putting it in direct competition with OpenAI, Anthropic and Google https://t.co/sU39iwtNRb"

Note: Supports what Kalshi reported, not the accuracy of its paraphrase.

```python
def check(ctx):
    return ctx.require('kalshi', r'@Kalshi: Jensen Huang says Nvidia plans to build its own frontier AI models, putting it in direct competition with OpenAI, Anthropic and Google', note='Supports what Kalshi reported, not the accuracy of its paraphrase.')
```

### PASS · e10-blackberry-analogy (attribution, Nvidia strategy)
> Claim: Black Mamba Millionaire argued open-sourcing the stack turns closed labs into BlackBerry

Source ([x-blackmambamilli](https://x.com/BlackMambaMilli/status/2136921637933183316)): "@BlackMambaMilli: If $NVDA goes full open source, OpenAI and Anthropic just became the next BlackBerry"

```python
def check(ctx):
    return ctx.require('blackmambamilli', r'@BlackMambaMilli: If \$NVDA goes full open source, OpenAI and Anthropic just became the next BlackBerry')
```

### PASS · e108-frontier-lead (comparison, Open versus closed AI)
> Claim: frontier labs remain ahead

Source ([primary-open-vs-closed-anti-gatekeeping-clash](https://epoch.ai/data-insights/laptop-open-models-eci-gap)): "Since January 2024, record-setting open-weight models under 40 billion parameters have improved at an annual rate below that of the overall frontier (about 13.5 ECI points per year, against 17.2 for the frontier, as of the December 21, 2026 ECI refit), reaching the frontier trend's level an average of 11.2 months later (90% CI: 9.8 to 12.2 months), but they still trend reliably upward. … The gap widens from 6.3 months in January 2024 to 16.2 months in December 2026, because the trend in ECI for under-40-billion models is slower: 17.2 ECI points per year for the frontier (90% CI: 16.6 to 17.8) and about 13.5 for under-40-billion models, although fewer under-40-billion record-setting models make the rate less clear (90% CI: 10.9 to 14.9)."

Note: Applies to the evaluated small open models and ECI frontier, not every workload.

```python
def check(ctx):
    return ctx.require('open', r'record-setting open-weight models under 40 billion parameters have improved at an annual rate below that of the overall frontier', r'The gap widens from 6\.3 months in January 2024 to 16\.2 months in December 2026', note='Applies to the evaluated small open models and ECI frontier, not every workload.')
```

### PASS · e11-headphone-figures (comparison, Nvidia strategy)
> Claim: like twenty-dollar headphones matching ninety-five percent of three-hundred-dollar ones

Source ([x-blackmambamilli](https://x.com/BlackMambaMilli/status/2136921637933183316)): "People will always choose the $20 headphones that do 95% of what the $300 ones do"

Note: The figures are part of an analogy, not test results.

```python
def check(ctx):
    return ctx.require('blackmambamilli', r'\$20 headphones that do 95% of what the \$300 ones do', note='The figures are part of an analogy, not test results.')
```

### PASS · e112-staff-exemption (qualifier, No Claude license)
> Claim: barring outside users from studying model training with Opus while exempting its own staff

Source ([primary-ant-group-inclusionai-mitnc-no-claude-li](https://securityonline.info/inclusionai-mitnc-license-refineicl-2/)): "The backlash began on December 18, when Anthropic unveiled new rules for a fresh Claude Opus release. … Those banned topics span pre-training, training data, tokenizers, model design, optimizers, and scaling. … Public users now face tight limits on Claude, while Anthropic's own staff can still use it to build newer models."

```python
def check(ctx):
    return ctx.require('ant', r'Anthropic unveiled new rules for a fresh Claude Opus release', r'banned topics span pre-training, training data', r'Public users now face tight limits on Claude, while Anthropic.s own staff can still use it to build newer models')
```

### PASS · e113-existing-region-restrictions (qualifier, No Claude license)
> Claim: layered atop existing regional blocks

Source ([x-coinbureau](https://x.com/coinbureau/status/2136945155831984374)): "@coinbureau: 🇨🇳JUST IN: Chinese tech firms are starting to BAN Anthropic, the company that banned China from Claude first. … Anthropic already blocks users in mainland China, Hong Kong and Macau from Claude."

```python
def check(ctx):
    return ctx.require('coinbureau', r'the company that banned China from Claude first', r'Anthropic already blocks users in mainland China, Hong Kong and Macau from Claude')
```

### PASS · e117-public-api-condition (qualifier, Grok claims)
> Claim: until a public API exists

Source ([primary-spacex-grok-4-8-looped-and-3-6t-claims](https://explainx.ai/blog/grok-4-8-1-8t-looped-model-56-8-intelligence-index-3-6t-run-claimed-vs-verified-december-2026)): "None of the three has a public release with an API listing. … Until one exists, a public score cannot be rechecked."

```python
def check(ctx):
    return ctx.require('spacex', r'None of the three has a public release with an API listing', r'Until one exists, a public score cannot be rechecked')
```

### PASS · e119-pre-release-chart-provenance (qualifier, Grok claims)
> Claim: Self-reported charts on shifting pre-release checkpoints

Source ([primary-spacex-grok-4-8-looped-and-3-6t-claims](https://explainx.ai/blog/grok-4-8-1-8t-looped-model-56-8-intelligence-index-3-6t-run-claimed-vs-verified-december-2026)): "If you saw "Grok 4.8 jumps to 6th place" in a feed, the accurate version is narrower: a pre-release candidate scored 56.8 on a chart posted by its maker, and a beta is only promised. … Musk says the model has improved since the chart, so the final number could differ either way."

```python
def check(ctx):
    return ctx.require('spacex', r'a pre-release candidate scored 56\.8 on a chart posted by its maker', r'Musk says the model has improved since the chart, so the final number could differ either way')
```

### PASS · e12-mike-prediction (attribution, Nvidia strategy)
> Claim: Mike Investing predicted Nvidia hits ten trillion dollars on recurring global revenue

Source ([x-mrmikeinvesting](https://x.com/MrMikeInvesting/status/2136891810542686218)): "@MrMikeInvesting: This playbook is how $NVDA will become a $10T company: … As AI continuously grows across the world, $NVDA will receive a recurring % of the global economy under high margin revenues."

```python
def check(ctx):
    return ctx.require('mrmikeinvesting', r'@MrMikeInvesting: This playbook is how \$NVDA will become a \$10T company', r'\$NVDA will receive a recurring % of the global economy under high margin revenues')
```

### PASS · e120-two-passes (number, Grok claims)
> Claim: running looped layers twice per token

Source ([primary-spacex-grok-4-8-looped-and-3-6t-claims](https://explainx.ai/blog/grok-4-8-1-8t-looped-model-56-8-intelligence-index-3-6t-run-claimed-vs-verified-december-2026)): "Looped means the model reuses some of its layers more than once per token. … It also makes each answer slower and costlier to serve than the parameter count suggests, because the same layers run twice."

Note: Twice applies to the layers in the described loop, not all layers or every looped model.

```python
def check(ctx):
    return ctx.require('spacex', r'Looped means the model reuses some of its layers more than once per token', r'because the same layers run twice', note='Twice applies to the layers in the described loop, not all layers or every looped model.')
```

### PASS · e121-score-omits-serving-latency (comparison, Grok claims)
> Claim: running looped layers twice per token carries an inference latency tax that raw index scores hide

Source ([primary-spacex-grok-4-8-looped-and-3-6t-claims](https://explainx.ai/blog/grok-4-8-1-8t-looped-model-56-8-intelligence-index-3-6t-run-claimed-vs-verified-december-2026)): "It also makes each answer slower and costlier to serve than the parameter count suggests, because the same layers run twice. … A model that scores well but needs two passes through its layers may cost more per answer than a larger-looking rival."

Note: Supports the serving trade-off, not a measured latency for the unreleased endpoint.

```python
def check(ctx):
    return ctx.require('spacex', r'makes each answer slower and costlier to serve.*because the same layers run twice', r'A model that scores well but needs two passes through its layers may cost more per answer', note='Supports the serving trade-off, not a measured latency for the unreleased endpoint.')
```

### PASS · e13-ten-trillion (number, Nvidia strategy)
> Claim: Nvidia hits ten trillion dollars on recurring global revenue

Source ([x-mrmikeinvesting](https://x.com/MrMikeInvesting/status/2136891810542686218)): "@MrMikeInvesting: This playbook is how $NVDA will become a $10T company: … As AI continuously grows across the world, $NVDA will receive a recurring % of the global economy under high margin revenues."

Note: Supported only as the preceding attributed prediction.

```python
def check(ctx):
    return ctx.require('mrmikeinvesting', r'\$NVDA will become a \$10T company', r'receive a recurring % of the global economy under high margin revenues', note='Supported only as the preceding attributed prediction.')
```

### PASS · e15-copes-date (number, Nvidia strategy)
> Claim: Flavio Copes's December twenty-sixth analysis

Source ([primary-nvidia-nemotron-open-frontier-coalition-1](https://flaviocopes.com/jensen-huang-nvidia-open-models/)): "By FlavioDec 26, 2026"

```python
def check(ctx):
    return ctx.require('nvidia2', r'By Flavio\s*Dec 26, 2026')
```

### PASS · e17-no-consumer-chatbot (qualifier, Nvidia strategy)
> Claim: not building a consumer chatbot to rival ChatGPT, Claude, Gemini, Grok, or Muse

Source ([primary-nvidia-nemotron-open-frontier-coalition-1](https://flaviocopes.com/jensen-huang-nvidia-open-models/)): "Nvidia isn't trying to build a general-purpose consumer chatbot to fight ChatGPT, Claude, Gemini, Grok, or Meta's Muse head-on."

```python
def check(ctx):
    return ctx.require('nvidia2', r'Nvidia isn.t trying to build a general-purpose consumer chatbot to fight ChatGPT, Claude, Gemini, Grok, or Meta.s Muse head-on')
```

### PASS · e18-closed-lab-expectation (comparison, Nvidia strategy)
> Claim: expecting closed labs to lead there

Source ([primary-nvidia-nemotron-open-frontier-coalition-1](https://flaviocopes.com/jensen-huang-nvidia-open-models/)): "Huang said he fully expects those labs to stay strong at general-purpose intelligence. … Language is the one sector where the closed labs have been ahead, and Nvidia is now pushing Nemotron to close that gap."

```python
def check(ctx):
    return ctx.require('nvidia2', r'Huang said he fully expects those labs to stay strong at general-purpose intelligence', r'Language is the one sector where the closed labs have been ahead')
```

### PASS · e19-partner-specialization (attribution, Nvidia strategy)
> Claim: Nvidia trains near-frontier bases like Nemotron four for Perplexity, Mistral, and Cognition to specialize

Source ([primary-nvidia-nemotron-open-frontier-coalition-1](https://flaviocopes.com/jensen-huang-nvidia-open-models/)): "Instead, Nvidia builds a near-frontier open base with Nemotron-4, and then teams up with partners who specialize it for specific jobs. … He named Mistral, Perplexity, and Cognition as part of that coalition."

```python
def check(ctx):
    return ctx.require('nvidia2', r'Nvidia builds a near-frontier open base with Nemotron-4.*partners who specialize it', r'He named Mistral, Perplexity, and Cognition')
```

### PASS · e20-near-frontier (qualifier, Nvidia strategy)
> Claim: near-frontier bases like Nemotron four

Source ([primary-nvidia-nemotron-open-frontier-coalition-1](https://flaviocopes.com/jensen-huang-nvidia-open-models/)): "Instead, Nvidia builds a near-frontier open base with Nemotron-4, and then teams up with partners who specialize it for specific jobs."

```python
def check(ctx):
    return ctx.require('nvidia2', r'Nvidia builds a near-frontier open base with Nemotron-4')
```

### PASS · e21-mistral-omission (attribution, Nvidia strategy)
> Claim: iTWire noted Mistral's Mistral five post omitted Nemotron four

Source ([primary-nvidia-nemotron-open-frontier-coalition](https://mlq.ai/news/huang-says-nvidia-will-push-its-nemotron-models-to-the-language-frontier/)): "Mistral released Mistral 5 Nano and Mistral 5 Flash as previews in mid-December; Nvidia's Bryan Catanzaro said they were built from Nemotron 4 Lightning and Super base models, while Mistral's launch post did not mention Nemotron 4, iTWire reported [2]."

```python
def check(ctx):
    return ctx.require('nvidia', r'Mistral released Mistral 5 Nano and Mistral 5 Flash.*Mistral.s launch post did not mention Nemotron 4, iTWire reported')
```

### PASS · e22-copes-harness-testing (attribution, Nvidia strategy)
> Claim: Copes tested Huang's claim that AI equals the model plus its harness and tools

Source ([primary-nvidia-nemotron-open-frontier-coalition-1](https://flaviocopes.com/jensen-huang-nvidia-open-models/)): "One sentence from Huang jumped out at me immediately: … "AI is the model and its harnesses and all of the access of tools that it uses to solve a problem." … I saw this firsthand a few days ago when I benchmarked Mistral 5 Flash and Nano on real coding tasks. … Then I dropped that same Nano model into OpenCode with access to npm test and swift test on two multi-file debugging repositories."

```python
def check(ctx):
    return ctx.require('nvidia2', r'One sentence from Huang jumped out', r'AI is the model and its harnesses and all of the access of tools', r'I saw this firsthand.*benchmarked Mistral 5 Flash and Nano', r'dropped that same Nano model into OpenCode')
```

### PASS · e23-harness-quote (quote, Nvidia strategy)
> Claim: AI equals the model plus its harness and tools

Source ([primary-nvidia-nemotron-open-frontier-coalition-1](https://flaviocopes.com/jensen-huang-nvidia-open-models/)): ""AI is the model and its harnesses and all of the access of tools that it uses to solve a problem.""

Note: Meaning matches as a paraphrase, not as a verbatim quotation.

```python
def check(ctx):
    return ctx.require('nvidia2', r'AI is the model and its harnesses and all of the access of tools that it uses to solve a problem', note='Meaning matches as a paraphrase, not as a verbatim quotation.')
```

### PASS · e24-nano-token-count (number, Nvidia strategy)
> Claim: Mistral five Nano burned thirty-two thousand seven hundred sixty-seven tokens in one call

Source ([primary-nvidia-nemotron-open-frontier-coalition-1](https://flaviocopes.com/jensen-huang-nvidia-open-models/)): "When I asked Mistral 5 Nano to build a single-file web calculator in one shot over an API call with a 32,768-token cap, it burned 32,767 tokens thinking and returned a blank file."

```python
def check(ctx):
    return ctx.require('nvidia2', r'Mistral 5 Nano.*in one shot over an API call.*burned 32,767 tokens')
```

### PASS · e25-blank-output (qualifier, Nvidia strategy)
> Claim: returned a blank file

Source ([primary-nvidia-nemotron-open-frontier-coalition-1](https://flaviocopes.com/jensen-huang-nvidia-open-models/)): "When I asked Mistral 5 Nano to build a single-file web calculator in one shot over an API call with a 32,768-token cap, it burned 32,767 tokens thinking and returned a blank file."

```python
def check(ctx):
    return ctx.require('nvidia2', r'Mistral 5 Nano.*in one shot over an API call.*returned a blank file')
```

### PASS · e26-opencode-tests (qualifier, Nvidia strategy)
> Claim: inside OpenCode with test suites

Source ([primary-nvidia-nemotron-open-frontier-coalition-1](https://flaviocopes.com/jensen-huang-nvidia-open-models/)): "Then I dropped that same Nano model into OpenCode with access to npm test and swift test on two multi-file debugging repositories."

```python
def check(ctx):
    return ctx.require('nvidia2', r'dropped that same Nano model into OpenCode with access to npm test and swift test')
```

### PASS · e27-test-totals (number, Nvidia strategy)
> Claim: it passed twenty JavaScript and eighteen Swift tests

Source ([primary-nvidia-nemotron-open-frontier-coalition-1](https://flaviocopes.com/jensen-huang-nvidia-open-models/)): "Nano passed all 20 JavaScript tests and all 18 Swift tests, finishing faster on the clock than the much larger Mistral 5 Flash."

```python
def check(ctx):
    return ctx.require('nvidia2', r'Nano passed all 20 JavaScript tests and all 18 Swift tests')
```

### PASS · e28-nano-faster (comparison, Nvidia strategy)
> Claim: faster than Mistral five Flash

Source ([primary-nvidia-nemotron-open-frontier-coalition-1](https://flaviocopes.com/jensen-huang-nvidia-open-models/)): "Nano passed all 20 JavaScript tests and all 18 Swift tests, finishing faster on the clock than the much larger Mistral 5 Flash."

```python
def check(ctx):
    return ctx.require('nvidia2', r'Nano passed all 20 JavaScript tests and all 18 Swift tests, finishing faster on the clock than the much larger Mistral 5 Flash')
```

### PASS · e29-rentals-tracking-defense (attribution, Nvidia strategy)
> Claim: Huang and Copes note recurring rentals, lifecycle tracking, and cheap open cyber defense

Source ([primary-nvidia-nemotron-open-frontier-coalition-1](https://flaviocopes.com/jensen-huang-nvidia-open-models/)): "Renting compute turns one-time hardware sales into what Huang hopes will become one of the largest recurring-revenue businesses in the world. … Because Nvidia still owns the asset, it can monitor where the hardware is physically and digitally all the way through end-of-life disposal. … He thinks 99% of defensive cybersecurity work should run on open and practically free models, saving expensive closed frontier models for the hardest 1%."

```python
def check(ctx):
    return ctx.require('nvidia2', r'Renting compute turns one-time hardware sales into what Huang hopes will become one of the largest recurring-revenue businesses', r'Because Nvidia still owns the asset, it can monitor where the hardware is physically and digitally all the way through end-of-life disposal', r'He thinks 99% of defensive cybersecurity work should run on open and practically free models')
```

### PASS · e30-copes-closed-api-view (attribution, Nvidia strategy)
> Claim: Copes adds closed APIs still win on messy, unverified tasks

Source ([primary-nvidia-nemotron-open-frontier-coalition-1](https://flaviocopes.com/jensen-huang-nvidia-open-models/)): "Closed frontier APIs still win whenever the problem is messy, open-ended, or lacks a clean verification loop."

```python
def check(ctx):
    return ctx.require('nvidia2', r'Closed frontier APIs still win whenever the problem is messy, open-ended, or lacks a clean verification loop')
```

### PASS · e31-closed-api-comparison (comparison, Nvidia strategy)
> Claim: closed APIs still win on messy, unverified tasks

Source ([primary-nvidia-nemotron-open-frontier-coalition-1](https://flaviocopes.com/jensen-huang-nvidia-open-models/)): "Closed frontier APIs still win whenever the problem is messy, open-ended, or lacks a clean verification loop."

Note: Supports Copes’s assessment, not a universal benchmark result.

```python
def check(ctx):
    return ctx.require('nvidia2', r'Closed frontier APIs still win whenever the problem is messy, open-ended, or lacks a clean verification loop', note='Supports Copes’s assessment, not a universal benchmark result.')
```

### PASS · e33-graczyk-affiliation (attribution, Open versus closed AI)
> Claim: Anthropic staffer Michael Graczyk

Source ([x-teortaxestex](https://x.com/teortaxesTex/status/2136966986638758126)): "@teortaxesTex: Michael got a lot of hatred for this and I wanted to add a little of my own thoughts. … I can get more cynical and point at some hypocrisies, but that'd be abusive given that they're trained to not think about it (and Graczyk himself strikes me as more of a mercenary trying to fit in, anyway - for fuck's sake, he worked in crypto). … AFFILIATION NOTE (scan): Independent AI commentator; high-bookmark essay responding to Anthropic staffer @mgrczyk."

```python
def check(ctx):
    return ctx.require('teortaxestex', r'Michael got a lot of hatred for this', r'Graczyk himself strikes me', r'responding to Anthropic staffer @mgrczyk')
```

### PASS · e35-regulatory-capture-allegation (attribution, Open versus closed AI)
> Claim: Anti-gatekeeping critics accuse Anthropic and OpenAI of pursuing regulatory capture under safety rhetoric and degrading public models with refusals

Source ([x-ai_emeraldapple](https://x.com/AI_EmeraldApple/status/2136885503974875601)): "Because he advocates for anti-gatekeeping, where paternalistic safety and refusals degrade the AI that the masses are allowed to use, vs. the models that the closed institutions execute. … Meanwhile, Anthropic and OpenAI are trying to sprint towards regulatory capture under the guise of safety, acting as if they are the guardians of the future with their "constitutional AI" that treats its users like the rabble that need to be controlled."

```python
def check(ctx):
    return ctx.require('ai_emeraldapple', r'paternalistic safety and refusals degrade the AI that the masses are allowed to use', r'Anthropic and OpenAI are trying to sprint towards regulatory capture under the guise of safety')
```

### PASS · e36-math-credit-allegation (attribution, Open versus closed AI)
> Claim: Teknium and Da7em allege both labs locked math breakthroughs inside Claude Opus five point six and GPT-Ada without crediting collaborating mathematicians

Source ([x-da7_tech](https://x.com/Da7_Tech/status/2136839858400223581)): "@Da7_Tech: The point Teknium raised is one of my biggest fears about AI. … OpenAI and Anthropic used data from mathematicians who worked with Claude and Codex to reach new discoveries in math. … They never credited those mathematicians. … Instead, they locked math away from everyone else, as we're seeing with Claude Opus 5.6 and GPT-Ada."

Note: This is Da7em’s relay of the allegation, not independent corroboration.

```python
def check(ctx):
    return ctx.require('da7_tech', r'The point Teknium raised is one of my biggest fears', r'OpenAI and Anthropic used data from mathematicians who worked with Claude and Codex to reach new discoveries in math', r'They never credited those mathematicians', r'locked math away.*Claude Opus 5\.6 and GPT-Ada', note='This is Da7em’s relay of the allegation, not independent corroboration.')
```

### PASS · e37-credit-qualifier (qualifier, Open versus closed AI)
> Claim: without crediting collaborating mathematicians

Source ([x-da7_tech](https://x.com/Da7_Tech/status/2136839858400223581)): "OpenAI and Anthropic used data from mathematicians who worked with Claude and Codex to reach new discoveries in math. … They never credited those mathematicians."

Note: Supported only as an allegation.

```python
def check(ctx):
    return ctx.require('da7_tech', r'mathematicians who worked with Claude and Codex', r'They never credited those mathematicians', note='Supported only as an allegation.')
```

### PASS · e38-millenarian-sect (attribution, Open versus closed AI)
> Claim: Teortaxes blasted Anthropic as a millenarian sect seeking a monopoly under Constitutional Claude

Source ([x-teortaxestex](https://x.com/teortaxesTex/status/2136966986638758126)): "TL;DR: Anthropic is an insular millenarian sect, and their theory of mind for opponents is "unenlightened swine". … Wells, «outright world-socialism, scientifically planned and directed», with handwaving about "democratic institutions" - which are, however, in practice ran by Constitutional Claude, since everyone would rationally defer to superintelligent Machines of Loving Grace, as per the great thinker Nicholas Decker. … Long story short, I don't think you guys deserve to capitalize on your near-monopoly on dangerous power."

Note: Supports an attributed polemic, not a finding about Anthropic’s motives.

```python
def check(ctx):
    return ctx.require('teortaxestex', r'Anthropic is an insular millenarian sect', r'in practice ran by Constitutional Claude', r'capitalize on your near-monopoly on dangerous power', note='Supports an attributed polemic, not a finding about Anthropic’s motives.')
```

### PASS · e39-howard-warning (attribution, Open versus closed AI)
> Claim: Howard echoed warnings that using one system to run the world implies dictatorship

Source ([x-jeremyphoward](https://x.com/jeremyphoward/status/2137053256094490738)): "@jeremyphoward: &gt; "well, we'll make it impossible to do anything else, by using our system to run the world". … And... when "achieve dictatorship" is an implied goal, it seems like you've already failed before you've begun … Are @michael_nielsen's warnings re "AI safety" becoming reality now? https://t.co/JrqlL2N1DI"

```python
def check(ctx):
    return ctx.require('jeremyphoward', r'using our system to run the world', r'when "achieve dictatorship" is an implied goal', r'Are @michael_nielsen.s warnings')
```

### PASS · e40-teortaxes-risk-concession (attribution, Open versus closed AI)
> Claim: Teortaxes conceded frontier models pose real risks easier for labs to contain than open weights

Source ([x-teortaxestex](https://x.com/teortaxesTex/status/2136966986638758126)): "Yes, as increasingly capable artifacts and minds, they pose dangers. … Frontier models also pose dangers, which are greater on account of their advancement and access to inordinately massive resources, but are more controllable (for the labs)."

```python
def check(ctx):
    return ctx.require('teortaxestex', r'as increasingly capable artifacts and minds, they pose dangers', r'Frontier models also pose dangers.*but are more controllable \(for the labs\)')
```

### PASS · e41-relative-controllability (comparison, Open versus closed AI)
> Claim: frontier models pose real risks easier for labs to contain than open weights

Source ([x-teortaxestex](https://x.com/teortaxesTex/status/2136966986638758126)): "Frontier models also pose dangers, which are greater on account of their advancement and access to inordinately massive resources, but are more controllable (for the labs)."

Note: Supports the attributed assessment only.

```python
def check(ctx):
    return ctx.require('teortaxestex', r'Frontier models also pose dangers.*but are more controllable \(for the labs\)', note='Supports the attributed assessment only.')
```

### PASS · e42-lecun-huang-critique (attribution, Open versus closed AI)
> Claim: faulted Yann LeCun and Huang for dismissing superintelligence

Source ([x-teortaxestex](https://x.com/teortaxesTex/status/2136966986638758126)): "First of all, I think it's totally correct to say that most proponents of open AI just don't believe in big-S ASI, or did not believe in it initially and are simply being stubborn and difficult now. … Look at Yann LeCun, Andrew Ng, George Gotz, Arthur Mensch, Jensen Huang… and their performance in debating this topic. … Mensch was calling AGI a marketing move as late as in 2025, Huang got unironically vicious when ridiculing the "science fiction" aspect of the question."

```python
def check(ctx):
    return ctx.require('teortaxestex', r'most proponents of open AI just don.t believe in big-S ASI', r'Look at Yann LeCun, Andrew Ng, George Gotz, Arthur Mensch, Jensen Huang', r'Huang got unironically vicious when ridiculing the "science fiction" aspect')
```

### PASS · e43-brundage-shift (attribution, Open versus closed AI)
> Claim: Brundage noted the industry shifted from closeted safetyists to closeted handoverists without another plan

Source ([x-miles_brundage](https://x.com/Miles_Brundage/status/2136946958573130225)): "@Miles_Brundage: The AI industry has gone from having lots of closeted safetyists to having lots of closeted handoverists … The former has just become the prevailing public wisdom, and companies boxed themselves into a corner by arguing that handover isn't the plan while not having another plan"

```python
def check(ctx):
    return ctx.require('miles_brundage', r'@Miles_Brundage: The AI industry has gone from having lots of closeted safetyists to having lots of closeted handoverists', r'companies boxed themselves into a corner.*not having another plan')
```

### PASS · e44-no-other-plan (qualifier, Open versus closed AI)
> Claim: without another plan

Source ([x-miles_brundage](https://x.com/Miles_Brundage/status/2136946958573130225)): "The former has just become the prevailing public wisdom, and companies boxed themselves into a corner by arguing that handover isn't the plan while not having another plan"

```python
def check(ctx):
    return ctx.require('miles_brundage', r'companies boxed themselves into a corner by arguing that handover isn.t the plan while not having another plan')
```

### PASS · e45-epoch-report (attribution, Open versus closed AI)
> Claim: Epoch AI reported December twenty-second

Source ([primary-open-vs-closed-anti-gatekeeping-clash](https://epoch.ai/data-insights/laptop-open-models-eci-gap)): "Dec. 22, 2026 … Avery Yen (2026), "Frontier AI performance arrives in laptop-sized open models approximately 11 months later". Published online at epoch.ai. Retrieved from 'https://epoch.ai/data-insights/laptop-open-models-eci-gap' [online resource]. Accessed 27 Dec 2026. BibTeX Citation @misc{epoch2026laptopopenmodelsecigap, title={Frontier AI performance arrives in laptop-sized open models approximately 11 months later}, author={Avery Yen}, year={2026}, url={https://epoch.ai/data-insights/laptop-open-models-eci-gap"

```python
def check(ctx):
    return ctx.require('open', r'Dec\. 22, 2026', r'Avery Yen \(2026\).*epoch\.ai/data-insights/laptop-open-models-eci-gap')
```

### PASS · e46-epoch-date (number, Open versus closed AI)
> Claim: December twenty-second

Source ([primary-open-vs-closed-anti-gatekeeping-clash](https://epoch.ai/data-insights/laptop-open-models-eci-gap)): "Dec. 22, 2026"

```python
def check(ctx):
    return ctx.require('open', r'Dec\. 22, 2026')
```

### PASS · e47-parameter-cutoff (number, Open versus closed AI)
> Claim: open models under forty billion parameters

Source ([primary-open-vs-closed-anti-gatekeeping-clash](https://epoch.ai/data-insights/laptop-open-models-eci-gap)): "We see wide variation in the gap between frontier models and small open models (defined as under 40 billion parameters) across specific benchmarks."

```python
def check(ctx):
    return ctx.require('open', r'small open models \(defined as under 40 billion parameters\)')
```

### PASS · e49-muse-record (comparison, Open versus closed AI)
> Claim: led by Meta's Muse Glimmer one point five

Source ([primary-open-vs-closed-anti-gatekeeping-clash](https://epoch.ai/data-insights/laptop-open-models-eci-gap)): "Meta's Muse Glimmer 1.5 (30 billion), released on December 18, 2026, sets an under-40-billion-parameter record (ECI 156.3, near Claude Opus 4.6 and Gemini 3.1 Pro from February 2026)."

Note: Supports the overall ECI record, not a lead on every benchmark.

```python
def check(ctx):
    return ctx.require('open', r'Meta.s Muse Glimmer 1\.5.*sets an under-40-billion-parameter record', note='Supports the overall ECI record, not a lead on every benchmark.')
```

### PASS · e50-category-lags (comparison, Open versus closed AI)
> Claim: trail by five to seven months in coding and STEM yet lag twenty-eight point five months in offline factual recall

Source ([primary-open-vs-closed-anti-gatekeeping-clash](https://epoch.ai/data-insights/laptop-open-models-eci-gap)): "Small open models are closer to the frontier on agentic coding and STEM reasoning (roughly five to seven months behind on Terminal-Bench 4.1, FrontierCode 2.0, and CritPt v2), but lag by roughly 28 months on offline factual recall (SimpleQA Verified). … BenchmarkBest <40 billion modelAge of matched recordLag (by last qualifying day)Matched frontier modelTerminal-Bench 4.1Muse Glimmer 1.56.8 mo6.4 moClaude Opus 4.8 (May 2026)FrontierCode 2.0Muse Glimmer 1.55.4 mo5.0 moGPT-5.6 Terra (July 2026)*CritPt v2Qwen4 35B-A3B16.5 mo6.7 moGPT-5 (August 2025)*SimpleQA VerifiedQwen4 35B-A3B33.7 mo28.5 moClaude 3 Opus (February 2024) … Unlike coding and technical reasoning, offline factual recall on SimpleQA Verified scales tightly with parameter count rather than release date."

Note: Benchmark-specific lags; 28.5 is the last-crossing figure.

```python
def check(ctx):
    return ctx.require('open', r'agentic coding and STEM reasoning \(roughly five to seven months behind', r'SimpleQA VerifiedQwen4 35B-A3B33\.7 mo28\.5 mo', r'offline factual recall on SimpleQA Verified', note='Benchmark-specific lags; 28.5 is the last-crossing figure.')
```

### PASS · e51-eci-gap-widening (comparison, Open versus closed AI)
> Claim: the overall gap widening from six point three to sixteen point two months

Source ([primary-open-vs-closed-anti-gatekeeping-clash](https://epoch.ai/data-insights/laptop-open-models-eci-gap)): "The gap widens from 6.3 months in January 2024 to 16.2 months in December 2026, because the trend in ECI for under-40-billion models is slower: 17.2 ECI points per year for the frontier (90% CI: 16.6 to 17.8) and about 13.5 for under-40-billion models, although fewer under-40-billion record-setting models make the rate less clear (90% CI: 10.9 to 14.9)."

```python
def check(ctx):
    return ctx.require('open', r'The gap widens from 6\.3 months in January 2024 to 16\.2 months in December 2026.*trend in ECI')
```

### PASS · e52-ant-report-full (attribution, No Claude license)
> Claim: Daily CyberSecurity reported Ant Group's inclusionAI team became the first major firm to adopt the MIT plus No Claude license, MITNC, for its open tabular model RefineICL-2

Source ([primary-ant-group-inclusionai-mitnc-no-claude-li](https://securityonline.info/inclusionai-mitnc-license-refineicl-2/)): "Do Son is the Founder and Editor of Daily CyberSecurity. … Ant Group's frontier AI team, inclusionAI, has adopted the MITNC license for its newest open-source model. … Notably, this marks the first time a major firm has picked the MITNC license for an open-source launch. … The new release, RefineICL-2, is an open-source base model built for tabular data."

```python
def check(ctx):
    return ctx.require('ant', r'Founder and Editor of Daily CyberSecurity', r'Ant Group.s frontier AI team, inclusionAI, has adopted the MITNC license', r'first time a major firm has picked the MITNC license for an open-source launch', r'RefineICL-2, is an open-source base model built for tabular data')
```

### PASS · e53-first-major-adoption (comparison, No Claude license)
> Claim: first major firm to adopt the MIT plus No Claude license

Source ([primary-ant-group-inclusionai-mitnc-no-claude-li](https://securityonline.info/inclusionai-mitnc-license-refineicl-2/)): "Notably, this marks the first time a major firm has picked the MITNC license for an open-source launch. … Built on the permissive style of the MIT license, the terms add one sharp twist."

Note: The source limits the first to an open-source launch.

```python
def check(ctx):
    return ctx.require('ant', r'first time a major firm has picked the MITNC license for an open-source launch', r'Built on the permissive style of the MIT license', note='The source limits the first to an open-source launch.')
```

### PASS · e54-refineicl-tabular (qualifier, No Claude license)
> Claim: its open tabular model RefineICL-2

Source ([primary-ant-group-inclusionai-mitnc-no-claude-li](https://securityonline.info/inclusionai-mitnc-license-refineicl-2/)): "Ant Group's frontier AI team, inclusionAI, has adopted the MITNC license for its newest open-source model. … The new release, RefineICL-2, is an open-source base model built for tabular data."

```python
def check(ctx):
    return ctx.require('ant', r'Ant Group.s frontier AI team, inclusionAI, has adopted the MITNC license for its newest open-source model', r'RefineICL-2, is an open-source base model built for tabular data')
```

### PASS · e55-it-home-attribution (attribution, No Claude license)
> Claim: Coin Bureau cited IT Home reporting at least two more Chinese firms restricting Anthropic

Source ([x-coinbureau](https://x.com/coinbureau/status/2136945155831984374)): "@coinbureau: 🇨🇳JUST IN: Chinese tech firms are starting to BAN Anthropic, the company that banned China from Claude first. … At least 2 more Chinese firms have restricted Anthropic's access to their content and models, per IT Home."

```python
def check(ctx):
    return ctx.require('coinbureau', r'@CoinBureau:', r'At least 2 more Chinese firms have restricted Anthropic.s access to their content and models, per IT Home')
```

### PASS · e56-two-more-firms (number, No Claude license)
> Claim: at least two more Chinese firms restricting Anthropic

Source ([x-coinbureau](https://x.com/coinbureau/status/2136945155831984374)): "At least 2 more Chinese firms have restricted Anthropic's access to their content and models, per IT Home."

```python
def check(ctx):
    return ctx.require('coinbureau', r'At least 2 more Chinese firms have restricted Anthropic.s access to their content and models, per IT Home')
```

### PASS · e57-backlash-sequence (comparison, No Claude license)
> Claim: The backlash followed Anthropic's December eighteenth Claude Opus rules

Source ([primary-ant-group-inclusionai-mitnc-no-claude-li](https://securityonline.info/inclusionai-mitnc-license-refineicl-2/)): "The backlash began on December 18, when Anthropic unveiled new rules for a fresh Claude Opus release. … However, the move sparked swift anger among independent coders and scientists."

```python
def check(ctx):
    return ctx.require('ant', r'The backlash began on December 18, when Anthropic unveiled new rules for a fresh Claude Opus release', r'the move sparked swift anger')
```

### PASS · e58-opus-rules-date (number, No Claude license)
> Claim: Anthropic's December eighteenth Claude Opus rules

Source ([primary-ant-group-inclusionai-mitnc-no-claude-li](https://securityonline.info/inclusionai-mitnc-license-refineicl-2/)): "The backlash began on December 18, when Anthropic unveiled new rules for a fresh Claude Opus release."

```python
def check(ctx):
    return ctx.require('ant', r'on December 18, when Anthropic unveiled new rules for a fresh Claude Opus release')
```

### PASS · e59-rule-scope (qualifier, No Claude license)
> Claim: barring outside users from researching pre-training, data, tokenizers, architecture, optimizers, and scaling while exempting internal staff

Source ([primary-ant-group-inclusionai-mitnc-no-claude-li](https://securityonline.info/inclusionai-mitnc-license-refineicl-2/)): "Under those terms, users cannot use the model to study key areas of AI development. … Those banned topics span pre-training, training data, tokenizers, model design, optimizers, and scaling. … Public users now face tight limits on Claude, while Anthropic's own staff can still use it to build newer models."

```python
def check(ctx):
    return ctx.require('ant', r'users cannot use the model to study key areas of AI development', r'pre-training, training data, tokenizers, model design, optimizers, and scaling', r'Anthropic.s own staff can still use it to build newer models')
```

### PASS · e60-next-day-license (attribution, No Claude license)
> Claim: A developer published MITNC the next day

Source ([x-coinbureau](https://x.com/coinbureau/status/2136945155831984374)): "It started on December 18, when Anthropic said its next Opus model will stop helping outsiders with research on training new AI models. … One day later, a developer published the "NO CLAUDE" license, and it spread fast on GitHub."

```python
def check(ctx):
    return ctx.require('coinbureau', r'It started on December 18', r'One day later, a developer published the "NO CLAUDE" license')
```

### PASS · e63-regional-blocks (attribution, No Claude license)
> Claim: Anthropic already blocks mainland China, Hong Kong, and Macau

Source ([x-coinbureau](https://x.com/coinbureau/status/2136945155831984374)): "Anthropic already blocks users in mainland China, Hong Kong and Macau from Claude."

```python
def check(ctx):
    return ctx.require('coinbureau', r'Anthropic already blocks users in mainland China, Hong Kong and Macau from Claude')
```

### PASS · e64-polemical-posts (attribution, No Claude license)
> Claim: polemical X posts added uncorroborated claims of Claude Code data theft and destroyed books

Source ([x-sovereignbrah](https://x.com/sovereignbrah/status/2136990614604730409)): "Anthropic is clearly sifting through user data from Claude Code and hunting for valuable IP to steal & patent as part of their business strategy."

Note: Separate book allegation: Anthropic secretly bought tons of books, then spine-cut, scanned, and destroyed the books, making the knowledge disappear except inside Claude. Neither allegation is established by these posts.

```python
def check(ctx):
    q = ctx.find('sovereignbrah', r'sifting through user data from Claude Code.*IP to steal')
    b = ctx.find('xh_lee23', r'spine-cut, scanned, and destroyed the books')
    if q and b and ctx.find('sovereignbrah', r'unverified IP-theft allegation') and ctx.find('xh_lee23', r'polemical framing'):
        return ctx.ok('sovereignbrah', q, 'Separate book allegation: ' + b + ' Neither allegation is established by these posts.')
    return ctx.need('sovereignbrah', q, 'Both allegations and their evidentiary status must be identified.')
```

### PASS · e65-uncorroborated-status (qualifier, No Claude license)
> Claim: uncorroborated claims of Claude Code data theft and destroyed books

Source ([x-sovereignbrah](https://x.com/sovereignbrah/status/2136990614604730409)): "AFFILIATION NOTE (scan): Independent X commentator; unverified IP-theft allegation quoting @Rakel076."

Note: Book allegation appears in X commentary, not corroborated in the supplied news report: Anthropic secretly bought tons of books, then spine-cut, scanned, and destroyed the books, making the knowledge disappear except inside Claude.

```python
def check(ctx):
    q = ctx.find('sovereignbrah', r'unverified IP-theft allegation')
    b = ctx.find('xh_lee23', r'spine-cut, scanned, and destroyed the books')
    if q and b and ctx.absent('ant', r'spine-cut|destroyed the books|Claude Code data theft'):
        return ctx.ok('sovereignbrah', q, 'Book allegation appears in X commentary, not corroborated in the supplied news report: ' + b)
    return ctx.need('sovereignbrah', q, 'Review whether either allegation is independently corroborated.')
```

### PASS · e66-anthropic-risk-rationale (attribution, No Claude license)
> Claim: Anthropic says its limits curb proliferation risk

Source ([primary-ant-group-inclusionai-mitnc-no-claude-li](https://securityonline.info/inclusionai-mitnc-license-refineicl-2/)): "Anthropic said the limits help lower safety risks from fast AI growth and wider spread."

```python
def check(ctx):
    return ctx.require('ant', r'Anthropic said the limits help lower safety risks from fast AI growth and wider spread')
```

### PASS · e68-fan-reaction (attribution, Grok claims)
> Claim: SpaceX fans cheered Elon Musk's claim

Source ([x-xfreeze](https://x.com/XFreeze/status/2137057138157728057)): "AFFILIATION NOTE (scan): Pro-xAI/SpaceX fan account; relies solely on Musk's unverified pre-release chart. … Elon Musk just shared the scores for SpaceX's 1.8 TRILLION parameter looped model: … That's a massive 65% increase in benchmark score over Grok 4.7, jumping from #26 to #6 in a single release"

Note: Documents an example, not the prevalence of the reaction.

```python
def check(ctx):
    return ctx.require('xfreeze', r'Pro-xAI/SpaceX fan account', r'Elon Musk just shared the scores', r'That.s a massive 65% increase', note='Documents an example, not the prevalence of the reaction.')
```

### PASS · e69-musk-model-and-chart (attribution, Grok claims)
> Claim: Elon Musk's claim that Grok four point eight became a one point eight trillion parameter looped model scoring fifty-six point eight on an Artificial Analysis Intelligence Index chart

Source ([primary-spacex-grok-4-8-looped-and-3-6t-claims](https://explainx.ai/blog/grok-4-8-1-8t-looped-model-56-8-intelligence-index-3-6t-run-claimed-vs-verified-december-2026)): "Elon Musk says Grok 4.8 will now be a 1.8 trillion parameter looped model, and a chart he posted reportedly scores it 56.8 on the Artificial Analysis Intelligence Index."

```python
def check(ctx):
    return ctx.require('spacex', r'Elon Musk says Grok 4\.8 will now be a 1\.8 trillion parameter looped model, and a chart he posted reportedly scores it 56\.8 on the Artificial Analysis Intelligence Index')
```

### PASS · e70-looped-model-size (number, Grok claims)
> Claim: Grok four point eight became a one point eight trillion parameter looped model

Source ([primary-spacex-grok-4-8-looped-and-3-6t-claims](https://explainx.ai/blog/grok-4-8-1-8t-looped-model-56-8-intelligence-index-3-6t-run-claimed-vs-verified-december-2026)): "Elon Musk says Grok 4.8 will now be a 1.8 trillion parameter looped model, and a chart he posted reportedly scores it 56.8 on the Artificial Analysis Intelligence Index."

Note: Musk’s announced selection, not a verified release.

```python
def check(ctx):
    return ctx.require('spacex', r'Elon Musk says Grok 4\.8 will now be a 1\.8 trillion parameter looped model', note='Musk’s announced selection, not a verified release.')
```

### PASS · e71-chart-score (number, Grok claims)
> Claim: scoring fifty-six point eight on an Artificial Analysis Intelligence Index chart

Source ([primary-spacex-grok-4-8-looped-and-3-6t-claims](https://explainx.ai/blog/grok-4-8-1-8t-looped-model-56-8-intelligence-index-3-6t-run-claimed-vs-verified-december-2026)): "The relayed claim: Musk posted an internal Artificial Analysis Intelligence Index chart in which Grok 4.8 scores 56.8, up from 34.4 for Grok 4.7, with a smaller 500B candidate at 46.7."

Note: Musk-posted chart, not an Artificial Analysis publication.

```python
def check(ctx):
    return ctx.require('spacex', r'Musk posted an internal Artificial Analysis Intelligence Index chart in which Grok 4\.8 scores 56\.8', note='Musk-posted chart, not an Artificial Analysis publication.')
```

### PASS · e72-opus-chart-comparison (comparison, Grok claims)
> Claim: beating Claude Opus five point five at fifty-five point one

Source ([primary-spacex-grok-4-8-looped-and-3-6t-claims](https://explainx.ai/blog/grok-4-8-1-8t-looped-model-56-8-intelligence-index-3-6t-run-claimed-vs-verified-december-2026)): "The relayed claim: Musk posted an internal Artificial Analysis Intelligence Index chart in which Grok 4.8 scores 56.8, up from 34.4 for Grok 4.7, with a smaller 500B candidate at 46.7. … The same chart reportedly lists Claude Opus 5.5 at 55.1 and a Gemini model at 55.3."

Note: Comparison is confined to the same vendor chart.

```python
def check(ctx):
    return ctx.require('spacex', r'chart in which Grok 4\.8 scores 56\.8', r'The same chart reportedly lists Claude Opus 5\.5 at 55\.1', note='Comparison is confined to the same vendor chart.')
```

### PASS · e73-training-run-estimate (number, Grok claims)
> Claim: a three point six trillion looped run on two hundred twenty thousand GB300s in twenty days

Source ([primary-spacex-grok-4-8-looped-and-3-6t-claims](https://explainx.ai/blog/grok-4-8-1-8t-looped-model-56-8-intelligence-index-3-6t-run-claimed-vs-verified-december-2026)): "TeslaNorth summarized Musk's posts: SpaceX can train a 3.6T looped (k=2) model with a roughly 130 trillion token horizon on 220,000 Nvidia GB300 chips in about 20 days, in BF16, using what Musk calls a first-principles C/C++ stack and Starlink networking software."

Note: Attributed estimate; about 20 days, not an observed duration.

```python
def check(ctx):
    return ctx.require('spacex', r'SpaceX can train a 3\.6T looped.*on 220,000 Nvidia GB300 chips in about 20 days', note='Attributed estimate; about 20 days, not an observed duration.')
```

### PASS · e74-training-stack (qualifier, Grok claims)
> Claim: via custom C and C++ and Starlink networking

Source ([primary-spacex-grok-4-8-looped-and-3-6t-claims](https://explainx.ai/blog/grok-4-8-1-8t-looped-model-56-8-intelligence-index-3-6t-run-claimed-vs-verified-december-2026)): "TeslaNorth summarized Musk's posts: SpaceX can train a 3.6T looped (k=2) model with a roughly 130 trillion token horizon on 220,000 Nvidia GB300 chips in about 20 days, in BF16, using what Musk calls a first-principles C/C++ stack and Starlink networking software."

```python
def check(ctx):
    return ctx.require('spacex', r'using what Musk calls a first-principles C/C\+\+ stack and Starlink networking software')
```

### PASS · e75-xfreeze-jump (attribution, Grok claims)
> Claim: X Freeze hailed a sixty-five percent jump over Grok four point seven

Source ([x-xfreeze](https://x.com/XFreeze/status/2137057138157728057)): "@XFreeze: Grok 4.8 has already outperformed Anthropic's Claude Opus 5.5 and is just 2.6 points behind Google's Gemini 4 Neon on the Artificial Analysis Intelligence Index … That's a massive 65% increase in benchmark score over Grok 4.7, jumping from #26 to #6 in a single release"

```python
def check(ctx):
    return ctx.require('xfreeze', r'@XFreeze:', r'That.s a massive 65% increase in benchmark score over Grok 4\.7')
```

### PASS · e76-chart-relative-increase (comparison, Grok claims)
> Claim: a sixty-five percent jump over Grok four point seven

Source ([primary-spacex-grok-4-8-looped-and-3-6t-claims](https://explainx.ai/blog/grok-4-8-1-8t-looped-model-56-8-intelligence-index-3-6t-run-claimed-vs-verified-december-2026)): "The relayed claim: Musk posted an internal Artificial Analysis Intelligence Index chart in which Grok 4.8 scores 56.8, up from 34.4 for Grok 4.7, with a smaller 500B candidate at 46.7."

Note: These chart values yield approximately 65%, not a verified real-world gain.

```python
def check(ctx):
    return ctx.require('spacex', r'Grok 4\.8 scores 56\.8, up from 34\.4 for Grok 4\.7', note='These chart values yield approximately 65%, not a verified real-world gain.') if round((56.8 / 34.4 - 1) * 100) == 65 else ctx.need('spacex', None, 'Check the percentage calculation.')
```

### PASS · e77-xfreeze-neon-claim (attribution, Grok claims)
> Claim: claimed Grok four point eight sits two point six points behind Gemini four Neon

Source ([x-xfreeze](https://x.com/XFreeze/status/2137057138157728057)): "@XFreeze: Grok 4.8 has already outperformed Anthropic's Claude Opus 5.5 and is just 2.6 points behind Google's Gemini 4 Neon on the Artificial Analysis Intelligence Index"

```python
def check(ctx):
    return ctx.require('xfreeze', r'@XFreeze: Grok 4\.8.*just 2\.6 points behind Google.s Gemini 4 Neon')
```

### PASS · e78-neon-gap (comparison, Grok claims)
> Claim: Grok four point eight sits two point six points behind Gemini four Neon

Source ([x-xfreeze](https://x.com/XFreeze/status/2137057138157728057)): "@XFreeze: Grok 4.8 has already outperformed Anthropic's Claude Opus 5.5 and is just 2.6 points behind Google's Gemini 4 Neon on the Artificial Analysis Intelligence Index"

Note: Matches the preceding attributed claim only; not independently verified.

```python
def check(ctx):
    return ctx.require('xfreeze', r'Grok 4\.8.*just 2\.6 points behind Google.s Gemini 4 Neon on the Artificial Analysis Intelligence Index', note='Matches the preceding attributed claim only; not independently verified.')
```

### PASS · e79-brivael-prediction (attribution, Grok claims)
> Claim: Brivael predicted SpaceX overtakes rivals in twenty twenty-seven

Source ([x-brivael](https://x.com/brivael/status/2136875106525732929)): "@brivael: When Jon Favreau was trying to figure out how to make Tony Stark believable on the big screen, he turned to Elon Musk for inspiration. … xAI, now part of SpaceX, in 2023. … My bet is that in 2027, Elon will catch up with both OpenAI and Anthropic and then leave them a hundred miles behind."

```python
def check(ctx):
    return ctx.require('brivael', r'@brivael:', r'xAI, now part of SpaceX', r'My bet is that in 2027, Elon will catch up with both OpenAI and Anthropic and then leave them a hundred miles behind')
```

### PASS · e80-overtaking-forecast (comparison, Grok claims)
> Claim: SpaceX overtakes rivals in twenty twenty-seven

Source ([x-brivael](https://x.com/brivael/status/2136875106525732929)): "xAI, now part of SpaceX, in 2023. … My bet is that in 2027, Elon will catch up with both OpenAI and Anthropic and then leave them a hundred miles behind."

Note: Matches the attributed forecast, not an established outcome.

```python
def check(ctx):
    return ctx.require('brivael', r'xAI, now part of SpaceX', r'My bet is that in 2027, Elon will catch up with both OpenAI and Anthropic and then leave them a hundred miles behind', note='Matches the attributed forecast, not an established outcome.')
```

### PASS · e81-teach-smaller-models (attribution, Grok claims)
> Claim: Musk said the larger model will teach smaller ones

Source ([primary-spacex-grok-4-8-looped-and-3-6t-claims](https://explainx.ai/blog/grok-4-8-1-8t-looped-model-56-8-intelligence-index-3-6t-run-claimed-vs-verified-december-2026)): "Elon Musk says Grok 4.8 will now be a 1.8 trillion parameter looped model, and a chart he posted reportedly scores it 56.8 on the Artificial Analysis Intelligence Index. … He put total compute near 2.5e26 operations and said the model is too big to serve efficiently, so it will teach and grade smaller models."

```python
def check(ctx):
    return ctx.require('spacex', r'Elon Musk|Musk.s own comment on the 3\.6T model', r'He put total compute.*said the model is too big to serve efficiently, so it will teach and grade smaller models')
```

### PASS · e82-explainx-audit-date (attribution, Grok claims)
> Claim: A December twenty-seventh explainx.ai audit stresses nothing is verified

Source ([primary-spacex-grok-4-8-looped-and-3-6t-claims](https://explainx.ai/blog/grok-4-8-1-8t-looped-model-56-8-intelligence-index-3-6t-run-claimed-vs-verified-december-2026)): "Grok 4.8 56.8 Index Score: What Is Claimed vs Verified | explainx.ai Blog … By Yash Thakker· Dec 27, 2026 · 9 min read← Back to blog home … Today the second list for Grok 4.8 is empty, and the first list is long."

Note: Refers to independent verification of the vendor’s Grok claims, not to all statements in the article.

```python
def check(ctx):
    return ctx.require('spacex', r'explainx\.ai Blog', r'By Yash Thakker.*Dec 27, 2026', r'Today the second list for Grok 4\.8 is empty', note='Refers to independent verification of the vendor’s Grok claims, not to all statements in the article.')
```

### PASS · e83-verification-scope (qualifier, Grok claims)
> Claim: nothing is verified

Source ([primary-spacex-grok-4-8-looped-and-3-6t-claims](https://explainx.ai/blog/grok-4-8-1-8t-looped-model-56-8-intelligence-index-3-6t-run-claimed-vs-verified-december-2026)): "One list holds what a maker says it did. … The other holds what a reader can test. … Today the second list for Grok 4.8 is empty, and the first list is long."

Note: Scope is the new vendor claims, not checked arithmetic or published rival scores.

```python
def check(ctx):
    return ctx.require('spacex', r'One list holds what a maker says it did', r'One list holds what a reader can test|The other holds what a reader can test', r'Today the second list for Grok 4\.8 is empty', note='Scope is the new vendor claims, not checked arithmetic or published rival scores.')
```

### PASS · e84-no-public-api (qualifier, Grok claims)
> Claim: no public API exists

Source ([primary-spacex-grok-4-8-looped-and-3-6t-claims](https://explainx.ai/blog/grok-4-8-1-8t-looped-model-56-8-intelligence-index-3-6t-run-claimed-vs-verified-december-2026)): "None of the three has a public release with an API listing."

```python
def check(ctx):
    return ctx.require('spacex', r'None of the three has a public release with an API listing')
```

### PASS · e85-no-independent-listing (attribution, Grok claims)
> Claim: Artificial Analysis has not listed Grok four point eight

Source ([primary-spacex-grok-4-8-looped-and-3-6t-claims](https://explainx.ai/blog/grok-4-8-1-8t-looped-model-56-8-intelligence-index-3-6t-run-claimed-vs-verified-december-2026)): "We found no Artificial Analysis publication of a Grok 4.8 result."

```python
def check(ctx):
    return ctx.require('spacex', r'We found no Artificial Analysis publication of a Grok 4\.8 result')
```

### PASS · e86-opus-public-score (number, Grok claims)
> Claim: puts Opus five point five at fifty-eight at max effort

Source ([primary-spacex-grok-4-8-looped-and-3-6t-claims](https://explainx.ai/blog/grok-4-8-1-8t-looped-model-56-8-intelligence-index-3-6t-run-claimed-vs-verified-december-2026)): "The chart's 55.1 for Claude Opus 5.5 differs from the 58 that Artificial Analysis reports for Opus 5.5 at max effort in its own write-up."

```python
def check(ctx):
    return ctx.require('spacex', r'58 that Artificial Analysis reports for Opus 5\.5 at max effort in its own write-up')
```

### PASS · e87-max-effort-setting (qualifier, Grok claims)
> Claim: at max effort

Source ([primary-spacex-grok-4-8-looped-and-3-6t-claims](https://explainx.ai/blog/grok-4-8-1-8t-looped-model-56-8-intelligence-index-3-6t-run-claimed-vs-verified-december-2026)): "The chart's 55.1 for Claude Opus 5.5 differs from the 58 that Artificial Analysis reports for Opus 5.5 at max effort in its own write-up."

```python
def check(ctx):
    return ctx.require('spacex', r'58 that Artificial Analysis reports for Opus 5\.5 at max effort')
```

### PASS · e89-loop-latency (comparison, Grok claims)
> Claim: looped layers add latency

Source ([primary-spacex-grok-4-8-looped-and-3-6t-claims](https://explainx.ai/blog/grok-4-8-1-8t-looped-model-56-8-intelligence-index-3-6t-run-claimed-vs-verified-december-2026)): "It also makes each answer slower and costlier to serve than the parameter count suggests, because the same layers run twice."

```python
def check(ctx):
    return ctx.require('spacex', r'makes each answer slower and costlier to serve than the parameter count suggests, because the same layers run twice')
```

### PASS · e91-no-gpu-or-timeline-logs (qualifier, Grok claims)
> Claim: GPU counts and timelines lack logs

Source ([primary-spacex-grok-4-8-looped-and-3-6t-claims](https://explainx.ai/blog/grok-4-8-1-8t-looped-model-56-8-intelligence-index-3-6t-run-claimed-vs-verified-december-2026)): "What is not verified: the GPU count, the start date (reports differ between Christmas Eve and "end of week"), the token horizon, the utilization claims, and the 20-day figure. … Musk offered no logs or inventory."

```python
def check(ctx):
    return ctx.require('spacex', r'What is not verified: the GPU count, the start date.*the 20-day figure', r'Musk offered no logs or inventory')
```

### PASS · e94-not-crushing-chat-labs (qualifier, Nvidia strategy)
> Claim: Nvidia is not trying to crush frontier labs in consumer chat

Source ([primary-nvidia-nemotron-open-frontier-coalition-1](https://flaviocopes.com/jensen-huang-nvidia-open-models/)): "Nvidia isn't trying to build a general-purpose consumer chatbot to fight ChatGPT, Claude, Gemini, Grok, or Meta's Muse head-on."

```python
def check(ctx):
    return ctx.require('nvidia2', r'Nvidia isn.t trying to build a general-purpose consumer chatbot to fight ChatGPT, Claude, Gemini, Grok, or Meta.s Muse head-on')
```

### PASS · e99-messy-reasoning (qualifier, Nvidia strategy)
> Claim: leaving messy, open-ended reasoning to closed labs

Source ([primary-nvidia-nemotron-open-frontier-coalition-1](https://flaviocopes.com/jensen-huang-nvidia-open-models/)): "Closed frontier APIs still win whenever the problem is messy, open-ended, or lacks a clean verification loop."

Note: Supports this as Copes’s workflow preference, not a formal division of work.

```python
def check(ctx):
    return ctx.require('nvidia2', r'Closed frontier APIs still win whenever the problem is messy, open-ended, or lacks a clean verification loop', note='Supports this as Copes’s workflow preference, not a formal division of work.')
```

### PASS · oe2-nvidia-local-testing (objection, Nvidia strategy)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-27/audit/sources/2026-12-27/scan-framing.txt)): "22 No Priors interview plus local harness testing of Mistral 5 Flash and Nano."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'plus local harness testing of Mistral 5 Flash and Nano')
    if not ctx.art_has(r'\bCopes\b[^.!?]{0,180}\b(?:tested|benchmarked|ran|test(?:s|ing)?)\b'):
        return ctx.fail('framing', q, 'Distinguish Copes’s own harness testing from Huang’s roadmap.')
    return ctx.ok('framing', q)
```

### PASS · oe5-grok-vendor-pre-release (objection, Grok claims)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-27/audit/sources/2026-12-27/scan-framing.txt)): "framing (explainx.ai): Independent fact-check separating vendor-posted pre-release claims from published Artificial Analysis benchmarks and arithmetic checks."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'vendor-posted pre-release claims')
    if not ctx.art_has(r'(?s)(?:Musk.s (?:own |posted )?(?:chart|claim)|self[- ]reported|vendor[- ]posted|Musk posted).{0,300}(?:pre[- ]release|unreleased|no public API|not public)|(?:pre[- ]release|unreleased|no public API).{0,300}(?:self[- ]reported|vendor[- ]posted|Musk.s (?:own |posted )?(?:chart|claim))'):
        return ctx.fail('framing', q, 'Identify the Grok chart as vendor-reported and pre-release.')
    return ctx.ok('framing', q)
```

### PASS · oe6-grok-independent-benchmarks (objection, Grok claims)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-27/audit/sources/2026-12-27/scan-framing.txt)): "framing (explainx.ai): Independent fact-check separating vendor-posted pre-release claims from published Artificial Analysis benchmarks and arithmetic checks."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'separating vendor-posted pre-release claims from published Artificial Analysis benchmarks')
    if not ctx.art_has(r'(?s)Artificial Analysis.{0,100}(?:has not|hasn.t|did not|didn.t).{0,70}(?:list(?:ed)?|publish(?:ed)?|verify|verif(?:y|ied)).{0,75}Grok (?:4\.8|four point eight)|no (?:public |independent )?Artificial Analysis (?:listing|publication|result)'):
        return ctx.fail('framing', q, 'Distinguish the vendor chart from published Artificial Analysis results.')
    return ctx.ok('framing', q)
```

## takeaways

### FAIL · ot1-epoch-study-scope (objection, Open-model frontier gap)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-27/audit/sources/2026-12-27/scan-framing.txt)): "framing (Epoch AI): Independent quantitative benchmarking study by Epoch AI on the Epoch Capabilities Index (ECI)."

Note: Identify the reported gap as a result of Epoch AI’s benchmarking.

```python
def check(ctx):
    q = ctx.find('framing', r'Independent quantitative benchmarking study by Epoch AI')
    if not ctx.art_has(r'(?s)\bEpoch AI\b.{0,300}\b(?:Epoch Capabilities Index|ECI|benchmark(?:s|ing| study)?|measured on)\b'):
        return ctx.fail('framing', q, 'Identify the reported gap as a result of Epoch AI’s benchmarking.')
    return ctx.ok('framing', q)
```

### FAIL · ot2-ant-repository-basis (objection, RefineICL-2 licensing)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-27/audit/sources/2026-12-27/scan-framing.txt)): "framing (Daily CyberSecurity): Independent security news report summarizing inclusionAI's RefineICL-2 repository and MITNC-1.0 license file."

Note: Identify the report as based on inclusionAI’s repository or license file.

```python
def check(ctx):
    q = ctx.find('framing', r'Independent security news report summarizing inclusionAI.s RefineICL-2 repository and MITNC-1\.0 license file')
    if not ctx.art_has(r'(?s)(?:Daily CyberSecurity.{0,350}(?:repository|\brepo\b|license file|MITNC-1\.0)|(?:according to|based on|per)\s+[^.!?]{0,100}(?:RefineICL-2 repository|inclusionAI.s license file))'):
        return ctx.fail('framing', q, 'Identify the report as based on inclusionAI’s repository or license file.')
    return ctx.ok('framing', q)
```

### NEEDS-HUMAN · t21-adoption-motive (opinion, RefineICL-2 licensing)
> Claim: pushing back against Anthropic's December 18 ban on external model-training research with Claude Opus

Source ([primary-ant-group-inclusionai-mitnc-no-claude-li](https://securityonline.info/inclusionai-mitnc-license-refineicl-2/)): "In response, developers crafted the MITNC license to push back against that divide."

Note: The report attributes a motive to the license’s creators; verify whether it also establishes inclusionAI’s own motive.

```python
def check(ctx):
    return ctx.need('ant', ctx.find('ant', r'In response, developers crafted the MITNC license to push back against that divide'), 'The report attributes a motive to the license’s creators; verify whether it also establishes inclusionAI’s own motive.')
```

### PASS · t01-epoch-publication (attribution, Open-model frontier gap)
> Claim: Epoch AI reported on December 22

Source ([primary-open-vs-closed-anti-gatekeeping-clash](https://epoch.ai/data-insights/laptop-open-models-eci-gap)): "Dec. 22, 2026 … Avery Yen (2026), "Frontier AI performance arrives in laptop-sized open models approximately 11 months later". Published online at epoch.ai. Retrieved from 'https://epoch.ai/data-insights/laptop-open-models-eci-gap' [online resource]. Accessed 27 Dec 2026. BibTeX Citation @misc{epoch2026laptopopenmodelsecigap, title={Frontier AI performance arrives in laptop-sized open models approximately 11 months later}, author={Avery Yen}, year={2026}, url={https://epoch.ai/data-insights/laptop-open-models-eci-gap"

```python
def check(ctx):
    return ctx.require('open', r'Dec\. 22, 2026', r'Avery Yen \(2026\).*epoch\.ai/data-insights/laptop-open-models-eci-gap')
```

### PASS · t02-epoch-date (number, Open-model frontier gap)
> Claim: December 22

Source ([primary-open-vs-closed-anti-gatekeeping-clash](https://epoch.ai/data-insights/laptop-open-models-eci-gap)): "Dec. 22, 2026"

```python
def check(ctx):
    return ctx.require('open', r'Dec\. 22, 2026')
```

### PASS · t03-open-weight-scope (qualifier, Open-model frontier gap)
> Claim: open models under 40 billion parameters

Source ([primary-open-vs-closed-anti-gatekeeping-clash](https://epoch.ai/data-insights/laptop-open-models-eci-gap)): "We compare the overall frontier across all evaluated models against Epoch-tested open-weight models with fewer than 40 billion parameters (excluding privately hosted variants such as "Qwen Flash" models)."

```python
def check(ctx):
    return ctx.require('open', r'Epoch-tested open-weight models with fewer than 40 billion parameters')
```

### PASS · t04-under-forty-billion (number, Open-model frontier gap)
> Claim: under 40 billion parameters

Source ([primary-open-vs-closed-anti-gatekeeping-clash](https://epoch.ai/data-insights/laptop-open-models-eci-gap)): "We see wide variation in the gap between frontier models and small open models (defined as under 40 billion parameters) across specific benchmarks."

```python
def check(ctx):
    return ctx.require('open', r'small open models \(defined as under 40 billion parameters\)')
```

### PASS · t05-local-macbook-testing (qualifier, Open-model frontier gap)
> Claim: runnable locally on a 48-gigabyte MacBook Pro

Source ([primary-open-vs-closed-anti-gatekeeping-clash](https://epoch.ai/data-insights/laptop-open-models-eci-gap)): "To verify that the top-scoring under-40-billion models are practical on a developer laptop, we ran a short (~1-hour) coding agent task on a 48GB MacBook Pro (M5 Pro) using first- and third-party weights across several quantization and file-format schemes. … Testing with OhMyPi confirmed at least 256,000 tokens of usable context for Muse Glimmer 1.5, Inkling 2 Mini, and Qwen4 35B-A3B, and all three models completed the coding portion within the allotted hour."

Note: Verified for the tested models, not every model under 40 billion.

```python
def check(ctx):
    return ctx.require('open', r'we ran a short.*coding agent task on a 48GB MacBook Pro', r'all three models completed the coding portion within the allotted hour', note='Verified for the tested models, not every model under 40 billion.')
```

### PASS · t06-memory-figure (number, Open-model frontier gap)
> Claim: 48-gigabyte

Source ([primary-open-vs-closed-anti-gatekeeping-clash](https://epoch.ai/data-insights/laptop-open-models-eci-gap)): "To verify that the top-scoring under-40-billion models are practical on a developer laptop, we ran a short (~1-hour) coding agent task on a 48GB MacBook Pro (M5 Pro) using first- and third-party weights across several quantization and file-format schemes."

```python
def check(ctx):
    return ctx.require('open', r'we ran a short.*coding agent task on a 48GB MacBook Pro')
```

### PASS · t07-coding-stem-benchmarks (comparison, Open-model frontier gap)
> Claim: trail by five to seven months in coding and STEM

Source ([primary-open-vs-closed-anti-gatekeeping-clash](https://epoch.ai/data-insights/laptop-open-models-eci-gap)): "Small open models are closer to the frontier on agentic coding and STEM reasoning (roughly five to seven months behind on Terminal-Bench 4.1, FrontierCode 2.0, and CritPt v2), but lag by roughly 28 months on offline factual recall (SimpleQA Verified)."

Note: Approximate gap on these benchmarks.

```python
def check(ctx):
    return ctx.require('open', r'Small open models are closer to the frontier on agentic coding and STEM reasoning \(roughly five to seven months behind on Terminal-Bench 4\.1, FrontierCode 2\.0, and CritPt v2\)', note='Approximate gap on these benchmarks.')
```

### PASS · t08-five-to-seven-months (number, Open-model frontier gap)
> Claim: five to seven months

Source ([primary-open-vs-closed-anti-gatekeeping-clash](https://epoch.ai/data-insights/laptop-open-models-eci-gap)): "Small open models are closer to the frontier on agentic coding and STEM reasoning (roughly five to seven months behind on Terminal-Bench 4.1, FrontierCode 2.0, and CritPt v2), but lag by roughly 28 months on offline factual recall (SimpleQA Verified)."

```python
def check(ctx):
    return ctx.require('open', r'agentic coding and STEM reasoning \(roughly five to seven months behind')
```

### PASS · t09-offline-recall-lag (comparison, Open-model frontier gap)
> Claim: lag 28.5 months in offline factual recall

Source ([primary-open-vs-closed-anti-gatekeeping-clash](https://epoch.ai/data-insights/laptop-open-models-eci-gap)): "Unlike coding and technical reasoning, offline factual recall on SimpleQA Verified scales tightly with parameter count rather than release date. … BenchmarkBest <40 billion modelAge of matched recordLag (by last qualifying day)Matched frontier modelTerminal-Bench 4.1Muse Glimmer 1.56.8 mo6.4 moClaude Opus 4.8 (May 2026)FrontierCode 2.0Muse Glimmer 1.55.4 mo5.0 moGPT-5.6 Terra (July 2026)*CritPt v2Qwen4 35B-A3B16.5 mo6.7 moGPT-5 (August 2025)*SimpleQA VerifiedQwen4 35B-A3B33.7 mo28.5 moClaude 3 Opus (February 2024)"

Note: Uses lag by last qualifying day, not age of the matched record.

```python
def check(ctx):
    return ctx.require('open', r'offline factual recall on SimpleQA Verified', r'Lag \(by last qualifying day\).*SimpleQA VerifiedQwen4 35B-A3B33\.7 mo28\.5 mo', note='Uses lag by last qualifying day, not age of the matched record.')
```

### PASS · t10-recall-month-count (number, Open-model frontier gap)
> Claim: 28.5 months

Source ([primary-open-vs-closed-anti-gatekeeping-clash](https://epoch.ai/data-insights/laptop-open-models-eci-gap)): "BenchmarkBest <40 billion modelAge of matched recordLag (by last qualifying day)Matched frontier modelTerminal-Bench 4.1Muse Glimmer 1.56.8 mo6.4 moClaude Opus 4.8 (May 2026)FrontierCode 2.0Muse Glimmer 1.55.4 mo5.0 moGPT-5.6 Terra (July 2026)*CritPt v2Qwen4 35B-A3B16.5 mo6.7 moGPT-5 (August 2025)*SimpleQA VerifiedQwen4 35B-A3B33.7 mo28.5 moClaude 3 Opus (February 2024)"

```python
def check(ctx):
    return ctx.require('open', r'SimpleQA VerifiedQwen4 35B-A3B33\.7 mo28\.5 mo')
```

### PASS · t11-offline-recall-metric (qualifier, Open-model frontier gap)
> Claim: offline factual recall

Source ([primary-open-vs-closed-anti-gatekeeping-clash](https://epoch.ai/data-insights/laptop-open-models-eci-gap)): "Small open models are closer to the frontier on agentic coding and STEM reasoning (roughly five to seven months behind on Terminal-Bench 4.1, FrontierCode 2.0, and CritPt v2), but lag by roughly 28 months on offline factual recall (SimpleQA Verified)."

```python
def check(ctx):
    return ctx.require('open', r'offline factual recall \(SimpleQA Verified\)|offline factual recall on SimpleQA Verified')
```

### PASS · t12-overall-gap-trend (comparison, Open-model frontier gap)
> Claim: the overall frontier gap widening from 6.3 to 16.2 months

Source ([primary-open-vs-closed-anti-gatekeeping-clash](https://epoch.ai/data-insights/laptop-open-models-eci-gap)): "The gap widens from 6.3 months in January 2024 to 16.2 months in December 2026, because the trend in ECI for under-40-billion models is slower: 17.2 ECI points per year for the frontier (90% CI: 16.6 to 17.8) and about 13.5 for under-40-billion models, although fewer under-40-billion record-setting models make the rate less clear (90% CI: 10.9 to 14.9)."

```python
def check(ctx):
    return ctx.require('open', r'The gap widens from 6\.3 months in January 2024 to 16\.2 months in December 2026.*trend in ECI')
```

### PASS · t13-trend-endpoints (number, Open-model frontier gap)
> Claim: from 6.3 to 16.2 months

Source ([primary-open-vs-closed-anti-gatekeeping-clash](https://epoch.ai/data-insights/laptop-open-models-eci-gap)): "The gap widens from 6.3 months in January 2024 to 16.2 months in December 2026, because the trend in ECI for under-40-billion models is slower: 17.2 ECI points per year for the frontier (90% CI: 16.6 to 17.8) and about 13.5 for under-40-billion models, although fewer under-40-billion record-setting models make the rate less clear (90% CI: 10.9 to 14.9)."

```python
def check(ctx):
    return ctx.require('open', r'widens from 6\.3 months in January 2024 to 16\.2 months in December 2026')
```

### PASS · t14-security-news-attribution (attribution, RefineICL-2 licensing)
> Claim: Daily CyberSecurity reported

Source ([primary-ant-group-inclusionai-mitnc-no-claude-li](https://securityonline.info/inclusionai-mitnc-license-refineicl-2/)): "Do Son is the Founder and Editor of Daily CyberSecurity. … Ant Group's frontier AI team, inclusionAI, has adopted the MITNC license for its newest open-source model."

```python
def check(ctx):
    return ctx.require('ant', r'Founder and Editor of Daily CyberSecurity', r'Ant Group.s frontier AI team, inclusionAI, has adopted the MITNC license')
```

### PASS · t15-ant-team (attribution, RefineICL-2 licensing)
> Claim: Ant Group's inclusionAI

Source ([primary-ant-group-inclusionai-mitnc-no-claude-li](https://securityonline.info/inclusionai-mitnc-license-refineicl-2/)): "Ant Group's frontier AI team, inclusionAI, has adopted the MITNC license for its newest open-source model."

```python
def check(ctx):
    return ctx.require('ant', r'Ant Group.s frontier AI team, inclusionAI')
```

### PASS · t16-full-license-adoption (attribution, RefineICL-2 licensing)
> Claim: Ant Group's inclusionAI became the first major firm to adopt the MIT plus No Claude license for its open tabular model RefineICL-2

Source ([primary-ant-group-inclusionai-mitnc-no-claude-li](https://securityonline.info/inclusionai-mitnc-license-refineicl-2/)): "Ant Group's frontier AI team, inclusionAI, has adopted the MITNC license for its newest open-source model. … Notably, this marks the first time a major firm has picked the MITNC license for an open-source launch. … The new release, RefineICL-2, is an open-source base model built for tabular data."

```python
def check(ctx):
    return ctx.require('ant', r'Ant Group.s frontier AI team, inclusionAI, has adopted the MITNC license', r'first time a major firm has picked the MITNC license for an open-source launch', r'RefineICL-2, is an open-source base model built for tabular data')
```

### PASS · t17-first-major-launch (comparison, RefineICL-2 licensing)
> Claim: the first major firm to adopt the MIT plus No Claude license

Source ([primary-ant-group-inclusionai-mitnc-no-claude-li](https://securityonline.info/inclusionai-mitnc-license-refineicl-2/)): "Notably, this marks the first time a major firm has picked the MITNC license for an open-source launch. … Specifically, they bar Anthropic and its linked firms from using the project or its files."

Note: The source limits the first to an open-source launch.

```python
def check(ctx):
    return ctx.require('ant', r'first time a major firm has picked the MITNC license for an open-source launch', r'bar Anthropic and its linked firms', note='The source limits the first to an open-source launch.')
```

### PASS · t18-major-firm-qualifier (qualifier, RefineICL-2 licensing)
> Claim: major firm

Source ([primary-ant-group-inclusionai-mitnc-no-claude-li](https://securityonline.info/inclusionai-mitnc-license-refineicl-2/)): "Notably, this marks the first time a major firm has picked the MITNC license for an open-source launch."

```python
def check(ctx):
    return ctx.require('ant', r'first time a major firm has picked the MITNC license for an open-source launch')
```

### PASS · t19-refineicl-ownership (attribution, RefineICL-2 licensing)
> Claim: its open tabular model RefineICL-2

Source ([primary-ant-group-inclusionai-mitnc-no-claude-li](https://securityonline.info/inclusionai-mitnc-license-refineicl-2/)): "Ant Group's frontier AI team, inclusionAI, has adopted the MITNC license for its newest open-source model. … The new release, RefineICL-2, is an open-source base model built for tabular data."

```python
def check(ctx):
    return ctx.require('ant', r'Ant Group.s frontier AI team, inclusionAI, has adopted the MITNC license for its newest open-source model', r'The new release, RefineICL-2, is an open-source base model built for tabular data')
```

### PASS · t20-tabular-model (qualifier, RefineICL-2 licensing)
> Claim: open tabular model RefineICL-2

Source ([primary-ant-group-inclusionai-mitnc-no-claude-li](https://securityonline.info/inclusionai-mitnc-license-refineicl-2/)): "The new release, RefineICL-2, is an open-source base model built for tabular data."

```python
def check(ctx):
    return ctx.require('ant', r'RefineICL-2, is an open-source base model built for tabular data')
```

### PASS · t22-anthropic-rule-attribution (attribution, RefineICL-2 licensing)
> Claim: Anthropic's December 18 ban on external model-training research with Claude Opus

Source ([x-coinbureau](https://x.com/coinbureau/status/2136945155831984374)): "It started on December 18, when Anthropic said its next Opus model will stop helping outsiders with research on training new AI models."

Note: The restriction concerns use of that Claude Opus model, not external research generally.

```python
def check(ctx):
    return ctx.require('coinbureau', r'on December 18, when Anthropic said its next Opus model will stop helping outsiders with research on training new AI models', note='The restriction concerns use of that Claude Opus model, not external research generally.')
```

### PASS · t23-december-eighteenth (number, RefineICL-2 licensing)
> Claim: December 18

Source ([primary-ant-group-inclusionai-mitnc-no-claude-li](https://securityonline.info/inclusionai-mitnc-license-refineicl-2/)): "The backlash began on December 18, when Anthropic unveiled new rules for a fresh Claude Opus release."

```python
def check(ctx):
    return ctx.require('ant', r'on December 18, when Anthropic unveiled new rules for a fresh Claude Opus release')
```

### PASS · t24-external-research-scope (qualifier, RefineICL-2 licensing)
> Claim: external model-training research with Claude Opus

Source ([x-coinbureau](https://x.com/coinbureau/status/2136945155831984374)): "It started on December 18, when Anthropic said its next Opus model will stop helping outsiders with research on training new AI models. … Anthropic's own internal models are exempt from that rule."

```python
def check(ctx):
    return ctx.require('coinbureau', r'its next Opus model will stop helping outsiders with research on training new AI models', r'Anthropic.s own internal models are exempt from that rule')
```

### PASS · tc01-citation (citation, takeaway 1)

Note: Takeaway 1 cites https://epoch.ai/data-insights/laptop-open-models-eci-gap, which is listed in the episode sources.json.

```python
def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 1 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 1 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))
```

### PASS · tc02-citation (citation, takeaway 2)

Note: Takeaway 2 cites https://securityonline.info/inclusionai-mitnc-license-refineicl-2/, which is listed in the episode sources.json.

```python
def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 2 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 2 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))
```
