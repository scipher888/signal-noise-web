# Executable audit, Daily State of AI 2026-12-19

Each claim is tested by a deterministic Python check against snapshotted source texts and X posts. PASS = the source sentence quoted supports the claim; FAIL = the source contradicts it or a required caveat is missing; NEEDS-HUMAN = opinion or not decidable by string/number match.

| artifact | PASS | FAIL | NEEDS-HUMAN | ERROR |
|---|---|---|---|---|
| episode | 77 | 13 | 32 | 0 |
| takeaways | 17 | 3 | 0 | 0 |

## Sources
- `primary-anthropic-pretraining-research-block`: [Expanding our safeguards on AI research](https://www.anthropic.com/news/expanding-safeguards-ai-research) (sha256 95caf0af4c8c…)
- `x-teknium`: [X post by @Teknium (Teknium 🪽)](https://x.com/Teknium/status/2134139644140834853) (sha256 8d476e8eba77…)
- `x-jumperz`: [X post by @jumperz (JUMPERZ)](https://x.com/jumperz/status/2134149290658271495) (sha256 0e15b2642beb…)
- `x-ramez`: [X post by @ramez (Ramez Naam)](https://x.com/ramez/status/2134126441935900958) (sha256 b7fe96dd79f0…)
- `x-miles_brundage`: [X post by @Miles_Brundage (Miles Brundage)](https://x.com/Miles_Brundage/status/2134162846309322810) (sha256 2772b30c20de…)
- `x-natolambert`: [X post by @natolambert (Nathan Lambert)](https://x.com/natolambert/status/2134261340361445421) (sha256 37c727d88839…)
- `primary-gemini-helium-launch`: [Gemini Helium: fast AI for high-volume workloads](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/) (sha256 e6f3327318e4…)
- `x-googledeepmind`: [X post by @GoogleDeepMind (Google DeepMind)](https://x.com/GoogleDeepMind/status/2133963958016999919) (sha256 4b943d2e83d5…)
- `x-demishassabis`: [X post by @demishassabis (Demis Hassabis)](https://x.com/demishassabis/status/2133966950648643796) (sha256 2cefb9235d93…)
- `x-artificialanlys`: [X post by @ArtificialAnlys (Artificial Analysis)](https://x.com/ArtificialAnlys/status/2133972228161327373) (sha256 7a0c58b79e71…)
- `x-arena`: [X post by @arena (Arena.ai)](https://x.com/arena/status/2133970152219971841) (sha256 6ee8db14f297…)
- `x-semianalysis_`: [X post by @SemiAnalysis_ (SemiAnalysis)](https://x.com/SemiAnalysis_/status/2134000809830412641) (sha256 27f0bda26046…)
- `x-emollick`: [X post by @emollick (Ethan Mollick)](https://x.com/emollick/status/2133973655617150994) (sha256 599295b9055e…)
- `primary-openai-gpt-live-1-2`: [Introducing GPT-Live-1.2 with full-duplex video](https://openai.com/index/introducing-gpt-live-1-2/) (sha256 eb4259133d04…)
- `x-openai`: [X post by @OpenAI (OpenAI)](https://x.com/OpenAI/status/2133960979360985268) (sha256 77c64a580bd7…)
- `x-gdb`: [X post by @gdb (Greg Brockman)](https://x.com/gdb/status/2133993424911282209) (sha256 a84d4da8a914…)
- `primary-meta-muse-glimmer-1-5`: [Muse Glimmer 1.5](https://dev.meta.ai/models/muse-glimmer) (sha256 101e4101dc9d…)
- `x-miaai_lab`: [X post by @MiaAI_lab (Mia)](https://x.com/MiaAI_lab/status/2134046850306957713) (sha256 43cbb50f9f84…)
- `x-michaelgannotti`: [X post by @MichaelGannotti (Mike Gannotti 🔳)](https://x.com/MichaelGannotti/status/2134247692268179739) (sha256 a1bb1cd7580d…)
- `scan-framing`: [Morning X-first scan: verification framing per story](https://www.signalandnoise.email/content/daily-state/2026-12-19/audit/sources/2026-12-19/scan-framing.txt) (sha256 187eb95a6717…)
- `primary-gemini-helium-launch-2`: [Gemini Helium is available today, replacing the month-old Gemini 4 Hydrogen](https://arstechnica.com/ai/2026/12/google-drops-ai-version-numbers-announces-gemini-helium-as-new-lightweight-option/) (sha256 c738e0ad5d17…)
- `x-artificialanlys-2`: [X post by @ArtificialAnlys (Artificial Analysis)](https://x.com/ArtificialAnlys/status/2134039172801605859) (sha256 e5ea4a279c03…)

## episode

### FAIL · e108-consumer-gpu-context (number, Muse Glimmer 1.5)
> Claim: Fitting a thirty-billion-parameter Apache model with a million-token window onto a single consumer GPU

Source ([x-michaelgannotti](https://x.com/MichaelGannotti/status/2134247692268179739)): "On a 24 GiB GPU, that means 512K context out of the box or a full million tokens if you offload the vision encoder to CPU."

Note: The cited consumer GPU setup requires CPU offload for the full window; weights-plus-cache footprint is not the full deployment footprint.

```python
def check(ctx):
    return ctx.support_or_contradict('michaelgannotti', r'full million tokens.*entirely on a single consumer GPU', r'On a 24 GiB GPU, that means 512K context out of the box or a full million tokens if you offload the vision encoder to CPU', 'The cited consumer GPU setup requires CPU offload for the full window; weights-plus-cache footprint is not the full deployment footprint.')
```

### FAIL · e110-half-declined (number, Muse Glimmer 1.5)
> Claim: Refusing half of general knowledge questions

Source ([x-artificialanlys-2](https://x.com/ArtificialAnlys/status/2134039172801605859)): "It declines to answer 51% of questions, up from 5% for Muse Glimmer, which cuts its hallucination rate from 84% to 34%"

Note: About half is supported on AA-Omniscience only; the claim generalizes the rate beyond that benchmark.

```python
def check(ctx):
    return ctx.support_or_contradict('artificialanlys2', r'declines to answer (?:50|51)% of general knowledge questions across workloads', r'It declines to answer 51% of questions, up from 5% for Muse Glimmer', 'About half is supported on AA-Omniscience only; the claim generalizes the rate beyond that benchmark.')
```

### FAIL · e13-opus-ceiling (comparison, Anthropic pretraining restrictions)
> Claim: keeping public releases near Claude Opus 5.5 in AI research

Source ([primary-anthropic-pretraining-research-block](https://www.anthropic.com/news/expanding-safeguards-ai-research)): "Both measures are designed to keep these models from advancing substantially beyond the capabilities of Claude Opus 5.5 in this area."

Note: The source states a design goal for the targeted area, not a demonstrated ceiling across AI research.

```python
def check(ctx):
    return ctx.support_or_contradict('anthropic', r'publicly released models (?:are|remain) near Claude Opus 5\.5 across AI research', r'Both measures are designed to keep these models from advancing substantially beyond the capabilities of Claude Opus 5\.5 in this area', 'The source states a design goal for the targeted area, not a demonstrated ceiling across AI research.')
```

### FAIL · e14-fallback (qualifier, Anthropic pretraining restrictions)
> Claim: Blocked requests show a notice and fall back to an earlier model

Source ([primary-anthropic-pretraining-research-block](https://www.anthropic.com/news/expanding-safeguards-ai-research)): "Blocked work will fall back to an earlier Claude model automatically in our apps, and API developers can opt in."

Note: Automatic fallback applies in apps; API developers must opt in.

```python
def check(ctx):
    return ctx.support_or_contradict('anthropic', r'visible.*automatically fall back.*for all users', r'Blocked work will fall back to an earlier Claude model automatically in our apps, and API developers can opt in', 'Automatic fallback applies in apps; API developers must opt in.')
```

### FAIL · e16-algorithm-argument (attribution, Anthropic pretraining restrictions)
> Claim: McCandlish argued that algorithms compound into compute multipliers that spread faster than chip export controls

Source ([primary-anthropic-pretraining-research-block](https://www.anthropic.com/news/expanding-safeguards-ai-research)): "Export controls on chips are still important, but as I mentioned, the spread of algorithms is harder to contain."

Note: McCandlish argues that algorithms are harder to contain; he does not compare their speed with export controls.

```python
def check(ctx):
    return ctx.support_or_contradict('anthropic', r'McCandlish.*multipliers.*spread faster than.*export controls', r'Export controls on chips are still important, but as I mentioned, the spread of algorithms is harder to contain', 'McCandlish argues that algorithms are harder to contain; he does not compare their speed with export controls.')
```

### FAIL · e17-export-comparison (comparison, Anthropic pretraining restrictions)
> Claim: compute multipliers that spread faster than chip export controls

Source ([primary-anthropic-pretraining-research-block](https://www.anthropic.com/news/expanding-safeguards-ai-research)): "Export controls on chips are still important, but as I mentioned, the spread of algorithms is harder to contain."

Note: Harder to contain is not a measured comparison of speed.

```python
def check(ctx):
    return ctx.support_or_contradict('anthropic', r'compute multipliers spread faster than chip export controls', r'Export controls on chips are still important.*spread of algorithms is harder to contain', 'Harder to contain is not a measured comparison of speed.')
```

### FAIL · e20-fable-baseline (comparison, Anthropic pretraining restrictions)
> Claim: Fable 5.2 matched baseline honesty and general coding scores

Source ([primary-anthropic-pretraining-research-block](https://www.anthropic.com/news/expanding-safeguards-ai-research)): "Fable 5.2 was at least as honest as a version trained without the changes in an internal evaluation, and within noise of it on hallucination, general coding, and traditional machine-learning work."

Note: Honesty was at least as good, not necessarily equal; coding was within noise in internal testing.

```python
def check(ctx):
    return ctx.support_or_contradict('anthropic', r'Fable 5\.2.*(?:matched|within noise).*both honesty and general coding', r'Fable 5\.2 was at least as honest.*in an internal evaluation, and within noise of it on hallucination, general coding', 'Honesty was at least as good, not necessarily equal; coding was within noise in internal testing.')
```

### FAIL · e21-internal-package (attribution, Anthropic pretraining restrictions)
> Claim: paired unrestricted internal research models with a six-week pretraining delay, a fourteen-day internal waiting test, and support for federal waiting-period laws

Source ([primary-anthropic-pretraining-research-block](https://www.anthropic.com/news/expanding-safeguards-ai-research)): "We delayed our next major pretraining run by at least six weeks, primarily to improve model-weight security and alignment, and we're testing a 14-day waiting period before we use new frontier models on capabilities research."

Note: The delay is a lower bound; internal models lack the described limits, and the quoted legislative proposal does not explicitly say federal.

```python
def check(ctx):
    return ctx.support_or_contradict('anthropic', r'delayed our next major pretraining run by exactly six weeks', r'We delayed our next major pretraining run by at least six weeks.*testing a 14-day waiting period', 'The delay is a lower bound; internal models lack the described limits, and the quoted legislative proposal does not explicitly say federal.')
```

### FAIL · e22-six-week-delay (number, Anthropic pretraining restrictions)
> Claim: six-week pretraining delay

Source ([primary-anthropic-pretraining-research-block](https://www.anthropic.com/news/expanding-safeguards-ai-research)): "We delayed our next major pretraining run by at least six weeks, primarily to improve model-weight security and alignment, and we're testing a 14-day waiting period before we use new frontier models on capabilities research."

Note: The claim drops at least.

```python
def check(ctx):
    return ctx.support_or_contradict('anthropic', r'delayed our next major pretraining run by exactly six weeks', r'delayed our next major pretraining run by at least six weeks', 'The claim drops at least.')
```

### FAIL · e37-minimal-surfaces (attribution, Gemini Helium)
> Claim: Helium adds a minimal thinking tier across the Gemini API, AI Studio, Antigravity, Workspace, Search AI Mode, and the Gemini app

Source ([primary-gemini-helium-launch](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/)): "Informed by feedback, we're reintroducing a minimal thinking level for developers via the API, making it easier to move latency-sensitive routing and high-volume workloads from earlier Flash models to Helium."

Note: The artifact conflates model rollout surfaces with availability of the minimal setting.

```python
def check(ctx):
    return ctx.support_or_contradict('gemini', r'minimal thinking.*available across.*API.*AI Studio.*Antigravity.*Workspace.*Search.*Gemini app', r'reintroducing a minimal thinking level for developers via the API', 'The artifact conflates model rollout surfaces with availability of the minimal setting.')
```

### FAIL · e43-arena-speed (comparison, Gemini Helium)
> Claim: forty-three percent faster than Hydrogen

Source ([x-arena](https://x.com/arena/status/2133970152219971841)): "Gemini 4 Hydrogen (xHigh): Helium scores 19 pts higher, costs 17% less ($1.25 vs. $1.51), and takes 43% less time (3.9 vs. 6.8 minutes)"

Note: Arena uses faster in its headline, but the underlying figure is 43% less task time, not 43% higher speed.

```python
def check(ctx):
    return ctx.support_or_contradict('arena', r'Hydrogen.*43% higher throughput', r'Gemini 4 Hydrogen \(xHigh\):.*takes 43% less time \(3\.9 vs\. 6\.8 minutes\)', 'Arena uses faster in its headline, but the underlying figure is 43% less task time, not 43% higher speed.')
```

### FAIL · e57-paid-default (qualifier, GPT-Live-1.2)
> Claim: it becomes the default voice model across paid ChatGPT tiers, Codex, and Dots

Source ([primary-openai-gpt-live-1-2](https://openai.com/index/introducing-gpt-live-1-2/)): "GPT-Live-1.2 Quip is now the default voice model for Free and Go users in ChatGPT."

Note: The regular model is default for Plus, Pro, Business, and Enterprise, not Go; Go has Quip.

```python
def check(ctx):
    return ctx.support_or_contradict('openai', r'GPT[-‑]Live[-‑]1\.2 is now the default voice model.*all paid tiers including Go', r'GPT[-‑]Live[-‑]1\.2 Quip is now the default voice model for Free and Go users', 'The regular model is default for Plus, Pro, Business, and Enterprise, not Go; Go has Quip.')
```

### FAIL · oe2-google-internal-metrics (objection, Gemini Helium)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-19/audit/sources/2026-12-19/scan-framing.txt)): "framing (Google AI Blog): Vendor launch blog from Google DeepMind; internal coding and efficiency metrics are company-reported."

Note: Identify Google’s internal coding and efficiency metrics as vendor-reported; a security caveat alone is insufficient.

```python
def check(ctx):
    q = ctx.find('framing', r'internal coding and efficiency metrics are company-reported')
    if not ctx.art_has(r'(?s)(?:Google(?: DeepMind)?|company[- ]reported|vendor[- ]reported).{0,150}(?:internal (?:live )?coding|fewer output tokens|efficiency metrics)|(?:fewer output tokens|internal coding|efficiency metrics).{0,100}(?:according to Google|company[- ]reported|vendor[- ]reported)'):
        return ctx.fail('framing', q, 'Identify Google’s internal coding and efficiency metrics as vendor-reported; a security caveat alone is insufficient.')
    return ctx.require('framing', r'internal coding and efficiency metrics are company-reported')
```

### NEEDS-HUMAN · e01-date (number, Daily State of AI)
> Claim: Saturday, December 19th, 2026

Note: The source sentences do not establish the episode date.

```python
def check(ctx):
    q = ctx.find('framing', r'Dec(?:ember)?\s+19(?:th)?,?\s+2026|2026-12-19')
    return ctx.ok('framing', q, 'December 19, 2026 was a Saturday.') if q else ctx.need('framing', None, 'The source sentences do not establish the episode date.')
```

### NEEDS-HUMAN · e02-four-debates (number, Daily State of AI)
> Claim: Today's feeds center on four debates

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-19/audit/sources/2026-12-19/scan-framing.txt)): "STORY: Anthropic blocks Claude for LLM pretraining research amid developer backlash"

Note: Four selected stories do not establish what the feeds as a whole center on.

```python
def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'STORY:'), 'Four selected stories do not establish what the feeds as a whole center on.')
```

### NEEDS-HUMAN · e100-benchmark-skepticism (opinion, GPT-Live-1.2)
> Claim: OpenAI's self-run benchmarks deserve skepticism until independent labs test them

Source ([primary-openai-gpt-live-1-2](https://openai.com/index/introducing-gpt-live-1-2/)): "We ran additional evaluations to fill gaps."

Note: The appropriate level of skepticism is editorial.

```python
def check(ctx):
    return ctx.need('openai', ctx.find('openai', r'We ran additional evaluations to fill gaps'), 'The appropriate level of skepticism is editorial.')
```

### NEEDS-HUMAN · e101-most-troubleshooting (opinion, GPT-Live-1.2)
> Claim: Most real-world troubleshooting stalls because describing a screen or hardware problem in text is painfully slow compared to simply pointing a camera

Source ([primary-openai-gpt-live-1-2](https://openai.com/index/introducing-gpt-live-1-2/)): "Show it what you see, and it can walk you through what to do step-by-step."

Note: An example does not establish the cause of most troubleshooting delays.

```python
def check(ctx):
    return ctx.need('openai', ctx.find('openai', r'Show it what you see, and it can walk you through what to do step-by-step'), 'An example does not establish the cause of most troubleshooting delays.')
```

### NEEDS-HUMAN · e102-text-versus-camera (comparison, GPT-Live-1.2)
> Claim: describing a screen or hardware problem in text is painfully slow compared to simply pointing a camera

Source ([primary-openai-gpt-live-1-2](https://openai.com/index/introducing-gpt-live-1-2/)): "Show it what you see, and it can walk you through what to do step-by-step."

Note: No timed text-versus-camera comparison is supplied.

```python
def check(ctx):
    return ctx.need('openai', ctx.find('openai', r'Show it what you see, and it can walk you through what to do step-by-step'), 'No timed text-versus-camera comparison is supplied.')
```

### NEEDS-HUMAN · e103-latency-overconfidence (opinion, GPT-Live-1.2)
> Claim: The catch is latency versus overconfidence

Note: Editorial characterization of a trade-off.

```python
def check(ctx):
    return ctx.need(None, None, 'Editorial characterization of a trade-off.')
```

### NEEDS-HUMAN · e104-confident-skipped-step (qualifier, GPT-Live-1.2)
> Claim: a voice model speaking fluidly over missed frames can sound dead certain while claiming a skipped step succeeded

Source ([primary-openai-gpt-live-1-2](https://openai.com/index/introducing-gpt-live-1-2/)): "While using live video, the model may make mistakes, such as missing quick movements, misreading small text, or claiming you completed a step you actually skipped."

Note: The source confirms possible skipped-step errors but does not establish perceived certainty or link those errors to missed frames.

```python
def check(ctx):
    return ctx.need('openai', ctx.find('openai', r'claiming you completed a step you actually skipped'), 'The source confirms possible skipped-step errors but does not establish perceived certainty or link those errors to missed frames.')
```

### NEEDS-HUMAN · e105-trust-prediction (opinion, GPT-Live-1.2)
> Claim: trust will hinge on catching errors early

Note: Prediction about user trust.

```python
def check(ctx):
    return ctx.need(None, None, 'Prediction about user trust.')
```

### NEEDS-HUMAN · e106-meta-strategy (opinion, Muse Glimmer 1.5)
> Claim: Meta makes the smart strategic bet

Note: Strategic judgment.

```python
def check(ctx):
    return ctx.need(None, None, 'Strategic judgment.')
```

### NEEDS-HUMAN · e107-trivia-tradeoff (opinion, Muse Glimmer 1.5)
> Claim: its weak trivia recall is an acceptable trade for a local coding specialist

Source ([x-artificialanlys-2](https://x.com/ArtificialAnlys/status/2134039172801605859)): "➤ Knowledge is the main weakness, though it hallucinates far less than Muse Glimmer."

Note: Acceptability depends on the intended use.

```python
def check(ctx):
    return ctx.need('artificialanlys2', ctx.find('artificialanlys2', r'Knowledge is the main weakness'), 'Acceptability depends on the intended use.')
```

### NEEDS-HUMAN · e109-unblocked-local-loops (qualifier, Muse Glimmer 1.5)
> Claim: gives developers autonomous coding loops free from cloud throttles or policy blocks

Source ([primary-meta-muse-glimmer-1-5](https://dev.meta.ai/models/muse-glimmer)): "Download the weights under Apache 2.0, then fine-tune, quantize and deploy anywhere, from a supported GPU to a compatible Mac."

Note: Local deployment avoids a hosted dependency but does not establish the absence of all policy blocks in the model, harness, or tools.

```python
def check(ctx):
    return ctx.need('meta', ctx.find('meta', r'Download the weights under Apache 2\.0'), 'Local deployment avoids a hosted dependency but does not establish the absence of all policy blocks in the model, harness, or tools.')
```

### NEEDS-HUMAN · e111-chat-impact (opinion, Muse Glimmer 1.5)
> Claim: Refusing half of general knowledge questions hurts open-ended chat

Source ([x-artificialanlys-2](https://x.com/ArtificialAnlys/status/2134039172801605859)): "It declines to answer 51% of questions, up from 5% for Muse Glimmer, which cuts its hallucination rate from 84% to 34%"

Note: A benchmark abstention rate does not measure open-ended chat experience.

```python
def check(ctx):
    return ctx.need('artificialanlys2', ctx.find('artificialanlys2', r'It declines to answer 51% of questions'), 'A benchmark abstention rate does not measure open-ended chat experience.')
```

### NEEDS-HUMAN · e112-abstain-versus-guess (opinion, Muse Glimmer 1.5)
> Claim: inside a code editor backed by real test suites, abstaining beats guessing

Note: This preference depends on workflow and error costs.

```python
def check(ctx):
    return ctx.need(None, None, 'This preference depends on workflow and error costs.')
```

### NEEDS-HUMAN · e113-shifting-boundary (opinion, Daily State of AI)
> Claim: Across all four stories sits one shifting boundary

Note: Editorial synthesis.

```python
def check(ctx):
    return ctx.need(None, None, 'Editorial synthesis.')
```

### NEEDS-HUMAN · e114-labs-tighten-controls (qualifier, Daily State of AI)
> Claim: flagship labs tighten controls over who can push frontier research in the cloud

Source ([primary-anthropic-pretraining-research-block](https://www.anthropic.com/news/expanding-safeguards-ai-research)): "Starting with our next Opus model, we will block research on pretraining, the first stage of building large language models (LLMs)."

Note: One lab’s policy does not establish a trend across flagship labs.

```python
def check(ctx):
    return ctx.need('anthropic', ctx.find('anthropic', r'Starting with our next Opus model, we will block research on pretraining'), 'One lab’s policy does not establish a trend across flagship labs.')
```

### NEEDS-HUMAN · e115-everyday-takeover (opinion, Daily State of AI)
> Claim: fast mid-tier models and permissive local weights are quietly taking over everyday execution

Note: The sources do not provide adoption data to test the asserted trend.

```python
def check(ctx):
    return ctx.need(None, None, 'The sources do not provide adoption data to test the asserted trend.')
```

### NEEDS-HUMAN · e116-signoff-date (number, Daily State of AI)
> Claim: Saturday, December 19th

Note: The source sentences do not establish the signoff date.

```python
def check(ctx):
    q = ctx.find('framing', r'Dec(?:ember)?\s+19(?:th)?,?\s+2026|2026-12-19')
    return ctx.ok('framing', q, 'December 19, 2026 was a Saturday.') if q else ctx.need('framing', None, 'The source sentences do not establish the signoff date.')
```

### NEEDS-HUMAN · e117-tomorrow (qualifier, Daily State of AI)
> Claim: we will see you tomorrow

Note: The snapshots do not establish the next publication date.

```python
def check(ctx):
    return ctx.need(None, None, 'The snapshots do not establish the next publication date.')
```

### NEEDS-HUMAN · e50-accuracy-peer-ranking (comparison, Gemini Helium)
> Claim: accuracy rose six points to fifty-six percent and stayed below Opus 5.5 and GPT-6.2 Sol

Source ([x-artificialanlys](https://x.com/ArtificialAnlys/status/2133972228161327373)): "Helium (xhigh) more than doubles that to 18%, higher than any Gemini 4 model at its top effort level, in exchange for a 6 point gain in accuracy (56% vs 50%)."

Note: The gain is supported; the cited Opus and Sol percentages are hallucination rates, not accuracy rates.

```python
def check(ctx):
    q = ctx.find('artificialanlys', r'6 point gain in accuracy \(56% vs 50%\)')
    return ctx.need('artificialanlys', q, 'The gain is supported; the cited Opus and Sol percentages are hallucination rates, not accuracy rates.')
```

### NEEDS-HUMAN · e86-messy-repositories (attribution, Muse Glimmer 1.5)
> Claim: commentator Mike Gannotti notes clean harness scores still need testing on messy real repositories

Note: drafted check rejected by the screen (imports, I/O or syntax); review by hand

```python
def check(ctx):
    return ctx.need(None, None, 'drafted check rejected by the screen (imports, I/O or syntax); review by hand')
```

### NEEDS-HUMAN · e87-weights-only (qualifier, Daily State of AI)
> Claim: Gemini's unresearched, weights-only take

Note: Requires provenance for the generation process; the story snapshots cannot establish whether research or tools were used.

```python
def check(ctx):
    return ctx.need(None, None, 'Requires provenance for the generation process; the story snapshots cannot establish whether research or tools were used.')
```

### NEEDS-HUMAN · e88-critics-stronger (opinion, Anthropic pretraining restrictions)
> Claim: critics like Miles Brundage and Nathan Lambert have the stronger case

Source ([x-miles_brundage](https://x.com/Miles_Brundage/status/2134162846309322810)): "@Miles_Brundage: I would be more sympathetic to the Anthropic policy update if they had better security now or were pausing AI R&amp;D while they improve it."

Note: Strength of the case is an editorial judgment.

```python
def check(ctx):
    return ctx.need('miles_brundage', ctx.find('miles_brundage', r'I would be more sympathetic'), 'Strength of the case is an editorial judgment.')
```

### NEEDS-HUMAN · e89-progress-continues (opinion, Anthropic pretraining restrictions)
> Claim: Throttling public models while keeping unrestricted research systems in-house does not halt algorithmic progress

Source ([primary-anthropic-pretraining-research-block](https://www.anthropic.com/news/expanding-safeguards-ai-research)): "Our internal research models do not have these limits, for reasons I explain below."

Note: The source establishes the policy distinction, not its effect on future progress.

```python
def check(ctx):
    return ctx.need('anthropic', ctx.find('anthropic', r'Our internal research models do not have these limits'), 'The source establishes the policy distinction, not its effect on future progress.')
```

### NEEDS-HUMAN · e90-concentration (opinion, Anthropic pretraining restrictions)
> Claim: it mainly concentrates frontier experimentation inside a smaller club and pushes developers straight toward competitors

Source ([x-teknium](https://x.com/Teknium/status/2134139644140834853)): "@Teknium: I officially use @OpenAI's astra 6.3 as my primary model now."

Note: An individual switch does not establish an industry-wide causal effect.

```python
def check(ctx):
    return ctx.need('teknium', ctx.find('teknium', r'I officially use @OpenAI.s astra 6\.3'), 'An individual switch does not establish an industry-wide causal effect.')
```

### NEEDS-HUMAN · e91-gatekeeping (opinion, Anthropic pretraining restrictions)
> Claim: Unilateral product bans without a shared industry pause trade open scientific scrutiny for selective gatekeeping

Source ([primary-anthropic-pretraining-research-block](https://www.anthropic.com/news/expanding-safeguards-ai-research)): "These steps are voluntary."

Note: The asserted trade-off is editorial.

```python
def check(ctx):
    return ctx.need('anthropic', ctx.find('anthropic', r'These steps are voluntary'), 'The asserted trade-off is editorial.')
```

### NEEDS-HUMAN · e92-goodwill-recovery (comparison, Anthropic pretraining restrictions)
> Claim: the goodwill lost from earlier quiet degradations will take far longer to rebuild than any model update

Source ([primary-anthropic-pretraining-research-block](https://www.anthropic.com/news/expanding-safeguards-ai-research)): "We quickly updated it to visibly fall back to an earlier model, but triggering the safeguard invisibly was the wrong choice."

Note: The source does not quantify goodwill or recovery time.

```python
def check(ctx):
    return ctx.need('anthropic', ctx.find('anthropic', r'triggering the safeguard invisibly was the wrong choice'), 'The source does not quantify goodwill or recovery time.')
```

### NEEDS-HUMAN · e93-cost-versus-naming (opinion, Gemini Helium)
> Claim: the cost-and-speed shift matters more than dropping version numbers

Source ([primary-gemini-helium-launch-2](https://arstechnica.com/ai/2026/12/google-drops-ai-version-numbers-announces-gemini-helium-as-new-lightweight-option/)): "A spokesperson confirms that just months after reaching the long-awaited v4 release, Gemini is dropping numbering entirely."

Note: Relative importance is editorial.

```python
def check(ctx):
    return ctx.need('gemini2', ctx.find('gemini2', r'Gemini is dropping numbering entirely'), 'Relative importance is editorial.')
```

### NEEDS-HUMAN · e94-hallucination-warning (opinion, Gemini Helium)
> Claim: the hallucination spike is a genuine warning sign

Source ([x-artificialanlys](https://x.com/ArtificialAnlys/status/2133972228161327373)): "Helium (xhigh) more than doubles that to 18%, higher than any Gemini 4 model at its top effort level, in exchange for a 6 point gain in accuracy (56% vs 50%)."

Note: Whether that change is a warning sign is a judgment.

```python
def check(ctx):
    return ctx.need('artificialanlys', ctx.find('artificialanlys', r'Helium \(xhigh\) more than doubles that to 18%'), 'Whether that change is a warning sign is a judgment.')
```

### NEEDS-HUMAN · e96-parallel-agent-economics (opinion, Gemini Helium)
> Claim: Matching flagship scores at roughly a third of Opus's task cost turns parallel agent loops from a luxury into routine infrastructure

Source ([x-artificialanlys](https://x.com/ArtificialAnlys/status/2133972228161327373)): "Helium (xhigh) scores 55 on Artificial Analysis Intelligence Index v5.1, 5 points ahead of Hydrogen (xhigh, 50), 1 point ahead of GPT-6.2 Sol (max, 54), and level with Claude Opus 5.5 (max, 55), at ~32% of Opus's Cost per Task ($3.80 vs $11.99)."

Note: A benchmark cost ratio does not establish adoption or operating economics in production.

```python
def check(ctx):
    return ctx.need('artificialanlys', ctx.find('artificialanlys', r'level with Claude Opus 5\.5.*~32% of Opus.s Cost per Task'), 'A benchmark cost ratio does not establish adoption or operating economics in production.')
```

### NEEDS-HUMAN · e98-verification-tax (opinion, Gemini Helium)
> Claim: developers using lower effort tiers for speed will pay a heavy verification tax unless they pair Helium with strict retrieval and checks

Source ([x-artificialanlys](https://x.com/ArtificialAnlys/status/2133972228161327373)): "Helium's hallucination rate rises further at lower effort levels, to 30% at low and 59% at minimal."

Note: The benchmark does not measure production verification costs or the proposed mitigations.

```python
def check(ctx):
    return ctx.need('artificialanlys', ctx.find('artificialanlys', r'Helium.s hallucination rate rises further at lower effort levels'), 'The benchmark does not measure production verification costs or the proposed mitigations.')
```

### NEEDS-HUMAN · e99-right-product-leap (opinion, GPT-Live-1.2)
> Claim: full-duplex video and screen sharing is the right product leap

Note: Product judgment.

```python
def check(ctx):
    return ctx.need(None, None, 'Product judgment.')
```

### NEEDS-HUMAN · oe4-openai-self-reported (objection, GPT-Live-1.2)

Note: drafted check rejected by the screen (imports, I/O or syntax); review by hand

```python
def check(ctx):
    return ctx.need(None, None, 'drafted check rejected by the screen (imports, I/O or syntax); review by hand')
```

### PASS · e03-anthropic-block (attribution, Anthropic pretraining restrictions)
> Claim: Anthropic blocking Claude from large language model pretraining research

Source ([primary-anthropic-pretraining-research-block](https://www.anthropic.com/news/expanding-safeguards-ai-research)): "We're expanding safeguards on the use of Claude for AI research. … Starting with our next Opus model, we will block research on pretraining, the first stage of building large language models (LLMs)."

```python
def check(ctx):
    return ctx.require('anthropic', r'expanding safeguards on the use of Claude for AI research', r'we will block research on pretraining, the first stage of building large language models')
```

### PASS · e04-helium-pitch (comparison, Gemini Helium)
> Claim: Google DeepMind launching Gemini Helium to match flagship scores at lower cost

Source ([x-artificialanlys](https://x.com/ArtificialAnlys/status/2133972228161327373)): "@GoogleDeepMind has released Gemini Helium, its successor to Gemini 4 Hydrogen. … Helium (xhigh) scores 55 on Artificial Analysis Intelligence Index v5.1, 5 points ahead of Hydrogen (xhigh, 50), 1 point ahead of GPT-6.2 Sol (max, 54), and level with Claude Opus 5.5 (max, 55), at ~32% of Opus's Cost per Task ($3.80 vs $11.99)."

Note: The match is on the Intelligence Index, not across all benchmarks.

```python
def check(ctx):
    return ctx.require('artificialanlys', r'@GoogleDeepMind has released Gemini Helium', r'level with Claude Opus 5\.5 \(max, 55\), at ~32% of Opus.s Cost per Task', note='The match is on the Intelligence Index, not across all benchmarks.')
```

### PASS · e05-openai-pitch (attribution, GPT-Live-1.2)
> Claim: OpenAI shipping GPT-Live-1.2 with full-duplex video and phone screen sharing

Source ([primary-openai-gpt-live-1-2](https://openai.com/index/introducing-gpt-live-1-2/)): "We're introducing GPT-Live-1.2, our smartest and most natural-sounding voice model yet, with native support for full-duplex video. … You can also share your phone screen with ChatGPT and talk through what's currently visible, like a car insurance form you're filling out or finding your way around a new app."

```python
def check(ctx):
    return ctx.require('openai', r'We.re introducing GPT[-‑]Live[-‑]1\.2.*native support for full-duplex video', r'share your phone screen with ChatGPT')
```

### PASS · e06-meta-pitch (attribution, Muse Glimmer 1.5)
> Claim: Meta releasing Muse Glimmer 1.5 as a thirty-billion-parameter Apache two point zero local coding model

Source ([primary-meta-muse-glimmer-1-5](https://dev.meta.ai/models/muse-glimmer)): "Introducing Muse Glimmer 1.5, a 30-billion-parameter dense multimodal language model that delivers best-in-class, agentic and coding performance on a Mac or PC with a single consumer GPU … Download the weights under Apache 2.0, then fine-tune, quantize and deploy anywhere, from a supported GPU to a compatible Mac."

```python
def check(ctx):
    return ctx.require('meta', r'Introducing Muse Glimmer 1\.5, a 30-billion-parameter.*coding performance on a Mac or PC', r'Download the weights under Apache 2\.0')
```

### PASS · e07-mccandlish-role (attribution, Anthropic pretraining restrictions)
> Claim: Anthropic co-founder and Responsible Scaling Officer Sam McCandlish

Source ([primary-anthropic-pretraining-research-block](https://www.anthropic.com/news/expanding-safeguards-ai-research)): "By Sam McCandlish, Co-Founder and Responsible Scaling Officer"

```python
def check(ctx):
    return ctx.require('anthropic', r'By Sam McCandlish, Co-Founder and Responsible Scaling Officer')
```

### PASS · e08-mccandlish-announcement (attribution, Anthropic pretraining restrictions)
> Claim: Sam McCandlish announced yesterday that starting with its next Opus model, Anthropic will block Claude from assisting with large language model pretraining research

Source ([primary-anthropic-pretraining-research-block](https://www.anthropic.com/news/expanding-safeguards-ai-research)): "PublishedDec 18, 2026 … By Sam McCandlish, Co-Founder and Responsible Scaling Officer … We're expanding safeguards on the use of Claude for AI research. … Starting with our next Opus model, we will block research on pretraining, the first stage of building large language models (LLMs)."

```python
def check(ctx):
    if not ctx.art_has(r'December 19th, 2026'):
        return ctx.need(None, None, 'Cannot resolve yesterday without the episode date.')
    return ctx.require('anthropic', r'Published\s*Dec 18, 2026', r'By Sam McCandlish', r'expanding safeguards on the use of Claude for AI research', r'Starting with our next Opus model, we will block research on pretraining, the first stage of building large language models')
```

### PASS · e09-next-opus (qualifier, Anthropic pretraining restrictions)
> Claim: starting with its next Opus model

Source ([primary-anthropic-pretraining-research-block](https://www.anthropic.com/news/expanding-safeguards-ai-research)): "Starting with our next Opus model, we will block research on pretraining, the first stage of building large language models (LLMs)."

```python
def check(ctx):
    return ctx.require('anthropic', r'Starting with our next Opus model, we will block research on pretraining')
```

### PASS · e10-blocked-topics (qualifier, Anthropic pretraining restrictions)
> Claim: covering data, tokenizers, architectures, optimizers, and scaling

Source ([primary-anthropic-pretraining-research-block](https://www.anthropic.com/news/expanding-safeguards-ai-research)): "Starting with our next Opus model, we'll block work on LLM pretraining data, tokenizers, model architectures, optimizers, and scaling, at all model sizes."

```python
def check(ctx):
    return ctx.require('anthropic', r'block work on LLM pretraining data, tokenizers, model architectures, optimizers, and scaling')
```

### PASS · e11-november-fable (qualifier, Anthropic pretraining restrictions)
> Claim: since releasing Claude Fable 5.2 in November

Source ([primary-anthropic-pretraining-research-block](https://www.anthropic.com/news/expanding-safeguards-ai-research)): "Since launching Claude Fable 5.2, we've also made targeted changes to how we train publicly released models, in order to slow how quickly each new model improves at LLM research and development. … For the highest-risk work, we've found that training changes on their own aren't enough to sufficiently reduce risk, so we also use blocks as "defense in depth." I recognize we didn't go into detail on our training changes when we disclosed them with the launch of Fable 5.2 in November-that's partly why I'm writing this post."

```python
def check(ctx):
    return ctx.require('anthropic', r'Since launching Claude Fable 5\.2', r'launch of Fable 5\.2 in November')
```

### PASS · e12-training-changes (attribution, Anthropic pretraining restrictions)
> Claim: Anthropic also disclosed that since releasing Claude Fable 5.2 in November, it baked training changes into public models to slow gains on pretraining, architectures, and GPU kernels

Source ([primary-anthropic-pretraining-research-block](https://www.anthropic.com/news/expanding-safeguards-ai-research)): "Since launching Claude Fable 5.2, we've also made targeted changes to how we train publicly released models, in order to slow how quickly each new model improves at LLM research and development. … We're also limiting how much each new model improves at developing pretraining methods, AI architectures, and kernels. … In areas like kernels, using training changes instead of blocks allows us to support more adjacent work, such as GPU code for video games. … For the highest-risk work, we've found that training changes on their own aren't enough to sufficiently reduce risk, so we also use blocks as "defense in depth." I recognize we didn't go into detail on our training changes when we disclosed them with the launch of Fable 5.2 in November-that's partly why I'm writing this post."

```python
def check(ctx):
    return ctx.require('anthropic', r'Since launching Claude Fable 5\.2.*how we train publicly released models', r'limiting how much each new model improves at developing pretraining methods, AI architectures, and kernels', r'kernels.*GPU code', r'launch of Fable 5\.2 in November')
```

### PASS · e15-allowed-work (qualifier, Anthropic pretraining restrictions)
> Claim: general coding and non-language-model machine learning remain allowed

Source ([primary-anthropic-pretraining-research-block](https://www.anthropic.com/news/expanding-safeguards-ai-research)): "Coding and machine-learning work on models other than LLMs (e.g., financial models, recommendation systems, or fraud prevention tools) aren't targeted."

Note: These uses are not targeted; the source separately warns of false positives.

```python
def check(ctx):
    return ctx.require('anthropic', r'Coding and machine-learning work on models other than LLMs.*aren.t targeted', note='These uses are not targeted; the source separately warns of false positives.')
```

### PASS · e18-risk-list (qualifier, Anthropic pretraining restrictions)
> Claim: risking unchecked dangerous models, runaway recursive loops, and faster catch-up by China

Source ([primary-anthropic-pretraining-research-block](https://www.anthropic.com/news/expanding-safeguards-ai-research)): "I don't want Claude to help build dangerous models without safeguards, or to feed an intelligence explosion that humans can't control. … Each compute multiplier leads to more capable models, which can themselves help find more multipliers. … If this loop continues, it could soon become possible for models to build themselves without human intervention-without humans understanding what is happening. … I also don't want Claude to help authoritarian governments such as China's close the gap with democracies."

```python
def check(ctx):
    return ctx.require('anthropic', r'help build dangerous models without safeguards', r'Each compute multiplier leads to more capable models, which can themselves help find more multipliers', r'If this loop continues.*without human intervention', r'help authoritarian governments such as China.s close the gap')
```

### PASS · e19-june-admission (attribution, Anthropic pretraining restrictions)
> Claim: He admitted an invisible June safeguard was wrong

Source ([primary-anthropic-pretraining-research-block](https://www.anthropic.com/news/expanding-safeguards-ai-research)): "Some people suspect otherwise, and that's partly our fault: in June, we launched a safeguard that weakened Claude's responses without telling users when it affected their requests. … We quickly updated it to visibly fall back to an earlier model, but triggering the safeguard invisibly was the wrong choice."

```python
def check(ctx):
    return ctx.require('anthropic', r'in June, we launched a safeguard.*without telling users', r'triggering the safeguard invisibly was the wrong choice')
```

### PASS · e23-fourteen-day-test (number, Anthropic pretraining restrictions)
> Claim: fourteen-day internal waiting test

Source ([primary-anthropic-pretraining-research-block](https://www.anthropic.com/news/expanding-safeguards-ai-research)): "We delayed our next major pretraining run by at least six weeks, primarily to improve model-weight security and alignment, and we're testing a 14-day waiting period before we use new frontier models on capabilities research."

```python
def check(ctx):
    return ctx.require('anthropic', r'testing a 14-day waiting period before we use new frontier models on capabilities research')
```

### PASS · e24-teknium-switch (attribution, Anthropic pretraining restrictions)
> Claim: On X, Nous Research co-founder Teknium switched to OpenAI's GPT-6.3 Astra

Source ([x-teknium](https://x.com/Teknium/status/2134139644140834853)): "@Teknium: I officially use @OpenAI's astra 6.3 as my primary model now. … After at least a year of Claude being my one and only, OpenAI has finally made a model that I feel works the way I need it to, has the quality I want it to, and while none of these labs are awesome, seem to be way better especially as of late, than Anthropic. … AFFILIATION NOTE (scan): External open-source AI developer (Nous Research co-founder); personal workflow decision."

```python
def check(ctx):
    return ctx.require('teknium', r'@Teknium: I officially use @OpenAI.s astra 6\.3 as my primary model now', r'After at least a year of Claude being my one and only', r'Nous Research co-founder')
```

### PASS · e25-brundage-pause (attribution, Anthropic pretraining restrictions)
> Claim: Miles Brundage questioned keeping top multipliers in-house without an internal pause

Source ([x-miles_brundage](https://x.com/Miles_Brundage/status/2134162846309322810)): "@Miles_Brundage: I would be more sympathetic to the Anthropic policy update if they had better security now or were pausing AI R&amp;D while they improve it. … Not doing so means that the flow of top-Claude-generated compute multipliers only goes to Ant itself and states who steal them, but not others"

```python
def check(ctx):
    return ctx.require('miles_brundage', r'@Miles_Brundage:.*pausing AI R(?:&amp;|&)D', r'top-Claude-generated compute multipliers only goes to Ant itself')
```

### PASS · e26-naam-monopoly (attribution, Anthropic pretraining restrictions)
> Claim: Ramez Naam warned of a winner-take-all monopoly

Source ([x-ramez](https://x.com/ramez/status/2134126441935900958)): "It's also consistent with their aspiration to a winner-take-all AI world, with Anthropic as the winner. … I find that world more concerning from a safety perspective than one of democratized AI capabilities. https://t.co/LwzYxtseEC"

```python
def check(ctx):
    return ctx.require('ramez', r'aspiration to a winner-take-all AI world, with Anthropic as the winner', r'I find that world more concerning')
```

### PASS · e27-lambert-china (attribution, Anthropic pretraining restrictions)
> Claim: Nathan Lambert called the China framing short-sighted

Source ([x-natolambert](https://x.com/natolambert/status/2134261340361445421)): "@natolambert: Fuck this shit, I understand why they may think this, but to do it so early in the development of LLMs, especially with China as the boogeyman, feels so short sighted and driven by a narrow culture internally."

```python
def check(ctx):
    return ctx.require('natolambert', r'China as the boogeyman, feels so short sighted')
```

### PASS · e28-jumperz-accusation (attribution, Anthropic pretraining restrictions)
> Claim: jumperz urged canceling Claude, accusing Anthropic of building on collective knowledge and shredding millions of books before gating research

Source ([x-jumperz](https://x.com/jumperz/status/2134149290658271495)): "@jumperz: cancel Claude. … these guys built their business on humanity's collective knowledge, shredded millions of books in the process, and now want to decide who gets to advance AI and who doesn't.."

Note: Verifies the attribution, not the allegation.

```python
def check(ctx):
    return ctx.require('jumperz', r'@jumperz: cancel Claude', r'built their business on humanity.s collective knowledge, shredded millions of books.*decide who gets to advance AI', note='Verifies the attribution, not the allegation.')
```

### PASS · e29-books-allegation (number, Anthropic pretraining restrictions)
> Claim: shredding millions of books before gating research

Source ([x-jumperz](https://x.com/jumperz/status/2134149290658271495)): "these guys built their business on humanity's collective knowledge, shredded millions of books in the process, and now want to decide who gets to advance AI and who doesn't.."

Note: Millions is the attributed allegation, not an independently verified count.

```python
def check(ctx):
    q = ctx.find('jumperz', r'shredded millions of books.*now want to decide who gets to advance AI')
    if q and ctx.art_has(r'accusing Anthropic of building on collective knowledge and shredding millions of books before gating research'):
        return ctx.ok('jumperz', q, 'Millions is the attributed allegation, not an independently verified count.')
    return ctx.need('jumperz', q, 'The post does not verify the allegation as fact.')
```

### PASS · e30-helium-launch (attribution, Gemini Helium)
> Claim: Google DeepMind launched Gemini Helium

Source ([x-googledeepmind](https://x.com/GoogleDeepMind/status/2133963958016999919)): "@GoogleDeepMind: We're dropping Gemini Helium."

```python
def check(ctx):
    return ctx.require('googledeepmind', r'@GoogleDeepMind: We.re dropping Gemini Helium')
```

### PASS · e31-hydrogen-replacement (qualifier, Gemini Helium)
> Claim: replacing month-old Gemini 4 Hydrogen

Source ([primary-gemini-helium-launch-2](https://arstechnica.com/ai/2026/12/google-drops-ai-version-numbers-announces-gemini-helium-as-new-lightweight-option/)): "Gemini Helium is Google's new lightweight option, which will eventually replace Gemini 4 Hydrogen (launched just a month ago) across the company's AI ecosystem."

Note: Replacement is a rollout, not immediate removal from every surface.

```python
def check(ctx):
    return ctx.require('gemini2', r'will eventually replace Gemini 4 Hydrogen \(launched just a month ago\)', note='Replacement is a rollout, not immediate removal from every surface.')
```

### PASS · e32-hydrogen-age (number, Gemini Helium)
> Claim: month-old Gemini 4 Hydrogen

Source ([primary-gemini-helium-launch-2](https://arstechnica.com/ai/2026/12/google-drops-ai-version-numbers-announces-gemini-helium-as-new-lightweight-option/)): "Gemini Helium is Google's new lightweight option, which will eventually replace Gemini 4 Hydrogen (launched just a month ago) across the company's AI ecosystem."

```python
def check(ctx):
    return ctx.require('gemini2', r'Gemini 4 Hydrogen \(launched just a month ago\)')
```

### PASS · e33-version-numbering (qualifier, Gemini Helium)
> Claim: dropping version numbers

Source ([primary-gemini-helium-launch-2](https://arstechnica.com/ai/2026/12/google-drops-ai-version-numbers-announces-gemini-helium-as-new-lightweight-option/)): "A spokesperson confirms that just months after reaching the long-awaited v4 release, Gemini is dropping numbering entirely."

```python
def check(ctx):
    return ctx.require('gemini2', r'Gemini is dropping numbering entirely')
```

### PASS · e34-unchanged-prices (comparison, Gemini Helium)
> Claim: Priced unchanged at one dollar fifty cents input and seven dollars fifty cents output per million tokens

Source ([primary-gemini-helium-launch-2](https://arstechnica.com/ai/2026/12/google-drops-ai-version-numbers-announces-gemini-helium-as-new-lightweight-option/)): "Gemini Helium will keep the same API rate as Hydrogen: $1.50 per million input tokens and $7.50 per million output tokens."

```python
def check(ctx):
    return ctx.require('gemini2', r'keep the same API rate as Hydrogen: \$1\.50 per million input tokens and \$7\.50 per million output tokens')
```

### PASS · e35-token-prices (number, Gemini Helium)
> Claim: one dollar fifty cents input and seven dollars fifty cents output per million tokens

Source ([primary-gemini-helium-launch](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/)): "Helium is priced at $1.50 per million input tokens and $7.50 per million output tokens, with a 1 million-token context window."

```python
def check(ctx):
    return ctx.require('gemini', r'\$1\.50 per million input tokens and \$7\.50 per million output tokens')
```

### PASS · e36-helium-context (number, Gemini Helium)
> Claim: one-million-token context window

Source ([primary-gemini-helium-launch](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/)): "Helium is priced at $1.50 per million input tokens and $7.50 per million output tokens, with a 1 million-token context window."

```python
def check(ctx):
    return ctx.require('gemini', r'Helium is priced.*with a 1 million-token context window')
```

### PASS · e38-helium-index-score (number, Gemini Helium)
> Claim: On Artificial Analysis Intelligence Index five point one, Helium at extra high scores fifty-five

Source ([x-artificialanlys](https://x.com/ArtificialAnlys/status/2133972228161327373)): "Helium (xhigh) scores 55 on Artificial Analysis Intelligence Index v5.1, 5 points ahead of Hydrogen (xhigh, 50), 1 point ahead of GPT-6.2 Sol (max, 54), and level with Claude Opus 5.5 (max, 55), at ~32% of Opus's Cost per Task ($3.80 vs $11.99)."

```python
def check(ctx):
    return ctx.require('artificialanlys', r'Helium \(xhigh\) scores 55 on Artificial Analysis Intelligence Index v5\.1')
```

### PASS · e39-helium-score-gaps (comparison, Gemini Helium)
> Claim: beating Hydrogen by five and GPT-6.2 Sol by one

Source ([x-artificialanlys](https://x.com/ArtificialAnlys/status/2133972228161327373)): "Helium (xhigh) scores 55 on Artificial Analysis Intelligence Index v5.1, 5 points ahead of Hydrogen (xhigh, 50), 1 point ahead of GPT-6.2 Sol (max, 54), and level with Claude Opus 5.5 (max, 55), at ~32% of Opus's Cost per Task ($3.80 vs $11.99)."

```python
def check(ctx):
    return ctx.require('artificialanlys', r'Helium \(xhigh\) scores 55.*5 points ahead of Hydrogen \(xhigh, 50\), 1 point ahead of GPT-6\.2 Sol \(max, 54\)')
```

### PASS · e40-opus-tie-cost (comparison, Gemini Helium)
> Claim: tying Claude Opus 5.5 at roughly thirty-two percent of Opus's task cost

Source ([x-artificialanlys](https://x.com/ArtificialAnlys/status/2133972228161327373)): "Helium (xhigh) scores 55 on Artificial Analysis Intelligence Index v5.1, 5 points ahead of Hydrogen (xhigh, 50), 1 point ahead of GPT-6.2 Sol (max, 54), and level with Claude Opus 5.5 (max, 55), at ~32% of Opus's Cost per Task ($3.80 vs $11.99)."

```python
def check(ctx):
    return ctx.require('artificialanlys', r'Helium \(xhigh\) scores 55.*level with Claude Opus 5\.5 \(max, 55\), at ~32% of Opus.s Cost per Task')
```

### PASS · e41-default-output-saving (comparison, Gemini Helium)
> Claim: default high matches Hydrogen's top score using over forty percent fewer output tokens

Source ([x-artificialanlys](https://x.com/ArtificialAnlys/status/2133972228161327373)): "At its default high effort, Helium scores 50, matching Hydrogen (xhigh, 50) at ~37% lower Cost per Task ($2.28 vs $3.61)"

Note: At its default thinking setting, it matches Hydrogen's top intelligence score while using over 40% fewer output tokens.

```python
def check(ctx):
    q = ctx.find('gemini', r'At its default thinking setting, it matches Hydrogen.s top intelligence score while using over 40% fewer output tokens')
    if not q:
        return ctx.need('gemini', None, 'No matching default-setting comparison.')
    return ctx.require('artificialanlys', r'At its default high effort, Helium scores 50, matching Hydrogen \(xhigh, 50\)', note=q)
```

### PASS · e42-arena-score (attribution, Gemini Helium)
> Claim: Arena puts Helium at twelve hundred eighty-four

Source ([x-arena](https://x.com/arena/status/2133970152219971841)): "@arena: Exciting news: Gemini 4 Helium (xHigh) by @GoogleDeepMind just landed in the Agent Arena Index with 1284 pts, +19 pts above the similar-sized Gemini 4 Hydrogen (xHigh), for 17% less cost and 43% faster speed."

```python
def check(ctx):
    return ctx.require('arena', r'@arena:.*Helium \(xHigh\).*Agent Arena Index with 1284 pts')
```

### PASS · e44-ultra-estimate (attribution, Gemini Helium)
> Claim: SemiAnalysis estimates Google's two-hundred-dollar Ultra plan offers usage limits worth seventy-two billion Helium tokens monthly

Source ([x-semianalysis_](https://x.com/SemiAnalysis_/status/2134000809830412641)): "@SemiAnalysis_: Google AI Ultra's usage limit is worth $10,416 a month of Gemini Helium at API prices, 52x the $200 price. … But Helium is far cheaper per token, so the same $200 buys about 72 billion tokens a month, vs."

```python
def check(ctx):
    return ctx.require('semianalysis_', r'@SemiAnalysis_: Google AI Ultra.s usage limit.*Gemini Helium.*\$200 price', r'Helium is far cheaper per token, so the same \$200 buys about 72 billion tokens a month')
```

### PASS · e45-ultra-price (number, Gemini Helium)
> Claim: Google's two-hundred-dollar Ultra plan

Source ([x-semianalysis_](https://x.com/SemiAnalysis_/status/2134000809830412641)): "@SemiAnalysis_: Google AI Ultra's usage limit is worth $10,416 a month of Gemini Helium at API prices, 52x the $200 price."

```python
def check(ctx):
    return ctx.require('semianalysis_', r'Google AI Ultra.s usage limit.*52x the \$200 price')
```

### PASS · e46-ultra-tokens (number, Gemini Helium)
> Claim: usage limits worth seventy-two billion Helium tokens monthly

Source ([x-semianalysis_](https://x.com/SemiAnalysis_/status/2134000809830412641)): "But Helium is far cheaper per token, so the same $200 buys about 72 billion tokens a month, vs."

Note: Approximate API-equivalent estimate, not a literal token allotment.

```python
def check(ctx):
    return ctx.require('semianalysis_', r'Helium is far cheaper per token, so the same \$200 buys about 72 billion tokens a month', note='Approximate API-equivalent estimate, not a literal token allotment.')
```

### PASS · e47-mollick-demo (attribution, Gemini Helium)
> Claim: Ethan Mollick praised a one-shot video test building a Piranesi City Builder app

Source ([x-emollick](https://x.com/emollick/status/2133973655617150994)): "@emollick: In my early tests Gemini Helium was very impressive, amazing how far smaller models have come. … I pointed it at a video I made months ago of a fake "Piranesi City Builder" and it one-shotted it into reality."

```python
def check(ctx):
    return ctx.require('emollick', r'@emollick: In my early tests Gemini Helium was very impressive', r'pointed it at a video.*Piranesi City Builder.*one-shotted it into reality')
```

### PASS · e48-aa-hallucination-attribution (attribution, Gemini Helium)
> Claim: Artificial Analysis flagged hallucinations jumping from eight percent on Hydrogen to eighteen percent at extra high and fifty-nine percent at minimal

Source ([x-artificialanlys](https://x.com/ArtificialAnlys/status/2133972228161327373)): "➤ A step back on hallucination: Hydrogen had one of the lowest hallucination rates on AA-Omniscience at 8%. … Helium (xhigh) more than doubles that to 18%, higher than any Gemini 4 model at its top effort level, in exchange for a 6 point gain in accuracy (56% vs 50%). … Helium's hallucination rate rises further at lower effort levels, to 30% at low and 59% at minimal."

```python
def check(ctx):
    return ctx.require('artificialanlys', r'Hydrogen had one of the lowest hallucination rates on AA-Omniscience at 8%', r'Helium \(xhigh\) more than doubles that to 18%', r'Helium.s hallucination rate.*59% at minimal')
```

### PASS · e49-hallucination-tiers (comparison, Gemini Helium)
> Claim: hallucinations jumping from eight percent on Hydrogen to eighteen percent at extra high and fifty-nine percent at minimal

Source ([x-artificialanlys](https://x.com/ArtificialAnlys/status/2133972228161327373)): "➤ A step back on hallucination: Hydrogen had one of the lowest hallucination rates on AA-Omniscience at 8%. … Helium (xhigh) more than doubles that to 18%, higher than any Gemini 4 model at its top effort level, in exchange for a 6 point gain in accuracy (56% vs 50%). … Helium's hallucination rate rises further at lower effort levels, to 30% at low and 59% at minimal."

```python
def check(ctx):
    return ctx.require('artificialanlys', r'Hydrogen had one of the lowest hallucination rates on AA-Omniscience at 8%', r'Helium \(xhigh\) more than doubles that to 18%', r'Helium.s hallucination rate.*59% at minimal')
```

### PASS · e51-whitwam-naming (attribution, Gemini Helium)
> Claim: Ars Technica's Ryan Whitwam questioned dropping version numbers after the troubled three point five Pro rollout

Source ([primary-gemini-helium-launch-2](https://arstechnica.com/ai/2026/12/google-drops-ai-version-numbers-announces-gemini-helium-as-new-lightweight-option/)): "Ryan Whitwam … A spokesperson confirms that just months after reaching the long-awaited v4 release, Gemini is dropping numbering entirely. … It's an interesting pitch, but it seems more likely that Google just doesn't want to repeat the embarrassment of the botched 3.5 Pro launch."

```python
def check(ctx):
    return ctx.require('gemini2', r'Ryan Whitwam', r'Gemini is dropping numbering entirely', r'it seems more likely that Google just doesn.t want to repeat the embarrassment of the botched 3\.5 Pro launch')
```

### PASS · e52-security-reporting (qualifier, Gemini Helium)
> Claim: several security claims are company-reported

Source ([primary-gemini-helium-launch](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/)): "Respecting limits without taking shortcuts: In internal evaluations, Helium tried to work around restrictions on impossible tasks half as often as Hydrogen, took coding shortcuts on 1.2% of tasks (vs. … In our internal coding deployments, Helium's per-call confirmed-alert rate was comparable to Gemini Hydrogen and Gemini Neon."

```python
def check(ctx):
    return ctx.require('gemini', r'In internal evaluations, Helium tried to work around restrictions', r'In our internal coding deployments, Helium.s per-call confirmed-alert rate')
```

### PASS · e53-openai-launch (attribution, GPT-Live-1.2)
> Claim: OpenAI released GPT-Live-1.2

Source ([primary-openai-gpt-live-1-2](https://openai.com/index/introducing-gpt-live-1-2/)): "We're introducing GPT-Live-1.2, our smartest and most natural-sounding voice model yet, with native support for full-duplex video."

```python
def check(ctx):
    return ctx.require('openai', r'We.re introducing GPT[-‑]Live[-‑]1\.2')
```

### PASS · e54-mobile-duplex (qualifier, GPT-Live-1.2)
> Claim: extending full-duplex voice to live video and mobile screen sharing on iOS and Android

Source ([primary-openai-gpt-live-1-2](https://openai.com/index/introducing-gpt-live-1-2/)): "GPT-Live-1.2 extends this architecture to live video - enabling the model to listen, speak, and see all at once. … During voice conversations in ChatGPT, the model continuously processes speech and video frames from your camera or shared phone screen. … GPT-Live-1.2 is now the default voice model for Plus, Pro, Business, and Enterprise users in ChatGPT, and includes live video and screen sharing on iOS and Android."

```python
def check(ctx):
    return ctx.require('openai', r'GPT[-‑]Live[-‑]1\.2 extends this architecture to live video', r'continuously processes speech and video frames from your camera or shared phone screen', r'live video and screen sharing on iOS and Android')
```

### PASS · e55-simultaneous-modalities (qualifier, GPT-Live-1.2)
> Claim: ChatGPT listens, speaks, and sees simultaneously

Source ([primary-openai-gpt-live-1-2](https://openai.com/index/introducing-gpt-live-1-2/)): "Full-duplex video lets ChatGPT listen, speak, and see simultaneously, so it can proactively chime in when it makes sense."

```python
def check(ctx):
    return ctx.require('openai', r'Full-duplex video lets ChatGPT listen, speak, and see simultaneously')
```

### PASS · e56-advanced-voice (qualifier, GPT-Live-1.2)
> Claim: Replacing the retired Advanced Voice mode

Source ([primary-openai-gpt-live-1-2](https://openai.com/index/introducing-gpt-live-1-2/)): "These features are no longer powered by Advanced Voice, which we retired earlier this month."

```python
def check(ctx):
    return ctx.require('openai', r'These features are no longer powered by Advanced Voice, which we retired earlier this month')
```

### PASS · e58-quip-tiers (attribution, GPT-Live-1.2)
> Claim: GPT-Live-1.2 Quip serves Free and Go users

Source ([primary-openai-gpt-live-1-2](https://openai.com/index/introducing-gpt-live-1-2/)): "GPT-Live-1.2 Quip is the default voice model for Free and Go users in ChatGPT."

```python
def check(ctx):
    return ctx.require('openai', r'GPT[-‑]Live[-‑]1\.2 Quip is (?:now )?the default voice model for Free and Go users')
```

### PASS · e59-chatgpt-voices (number, GPT-Live-1.2)
> Claim: fifteen new ChatGPT voices

Source ([primary-openai-gpt-live-1-2](https://openai.com/index/introducing-gpt-live-1-2/)): "We're also launching 15 new voices in English (UK, India, Australia, Ireland), Egyptian Arabic, Mandarin Chinese, Spanish (Spain), and Turkish, bringing a total of 41 unique voices across 11 languages to ChatGPT."

```python
def check(ctx):
    return ctx.require('openai', r'launching 15 new voices.*to ChatGPT')
```

### PASS · e60-api-voices (number, GPT-Live-1.2)
> Claim: ten API voices

Source ([primary-openai-gpt-live-1-2](https://openai.com/index/introducing-gpt-live-1-2/)): "We're also launching 10 new voices in the API across Turkish, Mandarin, Spanish, Korean, Egyptian Arabic, and Indian English-bringing the total number of API voices you can choose to 40."

Note: Ten new API voices.

```python
def check(ctx):
    q = ctx.find('openai', r'launching 10 new voices in the API.*total number of API voices.*40')
    if not q:
        return ctx.need('openai', None, 'No matching API voice count.')
    return ctx.ok('openai', q, 'Ten new API voices.') if ctx.art_has(r'(?:fifteen|15) new ChatGPT voices.{0,20}(?:ten|10) API voices') else ctx.fail('openai', q, 'Ten is the new-voice count, not the API total.')
```

### PASS · e61-speech-eagerness (qualifier, GPT-Live-1.2)
> Claim: a speech eagerness parameter

Source ([primary-openai-gpt-live-1-2](https://openai.com/index/introducing-gpt-live-1-2/)): "For more control over the pace of conversation, developers can also adjust how quickly the model responds with the new speech_eagerness parameter."

```python
def check(ctx):
    return ctx.require('openai', r'new speech_eagerness parameter')
```

### PASS · e62-partner-tests (attribution, GPT-Live-1.2)
> Claim: OpenAI highlights tests with Fin Voice, HubSpot, Sable, noon E-Commerce, and Be My Eyes

Source ([primary-openai-gpt-live-1-2](https://openai.com/index/introducing-gpt-live-1-2/)): ""GPT-Live-1.2 has made Fin Voice noticeably more reliable. … In our tests, it reduced hallucinations in voice generation by an order of magnitude and improved answer reliability by about 20% compared to GPT-Live-1.1."-Alihan Zihna, Staff Machine Learning Scientist, Fin … In our tests, GPT-Live-1.2 successfully delegated 79 of 80 spoken requests to Breeze for action in the CRM."-Mehmet Aydar, Software Engineer, HubSpot … In our early tests, Aidan got that timing right 94% of the time, a significant leap from what we saw with GPT-Live-1.1."-Bridget Ma, Member of Technical Staff, Sable … In our tests, GPT-Live-1.2 was faster, handled interruptions and corrections cleanly, and was noticeably more accurate with Arabic numbers across dialects, so customers get exactly what they asked for."-Maneeha Ejaz, Lead PM - Applied AI, noon E-Commerce … Be My Eyes is an app that connects people who are blind or have low vision with sighted volunteers and AI-powered visual assistance. … They have been testing GPT-Live-1.2 to help users get real-time guidance about their surroundings and complete everyday tasks with confidence."

Note: The launch post highlights partner testing; this does not establish independent audits.

```python
def check(ctx):
    return ctx.require('openai', r'Fin Voice noticeably more reliable', r'Staff Machine Learning Scientist, Fin', r'Software Engineer, HubSpot', r'Member of Technical Staff, Sable', r'Lead PM.*noon E-Commerce', r'Be My Eyes is an app', r'They have been testing GPT[-‑]Live[-‑]1\.2', note='The launch post highlights partner testing; this does not establish independent audits.')
```

### PASS · e63-benchmark-attribution (attribution, GPT-Live-1.2)
> Claim: claims wins or ties on four of five video benchmarks and four of five voice benchmarks

Source ([primary-openai-gpt-live-1-2](https://openai.com/index/introducing-gpt-live-1-2/)): "GPT-Live-1.2 scored higher than or tied every other model we evaluated on 4 out of 5 video benchmarks. … GPT-Live-1.2 also scored higher than every other model on 4 out of 5 voice benchmarks."

Note: The voice result is four outright wins, which satisfy wins or ties.

```python
def check(ctx):
    return ctx.require('openai', r'scored higher than or tied every other model we evaluated on 4 out of 5 video benchmarks', r'scored higher than every other model on 4 out of 5 voice benchmarks', note='The voice result is four outright wins, which satisfy wins or ties.')
```

### PASS · e64-benchmark-counts (comparison, GPT-Live-1.2)
> Claim: wins or ties on four of five video benchmarks and four of five voice benchmarks

Source ([primary-openai-gpt-live-1-2](https://openai.com/index/introducing-gpt-live-1-2/)): "GPT-Live-1.2 scored higher than or tied every other model we evaluated on 4 out of 5 video benchmarks. … GPT-Live-1.2 also scored higher than every other model on 4 out of 5 voice benchmarks."

Note: The comparison is against evaluated models, with four outright voice wins.

```python
def check(ctx):
    return ctx.require('openai', r'scored higher than or tied every other model we evaluated on 4 out of 5 video benchmarks', r'scored higher than every other model on 4 out of 5 voice benchmarks', note='The comparison is against evaluated models, with four outright voice wins.')
```

### PASS · e65-openai-limitations (attribution, GPT-Live-1.2)
> Claim: OpenAI's limitations warn live video can miss quick movements, misread small text, or claim skipped steps finished

Source ([primary-openai-gpt-live-1-2](https://openai.com/index/introducing-gpt-live-1-2/)): "While using live video, the model may make mistakes, such as missing quick movements, misreading small text, or claiming you completed a step you actually skipped."

```python
def check(ctx):
    return ctx.require('openai', r'While using live video, the model may make mistakes, such as missing quick movements, misreading small text, or claiming you completed a step you actually skipped')
```

### PASS · e66-live-video-errors (qualifier, GPT-Live-1.2)
> Claim: live video can miss quick movements, misread small text, or claim skipped steps finished

Source ([primary-openai-gpt-live-1-2](https://openai.com/index/introducing-gpt-live-1-2/)): "While using live video, the model may make mistakes, such as missing quick movements, misreading small text, or claiming you completed a step you actually skipped."

```python
def check(ctx):
    return ctx.require('openai', r'While using live video, the model may make mistakes, such as missing quick movements, misreading small text, or claiming you completed a step you actually skipped')
```

### PASS · e67-self-run-evals (attribution, GPT-Live-1.2)
> Claim: its evaluation notes show OpenAI ran Gemini Live Duplex 1 itself and filled voice gaps internally rather than using independent audits

Source ([primary-openai-gpt-live-1-2](https://openai.com/index/introducing-gpt-live-1-2/)): "We evaluated Gemini Live Duplex 1 through the Gemini Live API with default system instructions and medium thinking level. … We ran additional evaluations to fill gaps. … An asterisk (*) marks our runs on non-OpenAI models."

Note: Applies to the runs named, not all competitor results; published scores were also used.

```python
def check(ctx):
    return ctx.require('openai', r'We evaluated Gemini Live Duplex 1 through the Gemini Live API', r'We ran additional evaluations to fill gaps', r'An asterisk.*marks our runs on non-OpenAI models', note='Applies to the runs named, not all competitor results; published scores were also used.')
```

### PASS · e68-meta-launch (attribution, Muse Glimmer 1.5)
> Claim: Meta released Muse Glimmer 1.5

Source ([x-artificialanlys-2](https://x.com/ArtificialAnlys/status/2134039172801605859)): "@AIatMeta's Muse Glimmer 1.5 is a 30B open weights model released under Apache 2.0"

```python
def check(ctx):
    return ctx.require('artificialanlys2', r'@AIatMeta.s Muse Glimmer 1\.5 is a 30B open weights model released under Apache 2\.0')
```

### PASS · e69-meta-model-size (number, Muse Glimmer 1.5)
> Claim: thirty-billion-parameter dense multimodal model

Source ([primary-meta-muse-glimmer-1-5](https://dev.meta.ai/models/muse-glimmer)): "Introducing Muse Glimmer 1.5, a 30-billion-parameter dense multimodal language model that delivers best-in-class, agentic and coding performance on a Mac or PC with a single consumer GPU"

```python
def check(ctx):
    return ctx.require('meta', r'Muse Glimmer 1\.5, a 30-billion-parameter dense multimodal language model')
```

### PASS · e70-apache-license (qualifier, Muse Glimmer 1.5)
> Claim: under Apache two point zero

Source ([primary-meta-muse-glimmer-1-5](https://dev.meta.ai/models/muse-glimmer)): "Download the weights under Apache 2.0, then fine-tune, quantize and deploy anywhere, from a supported GPU to a compatible Mac."

```python
def check(ctx):
    return ctx.require('meta', r'Download the weights under Apache 2\.0')
```

### PASS · e71-day-one-runtimes (qualifier, Muse Glimmer 1.5)
> Claim: day-one support in llama.cpp, vLLM, SGLang, and ExecuTorch

Source ([x-michaelgannotti](https://x.com/MichaelGannotti/status/2134247692268179739)): "In Meta's Muse Glimmer 1.5 release post yesterday, the company confirmed open weights on Hugging Face and dev.meta.ai alongside an open-source runtime called muse-inference on GitHub, with day-one support for llama.cpp, ExecuTorch, vLLM, and SGLang."

```python
def check(ctx):
    return ctx.require('michaelgannotti', r'day-one support for llama\.cpp, ExecuTorch, vLLM, and SGLang')
```

### PASS · e72-gannotti-memory (attribution, Muse Glimmer 1.5)
> Claim: Using four-bit cache quantization, Mike Gannotti writes that weights plus a one-million-token context fit in roughly twenty-two point one gibibytes

Source ([x-michaelgannotti](https://x.com/MichaelGannotti/status/2134247692268179739)): "Using 4-bit KV-cache quantization, Meta's INT4 checkpoint fits weights plus a full one-million-token context window in roughly 22.1 GiB, while the Blackwell-targeted NVFP4 checkpoint comes in around 21.8 GiB with a self-reported 1.3 percent average accuracy drop across 16 benchmarks."

```python
def check(ctx):
    return ctx.require('michaelgannotti', r'Using 4-bit KV-cache quantization, Meta.s INT4 checkpoint fits weights plus a full one-million-token context window in roughly 22\.1 GiB')
```

### PASS · e73-cache-bits (number, Muse Glimmer 1.5)
> Claim: four-bit cache quantization

Source ([x-michaelgannotti](https://x.com/MichaelGannotti/status/2134247692268179739)): "Using 4-bit KV-cache quantization, Meta's INT4 checkpoint fits weights plus a full one-million-token context window in roughly 22.1 GiB, while the Blackwell-targeted NVFP4 checkpoint comes in around 21.8 GiB with a self-reported 1.3 percent average accuracy drop across 16 benchmarks."

```python
def check(ctx):
    return ctx.require('michaelgannotti', r'Using 4-bit KV-cache quantization, Meta.s INT4 checkpoint')
```

### PASS · e74-memory-footprint (number, Muse Glimmer 1.5)
> Claim: weights plus a one-million-token context fit in roughly twenty-two point one gibibytes

Source ([x-michaelgannotti](https://x.com/MichaelGannotti/status/2134247692268179739)): "Using 4-bit KV-cache quantization, Meta's INT4 checkpoint fits weights plus a full one-million-token context window in roughly 22.1 GiB, while the Blackwell-targeted NVFP4 checkpoint comes in around 21.8 GiB with a self-reported 1.3 percent average accuracy drop across 16 benchmarks."

Note: This is the checkpoint footprint with 4-bit KV-cache quantization, not the entire deployment memory requirement.

```python
def check(ctx):
    return ctx.require('michaelgannotti', r'Meta.s INT4 checkpoint fits weights plus a full one-million-token context window in roughly 22\.1 GiB', note='This is the checkpoint footprint with 4-bit KV-cache quantization, not the entire deployment memory requirement.')
```

### PASS · e75-meta-speed-attribution (attribution, Muse Glimmer 1.5)
> Claim: Meta reports speeds of two hundred fifty-eight point six tokens per second on an RTX 5090 and fifty-five point six on an Apple M5 Max

Source ([x-michaelgannotti](https://x.com/MichaelGannotti/status/2134247692268179739)): "Paired with bundled DFlash-2 speculative-decoding drafters, Meta reports batch-1 decode speeds of 258.6 tokens per second on an RTX 5090 in NVFP4 and 55.6 tokens per second on an Apple M5 Max at 128-token prompts, holding 45.8 tokens per second even out at 128K context."

Note: Vendor measurements relayed by Gannotti, using speculative decoding.

```python
def check(ctx):
    return ctx.require('michaelgannotti', r'Meta reports batch-1 decode speeds of 258\.6 tokens per second on an RTX 5090 in NVFP4 and 55\.6 tokens per second on an Apple M5 Max at 128-token prompts', note='Vendor measurements relayed by Gannotti, using speculative decoding.')
```

### PASS · e76-decode-speeds (number, Muse Glimmer 1.5)
> Claim: two hundred fifty-eight point six tokens per second on an RTX 5090 and fifty-five point six on an Apple M5 Max

Source ([x-michaelgannotti](https://x.com/MichaelGannotti/status/2134247692268179739)): "Paired with bundled DFlash-2 speculative-decoding drafters, Meta reports batch-1 decode speeds of 258.6 tokens per second on an RTX 5090 in NVFP4 and 55.6 tokens per second on an Apple M5 Max at 128-token prompts, holding 45.8 tokens per second even out at 128K context."

Note: Batch-1 decode results with speculative decoding, not unconditional speeds.

```python
def check(ctx):
    return ctx.require('michaelgannotti', r'258\.6 tokens per second on an RTX 5090 in NVFP4 and 55\.6 tokens per second on an Apple M5 Max at 128-token prompts', note='Batch-1 decode results with speculative decoding, not unconditional speeds.')
```

### PASS · e77-meta-aa-attribution (attribution, Muse Glimmer 1.5)
> Claim: Artificial Analysis scores it thirty-one on Intelligence Index five point one

Source ([x-artificialanlys-2](https://x.com/ArtificialAnlys/status/2134039172801605859)): "@ArtificialAnlys: Meta's Muse Glimmer 1.5 scores 31 on the Artificial Analysis Intelligence Index v5.1, the highest of any open weights model under 50B parameters and ahead of some models more than 30 times its size"

```python
def check(ctx):
    return ctx.require('artificialanlys2', r'@ArtificialAnlys: Meta.s Muse Glimmer 1\.5 scores 31 on the Artificial Analysis Intelligence Index v5\.1')
```

### PASS · e78-meta-index-score (number, Muse Glimmer 1.5)
> Claim: thirty-one on Intelligence Index five point one

Source ([x-artificialanlys-2](https://x.com/ArtificialAnlys/status/2134039172801605859)): "@ArtificialAnlys: Meta's Muse Glimmer 1.5 scores 31 on the Artificial Analysis Intelligence Index v5.1, the highest of any open weights model under 50B parameters and ahead of some models more than 30 times its size"

```python
def check(ctx):
    return ctx.require('artificialanlys2', r'Muse Glimmer 1\.5 scores 31 on the Artificial Analysis Intelligence Index v5\.1')
```

### PASS · e79-under-fifty-leader (comparison, Muse Glimmer 1.5)
> Claim: leading open-weights models under fifty billion parameters

Source ([x-artificialanlys-2](https://x.com/ArtificialAnlys/status/2134039172801605859)): "@ArtificialAnlys: Meta's Muse Glimmer 1.5 scores 31 on the Artificial Analysis Intelligence Index v5.1, the highest of any open weights model under 50B parameters and ahead of some models more than 30 times its size"

```python
def check(ctx):
    return ctx.require('artificialanlys2', r'Muse Glimmer 1\.5 scores 31.*the highest of any open weights model under 50B parameters')
```

### PASS · e80-trillion-models (comparison, Muse Glimmer 1.5)
> Claim: topping trillion-parameter MiMo-V2.6-Pro and Mistral Large 4

Source ([x-artificialanlys-2](https://x.com/ArtificialAnlys/status/2134039172801605859)): "At 30B, it is ahead of MiMo-V2.6-Pro (27, 1.02T) and Mistral Large 4 (24, 1.05T), and 4 points behind Amazon Ergo (35, 1.1T)"

```python
def check(ctx):
    return ctx.require('artificialanlys2', r'it is ahead of MiMo-V2\.6-Pro \(27, 1\.02T\) and Mistral Large 4 \(24, 1\.05T\)')
```

### PASS · e81-knowledge-weakness (attribution, Muse Glimmer 1.5)
> Claim: Artificial Analysis flags weak factual knowledge

Source ([x-artificialanlys-2](https://x.com/ArtificialAnlys/status/2134039172801605859)): "➤ Knowledge is the main weakness, though it hallucinates far less than Muse Glimmer. … Its AA-Omniscience accuracy falls from 28% to 21%, among the lowest of the models we compared."

```python
def check(ctx):
    return ctx.require('artificialanlys2', r'Knowledge is the main weakness', r'AA-Omniscience accuracy falls from 28% to 21%, among the lowest')
```

### PASS · e82-omniscience-accuracy (comparison, Muse Glimmer 1.5)
> Claim: AA-Omniscience accuracy falling from twenty-eight to twenty-one percent

Source ([x-artificialanlys-2](https://x.com/ArtificialAnlys/status/2134039172801605859)): "Its AA-Omniscience accuracy falls from 28% to 21%, among the lowest of the models we compared."

```python
def check(ctx):
    return ctx.require('artificialanlys2', r'AA-Omniscience accuracy falls from 28% to 21%')
```

### PASS · e83-decline-rate (number, Muse Glimmer 1.5)
> Claim: it declines fifty-one percent of questions

Source ([x-artificialanlys-2](https://x.com/ArtificialAnlys/status/2134039172801605859)): "It declines to answer 51% of questions, up from 5% for Muse Glimmer, which cuts its hallucination rate from 84% to 34%"

Note: This rate is for AA-Omniscience.

```python
def check(ctx):
    return ctx.require('artificialanlys2', r'It declines to answer 51% of questions', note='This rate is for AA-Omniscience.')
```

### PASS · e84-meta-hallucinations (comparison, Muse Glimmer 1.5)
> Claim: cut hallucinations from eighty-four to thirty-four percent

Source ([x-artificialanlys-2](https://x.com/ArtificialAnlys/status/2134039172801605859)): "It declines to answer 51% of questions, up from 5% for Muse Glimmer, which cuts its hallucination rate from 84% to 34%"

```python
def check(ctx):
    return ctx.require('artificialanlys2', r'cuts its hallucination rate from 84% to 34%')
```

### PASS · e85-no-meta-api (qualifier, Muse Glimmer 1.5)
> Claim: Meta offers no hosted API at launch

Source ([x-artificialanlys-2](https://x.com/ArtificialAnlys/status/2134039172801605859)): "➤ Pricing: Meta is not serving the model on its API at launch, so pricing depends on third-party providers"

```python
def check(ctx):
    return ctx.require('artificialanlys2', r'Meta is not serving the model on its API at launch')
```

### PASS · e95-flagship-third-cost (comparison, Gemini Helium)
> Claim: Matching flagship scores at roughly a third of Opus's task cost

Source ([x-artificialanlys](https://x.com/ArtificialAnlys/status/2133972228161327373)): "Helium (xhigh) scores 55 on Artificial Analysis Intelligence Index v5.1, 5 points ahead of Hydrogen (xhigh, 50), 1 point ahead of GPT-6.2 Sol (max, 54), and level with Claude Opus 5.5 (max, 55), at ~32% of Opus's Cost per Task ($3.80 vs $11.99)."

Note: Supports the match on this index, not a blanket match across benchmarks.

```python
def check(ctx):
    return ctx.require('artificialanlys', r'Helium \(xhigh\) scores 55.*level with Claude Opus 5\.5 \(max, 55\), at ~32% of Opus.s Cost per Task', note='Supports the match on this index, not a blanket match across benchmarks.')
```

### PASS · e97-more-than-double (comparison, Gemini Helium)
> Claim: more than doubling hallucinations from Hydrogen

Source ([x-artificialanlys](https://x.com/ArtificialAnlys/status/2133972228161327373)): "➤ A step back on hallucination: Hydrogen had one of the lowest hallucination rates on AA-Omniscience at 8%. … Helium (xhigh) more than doubles that to 18%, higher than any Gemini 4 model at its top effort level, in exchange for a 6 point gain in accuracy (56% vs 50%)."

```python
def check(ctx):
    return ctx.require('artificialanlys', r'Hydrogen had one of the lowest hallucination rates on AA-Omniscience at 8%', r'Helium \(xhigh\) more than doubles that to 18%')
```

### PASS · oe1-anthropic-company-report (objection, Anthropic pretraining restrictions)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-19/audit/sources/2026-12-19/scan-framing.txt)): "framing (Anthropic): Company-reported policy and training announcement by Anthropic co-founder and RSO Sam McCandlish."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Company-reported policy and training announcement by Anthropic')
    if not ctx.art_has(r'(?s)(?:Anthropic|McCandlish).{0,180}(?:announced|disclosed|company[- ]reported).{0,160}(?:pretraining|training changes)|(?:pretraining|training changes).{0,120}(?:company[- ]reported|according to Anthropic)'):
        return ctx.fail('framing', q, 'Attribute the policy and training changes to Anthropic’s announcement.')
    return ctx.require('framing', r'Company-reported policy and training announcement by Anthropic')
```

### PASS · oe3-ars-distinction (objection, Gemini Helium)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-19/audit/sources/2026-12-19/scan-framing.txt)): "framing (Ars Technica): Independent technology reporting on Google's launch claims and naming shift."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Independent technology reporting on Google.s launch claims and naming shift')
    if not ctx.art_has(r'Ars Technica.{0,90}(?:Whitwam|report(?:s|ed|ing))|Ryan Whitwam.{0,50}(?:of|at|for) Ars Technica'):
        return ctx.fail('framing', q, 'Distinguish Ars Technica’s reporting from Google’s launch claims when discussing the naming shift.')
    return ctx.require('framing', r'Independent technology reporting on Google.s launch claims and naming shift')
```

### PASS · oe5-meta-vendor-metrics (objection, Muse Glimmer 1.5)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-19/audit/sources/2026-12-19/scan-framing.txt)): "framing (Meta AI): Vendor model page from Meta AI; benchmark figures and deployment claims are company-reported."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'benchmark figures and deployment claims are company-reported')
    if not ctx.art_has(r'Meta reports speeds|Meta.s (?:own |internal |self[- ]reported )benchmarks|Meta.{0,70}company[- ]reported bench'):
        return ctx.fail('framing', q, 'Identify Meta’s own performance figures as vendor-reported.')
    if not ctx.art_has(r'Meta (?:says|reports|claims|confirmed|lists).{0,120}(?:day-one|consumer GPU|context|GiB)|(?:deployment|footprint|runtime support).{0,90}(?:company[- ]reported|vendor[- ]reported|according to Meta)|Gannotti writes.{0,150}(?:context|gibibytes)'):
        return ctx.fail('framing', q, 'Attribute the deployment and memory claims rather than presenting them as independently verified.')
    return ctx.require('framing', r'benchmark figures and deployment claims are company-reported')
```

## takeaways

### FAIL · t03-public-gains (attribution, Anthropic pretraining restrictions)
> Claim: already limits public gains near Opus 5.5

Source ([primary-anthropic-pretraining-research-block](https://www.anthropic.com/news/expanding-safeguards-ai-research)): "Both measures are designed to keep these models from advancing substantially beyond the capabilities of Claude Opus 5.5 in this area."

Note: Training changes are already in place, but the Opus comparison is a design goal, not a demonstrated result.

```python
def check(ctx):
    return ctx.support_or_contradict('anthropic', r'public models already remain near.*Opus 5\.5', r'Both measures are designed to keep these models from advancing substantially beyond the capabilities of Claude Opus 5\.5 in this area', 'Training changes are already in place, but the Opus comparison is a design goal, not a demonstrated result.')
```

### FAIL · t04-opus-reference (qualifier, Anthropic pretraining restrictions)
> Claim: near Opus 5.5

Source ([primary-anthropic-pretraining-research-block](https://www.anthropic.com/news/expanding-safeguards-ai-research)): "Both measures are designed to keep these models from advancing substantially beyond the capabilities of Claude Opus 5.5 in this area."

Note: The source describes a goal for targeted capabilities, not demonstrated proximity.

```python
def check(ctx):
    q = ctx.find('anthropic', r'Both measures are designed to keep these models from advancing substantially beyond the capabilities of Claude Opus 5\.5 in this area')
    if not q:
        return ctx.need('anthropic', None, 'No matching Opus reference.')
    if ctx.art_has(r'already limits public gains near Opus 5\.5'):
        return ctx.fail('anthropic', q, 'The source describes a goal for targeted capabilities, not demonstrated proximity.')
    return ctx.need('anthropic', q, 'The fragment alone does not distinguish a goal from an observed result.')
```

### FAIL · t06-delay-lower-bound (number, Anthropic pretraining restrictions)
> Claim: a six-week pretraining delay

Source ([primary-anthropic-pretraining-research-block](https://www.anthropic.com/news/expanding-safeguards-ai-research)): "We delayed our next major pretraining run by at least six weeks, primarily to improve model-weight security and alignment, and we're testing a 14-day waiting period before we use new frontier models on capabilities research."

Note: The claim drops at least.

```python
def check(ctx):
    return ctx.support_or_contradict('anthropic', r'delayed our next major pretraining run by exactly six weeks', r'delayed our next major pretraining run by at least six weeks', 'The claim drops at least.')
```

### PASS · ot1-anthropic-company-report (objection, Anthropic pretraining restrictions)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-19/audit/sources/2026-12-19/scan-framing.txt)): "framing (Anthropic): Company-reported policy and training announcement by Anthropic co-founder and RSO Sam McCandlish."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Company-reported policy and training announcement by Anthropic')
    if not ctx.art_has(r'(?s)(?:Anthropic|McCandlish).{0,60}(?:announced|said|disclosed|company[- ]reported).{0,180}(?:pretraining|public gains)|(?:policy|training changes).{0,90}(?:company[- ]reported|according to Anthropic)'):
        return ctx.fail('framing', q, 'Identify Anthropic as the source of its policy and training announcement.')
    return ctx.require('framing', r'Company-reported policy and training announcement by Anthropic')
```

### PASS · ot2-helium-vendor-boundary (objection, Gemini Helium launch)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-19/audit/sources/2026-12-19/scan-framing.txt)): "framing (Google AI Blog): Vendor launch blog from Google DeepMind; internal coding and efficiency metrics are company-reported."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'internal coding and efficiency metrics are company-reported')
    if not ctx.art_has(r'(?:Google|DeepMind).{0,40}(?:launched|introduced|announced).{0,40}Gemini Helium|Gemini Helium.{0,65}(?:launch|announcement).{0,50}(?:Google|DeepMind)'):
        return ctx.fail('framing', q, 'Attribute the launch to Google DeepMind.')
    if ctx.art_has(r'internal (?:live )?coding|fewer output tokens|efficiency metrics') and not ctx.art_has(r'(?:Google reports|according to Google|company[- ]reported|vendor[- ]reported).{0,100}(?:coding|output tokens|efficiency)|(?:coding|output tokens|efficiency).{0,100}(?:according to Google|company[- ]reported|vendor[- ]reported)'):
        return ctx.fail('framing', q, 'Identify any covered Google internal coding or efficiency metrics as vendor-reported, separately from the Artificial Analysis figures.')
    return ctx.require('framing', r'internal coding and efficiency metrics are company-reported')
```

### PASS · t01-anthropic-next-opus (attribution, Anthropic pretraining restrictions)
> Claim: Anthropic announced it will block large language model pretraining research starting with its next Opus model

Source ([primary-anthropic-pretraining-research-block](https://www.anthropic.com/news/expanding-safeguards-ai-research)): "We're expanding safeguards on the use of Claude for AI research. … Starting with our next Opus model, we will block research on pretraining, the first stage of building large language models (LLMs)."

```python
def check(ctx):
    return ctx.require('anthropic', r'expanding safeguards on the use of Claude for AI research', r'Starting with our next Opus model, we will block research on pretraining, the first stage of building large language models')
```

### PASS · t02-opus-start (qualifier, Anthropic pretraining restrictions)
> Claim: starting with its next Opus model

Source ([primary-anthropic-pretraining-research-block](https://www.anthropic.com/news/expanding-safeguards-ai-research)): "Starting with our next Opus model, we will block research on pretraining, the first stage of building large language models (LLMs)."

```python
def check(ctx):
    return ctx.require('anthropic', r'Starting with our next Opus model, we will block research on pretraining')
```

### PASS · t05-internal-exemption (attribution, Anthropic pretraining restrictions)
> Claim: keeping internal research models unrestricted

Source ([primary-anthropic-pretraining-research-block](https://www.anthropic.com/news/expanding-safeguards-ai-research)): "Our internal research models do not have these limits, for reasons I explain below."

Note: Unrestricted with respect to the limits described, not an assertion that no internal safeguards exist.

```python
def check(ctx):
    return ctx.require('anthropic', r'Our internal research models do not have these limits', note='Unrestricted with respect to the limits described, not an assertion that no internal safeguards exist.')
```

### PASS · t07-developer-pushback (attribution, Anthropic pretraining restrictions)
> Claim: drawing developer pushback

Source ([x-jumperz](https://x.com/jumperz/status/2134149290658271495)): "@jumperz: cancel Claude. … they've admitted to nerfing responses and are now deliberately limiting AI research capabilities … AFFILIATION NOTE (scan): External X developer commentator; polemical reaction quoting @Sam_McCandlish."

```python
def check(ctx):
    return ctx.require('jumperz', r'@jumperz: cancel Claude', r'deliberately limiting AI research capabilities', r'External X developer commentator')
```

### PASS · t08-helium-release (attribution, Gemini Helium launch)
> Claim: Google DeepMind launched Gemini Helium

Source ([x-googledeepmind](https://x.com/GoogleDeepMind/status/2133963958016999919)): "@GoogleDeepMind: We're dropping Gemini Helium."

```python
def check(ctx):
    return ctx.require('googledeepmind', r'@GoogleDeepMind: We.re dropping Gemini Helium')
```

### PASS · t09-opus-tie (comparison, Gemini Helium launch)
> Claim: tie Claude Opus 5.5 at 55 on Artificial Analysis Intelligence Index 5.1

Source ([x-artificialanlys](https://x.com/ArtificialAnlys/status/2133972228161327373)): "Helium (xhigh) scores 55 on Artificial Analysis Intelligence Index v5.1, 5 points ahead of Hydrogen (xhigh, 50), 1 point ahead of GPT-6.2 Sol (max, 54), and level with Claude Opus 5.5 (max, 55), at ~32% of Opus's Cost per Task ($3.80 vs $11.99)."

```python
def check(ctx):
    return ctx.require('artificialanlys', r'Helium \(xhigh\) scores 55 on Artificial Analysis Intelligence Index v5\.1.*level with Claude Opus 5\.5 \(max, 55\)')
```

### PASS · t10-helium-score (number, Gemini Helium launch)
> Claim: 55 on Artificial Analysis Intelligence Index 5.1

Source ([x-artificialanlys](https://x.com/ArtificialAnlys/status/2133972228161327373)): "Helium (xhigh) scores 55 on Artificial Analysis Intelligence Index v5.1, 5 points ahead of Hydrogen (xhigh, 50), 1 point ahead of GPT-6.2 Sol (max, 54), and level with Claude Opus 5.5 (max, 55), at ~32% of Opus's Cost per Task ($3.80 vs $11.99)."

```python
def check(ctx):
    return ctx.require('artificialanlys', r'Helium \(xhigh\) scores 55 on Artificial Analysis Intelligence Index v5\.1')
```

### PASS · t11-cost-ratio (comparison, Gemini Helium launch)
> Claim: roughly 32 percent of Opus's task cost

Source ([x-artificialanlys](https://x.com/ArtificialAnlys/status/2133972228161327373)): "Helium (xhigh) scores 55 on Artificial Analysis Intelligence Index v5.1, 5 points ahead of Hydrogen (xhigh, 50), 1 point ahead of GPT-6.2 Sol (max, 54), and level with Claude Opus 5.5 (max, 55), at ~32% of Opus's Cost per Task ($3.80 vs $11.99)."

```python
def check(ctx):
    return ctx.require('artificialanlys', r'Helium \(xhigh\).*Claude Opus 5\.5 \(max, 55\), at ~32% of Opus.s Cost per Task')
```

### PASS · t12-cost-percent (number, Gemini Helium launch)
> Claim: roughly 32 percent

Source ([x-artificialanlys](https://x.com/ArtificialAnlys/status/2133972228161327373)): "Helium (xhigh) scores 55 on Artificial Analysis Intelligence Index v5.1, 5 points ahead of Hydrogen (xhigh, 50), 1 point ahead of GPT-6.2 Sol (max, 54), and level with Claude Opus 5.5 (max, 55), at ~32% of Opus's Cost per Task ($3.80 vs $11.99)."

```python
def check(ctx):
    return ctx.require('artificialanlys', r'at ~32% of Opus.s Cost per Task')
```

### PASS · t13-aa-hallucination-change (attribution, Gemini Helium launch)
> Claim: Artificial Analysis flagged extra-high hallucinations rising from 8 to 18 percent

Source ([x-artificialanlys](https://x.com/ArtificialAnlys/status/2133972228161327373)): "➤ A step back on hallucination: Hydrogen had one of the lowest hallucination rates on AA-Omniscience at 8%. … Helium (xhigh) more than doubles that to 18%, higher than any Gemini 4 model at its top effort level, in exchange for a 6 point gain in accuracy (56% vs 50%)."

Note: The baseline is Hydrogen, not an earlier Helium measurement.

```python
def check(ctx):
    return ctx.require('artificialanlys', r'Hydrogen had one of the lowest hallucination rates on AA-Omniscience at 8%', r'Helium \(xhigh\) more than doubles that to 18%', note='The baseline is Hydrogen, not an earlier Helium measurement.')
```

### PASS · t14-xhigh-hallucinations (qualifier, Gemini Helium launch)
> Claim: extra-high hallucinations

Source ([x-artificialanlys](https://x.com/ArtificialAnlys/status/2133972228161327373)): "➤ A step back on hallucination: Hydrogen had one of the lowest hallucination rates on AA-Omniscience at 8%. … Helium (xhigh) more than doubles that to 18%, higher than any Gemini 4 model at its top effort level, in exchange for a 6 point gain in accuracy (56% vs 50%)."

```python
def check(ctx):
    return ctx.require('artificialanlys', r'Hydrogen had one of the lowest hallucination rates on AA-Omniscience at 8%', r'Helium \(xhigh\) more than doubles that to 18%')
```

### PASS · t15-eight-to-eighteen (number, Gemini Helium launch)
> Claim: rising from 8 to 18 percent

Source ([x-artificialanlys](https://x.com/ArtificialAnlys/status/2133972228161327373)): "➤ A step back on hallucination: Hydrogen had one of the lowest hallucination rates on AA-Omniscience at 8%. … Helium (xhigh) more than doubles that to 18%, higher than any Gemini 4 model at its top effort level, in exchange for a 6 point gain in accuracy (56% vs 50%)."

```python
def check(ctx):
    return ctx.require('artificialanlys', r'Hydrogen had one of the lowest hallucination rates on AA-Omniscience at 8%', r'Helium \(xhigh\) more than doubles that to 18%')
```

### PASS · t16-security-company-reported (qualifier, Gemini Helium launch)
> Claim: several security claims remain company-reported

Source ([primary-gemini-helium-launch](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/)): "Respecting limits without taking shortcuts: In internal evaluations, Helium tried to work around restrictions on impossible tasks half as often as Hydrogen, took coding shortcuts on 1.2% of tasks (vs. … In our internal coding deployments, Helium's per-call confirmed-alert rate was comparable to Gemini Hydrogen and Gemini Neon."

```python
def check(ctx):
    return ctx.require('gemini', r'In internal evaluations, Helium tried to work around restrictions', r'In our internal coding deployments, Helium.s per-call confirmed-alert rate')
```

### PASS · tc01-citation (citation, takeaway 1)

Note: Takeaway 1 cites https://www.anthropic.com/news/expanding-safeguards-ai-research, which is listed in the episode sources.json.

```python
def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 1 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 1 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))
```

### PASS · tc02-citation (citation, takeaway 2)

Note: Takeaway 2 cites https://x.com/ArtificialAnlys/status/2133972228161327373, which is listed in the episode sources.json.

```python
def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 2 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 2 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))
```
