# Executable audit, Daily State of AI 2026-12-25

Each claim is tested by a deterministic Python check against snapshotted source texts and X posts. PASS = the source sentence quoted supports the claim; FAIL = the source contradicts it or a required caveat is missing; NEEDS-HUMAN = opinion or not decidable by string/number match.

| artifact | PASS | FAIL | NEEDS-HUMAN | ERROR |
|---|---|---|---|---|
| episode | 119 | 9 | 64 | 0 |
| takeaways | 14 | 9 | 0 | 0 |

## Sources
- `primary-gemini4-medicine`: [Capabilities of Gemini 4 in Medicine — Partner Case Studies](https://arxiv.org/html/2612.38225) (sha256 83a18cf05b4b…)
- `x-jeffdean`: [X post by @JeffDean (Jeff Dean)](https://x.com/JeffDean/status/2136253509662101849) (sha256 71f7c921b9e7…)
- `x-kimmonismus`: [X post by @kimmonismus (Chubby♨️)](https://x.com/kimmonismus/status/2136210189905023273) (sha256 4363bff6de2f…)
- `primary-anthropic-crypto-notes`: [Anthropic Posts 222 Claude-Authored Crypto Notes to GitHub](https://aiweekly.co/alerts/anthropic-dumps-222-cryptography-research-notes-on-github-claims-proofs-of) (sha256 6b816fae093a…)
- `x-amy787`: [X post by @Amy787 (Amy)](https://x.com/Amy787/status/2136341533653909588) (sha256 46deac2cb55e…)
- `primary-openai-rsi-oeci`: [OpenAI says its agents now finish nearly half of 2 to 4-hour research tasks](https://thenextweb.com/news/openai-research-agents-46-percent-tasks-2400-a-day-jagged-frontier) (sha256 9b1f3730023e…)
- `x-deredleritt3r`: [X post by @deredleritt3r (prinz)](https://x.com/deredleritt3r/status/2136184914081206324) (sha256 22406e9b085b…)
- `x-ramez`: [X post by @ramez (Ramez Naam)](https://x.com/ramez/status/2136122206895718891) (sha256 2aeece32b6ca…)
- `primary-nvidia-frontier-model`: [Jensen Huang says Nvidia will now be a frontier AI model company](https://vectorwire.ai/article/jensen-huang-says-nvidia-will-now-be-a-frontier-ai-model-company-9abdda) (sha256 c4dc3c1e5f3b…)
- `x-three_cube`: [X post by @three_cube (OccupytheWeb)](https://x.com/three_cube/status/2136223618300551659) (sha256 9a0cb2989794…)
- `scan-framing`: [Morning X-first scan: verification framing per story](https://www.signalandnoise.email/content/daily-state/2026-12-25/audit/sources/2026-12-25/scan-framing.txt) (sha256 5ff6c7a8a3ee…)
- `primary-gemini4-medicine-abs`: [Capabilities of Gemini 4 in Medicine](https://arxiv.org/abs/2612.38225) (sha256 5e696b0d610c…)
- `primary-anthropic-crypto-notes-github`: [anthropics/crypto-notes README](https://github.com/anthropics/crypto-notes) (sha256 dc917b44fd8c…)
- `primary-openai-rsi-oeci-dealroom`: [OpenAI reports 22-point capability jump in 2026, citing seven hidden models](https://dealroom.co/news/184877-openai-reports-22-point-capability-jump-in-2026-citing-seven-hidden-mode/) (sha256 280862849109…)
- `x-ramez-2697`: [X post by @ramez (Ramez Naam)](https://x.com/ramez/status/2136107176129122697) (sha256 9075d97788b0…)
- `x-ramez-7746`: [X post by @ramez (Ramez Naam)](https://x.com/ramez/status/2136131238066847746) (sha256 0964cd1a56f4…)

## episode

### FAIL · e164-climb-precision (number, OpenAI capability index)
> Claim: a twenty-two-point climb

Source ([primary-openai-rsi-oeci-dealroom](https://dealroom.co/news/184877-openai-reports-22-point-capability-jump-in-2026-citing-seven-hidden-mode/)): "On that basis, its highest score rose about 22 points in 2026, after gaining roughly 9 points in 2025."

Note: The source qualifies the figure as approximate.

```python
def check(ctx):
    q = ctx.find('openai2', r'its highest score rose about 22 points in 2026')
    return ctx.fail('openai2', q, 'The source qualifies the figure as approximate.') if q else ctx.need('openai2', None, 'Need the reported climb.')
```

### FAIL · e17-chubby-summary (attribution, DeepMind medical preprint)
> Claim: commentator Chubby noted Gemini four led ten of twelve suites, spotted a likely causal variant in an unsolved newborn genome, and caught twenty-three of thirty planted prescription errors, arguing Google leads comfortably

Source ([x-kimmonismus](https://x.com/kimmonismus/status/2136210189905023273)): "Gemini 4 topped 10 of 12 medical benchmarks and identified a potentially diagnostic genetic variant in a newborn whose case had remained unsolved."

Note: Potentially diagnostic is weaker than likely causal; the paraphrase strengthens the attributed claim.

```python
def check(ctx):
    q = ctx.find('kimmonismus', r'topped 10 of 12 medical benchmarks and identified a potentially diagnostic genetic variant in a newborn whose case had remained unsolved')
    return ctx.fail('kimmonismus', q, 'Potentially diagnostic is weaker than likely causal; the paraphrase strengthens the attributed claim.') if q else ctx.need('kimmonismus', None, 'Check the wording of the variant claim.')
```

### FAIL · e20-causal-variant (attribution, DeepMind medical preprint)
> Claim: spotted a likely causal variant in an unsolved newborn genome

Source ([x-kimmonismus](https://x.com/kimmonismus/status/2136210189905023273)): "Gemini 4 topped 10 of 12 medical benchmarks and identified a potentially diagnostic genetic variant in a newborn whose case had remained unsolved."

Note: The attributed post says potentially diagnostic, not likely causal.

```python
def check(ctx):
    q = ctx.find('kimmonismus', r'potentially diagnostic genetic variant in a newborn whose case had remained unsolved')
    return ctx.fail('kimmonismus', q, 'The attributed post says potentially diagnostic, not likely causal.') if q else ctx.need('kimmonismus', None, 'Need the exact attributed wording.')
```

### FAIL · e21-causal-qualifier (qualifier, DeepMind medical preprint)
> Claim: likely causal

Source ([x-kimmonismus](https://x.com/kimmonismus/status/2136210189905023273)): "Gemini 4 topped 10 of 12 medical benchmarks and identified a potentially diagnostic genetic variant in a newborn whose case had remained unsolved."

Note: The post does not make this stronger causal assessment.

```python
def check(ctx):
    q = ctx.find('kimmonismus', r'potentially diagnostic genetic variant')
    return ctx.fail('kimmonismus', q, 'The post does not make this stronger causal assessment.') if q else ctx.need('kimmonismus', None, 'Need the attributed qualifier.')
```

### FAIL · e71-market-causation (attribution, Anthropic notes)
> Claim: lifting ZEC twenty-two percent and bitcoin seven percent Tuesday before expert review

Source ([primary-anthropic-crypto-notes](https://aiweekly.co/alerts/anthropic-dumps-222-cryptography-research-notes-on-github-claims-proofs-of)): "Crypto markets moved before the notes had been read."

Note: Temporal proximity does not establish that the notes lifted prices.

```python
def check(ctx):
    q = ctx.find('anthropic', r'Crypto markets moved before the notes had been read')
    return ctx.fail('anthropic', q, 'Temporal proximity does not establish that the notes lifted prices.') if q else ctx.need('anthropic', None, 'Need evidence of market causation.')
```

### FAIL · e90-prior-gain (number, OpenAI capability index)
> Claim: a nine-point gain in twenty twenty-five

Source ([primary-openai-rsi-oeci-dealroom](https://dealroom.co/news/184877-openai-reports-22-point-capability-jump-in-2026-citing-seven-hidden-mode/)): "On that basis, its highest score rose about 22 points in 2026, after gaining roughly 9 points in 2025."

Note: The source gives an approximate nine-point gain, not an exact one.

```python
def check(ctx):
    q = ctx.find('openai2', r'after gaining roughly 9 points in 2025')
    return ctx.fail('openai2', q, 'The source gives an approximate nine-point gain, not an exact one.') if q else ctx.need('openai2', None, 'Need the 2025 gain.')
```

### FAIL · e91-year-comparison (comparison, OpenAI capability index)
> Claim: its top score climbed roughly twenty-two points in twenty twenty-six after a nine-point gain in twenty twenty-five

Source ([primary-openai-rsi-oeci-dealroom](https://dealroom.co/news/184877-openai-reports-22-point-capability-jump-in-2026-citing-seven-hidden-mode/)): "On that basis, its highest score rose about 22 points in 2026, after gaining roughly 9 points in 2025."

Note: Both gains are approximate; the artifact retains that qualifier only for 2026.

```python
def check(ctx):
    q = ctx.find('openai2', r'its highest score rose about 22 points in 2026, after gaining roughly 9 points in 2025')
    return ctx.fail('openai2', q, 'Both gains are approximate; the artifact retains that qualifier only for 2026.') if q else ctx.need('openai2', None, 'Need both gains and qualifiers.')
```

### FAIL · e97-token-increase (number, OpenAI capability index)
> Claim: token use rose three percent

Source ([primary-openai-rsi-oeci-dealroom](https://dealroom.co/news/184877-openai-reports-22-point-capability-jump-in-2026-citing-seven-hidden-mode/)): "Median daily usage valued at API list prices fell 44%, while median token use rose 3% - a drop OpenAI attributes to cheaper, more efficient models."

Note: The source specifies median token use, not token use generally.

```python
def check(ctx):
    q = ctx.find('openai2', r'while median token use rose 3%')
    return ctx.fail('openai2', q, 'The source specifies median token use, not token use generally.') if q else ctx.need('openai2', None, 'Need the token statistic.')
```

### FAIL · oe3-medical-replication (objection, DeepMind medical preprint)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-25/audit/sources/2026-12-25/scan-framing.txt)): "framing (arXiv (Google DeepMind / Google Research)): Author/company-reported preprint with partner case studies; not independent peer-reviewed replication."

Note: Make clear that this is not independent peer-reviewed replication.

```python
def check(ctx):
    q = ctx.find('framing', r'not independent peer-reviewed replication')
    return ctx.ok('framing', q) if ctx.art_has(r'not (?:an? )?independent(?:ly)? (?:peer[- ]reviewed|replicat\w+|verif\w+)|no independent (?:peer[- ]review|replication|verification)|not (?:yet )?peer[- ]reviewed') else ctx.fail('framing', q, 'Make clear that this is not independent peer-reviewed replication.')
```

### NEEDS-HUMAN · e01-date (number, Intro)
> Claim: Friday, December 25th, 2026

Source ([primary-openai-rsi-oeci-dealroom](https://dealroom.co/news/184877-openai-reports-22-point-capability-jump-in-2026-citing-seven-hidden-mode/)): "NewsDec 25, 2026, 05:27 UTC"

Note: The timestamp dates the Dealroom article, not the episode.

```python
def check(ctx):
    q = ctx.find('openai2', r'Dec 25, 2026, 05:27 UTC')
    return ctx.need('openai2', q, 'The timestamp dates the Dealroom article, not the episode.')
```

### NEEDS-HUMAN · e02-debate-count (number, Intro)
> Claim: Today's feeds center on four debates

Note: Four selected stories do not establish what dominated the feeds.

```python
def check(ctx):
    return ctx.need('framing', None, 'Four selected stories do not establish what dominated the feeds.')
```

### NEEDS-HUMAN · e07-nvidia-debate (attribution, Nvidia pivot)
> Claim: X debate over Nvidia CEO Jensen Huang's open-model and chip-rental pivot

Source ([x-three_cube](https://x.com/three_cube/status/2136223618300551659)): "This is another brilliant strategic move by Jensen on par with the development of CUDA."

Note: One favorable post does not establish a debate about both parts of the strategy.

```python
def check(ctx):
    q = ctx.find('three_cube', r'This is another brilliant strategic move by Jensen')
    return ctx.need('three_cube', q, 'One favorable post does not establish a debate about both parts of the strategy.')
```

### NEEDS-HUMAN · e08-medical-debate (attribution, DeepMind medical preprint)
> Claim: Google DeepMind's December twenty-third medical preprint is driving debate on X

Source ([x-kimmonismus](https://x.com/kimmonismus/status/2136210189905023273)): "@kimmonismus: Google DeepMind just released its Gemini 4 medicine report, thanks to @SRSchmidgall for pointing me to the report."

Note: A post discussing the report does not establish that it drove a debate.

```python
def check(ctx):
    q = ctx.find('kimmonismus', r'Google DeepMind just released its Gemini 4 medicine report')
    return ctx.need('kimmonismus', q, 'A post discussing the report does not establish that it drove a debate.')
```

### NEEDS-HUMAN · e100-prinz-likes (number, OpenAI capability index)
> Claim: over twelve hundred likes

Note: No visible like count.

```python
def check(ctx):
    q = ctx.find('deredleritt3r', r'\b[\d,]+ likes\b')
    if not q:
        return ctx.need('deredleritt3r', None, 'No visible like count.')
    n = int(re.search(r'([\d,]+) likes', q, re.I)[1].replace(',', ''))
    return ctx.ok('deredleritt3r', q) if n > 1200 else ctx.fail('deredleritt3r', q, 'The count does not exceed 1,200.')
```

### NEEDS-HUMAN · e104-supporters (attribution, OpenAI capability index)
> Claim: Supporters say internal metrics capture progress ahead of public launches

Source ([primary-openai-rsi-oeci-dealroom](https://dealroom.co/news/184877-openai-reports-22-point-capability-jump-in-2026-citing-seven-hidden-mode/)): "Epoch AI's public index, which reported frontier growth of about 14 points a year, offers a broader external comparison - while OpenAI's internal data captures a view that public-release tracking alone misses."

Note: Dealroom offers this rationale; unnamed supporters are not identified.

```python
def check(ctx):
    return ctx.need('openai2', ctx.find('openai2', r'internal data captures a view that public-release tracking alone misses'), 'Dealroom offers this rationale; unnamed supporters are not identified.')
```

### NEEDS-HUMAN · e105-metric-opinion (opinion, OpenAI capability index)
> Claim: internal metrics capture progress ahead of public launches

Source ([primary-openai-rsi-oeci-dealroom](https://dealroom.co/news/184877-openai-reports-22-point-capability-jump-in-2026-citing-seven-hidden-mode/)): "Epoch AI's public index, which reported frontier growth of about 14 points a year, offers a broader external comparison - while OpenAI's internal data captures a view that public-release tracking alone misses."

Note: Whether the internal metrics reliably measure progress is a judgment.

```python
def check(ctx):
    return ctx.need('openai2', ctx.find('openai2', r'internal data captures a view that public-release tracking alone misses'), 'Whether the internal metrics reliably measure progress is a judgment.')
```

### NEEDS-HUMAN · e109-podcast-debate (attribution, Nvidia pivot)
> Claim: X users debated Nvidia CEO Jensen Huang's No Priors podcast declaration

Source ([x-three_cube](https://x.com/three_cube/status/2136223618300551659)): "I'm betting on Jensen and his vision."

Note: The snapshot shows one reaction, not a debate among users.

```python
def check(ctx):
    return ctx.need('three_cube', ctx.find('three_cube', r'I.m betting on Jensen and his vision'), 'The snapshot shows one reaction, not a debate among users.')
```

### NEEDS-HUMAN · e111-vector-wire (attribution, Nvidia pivot)
> Claim: covered by Vector Wire

Note: no source sentence matches /Huang: Nvidia Will Now Be a Frontier AI Model Company — Vector Wire/. 

```python
def check(ctx):
    return ctx.require('nvidia', r'Huang: Nvidia Will Now Be a Frontier AI Model Company — Vector Wire', r'Huang said on the No Priors podcast')
```

### NEEDS-HUMAN · e112-model-rental-plan (attribution, Nvidia pivot)
> Claim: Nvidia will become a frontier AI model company and rent chips wherever end-use questions arise

Note: no source sentence matches /Jensen Huang says Nvidia will be a frontier AI model company — and will rent, not sell, chips where questions exist/. Executive statement, not confirmation of implementation.

```python
def check(ctx):
    return ctx.require('nvidia', r'Jensen Huang says Nvidia will be a frontier AI model company — and will rent, not sell, chips where questions exist', r'Huang said of chips wherever end-use questions exist', note='Executive statement, not confirmation of implementation.')
```

### NEEDS-HUMAN · e117-huang-rival-expectation (attribution, Nvidia pivot)
> Claim: conceding rivals will likely keep leading general chatbots

Note: no source sentence matches /frontier general purpose model,.*Huang said — OpenAI, Anthropic, Gemini and Grok, he expects, will stay ahead there/. 

```python
def check(ctx):
    return ctx.require('nvidia', r'frontier general purpose model,.*Huang said — OpenAI, Anthropic, Gemini and Grok, he expects, will stay ahead there')
```

### NEEDS-HUMAN · e118-rival-lead (comparison, Nvidia pivot)
> Claim: rivals will likely keep leading general chatbots

Note: no source sentence matches /frontier general purpose model,.*Huang said — OpenAI, Anthropic, Gemini and Grok, he expects, will stay ahead there/. Huang predicts leadership in general-purpose models.

```python
def check(ctx):
    return ctx.require('nvidia', r'The language push runs through a coalition, not a consumer chatbot', r'frontier general purpose model,.*Huang said — OpenAI, Anthropic, Gemini and Grok, he expects, will stay ahead there', note='Huang predicts leadership in general-purpose models.')
```

### NEEDS-HUMAN · e123-compliance-context (qualifier, Nvidia pivot)
> Claim: Following a personal scandal, a board-reporting compliance chief, intelligence-community tracking hires, and congressional passage of three export-control bills by a unanimous Senate and a three hundred thirty-one to zero House vote

Note: Check the chronology of the appointment and declaration.

```python
def check(ctx):
    q = ctx.find('nvidia', r'Nvidia will have a chief compliance officer whose organization “reports directly to the board,” Huang said')
    return ctx.fail('nvidia', q, 'The chief was announced as a future appointment, not an event that preceded the rental declaration.') if q else ctx.need('nvidia', None, 'Check the chronology of the appointment and declaration.')
```

### NEEDS-HUMAN · e124-board-reporting (qualifier, Nvidia pivot)
> Claim: a board-reporting compliance chief

Note: no source sentence matches /Nvidia will have a chief compliance officer whose organization “reports directly to the board,” Huang said/. The role is planned.

```python
def check(ctx):
    return ctx.require('nvidia', r'Nvidia will have a chief compliance officer whose organization “reports directly to the board,” Huang said', note='The role is planned.')
```

### NEEDS-HUMAN · e134-supporters-rental (attribution, Nvidia pivot)
> Claim: Supporters see recurring rental revenue and specialized enterprise models

Note: no source sentence matches /a shift he hopes builds “one of the largest recurring revenues businesses in the world”/. The views are attributed to Huang and Baker respectively.

```python
def check(ctx):
    return ctx.require('nvidia', r'a shift he hopes builds “one of the largest recurring revenues businesses in the world”', r'Baker argued a near-frontier run lets firms like Walmart, ExxonMobil and Ford post-train their own models', note='The views are attributed to Huang and Baker respectively.')
```

### NEEDS-HUMAN · e135-analyst-warning (attribution, Nvidia pivot)
> Claim: analysts warn Nvidia risks competing with its largest frontier-lab customers under tighter export rules

Source ([primary-nvidia-frontier-model](https://vectorwire.ai/article/jensen-huang-says-nvidia-will-now-be-a-frontier-ai-model-company-9abdda)): "If it holds, the near-frontier becomes a commodity layer Nvidia supplies - partially competing with the frontier labs that are also its biggest customers."

Note: Vector Wire offers this analysis; the snapshot does not identify plural analysts issuing a warning tied to tighter rules.

```python
def check(ctx):
    q = ctx.find('nvidia', r'partially competing with the frontier labs that are also its biggest customers')
    return ctx.need('nvidia', q, 'Vector Wire offers this analysis; the snapshot does not identify plural analysts issuing a warning tied to tighter rules.')
```

### NEEDS-HUMAN · e137-tighter-rules (comparison, Nvidia pivot)
> Claim: under tighter export rules

Source ([primary-nvidia-frontier-model](https://vectorwire.ai/article/jensen-huang-says-nvidia-will-now-be-a-frontier-ai-model-company-9abdda)): "On Monday, Congress sent three chip export-control bills to the president's desk on a 331-0 House vote after unanimous Senate passage, The Verge reported6[3]."

Note: Passage and transmission do not establish that tighter rules were already in force.

```python
def check(ctx):
    return ctx.need('nvidia', ctx.find('nvidia', r'Congress sent three chip export-control bills to the president.s desk'), 'Passage and transmission do not establish that tighter rules were already in force.')
```

### NEEDS-HUMAN · e138-commentary-provenance (attribution, Commentary)
> Claim: Gemini's unresearched, weights-only take

Note: Need provenance for the commentary and its generation setup.

```python
def check(ctx):
    return ctx.need(None, None, 'Need provenance for the commentary and its generation setup.')
```

### NEEDS-HUMAN · e139-weights-only (qualifier, Commentary)
> Claim: unresearched, weights-only

Note: Source text does not verify the absence of research or tool use.

```python
def check(ctx):
    return ctx.need(None, None, 'Source text does not verify the absence of research or tool use.')
```

### NEEDS-HUMAN · e140-medical-skepticism (opinion, DeepMind medical preprint)
> Claim: the skeptical caveats carry more weight than the headline victory lap

Source ([primary-gemini4-medicine](https://arxiv.org/html/2612.38225)): "Strong benchmark scores do not establish readiness for direct diagnostic or acute-care use; clinical deployment requires deterministic safeguards, source checks, clinician review, prospective trials, and regulatory review."

Note: Editorial weighting of the evidence.

```python
def check(ctx):
    return ctx.need('gemini4', ctx.find('gemini4', r'Strong benchmark scores do not establish readiness'), 'Editorial weighting of the evidence.')
```

### NEEDS-HUMAN · e142-triage-routing (opinion, DeepMind medical preprint)
> Claim: Leading ten of twelve benchmarks and cutting API cost matter for routing routine triage

Source ([primary-gemini4-medicine](https://arxiv.org/html/2612.38225)): "Because strengths and budgets diverge, workload-aware routing fits better than one default model."

Note: The benchmark and cost results do not measure routine triage outcomes.

```python
def check(ctx):
    return ctx.need('gemini4', ctx.find('gemini4', r'workload-aware routing fits better than one default model'), 'The benchmark and cost results do not measure routine triage outcomes.')
```

### NEEDS-HUMAN · e145-failure-interpretation (opinion, DeepMind medical preprint)
> Claim: twenty-three percent strict completion on multi-file administrative operations and missed drug interactions show where current systems still crack

Source ([primary-gemini4-medicine](https://arxiv.org/html/2612.38225)): "A steeper cliff appeared on DAYJOB: Healthcare, where audited models satisfied 83% to 86% of single criteria, yet strict pass@1 topped out at 23.3% on Neon because every check per deliverable had to pass."

Note: Generalizing these examples to current systems is editorial interpretation.

```python
def check(ctx):
    return ctx.need('gemini4', ctx.find('gemini4', r'strict pass@1 topped out at 23\.3% on Neon'), 'Generalizing these examples to current systems is editorial interpretation.')
```

### NEEDS-HUMAN · e146-silent-omissions-opinion (opinion, DeepMind medical preprint)
> Claim: Medicine punishes the last five percent of silent omissions, not the average rubric score

Source ([primary-gemini4-medicine](https://arxiv.org/html/2612.38225)): "Post-run audits showed that fluent text can hide silent omissions and unsupported claims, in line with structured evaluations of medical summarization (Asgari et al., 2025)."

Note: Rhetorical comparison, not a measured clinical threshold.

```python
def check(ctx):
    return ctx.need('gemini4', ctx.find('gemini4', r'fluent text can hide silent omissions and unsupported claims'), 'Rhetorical comparison, not a measured clinical threshold.')
```

### NEEDS-HUMAN · e147-five-percent (number, DeepMind medical preprint)
> Claim: the last five percent of silent omissions

Source ([primary-gemini4-medicine](https://arxiv.org/html/2612.38225)): "Post-run audits showed that fluent text can hide silent omissions and unsupported claims, in line with structured evaluations of medical summarization (Asgari et al., 2025)."

Note: No 5% silent-omission metric is stated in that evidence; determine whether the number is rhetorical.

```python
def check(ctx):
    return ctx.need('gemini4', ctx.find('gemini4', r'fluent text can hide silent omissions and unsupported claims'), 'No 5% silent-omission metric is stated in that evidence; determine whether the number is rhetorical.')
```

### NEEDS-HUMAN · e149-clinician-signoff (opinion, DeepMind medical preprint)
> Claim: the right posture is cautious workflow assistance under clinician sign-off, not autonomy

Source ([primary-gemini4-medicine](https://arxiv.org/html/2612.38225)): "Strong benchmark scores do not establish readiness for direct diagnostic or acute-care use; clinical deployment requires deterministic safeguards, source checks, clinician review, prospective trials, and regulatory review."

Note: This is a recommendation, not a benchmark finding.

```python
def check(ctx):
    return ctx.need('gemini4', ctx.find('gemini4', r'clinical deployment requires deterministic safeguards, source checks, clinician review, prospective trials, and regulatory review'), 'This is a recommendation, not a benchmark finding.')
```

### NEEDS-HUMAN · e151-critics-sharper (opinion, Anthropic notes)
> Claim: the critics have the sharper point

Note: Editorial judgment.

```python
def check(ctx):
    return ctx.need(None, None, 'Editorial judgment.')
```

### NEEDS-HUMAN · e153-lean-usefulness (opinion, Anthropic notes)
> Claim: Putting Lean files online is useful in theory

Source ([primary-anthropic-crypto-notes](https://aiweekly.co/alerts/anthropic-dumps-222-cryptography-research-notes-on-github-claims-proofs-of)): "The proofs ship with Lean files intended to be machine-checked."

Note: Usefulness is an assessment.

```python
def check(ctx):
    return ctx.need('anthropic', ctx.find('anthropic', r'The proofs ship with Lean files intended to be machine-checked'), 'Usefulness is an assessment.')
```

### NEEDS-HUMAN · e154-formal-verification (attribution, Anthropic notes)
> Claim: formal verification catches logical leaps

Source ([primary-anthropic-crypto-notes](https://aiweekly.co/alerts/anthropic-dumps-222-cryptography-research-notes-on-github-claims-proofs-of)): "The proofs ship with Lean files intended to be machine-checked."

Note: Intent to machine-check does not establish that a check was run or caught any error in this corpus.

```python
def check(ctx):
    return ctx.need('anthropic', ctx.find('anthropic', r'The proofs ship with Lean files intended to be machine-checked'), 'Intent to machine-check does not establish that a check was run or caught any error in this corpus.')
```

### NEEDS-HUMAN · e155-commit-summary (attribution, Anthropic notes)
> Claim: claiming decades-old conjectures in a single commit signed only by a model with issues and pull requests closed

Source ([primary-anthropic-crypto-notes](https://aiweekly.co/alerts/anthropic-dumps-222-cryptography-research-notes-on-github-claims-proofs-of)): "Anthropic published a GitHub repository, anthropics/crypto-notes, containing 222 research notes on cryptography and complexity theory, every one of them marked "By Claude" with no human author on the commit."

Note: Displayed authorship does not establish a model-only commit signature; the other pieces are separately checkable.

```python
def check(ctx):
    q = ctx.find('anthropic', r'every one of them marked "By Claude" with no human author on the commit')
    return ctx.need('anthropic', q, 'Displayed authorship does not establish a model-only commit signature; the other pieces are separately checkable.')
```

### NEEDS-HUMAN · e159-issues-and-prs (qualifier, Anthropic notes)
> Claim: with issues and pull requests closed

Note: drafted check rejected by the screen (imports, I/O or syntax); review by hand

```python
def check(ctx):
    return ctx.need(None, None, 'drafted check rejected by the screen (imports, I/O or syntax); review by hand')
```

### NEEDS-HUMAN · e160-outsider-labor (opinion, Anthropic notes)
> Claim: dumps the hardest work, checking whether the formal definitions actually match the real mathematical problems, onto unpaid outsiders

Source ([primary-anthropic-crypto-notes](https://aiweekly.co/alerts/anthropic-dumps-222-cryptography-research-notes-on-github-claims-proofs-of)): "For the first time a frontier lab has signed a corpus of decades-old open-problem claims entirely to a model; the next move belongs to the experts who have to decide whether the Lean statements actually match the conjectures the notes say they settle."

Note: The allocation and compensation of review labor are not established.

```python
def check(ctx):
    return ctx.need('anthropic', ctx.find('anthropic', r'the next move belongs to the experts'), 'The allocation and compensation of review labor are not established.')
```

### NEEDS-HUMAN · e161-financial-audit-analogy (comparison, Anthropic notes)
> Claim: Like submitting unvetted financial audits stamped by software

Note: Editorial analogy.

```python
def check(ctx):
    return ctx.need(None, None, 'Editorial analogy.')
```

### NEEDS-HUMAN · e162-hype-and-prices (opinion, Anthropic notes)
> Claim: it manufactures hype and price swings faster than peers can verify the premises

Source ([primary-anthropic-crypto-notes](https://aiweekly.co/alerts/anthropic-dumps-222-cryptography-research-notes-on-github-claims-proofs-of)): "Crypto markets moved before the notes had been read."

Note: The source describes timing, not the claimed causal effect.

```python
def check(ctx):
    return ctx.need('anthropic', ctx.find('anthropic', r'Crypto markets moved before the notes had been read'), 'The source describes timing, not the claimed causal effect.')
```

### NEEDS-HUMAN · e163-dealroom-skepticism (opinion, OpenAI capability index)
> Claim: Dealroom's skepticism wins cleanly

Source ([primary-openai-rsi-oeci-dealroom](https://dealroom.co/news/184877-openai-reports-22-point-capability-jump-in-2026-citing-seven-hidden-mode/)): "The signal: This is a company-reported claim of faster progress, not independently verified proof."

Note: Editorial judgment.

```python
def check(ctx):
    return ctx.need('openai2', ctx.find('openai2', r'not independently verified proof'), 'Editorial judgment.')
```

### NEEDS-HUMAN · e167-race-analogy (comparison, OpenAI capability index)
> Claim: asks observers to grade a race where only one runner sees the track

Source ([primary-openai-rsi-oeci-dealroom](https://dealroom.co/news/184877-openai-reports-22-point-capability-jump-in-2026-citing-seven-hidden-mode/)): "The gain rests on models outsiders cannot inspect, dated by internal deployment rather than public release."

Note: Editorial analogy.

```python
def check(ctx):
    return ctx.need('openai2', ctx.find('openai2', r'The gain rests on models outsiders cannot inspect'), 'Editorial analogy.')
```

### NEEDS-HUMAN · e168-disclosure-preference (opinion, OpenAI capability index)
> Claim: sharing clean methodological disclosures alongside external benchmarks beats releasing self-graded scorecards that do not even reconcile earlier numbers on the same page

Source ([primary-openai-rsi-oeci-dealroom](https://dealroom.co/news/184877-openai-reports-22-point-capability-jump-in-2026-citing-seven-hidden-mode/)): "OpenAI's own November figure estimated frontier growth of 16.4 OECI points a year since August 2025; that text still sits on the page, and the update does not reconcile it with the new numbers."

Note: Preference about reporting practices.

```python
def check(ctx):
    return ctx.need('openai2', ctx.find('openai2', r'that text still sits on the page, and the update does not reconcile it'), 'Preference about reporting practices.')
```

### NEEDS-HUMAN · e170-split-opinion (opinion, Nvidia pivot)
> Claim: I am genuinely split

Note: Subjective judgment.

```python
def check(ctx):
    return ctx.need(None, None, 'Subjective judgment.')
```

### NEEDS-HUMAN · e171-switching-costs (opinion, Nvidia pivot)
> Claim: the hinge is whether Nvidia's coalition partners can turn near-frontier open weights into real switching costs before frontier labs build around Nvidia hardware

Source ([primary-nvidia-frontier-model](https://vectorwire.ai/article/jensen-huang-says-nvidia-will-now-be-a-frontier-ai-model-company-9abdda)): "The language push runs through a coalition, not a consumer chatbot."

Note: Strategic forecast; the source does not establish the timing or switching costs.

```python
def check(ctx):
    return ctx.need('nvidia', ctx.find('nvidia', r'The language push runs through a coalition'), 'Strategic forecast; the source does not establish the timing or switching costs.')
```

### NEEDS-HUMAN · e172-rentals-two-benefits (opinion, Nvidia pivot)
> Claim: Renting high-end chips solves two problems at once

Source ([primary-nvidia-frontier-model](https://vectorwire.ai/article/jensen-huang-says-nvidia-will-now-be-a-frontier-ai-model-company-9abdda)): ""Rather than selling the product, we're essentially going to be renting the product" - monitored for its entire life, a shift he hopes builds "one of the largest recurring revenues businesses in the world"[2]."

Note: The interview states intended benefits, not demonstrated solutions.

```python
def check(ctx):
    return ctx.need('nvidia', ctx.find('nvidia', r'monitored for its entire life, a shift he hopes builds'), 'The interview states intended benefits, not demonstrated solutions.')
```

### NEEDS-HUMAN · e173-two-problems (number, Nvidia pivot)
> Claim: two problems

Source ([primary-nvidia-frontier-model](https://vectorwire.ai/article/jensen-huang-says-nvidia-will-now-be-a-frontier-ai-model-company-9abdda)): ""Rather than selling the product, we're essentially going to be renting the product" - monitored for its entire life, a shift he hopes builds "one of the largest recurring revenues businesses in the world"[2]."

Note: The number counts editorially selected benefits, not a reported statistic.

```python
def check(ctx):
    return ctx.need('nvidia', ctx.find('nvidia', r'monitored for its entire life, a shift he hopes builds'), 'The number counts editorially selected benefits, not a reported statistic.')
```

### NEEDS-HUMAN · e174-recurring-revenue (comparison, Nvidia pivot)
> Claim: turning cyclical hardware sales into recurring revenue

Note: The source supports a hope, not an observed revenue transition or sales cyclicality.

```python
def check(ctx):
    return ctx.need('nvidia', ctx.find('nvidia', r'a shift he hopes builds “one of the largest recurring revenues businesses in the world”'), 'The source supports a hope, not an observed revenue transition or sales cyclicality.')
```

### NEEDS-HUMAN · e175-washington-visibility (opinion, Nvidia pivot)
> Claim: giving Washington lifecycle visibility

Source ([primary-nvidia-frontier-model](https://vectorwire.ai/article/jensen-huang-says-nvidia-will-now-be-a-frontier-ai-model-company-9abdda)): "Nvidia will have a chief compliance officer whose organization "reports directly to the board," Huang said, and has hired veterans of the intelligence community as employees "for the very first time" - "a small team that's gonna grow" - to share information with the US government on end-use concerns."

Note: Intended information sharing does not establish government access to lifecycle monitoring.

```python
def check(ctx):
    return ctx.need('nvidia', ctx.find('nvidia', r'to share information with the US government on end-use concerns'), 'Intended information sharing does not establish government access to lifecycle monitoring.')
```

### NEEDS-HUMAN · e176-model-competition-tradeoff (opinion, Nvidia pivot)
> Claim: Competing in models, though, walks a narrow tightrope between helping enterprise buyers customize AI and antagonizing the frontier labs writing Nvidia's largest checks

Source ([primary-nvidia-frontier-model](https://vectorwire.ai/article/jensen-huang-says-nvidia-will-now-be-a-frontier-ai-model-company-9abdda)): "If it holds, the near-frontier becomes a commodity layer Nvidia supplies - partially competing with the frontier labs that are also its biggest customers."

Note: The predicted customer reaction is editorial judgment.

```python
def check(ctx):
    return ctx.need('nvidia', ctx.find('nvidia', r'partially competing with the frontier labs that are also its biggest customers'), 'The predicted customer reaction is editorial judgment.')
```

### NEEDS-HUMAN · e178-verification-gap (opinion, Conclusion)
> Claim: today's debates show the gap between claiming capability and bearing the cost of verification

Note: Editorial synthesis.

```python
def check(ctx):
    return ctx.need(None, None, 'Editorial synthesis.')
```

### NEEDS-HUMAN · e179-trust (opinion, Conclusion)
> Claim: trust now belongs to whoever shows the receipts

Note: Editorial judgment.

```python
def check(ctx):
    return ctx.need(None, None, 'Editorial judgment.')
```

### NEEDS-HUMAN · e180-signoff-date (number, Sign-off)
> Claim: Friday, December 25th

Source ([primary-openai-rsi-oeci-dealroom](https://dealroom.co/news/184877-openai-reports-22-point-capability-jump-in-2026-citing-seven-hidden-mode/)): "NewsDec 25, 2026, 05:27 UTC"

Note: The article date does not establish the sign-off or episode date.

```python
def check(ctx):
    return ctx.need('openai2', ctx.find('openai2', r'Dec 25, 2026, 05:27 UTC'), 'The article date does not establish the sign-off or episode date.')
```

### NEEDS-HUMAN · e181-next-episode (attribution, Sign-off)
> Claim: we will see you tomorrow

Note: Need an episode schedule to verify this promise.

```python
def check(ctx):
    return ctx.need(None, None, 'Need an episode schedule to verify this promise.')
```

### NEEDS-HUMAN · e25-comfortable-lead (opinion, DeepMind medical preprint)
> Claim: Google leads comfortably

Source ([x-kimmonismus](https://x.com/kimmonismus/status/2136210189905023273)): "So far, Google is leading by a good margin."

Note: This is the commentator’s assessment.

```python
def check(ctx):
    return ctx.need('kimmonismus', ctx.find('kimmonismus', r'Google is leading by a good margin'), 'This is the commentator’s assessment.')
```

### NEEDS-HUMAN · e26-cost-score-summary (attribution, DeepMind medical preprint)
> Claim: DeepMind reports Neon led overall at sixty-seven point zero five percent at two point six times lower estimated API cost than Opus five point five, while Helium matched Opus five point five at six point one times lower cost on provisional pricing

Note: no source sentence matches /Helium matched Opus 5\.5’s accuracy at 6\.1-fold lower cost/. 

```python
def check(ctx):
    return ctx.require('gemini4', r'Gemini 4 Neon \(xhigh\)\s+67\.05\s+69\.67', r'On the unweighted macro-average, Neon ranked first', r'Neon achieved a 2\.6-fold lower estimated API cost than Opus 5\.5', r'Helium matched Opus 5\.5’s accuracy at 6\.1-fold lower cost', r'Under provisional pricing, Helium achieved a 6\.1-fold lower cost than Opus 5\.5')
```

### NEEDS-HUMAN · e36-critics-and-caveats (qualifier, DeepMind medical preprint)
> Claim: Critics and paper caveats temper that claim

Source ([primary-gemini4-medicine](https://arxiv.org/html/2612.38225)): "Against Opus 5.5, Neon won 11 of 12 benchmarks, yet its overall margin was not statistically significant (p=0.10p=0.10) because one large loss on AMIE Multimodal offset the remaining gains."

Note: The paper supplies caveats; the outside critics are not identified.

```python
def check(ctx):
    return ctx.need('gemini4', ctx.find('gemini4', r'its overall margin was not statistically significant'), 'The paper supplies caveats; the outside critics are not identified.')
```

### NEEDS-HUMAN · e40-early-closure (attribution, DeepMind medical preprint)
> Claim: because Neon closed simulated interviews early

Note: no source sentence matches /This gap accounted for peak-effort Neon’s sole loss to Opus 5\.5 and offset a 4\.3-point mean lead/. 

```python
def check(ctx):
    return ctx.require('gemini4', r'premature closure cut follow-up questioning short on Gemini 4 Neon', r'This gap accounted for peak-effort Neon’s sole loss to Opus 5\.5 and offset a 4\.3-point mean lead', r'Neon and Gemini 4 Hydrogen closed simulated AMIE Multimodal interviews early')
```

### NEEDS-HUMAN · e48-cache-factor (number, DeepMind medical preprint)
> Claim: one point nine times

Note: no source sentence matches /Under equalized caching, peak-effort Neon shifted to 53% to 54% of Opus 5\.5’s cost, or roughly 1\.9-fold lower/. 

```python
def check(ctx):
    return ctx.require('gemini4', r'Under equalized caching, peak-effort Neon shifted to 53% to 54% of Opus 5\.5’s cost, or roughly 1\.9-fold lower')
```

### NEEDS-HUMAN · e50-no-clean-controls (qualifier, DeepMind medical preprint)
> Claim: the offline Practo test lacked clean control orders

Note: no source sentence matches /Practo’s prescribing test lacked clean-order negative controls/. 

```python
def check(ctx):
    return ctx.require('gemini4', r'Practo’s prescribing test lacked clean-order negative controls', r'Practo, which operates outpatient EHR and digital prescribing tools in India, ran an offline evaluation')
```

### NEEDS-HUMAN · e65-amy-engagement (attribution, Anthropic notes)
> Claim: post by X account Amy drew over thirteen hundred likes

Source ([x-amy787](https://x.com/Amy787/status/2136341533653909588)): "@Amy787: Anthropic steals Chinese researchers unpublished report - and says it made by "Claude"."

Note: The snapshot identifies the account but does not show a like count.

```python
def check(ctx):
    q = ctx.find('amy787', r'@Amy787: Anthropic steals')
    return ctx.need('amy787', q, 'The snapshot identifies the account but does not show a like count.')
```

### NEEDS-HUMAN · e66-amy-likes (number, Anthropic notes)
> Claim: over thirteen hundred likes

Note: No verifiable engagement count.

```python
def check(ctx):
    q = ctx.find('amy787', r'\b(?:1,?3\d{2}|1,?[4-9]\d{2}|[2-9],?\d{3}) likes\b')
    if not q:
        return ctx.need('amy787', None, 'No verifiable engagement count.')
    m = re.search(r'([\d,]+) likes', q, re.I)
    return ctx.ok('amy787', q) if int(m[1].replace(',', '')) > 1300 else ctx.fail('amy787', q, 'Exactly 1,300 is not over 1,300.')
```

### NEEDS-HUMAN · e69-no-corroboration (qualifier, Anthropic notes)
> Claim: a claim uncorroborated by the repository or AI Weekly

Source ([x-amy787](https://x.com/Amy787/status/2136341533653909588)): "AFFILIATION NOTE (scan): Unverified third-party allegation on X; treat as unconfirmed claim rather than established fact."

Note: The scan labels it unverified; absence of corroboration in two other texts requires editorial review.

```python
def check(ctx):
    return ctx.need('amy787', ctx.find('amy787', r'Unverified third-party allegation on X'), 'The scan labels it unverified; absence of corroboration in two other texts requires editorial review.')
```

### NEEDS-HUMAN · e75-readme-and-defenders (attribution, Anthropic notes)
> Claim: Defenders note Anthropic's readme presents the files strictly as rough working notes as is under MIT and CC0 licenses, letting cryptographers inspect Bitcoin payment-channel freeze risks openly

Note: Need the README qualifier and a source for the defenders.

```python
def check(ctx):
    q = ctx.find('anthropic2', r'Unless otherwise specified, these notes are presented “as is”')
    return ctx.fail('anthropic2', q, 'Strictly as is omits an explicit exception; the README also does not identify any defenders.') if q else ctx.need('anthropic2', None, 'Need the README qualifier and a source for the defenders.')
```

### NEEDS-HUMAN · e76-as-is-exception (qualifier, Anthropic notes)
> Claim: strictly as rough working notes as is

Note: neither support nor contradiction found. Strictly as is removes the stated exception.

```python
def check(ctx):
    return ctx.support_or_contradict('anthropic2', r'all notes are presented as is without exception', r'Unless otherwise specified, these notes are presented “as is”', 'Strictly as is removes the stated exception.')
```

### NEEDS-HUMAN · e78-critics-attribution (attribution, Anthropic notes)
> Claim: Critics counter that publishing unreviewed proofs with pull requests and issues disabled shifts verification labor onto outside experts, moves markets prematurely, and invites definition and attribution disputes

Source ([primary-anthropic-crypto-notes](https://aiweekly.co/alerts/anthropic-dumps-222-cryptography-research-notes-on-github-claims-proofs-of)): "For the first time a frontier lab has signed a corpus of decades-old open-problem claims entirely to a model; the next move belongs to the experts who have to decide whether the Lean statements actually match the conjectures the notes say they settle."

Note: The editorial notes verification concerns but does not identify critics making all these assertions or establish market causation.

```python
def check(ctx):
    return ctx.need('anthropic', ctx.find('anthropic', r'the next move belongs to the experts'), 'The editorial notes verification concerns but does not identify critics making all these assertions or establish market causation.')
```

### NEEDS-HUMAN · e80-contributions-closed (qualifier, Anthropic notes)
> Claim: with pull requests and issues disabled

Note: drafted check rejected by the screen (imports, I/O or syntax); review by hand

```python
def check(ctx):
    return ctx.need(None, None, 'drafted check rejected by the screen (imports, I/O or syntax); review by hand')
```

### NEEDS-HUMAN · e81-review-burden (opinion, Anthropic notes)
> Claim: shifts verification labor onto outside experts, moves markets prematurely, and invites definition and attribution disputes

Source ([primary-anthropic-crypto-notes](https://aiweekly.co/alerts/anthropic-dumps-222-cryptography-research-notes-on-github-claims-proofs-of)): "For the first time a frontier lab has signed a corpus of decades-old open-problem claims entirely to a model; the next move belongs to the experts who have to decide whether the Lean statements actually match the conjectures the notes say they settle."

Note: Interpretation about external burdens and market effects.

```python
def check(ctx):
    return ctx.need('anthropic', ctx.find('anthropic', r'the next move belongs to the experts'), 'Interpretation about external burdens and market effects.')
```

### NEEDS-HUMAN · e99-prinz-summary (attribution, OpenAI capability index)
> Claim: commentator prinz drew over twelve hundred likes inferring a four-week internal cadence and claiming recent math results took an internal model just hours

Source ([x-deredleritt3r](https://x.com/deredleritt3r/status/2136184914081206324)): "Second, I am now nearly certain that arithmetic tensor geometry and Schanuel's conjecture results were each the product of just a few hours of thinking by OpenAI's latest internal model.* Think about what it means that results of *this* magnitude were obtained not just fully autonomously, but seemingly without much effort."

Note: The post contains the inferences but no visible like count.

```python
def check(ctx):
    q = ctx.find('deredleritt3r', r'just a few hours of thinking by OpenAI.s latest internal model')
    return ctx.need('deredleritt3r', q, 'The post contains the inferences but no visible like count.')
```

### NEEDS-HUMAN · oe10-november-self-report (objection, OpenAI capability index)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-25/audit/sources/2026-12-25/scan-framing.txt)): "framing (TNW): Baseline report context from November 2026 detailing task-level agent autonomy metrics and self-reported caveats."

Note: The episode cites the November index figure, not the task-level autonomy results.

```python
def check(ctx):
    q = ctx.find('framing', r'Baseline report context from November 2026 detailing task-level agent autonomy metrics and self-reported caveats')
    if not ctx.art_has(r'agent autonomy|research tasks.{0,80}(?:without|no) human help|\b46\s*%'):
        return ctx.need('framing', q, 'The episode cites the November index figure, not the task-level autonomy results.')
    return ctx.ok('framing', q) if ctx.art_has(r'self[- ]report(?:ed|s)?|researchers may have changed which tasks') else ctx.fail('framing', q, 'Carry the self-report or task-selection caveat if citing the November autonomy results.')
```

### NEEDS-HUMAN · oe6-notes-contributions (objection, Anthropic notes)

Note: drafted check rejected by the screen (imports, I/O or syntax); review by hand

```python
def check(ctx):
    return ctx.need(None, None, 'drafted check rejected by the screen (imports, I/O or syntax); review by hand')
```

### PASS · e03-medical-intro (attribution, DeepMind medical preprint)
> Claim: Google DeepMind's Gemini four medical preprint drawing X praise alongside audit caveats

Source ([x-jeffdean](https://x.com/JeffDean/status/2136253509662101849)): "@JeffDean: Congrats to so many of my former @Google Gemini colleagues on the excellent performance of the latest Gemini models on medical tasks! 🎉 https://t.co/FJfkJD8Thp"

Note: Six partner case studies spanning target discovery, clinical genomics, wet-lab drug design, hospital EHR review, outpatient prescribing, and preventive care showed both the promise and risks of frontier AI in practice: Gemini 4 accelerated research and clinical analysis while surfacing upstream data anomalies, prescribing errors, and safety contradictions, yet post-run audits identified factual and planning gaps underscoring the need for source verification and clinician oversight. | framing (arXiv (Google DeepMind / Google Research)): Author/company-reported preprint with partner case studies; not independent peer-reviewed replication.

```python
def check(ctx):
    q = ctx.find('jeffdean', r'Congrats to so many of my former @Google Gemini colleagues on the excellent performance')
    a = ctx.find('gemini42', r'post-run audits identified factual and planning gaps')
    f = ctx.find('framing', r'Author/company-reported preprint with partner case studies')
    return ctx.ok('jeffdean', q, a + ' | ' + f) if q and a and f else ctx.need('jeffdean', q, 'Need the praise, audit caveat and preprint framing.')
```

### PASS · e04-backlash (attribution, Anthropic notes)
> Claim: an X attribution backlash over Anthropic's two hundred twenty-two Claude-authored cryptography notes

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-25/audit/sources/2026-12-25/scan-framing.txt)): "STORY: Anthropic Releases 222 Claude-Authored Cryptography Notes on GitHub Amid Attribution Backlash"

```python
def check(ctx):
    return ctx.require('framing', r'Anthropic Releases 222 Claude-Authored Cryptography Notes on GitHub Amid Attribution Backlash')
```

### PASS · e05-note-count (number, Anthropic notes)
> Claim: two hundred twenty-two Claude-authored cryptography notes

Source ([primary-anthropic-crypto-notes](https://aiweekly.co/alerts/anthropic-dumps-222-cryptography-research-notes-on-github-claims-proofs-of)): "Anthropic published a GitHub repository, anthropics/crypto-notes, containing 222 research notes on cryptography and complexity theory, every one of them marked "By Claude" with no human author on the commit."

```python
def check(ctx):
    return ctx.require('anthropic', r'containing 222 research notes on cryptography and complexity theory, every one of them marked "By Claude"')
```

### PASS · e06-dealroom-intro (attribution, OpenAI capability index)
> Claim: Dealroom's breakdown of OpenAI's updated internal capability jump

Source ([primary-openai-rsi-oeci-dealroom](https://dealroom.co/news/184877-openai-reports-22-point-capability-jump-in-2026-citing-seven-hidden-mode/)): "OpenAI on December 23 updated its "Research acceleration: The jagged frontier" report, adding seven previously unpublished internal models to OECI, its aggregate measure of model capabilities. … On that basis, its highest score rose about 22 points in 2026, after gaining roughly 9 points in 2025."

```python
def check(ctx):
    return ctx.require('openai2', r'updated its "Research acceleration: The jagged frontier" report, adding seven previously unpublished internal models to OECI', r'its highest score rose about 22 points in 2026')
```

### PASS · e09-preprint-date (number, DeepMind medical preprint)
> Claim: December twenty-third medical preprint

Source ([primary-gemini4-medicine-abs](https://arxiv.org/abs/2612.38225)): "[Submitted on 23 Dec 2026] … Title:Capabilities of Gemini 4 in Medicine"

```python
def check(ctx):
    return ctx.require('gemini42', r'Submitted on 23 Dec 2026', r'Title:Capabilities of Gemini 4 in Medicine')
```

### PASS · e10-model-lineup (attribution, DeepMind medical preprint)
> Claim: DeepMind tested four Gemini four variants, Neon, Carbon, Helium, and Hydrogen, against Claude Opus five point five and GPT-6 Astra

Source ([primary-gemini4-medicine-abs](https://arxiv.org/abs/2612.38225)): "We evaluated four Gemini 4 models (Neon, Carbon, Helium, and Hydrogen) alongside Claude Opus 5.5 and GPT-6 Astra across three effort levels on 12 benchmark suites (11,359 tasks) spanning scanned charts, imaging, telehealth, clinical cases, and live software."

```python
def check(ctx):
    return ctx.require('gemini42', r'We evaluated four Gemini 4 models \(Neon, Carbon, Helium, and Hydrogen\) alongside Claude Opus 5\.5 and GPT-6 Astra')
```

### PASS · e101-four-week-cadence (number, OpenAI capability index)
> Claim: a four-week internal cadence

Source ([x-deredleritt3r](https://x.com/deredleritt3r/status/2136184914081206324)): "Instead, we found out that OpenAI is at a 4-week internal model release cadence."

Note: Confirms the commentator said it, not the actual cadence.

```python
def check(ctx):
    return ctx.require('deredleritt3r', r'OpenAI is at a 4-week internal model release cadence', note='Confirms the commentator said it, not the actual cadence.')
```

### PASS · e102-hours-inference (number, OpenAI capability index)
> Claim: recent math results took an internal model just hours

Source ([x-deredleritt3r](https://x.com/deredleritt3r/status/2136184914081206324)): "Second, I am now nearly certain that arithmetic tensor geometry and Schanuel's conjecture results were each the product of just a few hours of thinking by OpenAI's latest internal model.* Think about what it means that results of *this* magnitude were obtained not just fully autonomously, but seemingly without much effort."

Note: Only the attributed inference is supported.

```python
def check(ctx):
    return ctx.require('deredleritt3r', r'I am now nearly certain that arithmetic tensor geometry and Schanuel.s conjecture results were each the product of just a few hours of thinking by OpenAI.s latest internal model', note='Only the attributed inference is supported.')
```

### PASS · e103-unconfirmed-deductions (qualifier, OpenAI capability index)
> Claim: deductions OpenAI has not confirmed

Source ([x-deredleritt3r](https://x.com/deredleritt3r/status/2136184914081206324)): "AFFILIATION NOTE (scan): External commentator; inference about hours spent on math results is author's own deduction."

Note: The snapshot identifies the hours claim as the author’s deduction, not an OpenAI result.

```python
def check(ctx):
    return ctx.require('deredleritt3r', r'External commentator; inference about hours spent on math results is author.s own deduction', note='The snapshot identifies the hours claim as the author’s deduction, not an OpenAI result.')
```

### PASS · e106-dealroom-caveats (attribution, OpenAI capability index)
> Claim: Dealroom notes the jump relies on uninspectable models, proprietary tests, and an unreconciled November line citing sixteen point four points of annual growth

Source ([primary-openai-rsi-oeci-dealroom](https://dealroom.co/news/184877-openai-reports-22-point-capability-jump-in-2026-citing-seven-hidden-mode/)): "The gain rests on models outsiders cannot inspect, dated by internal deployment rather than public release. … OECI mirrors the methodology of Epoch AI's Capabilities Index, which combines many benchmark results into one score, but blends public tests with OpenAI's own internal benchmarks. … OpenAI's own November figure estimated frontier growth of 16.4 OECI points a year since August 2025; that text still sits on the page, and the update does not reconcile it with the new numbers."

```python
def check(ctx):
    return ctx.require('openai2', r'The gain rests on models outsiders cannot inspect', r'blends public tests with OpenAI.s own internal benchmarks', r'November figure estimated frontier growth of 16\.4 OECI points a year since August 2025; that text still sits on the page, and the update does not reconcile it')
```

### PASS · e107-index-limitations (qualifier, OpenAI capability index)
> Claim: uninspectable models, proprietary tests, and an unreconciled November line

Source ([primary-openai-rsi-oeci-dealroom](https://dealroom.co/news/184877-openai-reports-22-point-capability-jump-in-2026-citing-seven-hidden-mode/)): "The gain rests on models outsiders cannot inspect, dated by internal deployment rather than public release. … OECI mirrors the methodology of Epoch AI's Capabilities Index, which combines many benchmark results into one score, but blends public tests with OpenAI's own internal benchmarks. … OpenAI's own November figure estimated frontier growth of 16.4 OECI points a year since August 2025; that text still sits on the page, and the update does not reconcile it with the new numbers."

```python
def check(ctx):
    return ctx.require('openai2', r'models outsiders cannot inspect', r'blends public tests with OpenAI.s own internal benchmarks', r'November figure estimated frontier growth.*the update does not reconcile it')
```

### PASS · e108-november-rate (number, OpenAI capability index)
> Claim: sixteen point four points of annual growth

Source ([primary-openai-rsi-oeci-dealroom](https://dealroom.co/news/184877-openai-reports-22-point-capability-jump-in-2026-citing-seven-hidden-mode/)): "OpenAI's own November figure estimated frontier growth of 16.4 OECI points a year since August 2025; that text still sits on the page, and the update does not reconcile it with the new numbers."

```python
def check(ctx):
    return ctx.require('openai2', r'November figure estimated frontier growth of 16\.4 OECI points a year since August 2025')
```

### PASS · e11-variant-count (number, DeepMind medical preprint)
> Claim: four Gemini four variants

Source ([primary-gemini4-medicine-abs](https://arxiv.org/abs/2612.38225)): "We evaluated four Gemini 4 models (Neon, Carbon, Helium, and Hydrogen) alongside Claude Opus 5.5 and GPT-6 Astra across three effort levels on 12 benchmark suites (11,359 tasks) spanning scanned charts, imaging, telehealth, clinical cases, and live software."

```python
def check(ctx):
    return ctx.require('gemini42', r'four Gemini 4 models \(Neon, Carbon, Helium, and Hydrogen\)')
```

### PASS · e110-ceo-role (attribution, Nvidia pivot)
> Claim: Nvidia CEO Jensen Huang

Source ([primary-nvidia-frontier-model](https://vectorwire.ai/article/jensen-huang-says-nvidia-will-now-be-a-frontier-ai-model-company-9abdda)): "1No Priors: Jensen Huang's first interview since returning as Nvidia CEO (with Gavin Baker) ↗youtube.comMedium-"

```python
def check(ctx):
    return ctx.require('nvidia', r'Jensen Huang.s first interview since returning as Nvidia CEO')
```

### PASS · e113-end-use-condition (qualifier, Nvidia pivot)
> Claim: wherever end-use questions arise

Source ([primary-nvidia-frontier-model](https://vectorwire.ai/article/jensen-huang-says-nvidia-will-now-be-a-frontier-ai-model-company-9abdda)): "◆"Rather than selling the product, we're essentially going to be renting the product," Huang said of chips wherever end-use questions exist1.SINGLE SOURCE"

```python
def check(ctx):
    return ctx.require('nvidia', r'Huang said of chips wherever end-use questions exist')
```

### PASS · e114-open-lines-and-mistral (attribution, Nvidia pivot)
> Claim: Huang cited five open-model lines and joint Nemotron-four pre-training behind Mistral five Nano and Flash

Source ([primary-nvidia-frontier-model](https://vectorwire.ai/article/jensen-huang-says-nvidia-will-now-be-a-frontier-ai-model-company-9abdda)): "He counted five open-model lines - Nemotron in language, Cosmos in physical AI, Groot in humanoid robotics, Alpamayo in driving, and BioNeMo in biology - and claimed the lead in four: "With the exception of language, we are the frontier. … The receipt is public: "Mistral might be dropping Mistral 5, and it is right there… built on a foundation of Nemotron-4," he said. … Mistral shipped the Mistral 5 Nano and Flash open-weight previews on Dec. 17, pre-trained jointly by the Mistral and Nemotron teams"

```python
def check(ctx):
    return ctx.require('nvidia', r'He counted five open-model lines', r'built on a foundation of Nemotron-4,.*he said', r'Mistral shipped the Mistral 5 Nano and Flash open-weight previews.*pre-trained jointly by the Mistral and Nemotron teams')
```

### PASS · e115-open-line-count (number, Nvidia pivot)
> Claim: five open-model lines

Source ([primary-nvidia-frontier-model](https://vectorwire.ai/article/jensen-huang-says-nvidia-will-now-be-a-frontier-ai-model-company-9abdda)): "He counted five open-model lines - Nemotron in language, Cosmos in physical AI, Groot in humanoid robotics, Alpamayo in driving, and BioNeMo in biology - and claimed the lead in four: "With the exception of language, we are the frontier."

```python
def check(ctx):
    return ctx.require('nvidia', r'He counted five open-model lines')
```

### PASS · e116-joint-pretraining (qualifier, Nvidia pivot)
> Claim: joint Nemotron-four pre-training behind Mistral five Nano and Flash

Source ([primary-nvidia-frontier-model](https://vectorwire.ai/article/jensen-huang-says-nvidia-will-now-be-a-frontier-ai-model-company-9abdda)): "The receipt is public: "Mistral might be dropping Mistral 5, and it is right there… built on a foundation of Nemotron-4," he said. … Mistral shipped the Mistral 5 Nano and Flash open-weight previews on Dec. 17, pre-trained jointly by the Mistral and Nemotron teams"

```python
def check(ctx):
    return ctx.require('nvidia', r'built on a foundation of Nemotron-4', r'Mistral shipped the Mistral 5 Nano and Flash open-weight previews.*pre-trained jointly by the Mistral and Nemotron teams')
```

### PASS · e119-prediction-qualifier (qualifier, Nvidia pivot)
> Claim: likely keep leading

Source ([primary-nvidia-frontier-model](https://vectorwire.ai/article/jensen-huang-says-nvidia-will-now-be-a-frontier-ai-model-company-9abdda)): "It "doesn't need to be a frontier general purpose model," Huang said - OpenAI, Anthropic, Gemini and Grok, he expects, will stay ahead there - because Nvidia's "goal is to be close, but through that post-training to be super," where "the general purpose model can't compete"."

```python
def check(ctx):
    return ctx.require('nvidia', r'he expects, will stay ahead there')
```

### PASS · e12-benchmark-count (number, DeepMind medical preprint)
> Claim: twelve benchmarks

Source ([primary-gemini4-medicine-abs](https://arxiv.org/abs/2612.38225)): "We evaluated four Gemini 4 models (Neon, Carbon, Helium, and Hydrogen) alongside Claude Opus 5.5 and GPT-6 Astra across three effort levels on 12 benchmark suites (11,359 tasks) spanning scanned charts, imaging, telehealth, clinical cases, and live software."

```python
def check(ctx):
    return ctx.require('gemini42', r'across three effort levels on 12 benchmark suites')
```

### PASS · e120-post-training-and-defense (attribution, Nvidia pivot)
> Claim: arguing specialized post-training lets open models win in targeted fields and handle ninety-nine percent of cybersecurity defense

Source ([primary-nvidia-frontier-model](https://vectorwire.ai/article/jensen-huang-says-nvidia-will-now-be-a-frontier-ai-model-company-9abdda)): "It "doesn't need to be a frontier general purpose model," Huang said - OpenAI, Anthropic, Gemini and Grok, he expects, will stay ahead there - because Nvidia's "goal is to be close, but through that post-training to be super," where "the general purpose model can't compete". … The same thesis anchors his cybersecurity doctrine: "ninety-nine percent of the cybersecurity work that every company needs to do really ought to be done with open models and free models," Huang argued - "One model attacking us should be defended by swarms of free models… you can't have asymmetry unless one side of it is practically free"."

Note: Huang’s recommendation, not a measured defense success rate.

```python
def check(ctx):
    return ctx.require('nvidia', r'through that post-training to be super,.*the general purpose model can.t compete', r'ninety-nine percent of the cybersecurity work that every company needs to do really ought to be done with open models and free models', note='Huang’s recommendation, not a measured defense success rate.')
```

### PASS · e121-targeted-models (comparison, Nvidia pivot)
> Claim: open models win in targeted fields

Source ([primary-nvidia-frontier-model](https://vectorwire.ai/article/jensen-huang-says-nvidia-will-now-be-a-frontier-ai-model-company-9abdda)): "ANALYSIS The declaration turns Nvidia's open-model work from a sideline into a stated ambition: define the frontier everywhere but language, and sit close enough in language that specialized post-training wins anyway."

Note: Strategic thesis in the report, not demonstrated results.

```python
def check(ctx):
    return ctx.require('nvidia', r'sit close enough in language that specialized post-training wins anyway', note='Strategic thesis in the report, not demonstrated results.')
```

### PASS · e122-cyber-defense-share (number, Nvidia pivot)
> Claim: ninety-nine percent of cybersecurity defense

Source ([primary-nvidia-frontier-model](https://vectorwire.ai/article/jensen-huang-says-nvidia-will-now-be-a-frontier-ai-model-company-9abdda)): "The same thesis anchors his cybersecurity doctrine: "ninety-nine percent of the cybersecurity work that every company needs to do really ought to be done with open models and free models," Huang argued - "One model attacking us should be defended by swarms of free models… you can't have asymmetry unless one side of it is practically free"."

Note: This is an attributed recommendation about cybersecurity work, not measured performance.

```python
def check(ctx):
    return ctx.require('nvidia', r'ninety-nine percent of the cybersecurity work that every company needs to do really ought to be done with open models and free models', note='This is an attributed recommendation about cybersecurity work, not measured performance.')
```

### PASS · e125-tracking-hires (qualifier, Nvidia pivot)
> Claim: intelligence-community tracking hires

Source ([primary-nvidia-frontier-model](https://vectorwire.ai/article/jensen-huang-says-nvidia-will-now-be-a-frontier-ai-model-company-9abdda)): "Nvidia will have a chief compliance officer whose organization "reports directly to the board," Huang said, and has hired veterans of the intelligence community as employees "for the very first time" - "a small team that's gonna grow" - to share information with the US government on end-use concerns. … Business Insider reported this month that Nvidia is building an intelligence team for chip tracking5."

```python
def check(ctx):
    return ctx.require('nvidia', r'has hired veterans of the intelligence community as employees.*end-use concerns', r'Nvidia is building an intelligence team for chip tracking')
```

### PASS · e126-congress-passage (attribution, Nvidia pivot)
> Claim: congressional passage of three export-control bills by a unanimous Senate and a three hundred thirty-one to zero House vote

Source ([primary-nvidia-frontier-model](https://vectorwire.ai/article/jensen-huang-says-nvidia-will-now-be-a-frontier-ai-model-company-9abdda)): "On Monday, Congress sent three chip export-control bills to the president's desk on a 331-0 House vote after unanimous Senate passage, The Verge reported6[3]."

```python
def check(ctx):
    return ctx.require('nvidia', r'Congress sent three chip export-control bills to the president.s desk on a 331-0 House vote after unanimous Senate passage, The Verge reported')
```

### PASS · e127-three-bills (number, Nvidia pivot)
> Claim: three export-control bills

Source ([primary-nvidia-frontier-model](https://vectorwire.ai/article/jensen-huang-says-nvidia-will-now-be-a-frontier-ai-model-company-9abdda)): "On Monday, Congress sent three chip export-control bills to the president's desk on a 331-0 House vote after unanimous Senate passage, The Verge reported6[3]."

```python
def check(ctx):
    return ctx.require('nvidia', r'Congress sent three chip export-control bills')
```

### PASS · e128-unanimous-senate (qualifier, Nvidia pivot)
> Claim: a unanimous Senate

Source ([primary-nvidia-frontier-model](https://vectorwire.ai/article/jensen-huang-says-nvidia-will-now-be-a-frontier-ai-model-company-9abdda)): "On Monday, Congress sent three chip export-control bills to the president's desk on a 331-0 House vote after unanimous Senate passage, The Verge reported6[3]."

```python
def check(ctx):
    return ctx.require('nvidia', r'three chip export-control bills.*after unanimous Senate passage')
```

### PASS · e129-house-vote (number, Nvidia pivot)
> Claim: a three hundred thirty-one to zero House vote

Source ([primary-nvidia-frontier-model](https://vectorwire.ai/article/jensen-huang-says-nvidia-will-now-be-a-frontier-ai-model-company-9abdda)): "On Monday, Congress sent three chip export-control bills to the president's desk on a 331-0 House vote after unanimous Senate passage, The Verge reported6[3]."

```python
def check(ctx):
    return ctx.require('nvidia', r'on a 331-0 House vote after unanimous Senate passage')
```

### PASS · e13-task-count (number, DeepMind medical preprint)
> Claim: eleven thousand three hundred fifty-nine tasks

Source ([primary-gemini4-medicine-abs](https://arxiv.org/abs/2612.38225)): "We evaluated four Gemini 4 models (Neon, Carbon, Helium, and Hydrogen) alongside Claude Opus 5.5 and GPT-6 Astra across three effort levels on 12 benchmark suites (11,359 tasks) spanning scanned charts, imaging, telehealth, clinical cases, and live software."

```python
def check(ctx):
    return ctx.require('gemini42', r'12 benchmark suites \(11,359 tasks\)')
```

### PASS · e130-retained-ownership (attribution, Nvidia pivot)
> Claim: Huang said Nvidia will retain chip ownership through rentals

Source ([primary-nvidia-frontier-model](https://vectorwire.ai/article/jensen-huang-says-nvidia-will-now-be-a-frontier-ai-model-company-9abdda)): ""Wherever there are questions, we will retain ownership of our technology through the entire supply chain," he said. … ◆"Rather than selling the product, we're essentially going to be renting the product," Huang said of chips wherever end-use questions exist1.SINGLE SOURCE"

Note: The statement is conditioned on end-use questions.

```python
def check(ctx):
    return ctx.require('nvidia', r'Wherever there are questions, we will retain ownership of our technology through the entire supply chain', r'Rather than selling the product, we.re essentially going to be renting the product', note='The statement is conditioned on end-use questions.')
```

### PASS · e131-occupytheweb-reaction (attribution, Nvidia pivot)
> Claim: On X, OccupytheWeb praised the strategy alongside an unsupported claim, uncorroborated by Vector Wire, that Nvidia owns HuggingFace

Source ([x-three_cube](https://x.com/three_cube/status/2136223618300551659)): "This is another brilliant strategic move by Jensen on par with the development of CUDA. … AFFILIATION NOTE (scan): External commentator; post contains an unsupported assertion ('Nvidia owns HuggingFace') not corroborated by the primary report."

```python
def check(ctx):
    return ctx.require('three_cube', r'This is another brilliant strategic move by Jensen', r'post contains an unsupported assertion.*Nvidia owns HuggingFace.*not corroborated by the primary report')
```

### PASS · e132-ownership-caveat (qualifier, Nvidia pivot)
> Claim: an unsupported claim, uncorroborated by Vector Wire

Source ([x-three_cube](https://x.com/three_cube/status/2136223618300551659)): "AFFILIATION NOTE (scan): External commentator; post contains an unsupported assertion ('Nvidia owns HuggingFace') not corroborated by the primary report."

```python
def check(ctx):
    return ctx.require('three_cube', r'unsupported assertion.*Nvidia owns HuggingFace.*not corroborated by the primary report')
```

### PASS · e133-ownership-assertion (attribution, Nvidia pivot)
> Claim: Nvidia owns HuggingFace

Source ([x-three_cube](https://x.com/three_cube/status/2136223618300551659)): "Nvidia owns HuggingFace. … AFFILIATION NOTE (scan): External commentator; post contains an unsupported assertion ('Nvidia owns HuggingFace') not corroborated by the primary report."

Note: Only verifies that the X account made the unsupported assertion.

```python
def check(ctx):
    return ctx.require('three_cube', r'\bNvidia owns HuggingFace\.', r'unsupported assertion.*Nvidia owns HuggingFace', note='Only verifies that the X account made the unsupported assertion.')
```

### PASS · e136-largest-customers (comparison, Nvidia pivot)
> Claim: its largest frontier-lab customers

Source ([primary-nvidia-frontier-model](https://vectorwire.ai/article/jensen-huang-says-nvidia-will-now-be-a-frontier-ai-model-company-9abdda)): "If it holds, the near-frontier becomes a commodity layer Nvidia supplies - partially competing with the frontier labs that are also its biggest customers."

Note: This is Vector Wire’s characterization, not a documented customer ranking.

```python
def check(ctx):
    return ctx.require('nvidia', r'the frontier labs that are also its biggest customers', note='This is Vector Wire’s characterization, not a documented customer ranking.')
```

### PASS · e14-no-fine-tuning (qualifier, DeepMind medical preprint)
> Claim: without custom fine-tuning

Source ([primary-gemini4-medicine-abs](https://arxiv.org/abs/2612.38225)): "Without custom fine-tuning or specialization, Gemini 4 formed the full empirical cost-accuracy frontier and led 10 of 12 benchmarks at peak effort."

```python
def check(ctx):
    return ctx.require('gemini42', r'Without custom fine-tuning or specialization, Gemini 4')
```

### PASS · e141-ten-benchmarks (number, DeepMind medical preprint)
> Claim: Leading ten of twelve benchmarks

Source ([primary-gemini4-medicine-abs](https://arxiv.org/abs/2612.38225)): "Without custom fine-tuning or specialization, Gemini 4 formed the full empirical cost-accuracy frontier and led 10 of 12 benchmarks at peak effort."

```python
def check(ctx):
    return ctx.require('gemini42', r'led 10 of 12 benchmarks at peak effort')
```

### PASS · e143-rounded-strict-rate (number, DeepMind medical preprint)
> Claim: twenty-three percent strict completion on multi-file administrative operations

Source ([primary-gemini4-medicine](https://arxiv.org/html/2612.38225)): "A steeper cliff appeared on DAYJOB: Healthcare, where audited models satisfied 83% to 86% of single criteria, yet strict pass@1 topped out at 23.3% on Neon because every check per deliverable had to pass. … Containerized operations tasks (N=50N=50, three rollouts) require inspecting multi-file case folders and saving finished deliverables (appeals, reconciliations, trial forms) to disk."

Note: 23.3% rounds to 23%; this applies to DAYJOB, not all administrative tasks.

```python
def check(ctx):
    return ctx.require('gemini4', r'DAYJOB: Healthcare, where audited models satisfied 83% to 86% of single criteria, yet strict pass@1 topped out at 23\.3% on Neon', r'Containerized operations tasks.*multi-file case folders', note='23.3% rounds to 23%; this applies to DAYJOB, not all administrative tasks.')
```

### PASS · e144-missed-interactions (attribution, DeepMind medical preprint)
> Claim: missed drug interactions

Source ([primary-gemini4-medicine](https://arxiv.org/html/2612.38225)): "In our collaborators' evaluations, these failures spanned misquoted read counts and dates in genomics narratives, a 20.7-point viability overshoot across assays in MelanomaBox, and a dropped lithium-resumption step in Abridge, alongside recurring care-plan gaps (missed same-day obstetric assessment) and missed drug interactions in the Practo tasks."

```python
def check(ctx):
    return ctx.require('gemini4', r'missed drug interactions in the Practo tasks')
```

### PASS · e148-prospective-gates (qualifier, DeepMind medical preprint)
> Claim: Until generalist models pass prospective trials with deterministic guardrails rather than grading well on static or simulated tests

Source ([primary-gemini4-medicine](https://arxiv.org/html/2612.38225)): "Strong benchmark scores do not establish readiness for direct diagnostic or acute-care use; clinical deployment requires deterministic safeguards, source checks, clinician review, prospective trials, and regulatory review."

```python
def check(ctx):
    return ctx.require('gemini4', r'Strong benchmark scores do not establish readiness for direct diagnostic or acute-care use; clinical deployment requires deterministic safeguards, source checks, clinician review, prospective trials, and regulatory review')
```

### PASS · e15-dean-congratulations (attribution, DeepMind medical preprint)
> Claim: On X, Google Chief Scientist Jeff Dean congratulated his former Gemini colleagues

Source ([x-jeffdean](https://x.com/JeffDean/status/2136253509662101849)): "@JeffDean: Congrats to so many of my former @Google Gemini colleagues on the excellent performance of the latest Gemini models on medical tasks! 🎉 https://t.co/FJfkJD8Thp … AFFILIATION NOTE (scan): Google Chief Scientist / former Gemini colleague; company-affiliated voice, not independent evaluation."

```python
def check(ctx):
    return ctx.require('jeffdean', r'@JeffDean: Congrats to so many of my former @Google Gemini colleagues', r'Google Chief Scientist / former Gemini colleague')
```

### PASS · e150-anthropic-count (number, Anthropic notes)
> Claim: Anthropic's two hundred twenty-two cryptography notes

Source ([primary-anthropic-crypto-notes](https://aiweekly.co/alerts/anthropic-dumps-222-cryptography-research-notes-on-github-claims-proofs-of)): "Anthropic published a GitHub repository, anthropics/crypto-notes, containing 222 research notes on cryptography and complexity theory, every one of them marked "By Claude" with no human author on the commit."

```python
def check(ctx):
    return ctx.require('anthropic', r'Anthropic published a GitHub repository, anthropics/crypto-notes, containing 222 research notes on cryptography and complexity theory')
```

### PASS · e152-unverified-plagiarism (qualifier, Anthropic notes)
> Claim: even setting aside unverified plagiarism rumors

Source ([x-amy787](https://x.com/Amy787/status/2136341533653909588)): "@Amy787: Anthropic steals Chinese researchers unpublished report - and says it made by "Claude". … AFFILIATION NOTE (scan): Unverified third-party allegation on X; treat as unconfirmed claim rather than established fact."

```python
def check(ctx):
    return ctx.require('amy787', r'Anthropic steals Chinese researchers unpublished report', r'Unverified third-party allegation on X')
```

### PASS · e156-old-conjectures (qualifier, Anthropic notes)
> Claim: decades-old conjectures

Source ([primary-anthropic-crypto-notes](https://aiweekly.co/alerts/anthropic-dumps-222-cryptography-research-notes-on-github-claims-proofs-of)): "Anthropic Dumps 222 Cryptography Research Notes on GitHub, Claims Proofs of Decades-Old Open Problems"

Note: This describes the headline category, not the age of every claim in the corpus.

```python
def check(ctx):
    return ctx.require('anthropic', r'claims Proofs of Decades-Old Open Problems', note='This describes the headline category, not the age of every claim in the corpus.')
```

### PASS · e157-single-commit (number, Anthropic notes)
> Claim: a single commit

Source ([primary-anthropic-crypto-notes](https://aiweekly.co/alerts/anthropic-dumps-222-cryptography-research-notes-on-github-claims-proofs-of)): "The README calls the material "rough notes and working ideas related to cryptography research," presented "as is," and adds that "Pull requests and issues will not be accepted." The repo went live Tuesday as a single "Initial release" commit, dual-licensed under MIT or CC0."

```python
def check(ctx):
    return ctx.require('anthropic', r'a single "Initial release" commit')
```

### PASS · e158-model-only-credit (qualifier, Anthropic notes)
> Claim: signed only by a model

Source ([primary-anthropic-crypto-notes](https://aiweekly.co/alerts/anthropic-dumps-222-cryptography-research-notes-on-github-claims-proofs-of)): "For the first time a frontier lab has signed a corpus of decades-old open-problem claims entirely to a model; the next move belongs to the experts who have to decide whether the Lean statements actually match the conjectures the notes say they settle. … Anthropic published a GitHub repository, anthropics/crypto-notes, containing 222 research notes on cryptography and complexity theory, every one of them marked "By Claude" with no human author on the commit."

Note: Checks stated credit, not a technical commit signature.

```python
def check(ctx):
    return ctx.require('anthropic', r'signed a corpus of decades-old open-problem claims entirely to a model', r'with no human author on the commit', note='Checks stated credit, not a technical commit signature.')
```

### PASS · e16-dean-role (attribution, DeepMind medical preprint)
> Claim: Google Chief Scientist Jeff Dean

Source ([x-jeffdean](https://x.com/JeffDean/status/2136253509662101849)): "AFFILIATION NOTE (scan): Google Chief Scientist / former Gemini colleague; company-affiliated voice, not independent evaluation."

```python
def check(ctx):
    return ctx.require('jeffdean', r'Google Chief Scientist / former Gemini colleague')
```

### PASS · e165-unnamed-seven (number, OpenAI capability index)
> Claim: seven unnamed models

Source ([primary-openai-rsi-oeci-dealroom](https://dealroom.co/news/184877-openai-reports-22-point-capability-jump-in-2026-citing-seven-hidden-mode/)): "The seven added models were not named or described."

```python
def check(ctx):
    return ctx.require('openai2', r'The seven added models were not named or described')
```

### PASS · e166-private-test-mix (qualifier, OpenAI capability index)
> Claim: unnamed models and private test mixes

Source ([primary-openai-rsi-oeci-dealroom](https://dealroom.co/news/184877-openai-reports-22-point-capability-jump-in-2026-citing-seven-hidden-mode/)): "The seven added models were not named or described. … OECI mirrors the methodology of Epoch AI's Capabilities Index, which combines many benchmark results into one score, but blends public tests with OpenAI's own internal benchmarks."

Note: The test mix includes public tests; it is not exclusively private.

```python
def check(ctx):
    return ctx.require('openai2', r'The seven added models were not named or described', r'blends public tests with OpenAI.s own internal benchmarks', note='The test mix includes public tests; it is not exclusively private.')
```

### PASS · e169-unreconciled-scorecard (qualifier, OpenAI capability index)
> Claim: self-graded scorecards that do not even reconcile earlier numbers on the same page

Source ([primary-openai-rsi-oeci-dealroom](https://dealroom.co/news/184877-openai-reports-22-point-capability-jump-in-2026-citing-seven-hidden-mode/)): "The signal: This is a company-reported claim of faster progress, not independently verified proof. … OpenAI's own November figure estimated frontier growth of 16.4 OECI points a year since August 2025; that text still sits on the page, and the update does not reconcile it with the new numbers."

Note: Company-reported does not mean all underlying tests are proprietary.

```python
def check(ctx):
    return ctx.require('openai2', r'company-reported claim of faster progress, not independently verified proof', r'that text still sits on the page, and the update does not reconcile it with the new numbers', note='Company-reported does not mean all underlying tests are proprietary.')
```

### PASS · e177-largest-checks (comparison, Nvidia pivot)
> Claim: the frontier labs writing Nvidia's largest checks

Source ([primary-nvidia-frontier-model](https://vectorwire.ai/article/jensen-huang-says-nvidia-will-now-be-a-frontier-ai-model-company-9abdda)): "If it holds, the near-frontier becomes a commodity layer Nvidia supplies - partially competing with the frontier labs that are also its biggest customers."

Note: Verifies the report’s characterization, not individual payments.

```python
def check(ctx):
    return ctx.require('nvidia', r'the frontier labs that are also its biggest customers', note='Verifies the report’s characterization, not individual payments.')
```

### PASS · e18-gemini-leads (comparison, DeepMind medical preprint)
> Claim: Gemini four led ten of twelve suites

Source ([primary-gemini4-medicine](https://arxiv.org/html/2612.38225)): "At peak effort, the Gemini 4 family led 10 of 12 benchmarks spanning interactive software agents, long scanned charts, audio-visual telehealth, and medical imaging, while GPT-6 Astra held narrow leads on HealthBench Professional and AMIE Multimodal."

```python
def check(ctx):
    return ctx.require('gemini4', r'At peak effort, the Gemini 4 family led 10 of 12 benchmarks')
```

### PASS · e19-ten-of-twelve (number, DeepMind medical preprint)
> Claim: ten of twelve suites

Source ([primary-gemini4-medicine-abs](https://arxiv.org/abs/2612.38225)): "Without custom fine-tuning or specialization, Gemini 4 formed the full empirical cost-accuracy frontier and led 10 of 12 benchmarks at peak effort."

```python
def check(ctx):
    return ctx.require('gemini42', r'led 10 of 12 benchmarks at peak effort')
```

### PASS · e22-unsolved-case (qualifier, DeepMind medical preprint)
> Claim: unsolved newborn genome

Source ([x-kimmonismus](https://x.com/kimmonismus/status/2136210189905023273)): "Gemini 4 topped 10 of 12 medical benchmarks and identified a potentially diagnostic genetic variant in a newborn whose case had remained unsolved."

```python
def check(ctx):
    return ctx.require('kimmonismus', r'genetic variant in a newborn whose case had remained unsolved')
```

### PASS · e23-detected-errors (number, DeepMind medical preprint)
> Claim: caught twenty-three of thirty planted prescription errors

Source ([x-kimmonismus](https://x.com/kimmonismus/status/2136210189905023273)): "It also caught 23 of 30 deliberately planted prescription errors."

```python
def check(ctx):
    return ctx.require('kimmonismus', r'caught 23 of 30 deliberately planted prescription errors')
```

### PASS · e24-planted-errors (qualifier, DeepMind medical preprint)
> Claim: planted prescription errors

Source ([x-kimmonismus](https://x.com/kimmonismus/status/2136210189905023273)): "It also caught 23 of 30 deliberately planted prescription errors."

```python
def check(ctx):
    return ctx.require('kimmonismus', r'deliberately planted prescription errors')
```

### PASS · e27-neon-leads (comparison, DeepMind medical preprint)
> Claim: Neon led overall

Source ([primary-gemini4-medicine](https://arxiv.org/html/2612.38225)): "On the unweighted macro-average, Neon ranked first (67.0%) and Helium ranked second (65.1%), ahead of Claude Opus 5.5 and Astra, and all four Gemini 4 models posted higher peak means than Astra."

```python
def check(ctx):
    return ctx.require('gemini4', r'On the unweighted macro-average, Neon ranked first')
```

### PASS · e28-neon-score (number, DeepMind medical preprint)
> Claim: sixty-seven point zero five percent

Source ([primary-gemini4-medicine](https://arxiv.org/html/2612.38225)): "Gemini 4 Neon (xhigh) 67.05 69.67 … 12-bench macro (%)"

```python
def check(ctx):
    return ctx.require('gemini4', r'Gemini 4 Neon \(xhigh\)\s+67\.05\s+69\.67', r'12-bench macro \(%\)')
```

### PASS · e29-neon-cost (comparison, DeepMind medical preprint)
> Claim: two point six times lower estimated API cost than Opus five point five

Source ([primary-gemini4-medicine](https://arxiv.org/html/2612.38225)): "At peak effort, Neon achieved a 2.6-fold lower estimated API cost than Opus 5.5 and also cost less than Astra."

```python
def check(ctx):
    return ctx.require('gemini4', r'Neon achieved a 2\.6-fold lower estimated API cost than Opus 5\.5')
```

### PASS · e30-neon-cost-factor (number, DeepMind medical preprint)
> Claim: two point six times

Source ([primary-gemini4-medicine-abs](https://arxiv.org/abs/2612.38225)): "Neon achieved the highest overall average at 2.6-fold lower estimated API cost than Opus 5.5, the top evaluated external model, and Helium matched Opus 5.5's accuracy at 6.1-fold lower cost."

```python
def check(ctx):
    return ctx.require('gemini42', r'Neon achieved the highest overall average at 2\.6-fold lower estimated API cost than Opus 5\.5')
```

### PASS · e31-cost-estimate (qualifier, DeepMind medical preprint)
> Claim: estimated API cost

Source ([primary-gemini4-medicine](https://arxiv.org/html/2612.38225)): "At peak effort, Neon achieved a 2.6-fold lower estimated API cost than Opus 5.5 and also cost less than Astra."

```python
def check(ctx):
    return ctx.require('gemini4', r'Neon achieved a 2\.6-fold lower estimated API cost')
```

### PASS · e32-helium-accuracy (comparison, DeepMind medical preprint)
> Claim: Helium matched Opus five point five

Source ([primary-gemini4-medicine-abs](https://arxiv.org/abs/2612.38225)): "Neon achieved the highest overall average at 2.6-fold lower estimated API cost than Opus 5.5, the top evaluated external model, and Helium matched Opus 5.5's accuracy at 6.1-fold lower cost."

```python
def check(ctx):
    return ctx.require('gemini42', r'Helium matched Opus 5\.5.s accuracy')
```

### PASS · e33-helium-cost (comparison, DeepMind medical preprint)
> Claim: six point one times lower cost

Source ([primary-gemini4-medicine](https://arxiv.org/html/2612.38225)): "Under provisional pricing, Helium achieved a 6.1-fold lower cost than Opus 5.5 and a 2.8-fold lower cost than Astra."

```python
def check(ctx):
    return ctx.require('gemini4', r'Under provisional pricing, Helium achieved a 6\.1-fold lower cost than Opus 5\.5')
```

### PASS · e34-helium-factor (number, DeepMind medical preprint)
> Claim: six point one times

Source ([primary-gemini4-medicine-abs](https://arxiv.org/abs/2612.38225)): "Neon achieved the highest overall average at 2.6-fold lower estimated API cost than Opus 5.5, the top evaluated external model, and Helium matched Opus 5.5's accuracy at 6.1-fold lower cost."

```python
def check(ctx):
    return ctx.require('gemini42', r'Helium matched Opus 5\.5.s accuracy at 6\.1-fold lower cost')
```

### PASS · e35-provisional-price (qualifier, DeepMind medical preprint)
> Claim: on provisional pricing

Source ([primary-gemini4-medicine](https://arxiv.org/html/2612.38225)): "Gemini 4 Helium uses provisional Gemini 4 Hydrogen-tier pricing ($1.50/$0.075/$7.50 per million tokens; Appendix C)."

```python
def check(ctx):
    return ctx.require('gemini4', r'Helium uses provisional Gemini 4 Hydrogen-tier pricing')
```

### PASS · e37-astra-leads (comparison, DeepMind medical preprint)
> Claim: GPT-6 Astra led HealthBench Professional and AMIE Multimodal

Source ([primary-gemini4-medicine](https://arxiv.org/html/2612.38225)): "At peak effort, the Gemini 4 family led 10 of 12 benchmarks spanning interactive software agents, long scanned charts, audio-visual telehealth, and medical imaging, while GPT-6 Astra held narrow leads on HealthBench Professional and AMIE Multimodal."

```python
def check(ctx):
    return ctx.require('gemini4', r'GPT-6 Astra held narrow leads on HealthBench Professional and AMIE Multimodal')
```

### PASS · e38-ecg-edge (comparison, DeepMind medical preprint)
> Claim: Opus five point five edged Neon on electrocardiograms

Source ([primary-gemini4-medicine](https://arxiv.org/html/2612.38225)): "Gemini 4 leads audio-visual telehealth, Specialist Multimodal, and every MedGemma imaging dataset, with the widest gaps on telehealth and fundus grading, while GPT-6 Astra edges Carbon and Helium on AMIE Multimodal and Claude Opus 5.5 edges Neon on rendered 12-lead ECGs (all 18 settings in Table B.1)."

```python
def check(ctx):
    return ctx.require('gemini4', r'Claude Opus 5\.5 edges Neon on rendered 12-lead ECGs')
```

### PASS · e39-not-significant (qualifier, DeepMind medical preprint)
> Claim: Neon's overall margin over Opus five point five was not statistically significant

Source ([primary-gemini4-medicine](https://arxiv.org/html/2612.38225)): "Against Opus 5.5, Neon won 11 of 12 benchmarks, yet its overall margin was not statistically significant (p=0.10p=0.10) because one large loss on AMIE Multimodal offset the remaining gains."

```python
def check(ctx):
    return ctx.require('gemini4', r'Against Opus 5\.5, Neon won 11 of 12 benchmarks, yet its overall margin was not statistically significant')
```

### PASS · e41-simulated-interviews (qualifier, DeepMind medical preprint)
> Claim: simulated interviews

Source ([primary-gemini4-medicine](https://arxiv.org/html/2612.38225)): "Neon trailed Claude Opus 5.5 slightly on rendered 12-lead electrocardiograms, Neon and Gemini 4 Hydrogen closed simulated AMIE Multimodal interviews early, and strict pass@1 stayed low for every family on DAYJOB: Healthcare."

```python
def check(ctx):
    return ctx.require('gemini4', r'closed simulated AMIE Multimodal interviews early')
```

### PASS · e42-external-sweep (comparison, DeepMind medical preprint)
> Claim: it swept all seven external suites

Source ([primary-gemini4-medicine](https://arxiv.org/html/2612.38225)): "Across the seven independent external suites alone, Neon won every benchmark against Opus 5.5 (p=0.016p=0.016)."

Note: The sweep is against Opus 5.5, not the full field.

```python
def check(ctx):
    return ctx.require('gemini4', r'Across the seven independent external suites alone, Neon won every benchmark against Opus 5\.5', note='The sweep is against Opus 5.5, not the full field.')
```

### PASS · e43-seven-suites (number, DeepMind medical preprint)
> Claim: all seven external suites

Source ([primary-gemini4-medicine](https://arxiv.org/html/2612.38225)): "Across the seven independent external suites alone, Neon won every benchmark against Opus 5.5 (p=0.016p=0.016)."

```python
def check(ctx):
    return ctx.require('gemini4', r'Across the seven independent external suites alone, Neon won every benchmark against Opus 5\.5')
```

### PASS · e44-strict-metric (qualifier, DeepMind medical preprint)
> Claim: Strict pass at one on multi-file administrative operations

Source ([primary-gemini4-medicine](https://arxiv.org/html/2612.38225)): "On administrative and multi-file benchmarks, strict all-or-nothing pass@1 masked high accuracy on individual sub-checks."

```python
def check(ctx):
    return ctx.require('gemini4', r'On administrative and multi-file benchmarks, strict all-or-nothing pass@1 masked high accuracy on individual sub-checks')
```

### PASS · e45-strict-rate (number, DeepMind medical preprint)
> Claim: Strict pass at one on multi-file administrative operations reached just twenty-three point three percent

Source ([primary-gemini4-medicine](https://arxiv.org/html/2612.38225)): "A steeper cliff appeared on DAYJOB: Healthcare, where audited models satisfied 83% to 86% of single criteria, yet strict pass@1 topped out at 23.3% on Neon because every check per deliverable had to pass. … Containerized operations tasks (N=50N=50, three rollouts) require inspecting multi-file case folders and saving finished deliverables (appeals, reconciliations, trial forms) to disk."

```python
def check(ctx):
    return ctx.require('gemini4', r'DAYJOB: Healthcare, where audited models satisfied 83% to 86% of single criteria, yet strict pass@1 topped out at 23\.3% on Neon', r'Containerized operations tasks.*multi-file case folders')
```

### PASS · e46-cache-adjusted-edge (comparison, DeepMind medical preprint)
> Claim: equalizing cache assumptions narrowed Neon's cost edge to one point nine times

Source ([primary-gemini4-medicine](https://arxiv.org/html/2612.38225)): "Equalizing agentic cache rates narrows the peak-effort cost gap against Opus 5.5 to roughly 1.9-fold for Gemini 4 Neon and 4.3- to 4.4-fold for Gemini 4 Helium, and preserves the eight-point frontier."

```python
def check(ctx):
    return ctx.require('gemini4', r'Equalizing agentic cache rates narrows the peak-effort cost gap against Opus 5\.5 to roughly 1\.9-fold for Gemini 4 Neon')
```

### PASS · e47-cache-assumptions (qualifier, DeepMind medical preprint)
> Claim: equalizing cache assumptions

Source ([primary-gemini4-medicine](https://arxiv.org/html/2612.38225)): "Because primary cost estimates paired a standardized Gemini 4 cache share with provider-logged external caching, we also tested equalized agentic prefix-cache rates at 96% or at Opus 5.5's observed 85.7% mean (Appendix C)."

```python
def check(ctx):
    return ctx.require('gemini4', r'we also tested equalized agentic prefix-cache rates')
```

### PASS · e49-offline-practo (qualifier, DeepMind medical preprint)
> Claim: offline Practo test

Source ([primary-gemini4-medicine](https://arxiv.org/html/2612.38225)): "Practo, which operates outpatient EHR and digital prescribing tools in India, ran an offline evaluation comparing Gemini 4 Argon with Gemini 3.1 Pro on two de-identified outpatient tasks, executing three independent runs per model and task with clinician grading."

```python
def check(ctx):
    return ctx.require('gemini4', r'Practo, which operates outpatient EHR and digital prescribing tools in India, ran an offline evaluation')
```

### PASS · e51-seven-missed (number, DeepMind medical preprint)
> Claim: missing seven errors

Source ([primary-gemini4-medicine](https://arxiv.org/html/2612.38225)): "On the e-prescription task, Gemini 4 Argon missed seven planted prescribing errors out of 30 checks across the three runs, including a QT-prolonging drug-drug interaction."

```python
def check(ctx):
    return ctx.require('gemini4', r'Gemini 4 Argon missed seven planted prescribing errors out of 30 checks')
```

### PASS · e52-pilot-count (number, DeepMind medical preprint)
> Claim: Six partner pilots

Source ([primary-gemini4-medicine](https://arxiv.org/html/2612.38225)): "The six partner studies (Section 4) were small, exploratory pilots run offline or in research sandboxes on earlier Gemini 4 Argon (now deprecated) and Gemini 4 Carbon model variants, with Johns Hopkins evaluating Gemini 4 in an ongoing trial with blinded outcomes."

```python
def check(ctx):
    return ctx.require('gemini4', r'The six partner studies .* were small, exploratory pilots')
```

### PASS · e53-earlier-variants (qualifier, DeepMind medical preprint)
> Claim: on earlier Argon and Carbon variants

Source ([primary-gemini4-medicine](https://arxiv.org/html/2612.38225)): "The six partner studies (Section 4) were small, exploratory pilots run offline or in research sandboxes on earlier Gemini 4 Argon (now deprecated) and Gemini 4 Carbon model variants, with Johns Hopkins evaluating Gemini 4 in an ongoing trial with blinded outcomes."

```python
def check(ctx):
    return ctx.require('gemini4', r'on earlier Gemini 4 Argon \(now deprecated\) and Gemini 4 Carbon model variants')
```

### PASS · e54-pilot-findings (attribution, DeepMind medical preprint)
> Claim: Six partner pilots on earlier Argon and Carbon variants uncovered data bugs and safety contradictions

Source ([primary-gemini4-medicine](https://arxiv.org/html/2612.38225)): "Across all six partner workflows, direct code execution and multi-source retrieval enabled Gemini 4 Argon and Gemini 4 Carbon to inspect raw genetics tables, sequencing alignments, compound libraries, and multi-note EHR charts firsthand. … Models surfaced upstream data anomalies, mapping artifacts, prescribing errors, and clinical safety contradictions before final conclusions were reached. … The six partner studies (Section 4) were small, exploratory pilots run offline or in research sandboxes on earlier Gemini 4 Argon (now deprecated) and Gemini 4 Carbon model variants, with Johns Hopkins evaluating Gemini 4 in an ongoing trial with blinded outcomes."

```python
def check(ctx):
    return ctx.require('gemini4', r'Across all six partner workflows, direct code execution and multi-source retrieval enabled Gemini 4 Argon and Gemini 4 Carbon', r'Models surfaced upstream data anomalies, mapping artifacts, prescribing errors, and clinical safety contradictions', r'on earlier Gemini 4 Argon \(now deprecated\) and Gemini 4 Carbon model variants')
```

### PASS · e55-audit-findings (attribution, DeepMind medical preprint)
> Claim: audits flagged misquoted counts, a twenty-point-seven-point drug forecast overshoot, and an omitted lithium restart step

Source ([primary-gemini4-medicine](https://arxiv.org/html/2612.38225)): "In our collaborators' evaluations, these failures spanned misquoted read counts and dates in genomics narratives, a 20.7-point viability overshoot across assays in MelanomaBox, and a dropped lithium-resumption step in Abridge, alongside recurring care-plan gaps (missed same-day obstetric assessment) and missed drug interactions in the Practo tasks."

```python
def check(ctx):
    return ctx.require('gemini4', r'misquoted read counts and dates in genomics narratives, a 20\.7-point viability overshoot across assays in MelanomaBox, and a dropped lithium-resumption step in Abridge')
```

### PASS · e56-forecast-overshoot (number, DeepMind medical preprint)
> Claim: a twenty-point-seven-point drug forecast overshoot

Source ([primary-gemini4-medicine](https://arxiv.org/html/2612.38225)): "It predicted 22.6% viability (90% predictive interval 15.8-31.4%), overshooting suppression by 20.7 percentage points and missing its own uncertainty interval."

```python
def check(ctx):
    return ctx.require('gemini4', r'overshooting suppression by 20\.7 percentage points')
```

### PASS · e57-attribution-row (attribution, Anthropic notes)
> Claim: an attribution row flared on X over Anthropic's GitHub repository

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-25/audit/sources/2026-12-25/scan-framing.txt)): "STORY: Anthropic Releases 222 Claude-Authored Cryptography Notes on GitHub Amid Attribution Backlash"

```python
def check(ctx):
    return ctx.require('framing', r'Anthropic Releases 222 Claude-Authored Cryptography Notes on GitHub Amid Attribution Backlash')
```

### PASS · e58-repo-release (attribution, Anthropic notes)
> Claim: Anthropic's GitHub repository of two hundred twenty-two cryptography and complexity notes posted Tuesday

Source ([primary-anthropic-crypto-notes](https://aiweekly.co/alerts/anthropic-dumps-222-cryptography-research-notes-on-github-claims-proofs-of)): "Anthropic published a GitHub repository, anthropics/crypto-notes, containing 222 research notes on cryptography and complexity theory, every one of them marked "By Claude" with no human author on the commit. … The README calls the material "rough notes and working ideas related to cryptography research," presented "as is," and adds that "Pull requests and issues will not be accepted." The repo went live Tuesday as a single "Initial release" commit, dual-licensed under MIT or CC0."

```python
def check(ctx):
    return ctx.require('anthropic', r'Anthropic published a GitHub repository, anthropics/crypto-notes, containing 222 research notes on cryptography and complexity theory', r'The repo went live Tuesday')
```

### PASS · e59-corpus-count (number, Anthropic notes)
> Claim: two hundred twenty-two cryptography and complexity notes

Source ([primary-anthropic-crypto-notes](https://aiweekly.co/alerts/anthropic-dumps-222-cryptography-research-notes-on-github-claims-proofs-of)): "Anthropic published a GitHub repository, anthropics/crypto-notes, containing 222 research notes on cryptography and complexity theory, every one of them marked "By Claude" with no human author on the commit."

```python
def check(ctx):
    return ctx.require('anthropic', r'containing 222 research notes on cryptography and complexity theory')
```

### PASS · e60-tuesday-release (qualifier, Anthropic notes)
> Claim: posted Tuesday

Source ([primary-anthropic-crypto-notes](https://aiweekly.co/alerts/anthropic-dumps-222-cryptography-research-notes-on-github-claims-proofs-of)): "The README calls the material "rough notes and working ideas related to cryptography research," presented "as is," and adds that "Pull requests and issues will not be accepted." The repo went live Tuesday as a single "Initial release" commit, dual-licensed under MIT or CC0."

```python
def check(ctx):
    return ctx.require('anthropic', r'The repo went live Tuesday')
```

### PASS · e61-signatures (attribution, Anthropic notes)
> Claim: every one signed By Claude with no human author

Source ([primary-anthropic-crypto-notes](https://aiweekly.co/alerts/anthropic-dumps-222-cryptography-research-notes-on-github-claims-proofs-of)): "Anthropic published a GitHub repository, anthropics/crypto-notes, containing 222 research notes on cryptography and complexity theory, every one of them marked "By Claude" with no human author on the commit."

Note: This verifies displayed attribution, not the absence of human involvement.

```python
def check(ctx):
    return ctx.require('anthropic', r'every one of them marked "By Claude" with no human author on the commit', note='This verifies displayed attribution, not the absence of human involvement.')
```

### PASS · e62-by-claude (quote, Anthropic notes)
> Claim: By Claude

Source ([primary-anthropic-crypto-notes](https://aiweekly.co/alerts/anthropic-dumps-222-cryptography-research-notes-on-github-claims-proofs-of)): "Anthropic published a GitHub repository, anthropics/crypto-notes, containing 222 research notes on cryptography and complexity theory, every one of them marked "By Claude" with no human author on the commit."

```python
def check(ctx):
    return ctx.require('anthropic', r'marked "By Claude"')
```

### PASS · e63-no-human-credit (qualifier, Anthropic notes)
> Claim: with no human author

Source ([primary-anthropic-crypto-notes](https://aiweekly.co/alerts/anthropic-dumps-222-cryptography-research-notes-on-github-claims-proofs-of)): "Anthropic published a GitHub repository, anthropics/crypto-notes, containing 222 research notes on cryptography and complexity theory, every one of them marked "By Claude" with no human author on the commit."

Note: The source describes credit on the commit.

```python
def check(ctx):
    return ctx.require('anthropic', r'with no human author on the commit', note='The source describes credit on the commit.')
```

### PASS · e64-unverified-post (qualifier, Anthropic notes)
> Claim: An unverified post

Source ([x-amy787](https://x.com/Amy787/status/2136341533653909588)): "AFFILIATION NOTE (scan): Unverified third-party allegation on X; treat as unconfirmed claim rather than established fact."

```python
def check(ctx):
    return ctx.require('amy787', r'Unverified third-party allegation on X')
```

### PASS · e67-copying-allegation (attribution, Anthropic notes)
> Claim: alleging Anthropic copied an unpublished Chinese report and left the researchers' names inside

Source ([x-amy787](https://x.com/Amy787/status/2136341533653909588)): "@Amy787: Anthropic steals Chinese researchers unpublished report - and says it made by "Claude". … But Claude even leaves the Chinese researchers names on the report. … AFFILIATION NOTE (scan): Unverified third-party allegation on X; treat as unconfirmed claim rather than established fact."

Note: Supports attribution of the allegation only.

```python
def check(ctx):
    return ctx.require('amy787', r'Anthropic steals Chinese researchers unpublished report', r'Claude even leaves the Chinese researchers names on the report', r'Unverified third-party allegation on X', note='Supports attribution of the allegation only.')
```

### PASS · e68-unpublished-report (qualifier, Anthropic notes)
> Claim: an unpublished Chinese report

Source ([x-amy787](https://x.com/Amy787/status/2136341533653909588)): "@Amy787: Anthropic steals Chinese researchers unpublished report - and says it made by "Claude"."

Note: Unverified allegation, not a verified description of a document.

```python
def check(ctx):
    return ctx.require('amy787', r'Chinese researchers unpublished report', note='Unverified allegation, not a verified description of a document.')
```

### PASS · e70-corpus-topics (attribution, Anthropic notes)
> Claim: AI Weekly noted the corpus pairs Lean proof files for open problems like the Aaronson-Ambainis conjecture, a Kolmogorov circuit lower bound, and graph isomorphism with analyses of Bitcoin's post-quantum proposal and Zcash's Tachyon redesign

Source ([primary-anthropic-crypto-notes](https://aiweekly.co/alerts/anthropic-dumps-222-cryptography-research-notes-on-github-claims-proofs-of)): "The repo includes a claimed proof of the Aaronson-Ambainis conjecture, open since 2008, and note 139 claims a superlinear circuit lower bound that disproves a Kolmogorov conjecture whose previous bound "stood near 3n for about thirty years," officechai reported. … A third claims graph isomorphism in n^O(log n) time, shaving a logarithm off the exponent in Babai's quasipolynomial algorithm. … The proofs ship with Lean files intended to be machine-checked. … Note 000011 is a 17-chapter review of a proposed Bitcoin upgrade combining P-521 elliptic-curve signatures with a hash-based backup called SHRINCS, and it flags concrete breakage in payment channels: "If they signed only for the ECC leaf and it is disabled, either party can freeze the other's money," Bitcoin Magazine reported. … The same note works out that "a block holds 4,728 payments made with today's Taproot outputs, 3,361 payments through P-521 leaves and 321 through stateless SHRINCS backups." A second note, 000012, uses Zcash's proposed Tachyon redesign as a stress test for replacing elliptic curves with hash- and lattice-based cryptography, opening by calling Zcash "perhaps the most sophisticated cryptography ever deployed." … Two notes examine post-quantum upgrades to existing cryptocurrencies."

Note: Checks coverage of topics, not correctness of the claims.

```python
def check(ctx):
    return ctx.require('anthropic', r'claimed proof of the Aaronson-Ambainis conjecture', r'superlinear circuit lower bound that disproves a Kolmogorov conjecture', r'A third claims graph isomorphism', r'The proofs ship with Lean files intended to be machine-checked', r'review of a proposed Bitcoin upgrade', r'Zcash.s proposed Tachyon redesign', r'Two notes examine post-quantum upgrades', note='Checks coverage of topics, not correctness of the claims.')
```

### PASS · e72-zec-move (number, Anthropic notes)
> Claim: ZEC twenty-two percent

Source ([primary-anthropic-crypto-notes](https://aiweekly.co/alerts/anthropic-dumps-222-cryptography-research-notes-on-github-claims-proofs-of)): "ZEC climbed 22.27% to $756.50 after trading below $600 earlier Tuesday, and bitcoin gained roughly 7% to an intraday high of $49,537 on Bitstamp, news.bitcoin.com reported."

Note: 22.27% rounds to 22% at whole-percent precision.

```python
def check(ctx):
    return ctx.require('anthropic', r'ZEC climbed 22\.27%', note='22.27% rounds to 22% at whole-percent precision.')
```

### PASS · e73-bitcoin-move (number, Anthropic notes)
> Claim: bitcoin seven percent

Source ([primary-anthropic-crypto-notes](https://aiweekly.co/alerts/anthropic-dumps-222-cryptography-research-notes-on-github-claims-proofs-of)): "ZEC climbed 22.27% to $756.50 after trading below $600 earlier Tuesday, and bitcoin gained roughly 7% to an intraday high of $49,537 on Bitstamp, news.bitcoin.com reported."

Note: Reported as an approximation.

```python
def check(ctx):
    return ctx.require('anthropic', r'bitcoin gained roughly 7%', note='Reported as an approximation.')
```

### PASS · e74-market-timing (qualifier, Anthropic notes)
> Claim: Tuesday before expert review

Source ([primary-anthropic-crypto-notes](https://aiweekly.co/alerts/anthropic-dumps-222-cryptography-research-notes-on-github-claims-proofs-of)): "Crypto markets moved before the notes had been read. … ZEC climbed 22.27% to $756.50 after trading below $600 earlier Tuesday, and bitcoin gained roughly 7% to an intraday high of $49,537 on Bitstamp, news.bitcoin.com reported."

```python
def check(ctx):
    return ctx.require('anthropic', r'Crypto markets moved before the notes had been read', r'ZEC climbed 22\.27%.*earlier Tuesday, and bitcoin gained roughly 7%')
```

### PASS · e77-dual-license (qualifier, Anthropic notes)
> Claim: under MIT and CC0 licenses

Source ([primary-anthropic-crypto-notes-github](https://github.com/anthropics/crypto-notes)): "The contents are dual-licensed under MIT or CC0 1.0."

Note: Alternative licenses; third-party material keeps its own license.

```python
def check(ctx):
    return ctx.require('anthropic2', r'The contents are dual-licensed under MIT or CC0 1\.0', note='Alternative licenses; third-party material keeps its own license.')
```

### PASS · e79-unreviewed-proofs (qualifier, Anthropic notes)
> Claim: unreviewed proofs

Source ([primary-anthropic-crypto-notes](https://aiweekly.co/alerts/anthropic-dumps-222-cryptography-research-notes-on-github-claims-proofs-of)): "The proofs ship with Lean files intended to be machine-checked. … None have been peer reviewed."

Note: The source describes proof claims without peer review, not verified proofs.

```python
def check(ctx):
    return ctx.require('anthropic', r'The proofs ship with Lean files intended to be machine-checked', r'None have been peer reviewed', note='The source describes proof claims without peer review, not verified proofs.')
```

### PASS · e82-dealroom-update (attribution, OpenAI capability index)
> Claim: Dealroom News reported early Friday on OpenAI's December twenty-third update to its Jagged Frontier report, adding seven unnamed internal models to its OpenAI Capabilities Index

Source ([primary-openai-rsi-oeci-dealroom](https://dealroom.co/news/184877-openai-reports-22-point-capability-jump-in-2026-citing-seven-hidden-mode/)): "NewsDec 25, 2026, 05:27 UTC … OpenAI on December 23 updated its "Research acceleration: The jagged frontier" report, adding seven previously unpublished internal models to OECI, its aggregate measure of model capabilities. … The seven added models were not named or described."

```python
def check(ctx):
    return ctx.require('openai2', r'Dec 25, 2026, 05:27 UTC', r'OpenAI on December 23 updated its "Research acceleration: The jagged frontier" report, adding seven previously unpublished internal models to OECI', r'The seven added models were not named or described')
```

### PASS · e83-early-friday (qualifier, OpenAI capability index)
> Claim: early Friday

Source ([primary-openai-rsi-oeci-dealroom](https://dealroom.co/news/184877-openai-reports-22-point-capability-jump-in-2026-citing-seven-hidden-mode/)): "NewsDec 25, 2026, 05:27 UTC"

Note: December 25, 2026 was Friday; early refers to UTC.

```python
def check(ctx):
    return ctx.require('openai2', r'Dec 25, 2026, 05:27 UTC', note='December 25, 2026 was Friday; early refers to UTC.')
```

### PASS · e84-update-date (number, OpenAI capability index)
> Claim: December twenty-third update

Source ([primary-openai-rsi-oeci-dealroom](https://dealroom.co/news/184877-openai-reports-22-point-capability-jump-in-2026-citing-seven-hidden-mode/)): "OpenAI on December 23 updated its "Research acceleration: The jagged frontier" report, adding seven previously unpublished internal models to OECI, its aggregate measure of model capabilities."

```python
def check(ctx):
    return ctx.require('openai2', r'OpenAI on December 23 updated its "Research acceleration: The jagged frontier" report')
```

### PASS · e85-seven-models (number, OpenAI capability index)
> Claim: seven unnamed internal models

Source ([primary-openai-rsi-oeci-dealroom](https://dealroom.co/news/184877-openai-reports-22-point-capability-jump-in-2026-citing-seven-hidden-mode/)): "OpenAI on December 23 updated its "Research acceleration: The jagged frontier" report, adding seven previously unpublished internal models to OECI, its aggregate measure of model capabilities. … The seven added models were not named or described."

```python
def check(ctx):
    return ctx.require('openai2', r'adding seven previously unpublished internal models to OECI', r'The seven added models were not named or described')
```

### PASS · e86-unnamed-internal (qualifier, OpenAI capability index)
> Claim: unnamed internal models

Source ([primary-openai-rsi-oeci-dealroom](https://dealroom.co/news/184877-openai-reports-22-point-capability-jump-in-2026-citing-seven-hidden-mode/)): "OpenAI on December 23 updated its "Research acceleration: The jagged frontier" report, adding seven previously unpublished internal models to OECI, its aggregate measure of model capabilities. … The seven added models were not named or described."

```python
def check(ctx):
    return ctx.require('openai2', r'previously unpublished internal models', r'The seven added models were not named or described')
```

### PASS · e87-reported-metrics (attribution, OpenAI capability index)
> Claim: OpenAI says its top score climbed roughly twenty-two points in twenty twenty-six after a nine-point gain in twenty twenty-five, while logged experiments per active experimenter reached two point eight three times the twenty twenty-five baseline and median daily API-valued usage cost fell forty-four percent as token use rose three percent

Source ([primary-openai-rsi-oeci-dealroom](https://dealroom.co/news/184877-openai-reports-22-point-capability-jump-in-2026-citing-seven-hidden-mode/)): "On that basis, its highest score rose about 22 points in 2026, after gaining roughly 9 points in 2025. … Logged experiments per active experimenter reached 2.83 times the 2025 baseline, up from 1.68 times a month earlier. … Median daily usage valued at API list prices fell 44%, while median token use rose 3% - a drop OpenAI attributes to cheaper, more efficient models."

Note: The earlier gain was approximate, and the 3% is for median token use.

```python
def check(ctx):
    return ctx.require('openai2', r'its highest score rose about 22 points in 2026, after gaining roughly 9 points in 2025', r'Logged experiments per active experimenter reached 2\.83 times the 2025 baseline', r'Median daily usage valued at API list prices fell 44%, while median token use rose 3%', note='The earlier gain was approximate, and the 3% is for median token use.')
```

### PASS · e88-annual-gain (number, OpenAI capability index)
> Claim: roughly twenty-two points in twenty twenty-six

Source ([primary-openai-rsi-oeci-dealroom](https://dealroom.co/news/184877-openai-reports-22-point-capability-jump-in-2026-citing-seven-hidden-mode/)): "On that basis, its highest score rose about 22 points in 2026, after gaining roughly 9 points in 2025."

```python
def check(ctx):
    return ctx.require('openai2', r'its highest score rose about 22 points in 2026')
```

### PASS · e89-about-twenty-two (qualifier, OpenAI capability index)
> Claim: roughly twenty-two points

Source ([primary-openai-rsi-oeci-dealroom](https://dealroom.co/news/184877-openai-reports-22-point-capability-jump-in-2026-citing-seven-hidden-mode/)): "On that basis, its highest score rose about 22 points in 2026, after gaining roughly 9 points in 2025."

```python
def check(ctx):
    return ctx.require('openai2', r'highest score rose about 22 points')
```

### PASS · e92-experiments-ratio (comparison, OpenAI capability index)
> Claim: logged experiments per active experimenter reached two point eight three times the twenty twenty-five baseline

Source ([primary-openai-rsi-oeci-dealroom](https://dealroom.co/news/184877-openai-reports-22-point-capability-jump-in-2026-citing-seven-hidden-mode/)): "Logged experiments per active experimenter reached 2.83 times the 2025 baseline, up from 1.68 times a month earlier."

```python
def check(ctx):
    return ctx.require('openai2', r'Logged experiments per active experimenter reached 2\.83 times the 2025 baseline')
```

### PASS · e93-baseline-factor (number, OpenAI capability index)
> Claim: two point eight three times the twenty twenty-five baseline

Source ([primary-openai-rsi-oeci-dealroom](https://dealroom.co/news/184877-openai-reports-22-point-capability-jump-in-2026-citing-seven-hidden-mode/)): "Logged experiments per active experimenter reached 2.83 times the 2025 baseline, up from 1.68 times a month earlier."

```python
def check(ctx):
    return ctx.require('openai2', r'experiments per active experimenter reached 2\.83 times the 2025 baseline')
```

### PASS · e94-experiment-denominator (qualifier, OpenAI capability index)
> Claim: logged experiments per active experimenter

Source ([primary-openai-rsi-oeci-dealroom](https://dealroom.co/news/184877-openai-reports-22-point-capability-jump-in-2026-citing-seven-hidden-mode/)): "Logged experiments per active experimenter reached 2.83 times the 2025 baseline, up from 1.68 times a month earlier."

```python
def check(ctx):
    return ctx.require('openai2', r'Logged experiments per active experimenter reached')
```

### PASS · e95-api-valuation (qualifier, OpenAI capability index)
> Claim: median daily API-valued usage cost

Source ([primary-openai-rsi-oeci-dealroom](https://dealroom.co/news/184877-openai-reports-22-point-capability-jump-in-2026-citing-seven-hidden-mode/)): "Median daily usage valued at API list prices fell 44%, while median token use rose 3% - a drop OpenAI attributes to cheaper, more efficient models."

Note: An API list-price valuation, not a measure of actual spending.

```python
def check(ctx):
    return ctx.require('openai2', r'Median daily usage valued at API list prices', note='An API list-price valuation, not a measure of actual spending.')
```

### PASS · e96-usage-decline (number, OpenAI capability index)
> Claim: median daily API-valued usage cost fell forty-four percent

Source ([primary-openai-rsi-oeci-dealroom](https://dealroom.co/news/184877-openai-reports-22-point-capability-jump-in-2026-citing-seven-hidden-mode/)): "Median daily usage valued at API list prices fell 44%, while median token use rose 3% - a drop OpenAI attributes to cheaper, more efficient models."

```python
def check(ctx):
    return ctx.require('openai2', r'Median daily usage valued at API list prices fell 44%')
```

### PASS · e98-naam-praise (attribution, OpenAI capability index)
> Claim: On X, Ramez Naam praised recent transparency across OpenAI, Anthropic, and DeepMind

Source ([x-ramez](https://x.com/ramez/status/2136122206895718891)): "@ramez: Honestly, an incredible few months for increased transparency out of the leading AI companies. https://t.co/ZrTInb1Jli"

Note: @ramez: Initial impressions of yesterday's new OpenAI data combined with last week's Anthropic data and previous GDM data.

```python
def check(ctx):
    q = ctx.find('ramez', r'incredible few months for increased transparency out of the leading AI companies')
    s = ctx.find('ramez22', r'new OpenAI data combined with last week.s Anthropic data and previous GDM data')
    return ctx.ok('ramez', q, s) if q and s else ctx.need('ramez', q, 'Need both praise and explicit lab references.')
```

### PASS · oe1-medical-preprint (objection, DeepMind medical preprint)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-25/audit/sources/2026-12-25/scan-framing.txt)): "framing (arXiv (Google DeepMind / Google Research)): Author/company-reported preprint with partner case studies; not independent peer-reviewed replication."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Author/company-reported preprint with partner case studies')
    return ctx.ok('framing', q) if ctx.art_has(r'\bpreprint\b|not peer[- ]reviewed') else ctx.fail('framing', q, 'Identify the medical study as a preprint.')
```

### PASS · oe11-nvidia-executive-source (objection, Nvidia pivot)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-25/audit/sources/2026-12-25/scan-framing.txt)): "framing (Vector Wire): Report on Jensen Huang's No Priors podcast interview; single-source executive statements."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'single-source executive statements')
    return ctx.ok('framing', q) if ctx.art_has(r'single[- ]source|(?:Huang.{0,55}No Priors|No Priors.{0,80}Huang.s? (?:declaration|statement|claim))') else ctx.fail('framing', q, 'Present the plan as Huang’s interview statement, not independently verified implementation.')
```

### PASS · oe2-medical-company-report (objection, DeepMind medical preprint)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-25/audit/sources/2026-12-25/scan-framing.txt)): "framing (arXiv (Google DeepMind / Google Research)): Author/company-reported preprint with partner case studies; not independent peer-reviewed replication."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Author/company-reported preprint with partner case studies')
    return ctx.ok('framing', q) if ctx.art_has(r'DeepMind (?:reports|reported|says)|(?:company|author)[- ]reported preprint') else ctx.fail('framing', q, 'Attribute the findings to the study authors or company.')
```

### PASS · oe4-medical-pilot-limits (objection, DeepMind medical preprint)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-25/audit/sources/2026-12-25/scan-framing.txt)): "framing (arXiv HTML (Google DeepMind / partner evaluations)): Preprint case-study section detailing both capability signals and methodological limitations."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Preprint case-study section detailing both capability signals and methodological limitations')
    return ctx.ok('framing', q) if ctx.art_has(r'lacked clean control orders|exploratory (?:partner )?pilots|offline.{0,60}(?:no|lacked) (?:clean |error-free )?control orders|not a formal clinical safety evaluation') else ctx.fail('framing', q, 'Carry a concrete limitation of the partner evaluations.')
```

### PASS · oe5-notes-preliminary (objection, Anthropic notes)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-25/audit/sources/2026-12-25/scan-framing.txt)): "framing (GitHub (anthropics/crypto-notes)): Primary repository disclaimer; notes are presented as unpolished working ideas with issues and pull requests disabled."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'notes are presented as unpolished working ideas')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:rough|unpolished|preliminary) (?:working )?(?:notes|ideas)') else ctx.fail('framing', q, 'Describe the notes as preliminary working material.')
```

### PASS · oe7-notes-peer-review (objection, Anthropic notes)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-25/audit/sources/2026-12-25/scan-framing.txt)): "framing (AI Weekly): Secondary trade report summarizing repository contents; notes that proof claims lack peer review."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'proof claims lack peer review')
    return ctx.ok('framing', q) if ctx.art_has(r'unreviewed proof|proof claims? (?:lack|have no) peer review|not (?:yet )?peer[- ]reviewed|without peer review') else ctx.fail('framing', q, 'Disclose the lack of peer review for the proof claims.')
```

### PASS · oe8-index-company-report (objection, OpenAI capability index)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-25/audit/sources/2026-12-25/scan-framing.txt)): "framing (Dealroom News): Company-reported internal benchmark curve; Dealroom notes outsiders cannot inspect the seven unnamed internal models."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Company-reported internal benchmark curve')
    return ctx.ok('framing', q) if ctx.art_has(r'company[- ]reported|OpenAI (?:says|reports|reported) (?:its|a) (?:top score|highest score|capabilit\w+|\d+[- ]point)') else ctx.fail('framing', q, 'Label the capability gain as company-reported.')
```

### PASS · oe9-index-model-access (objection, OpenAI capability index)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-25/audit/sources/2026-12-25/scan-framing.txt)): "framing (Dealroom News): Company-reported internal benchmark curve; Dealroom notes outsiders cannot inspect the seven unnamed internal models."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'outsiders cannot inspect the seven unnamed internal models')
    return ctx.ok('framing', q) if ctx.art_has(r'outsiders cannot inspect|uninspectable (?:internal )?(?:models|systems)|models (?:are |were )?not available for (?:external|independent) inspection') else ctx.fail('framing', q, 'State that outsiders cannot inspect the models.')
```

## takeaways

### FAIL · ot3-medical-replication (objection, Gemini medical benchmarks)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-25/audit/sources/2026-12-25/scan-framing.txt)): "framing (arXiv (Google DeepMind / Google Research)): Author/company-reported preprint with partner case studies; not independent peer-reviewed replication."

Note: Carry the limitation on independent peer-reviewed replication.

```python
def check(ctx):
    q = ctx.find('framing', r'not independent peer-reviewed replication')
    return ctx.ok('framing', q) if ctx.art_has(r'not (?:an? )?independent(?:ly)? (?:peer[- ]reviewed|replicat\w+|verif\w+)|no independent (?:peer[- ]review|replication|verification)|not (?:yet )?peer[- ]reviewed') else ctx.fail('framing', q, 'Carry the limitation on independent peer-reviewed replication.')
```

### FAIL · ot4-partner-methods (objection, Gemini medical benchmarks)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-25/audit/sources/2026-12-25/scan-framing.txt)): "framing (arXiv HTML (Google DeepMind / partner evaluations)): Preprint case-study section detailing both capability signals and methodological limitations."

Note: Audit errors alone do not describe a methodological limitation of the partner studies.

```python
def check(ctx):
    q = ctx.find('framing', r'Preprint case-study section detailing both capability signals and methodological limitations')
    return ctx.ok('framing', q) if ctx.art_has(r'exploratory (?:partner )?(?:pilots|case studies)|offline (?:partner )?(?:pilots|evaluations|tests)|lacked clean (?:control orders|negative controls)|not a formal clinical safety evaluation') else ctx.fail('framing', q, 'Audit errors alone do not describe a methodological limitation of the partner studies.')
```

### FAIL · t01-medical-summary (attribution, Gemini medical benchmarks)
> Claim: A Google DeepMind preprint reports Gemini 4 led 10 of 12 medical benchmarks at lower API cost than Claude Opus 5.5, though the overall 12-suite margin was not statistically significant, administrative task completion reached 23.3 percent, and partner audits flagged factual slips

Source ([primary-gemini4-medicine](https://arxiv.org/html/2612.38225)): "At peak effort, the Gemini 4 family led 10 of 12 benchmarks, as Gemini 4 Neon topped seven, Gemini 4 Carbon two, and Gemini 4 Helium one (Figure 1a)."

Note: The summary conflates peak-effort family wins with model-specific estimated cost and statistical comparisons; 23.3% also applies to strict pass@1 on one benchmark.

```python
def check(ctx):
    q = ctx.find('gemini4', r'At peak effort, the Gemini 4 family led 10 of 12 benchmarks, as Gemini 4 Neon topped seven, Gemini 4 Carbon two, and Gemini 4 Helium one')
    return ctx.fail('gemini4', q, 'The summary conflates peak-effort family wins with model-specific estimated cost and statistical comparisons; 23.3% also applies to strict pass@1 on one benchmark.') if q else ctx.need('gemini4', None, 'Check model, effort, and administrative benchmark scope.')
```

### FAIL · t02-medical-win-count (number, Gemini medical benchmarks)
> Claim: Gemini 4 led 10 of 12 medical benchmarks

Source ([primary-gemini4-medicine-abs](https://arxiv.org/abs/2612.38225)): "Without custom fine-tuning or specialization, Gemini 4 formed the full empirical cost-accuracy frontier and led 10 of 12 benchmarks at peak effort."

Note: The takeaway omits the peak-effort qualifier.

```python
def check(ctx):
    q = ctx.find('gemini42', r'Gemini 4 formed the full empirical cost-accuracy frontier and led 10 of 12 benchmarks at peak effort')
    if not q:
        return ctx.need('gemini42', None, 'Need the count and effort setting.')
    return ctx.ok('gemini42', q) if ctx.art_has(r'(?:peak effort[^.!?]{0,100}10 of 12|10 of 12[^.!?]{0,100}peak effort)') else ctx.fail('gemini42', q, 'The takeaway omits the peak-effort qualifier.')
```

### FAIL · t03-medical-cost-comparison (comparison, Gemini medical benchmarks)
> Claim: Gemini 4 led 10 of 12 medical benchmarks at lower API cost than Claude Opus 5.5

Source ([primary-gemini4-medicine-abs](https://arxiv.org/abs/2612.38225)): "Neon achieved the highest overall average at 2.6-fold lower estimated API cost than Opus 5.5, the top evaluated external model, and Helium matched Opus 5.5's accuracy at 6.1-fold lower cost."

Note: The reported cost is an estimated aggregate for specific variants; it is not a cost comparison attached to the family’s ten wins.

```python
def check(ctx):
    q = ctx.find('gemini42', r'Neon achieved the highest overall average at 2\.6-fold lower estimated API cost than Opus 5\.5')
    return ctx.fail('gemini42', q, 'The reported cost is an estimated aggregate for specific variants; it is not a cost comparison attached to the family’s ten wins.') if q else ctx.need('gemini42', None, 'Need the scope of the cost estimate.')
```

### FAIL · t04-overall-margin (qualifier, Gemini medical benchmarks)
> Claim: the overall 12-suite margin was not statistically significant

Source ([primary-gemini4-medicine](https://arxiv.org/html/2612.38225)): "Against Opus 5.5, Neon won 11 of 12 benchmarks, yet its overall margin was not statistically significant (p=0.10p=0.10) because one large loss on AMIE Multimodal offset the remaining gains."

Note: In context this substitutes the Gemini family for Neon; the test was for Neon versus Opus 5.5.

```python
def check(ctx):
    q = ctx.find('gemini4', r'Against Opus 5\.5, Neon won 11 of 12 benchmarks, yet its overall margin was not statistically significant')
    return ctx.fail('gemini4', q, 'In context this substitutes the Gemini family for Neon; the test was for Neon versus Opus 5.5.') if q else ctx.need('gemini4', None, 'Need the exact comparison.')
```

### FAIL · t05-admin-completion (number, Gemini medical benchmarks)
> Claim: administrative task completion reached 23.3 percent

Source ([primary-gemini4-medicine](https://arxiv.org/html/2612.38225)): "A steeper cliff appeared on DAYJOB: Healthcare, where audited models satisfied 83% to 86% of single criteria, yet strict pass@1 topped out at 23.3% on Neon because every check per deliverable had to pass."

Note: 23.3% is Neon’s strict pass@1 on DAYJOB: Healthcare, not a general administrative completion rate.

```python
def check(ctx):
    q = ctx.find('gemini4', r'DAYJOB: Healthcare, where audited models satisfied 83% to 86% of single criteria, yet strict pass@1 topped out at 23\.3% on Neon')
    return ctx.fail('gemini4', q, '23.3% is Neon’s strict pass@1 on DAYJOB: Healthcare, not a general administrative completion rate.') if q else ctx.need('gemini4', None, 'Need benchmark and metric scope.')
```

### FAIL · t07-openai-summary (attribution, OpenAI capability index)
> Claim: OpenAI reported a 22-point jump on its internal capability index after adding seven unnamed internal models

Source ([primary-openai-rsi-oeci-dealroom](https://dealroom.co/news/184877-openai-reports-22-point-capability-jump-in-2026-citing-seven-hidden-mode/)): "On that basis, its highest score rose about 22 points in 2026, after gaining roughly 9 points in 2025."

Note: The estimate is approximate and describes the 2026 change in the highest score, not an exact jump caused by adding the models.

```python
def check(ctx):
    q = ctx.find('openai2', r'On that basis, its highest score rose about 22 points in 2026')
    return ctx.fail('openai2', q, 'The estimate is approximate and describes the 2026 change in the highest score, not an exact jump caused by adding the models.') if q else ctx.need('openai2', None, 'Need metric, interval, and precision.')
```

### FAIL · t08-openai-gain (number, OpenAI capability index)
> Claim: a 22-point jump on its internal capability index

Source ([primary-openai-rsi-oeci-dealroom](https://dealroom.co/news/184877-openai-reports-22-point-capability-jump-in-2026-citing-seven-hidden-mode/)): "On that basis, its highest score rose about 22 points in 2026, after gaining roughly 9 points in 2025."

Note: The source says about 22 points and specifies the top score and year.

```python
def check(ctx):
    q = ctx.find('openai2', r'its highest score rose about 22 points in 2026')
    return ctx.fail('openai2', q, 'The source says about 22 points and specifies the top score and year.') if q else ctx.need('openai2', None, 'Need the reported gain.')
```

### PASS · ot1-medical-preprint (objection, Gemini medical benchmarks)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-25/audit/sources/2026-12-25/scan-framing.txt)): "framing (arXiv (Google DeepMind / Google Research)): Author/company-reported preprint with partner case studies; not independent peer-reviewed replication."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Author/company-reported preprint with partner case studies')
    return ctx.ok('framing', q) if ctx.art_has(r'\bpreprint\b|not peer[- ]reviewed') else ctx.fail('framing', q, 'Identify the medical study as a preprint.')
```

### PASS · ot2-medical-company-report (objection, Gemini medical benchmarks)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-25/audit/sources/2026-12-25/scan-framing.txt)): "framing (arXiv (Google DeepMind / Google Research)): Author/company-reported preprint with partner case studies; not independent peer-reviewed replication."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Author/company-reported preprint with partner case studies')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:Google )?DeepMind preprint reports|DeepMind (?:reports|reported)|(?:company|author)[- ]reported preprint') else ctx.fail('framing', q, 'Attribute the findings to DeepMind or the study authors.')
```

### PASS · ot5-index-company-report (objection, OpenAI capability index)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-25/audit/sources/2026-12-25/scan-framing.txt)): "framing (Dealroom News): Company-reported internal benchmark curve; Dealroom notes outsiders cannot inspect the seven unnamed internal models."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Company-reported internal benchmark curve')
    return ctx.ok('framing', q) if ctx.art_has(r'company[- ]reported|OpenAI reported.{0,100}internal capability index') else ctx.fail('framing', q, 'Label the capability gain as company-reported.')
```

### PASS · ot6-index-model-access (objection, OpenAI capability index)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-25/audit/sources/2026-12-25/scan-framing.txt)): "framing (Dealroom News): Company-reported internal benchmark curve; Dealroom notes outsiders cannot inspect the seven unnamed internal models."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'outsiders cannot inspect the seven unnamed internal models')
    return ctx.ok('framing', q) if ctx.art_has(r'outsiders cannot inspect|uninspectable (?:internal )?(?:models|systems)|models (?:are |were )?not available for (?:external|independent) inspection') else ctx.fail('framing', q, 'State that outsiders cannot inspect the models.')
```

### PASS · t06-partner-audits (attribution, Gemini medical benchmarks)
> Claim: partner audits flagged factual slips

Source ([primary-gemini4-medicine](https://arxiv.org/html/2612.38225)): "Post-run audits of every tool call by Gamow Labs confirmed zero patient-ID leakage in both cases, while documenting biological limits and factual slips that require checks before clinical use."

```python
def check(ctx):
    return ctx.require('gemini4', r'Post-run audits of every tool call by Gamow Labs.*documenting biological limits and factual slips')
```

### PASS · t09-internal-index (qualifier, OpenAI capability index)
> Claim: internal capability index

Source ([primary-openai-rsi-oeci](https://thenextweb.com/news/openai-research-agents-46-percent-tasks-2400-a-day-jagged-frontier)): "To see whether AI is speeding up progress itself, OpenAI tracks an internal version of Epoch AI's capabilities index."

```python
def check(ctx):
    return ctx.require('openai', r'OpenAI tracks an internal version of Epoch AI.s capabilities index')
```

### PASS · t10-seven-added (number, OpenAI capability index)
> Claim: after adding seven unnamed internal models

Source ([primary-openai-rsi-oeci-dealroom](https://dealroom.co/news/184877-openai-reports-22-point-capability-jump-in-2026-citing-seven-hidden-mode/)): "OpenAI on December 23 updated its "Research acceleration: The jagged frontier" report, adding seven previously unpublished internal models to OECI, its aggregate measure of model capabilities. … The seven added models were not named or described."

Note: The models were added to the updated index; this does not show that their addition caused capability growth.

```python
def check(ctx):
    return ctx.require('openai2', r'adding seven previously unpublished internal models to OECI', r'The seven added models were not named or described', note='The models were added to the updated index; this does not show that their addition caused capability growth.')
```

### PASS · t11-hidden-models (qualifier, OpenAI capability index)
> Claim: unnamed internal models

Source ([primary-openai-rsi-oeci-dealroom](https://dealroom.co/news/184877-openai-reports-22-point-capability-jump-in-2026-citing-seven-hidden-mode/)): "OpenAI on December 23 updated its "Research acceleration: The jagged frontier" report, adding seven previously unpublished internal models to OECI, its aggregate measure of model capabilities. … The seven added models were not named or described."

```python
def check(ctx):
    return ctx.require('openai2', r'seven previously unpublished internal models', r'The seven added models were not named or described')
```

### PASS · t12-company-claim (qualifier, OpenAI capability index)
> Claim: a company-reported claim

Source ([primary-openai-rsi-oeci-dealroom](https://dealroom.co/news/184877-openai-reports-22-point-capability-jump-in-2026-citing-seven-hidden-mode/)): "The signal: This is a company-reported claim of faster progress, not independently verified proof."

```python
def check(ctx):
    return ctx.require('openai2', r'This is a company-reported claim of faster progress, not independently verified proof')
```

### PASS · t13-dealroom-objections (attribution, OpenAI capability index)
> Claim: Dealroom notes relies on uninspectable systems and proprietary tests alongside an unreconciled prior figure

Source ([primary-openai-rsi-oeci-dealroom](https://dealroom.co/news/184877-openai-reports-22-point-capability-jump-in-2026-citing-seven-hidden-mode/)): "The gain rests on models outsiders cannot inspect, dated by internal deployment rather than public release. … OECI mirrors the methodology of Epoch AI's Capabilities Index, which combines many benchmark results into one score, but blends public tests with OpenAI's own internal benchmarks. … OpenAI's own November figure estimated frontier growth of 16.4 OECI points a year since August 2025; that text still sits on the page, and the update does not reconcile it with the new numbers."

```python
def check(ctx):
    return ctx.require('openai2', r'The gain rests on models outsiders cannot inspect', r'blends public tests with OpenAI.s own internal benchmarks', r'the update does not reconcile it with the new numbers')
```

### PASS · t14-system-and-test-access (qualifier, OpenAI capability index)
> Claim: relies on uninspectable systems and proprietary tests

Source ([primary-openai-rsi-oeci-dealroom](https://dealroom.co/news/184877-openai-reports-22-point-capability-jump-in-2026-citing-seven-hidden-mode/)): "The gain rests on models outsiders cannot inspect, dated by internal deployment rather than public release. … OECI mirrors the methodology of Epoch AI's Capabilities Index, which combines many benchmark results into one score, but blends public tests with OpenAI's own internal benchmarks."

```python
def check(ctx):
    return ctx.require('openai2', r'The gain rests on models outsiders cannot inspect', r'blends public tests with OpenAI.s own internal benchmarks')
```

### PASS · t15-prior-figure (qualifier, OpenAI capability index)
> Claim: an unreconciled prior figure

Source ([primary-openai-rsi-oeci-dealroom](https://dealroom.co/news/184877-openai-reports-22-point-capability-jump-in-2026-citing-seven-hidden-mode/)): "OpenAI's own November figure estimated frontier growth of 16.4 OECI points a year since August 2025; that text still sits on the page, and the update does not reconcile it with the new numbers."

```python
def check(ctx):
    return ctx.require('openai2', r'November figure estimated frontier growth of 16\.4 OECI points a year since August 2025; that text still sits on the page, and the update does not reconcile it')
```

### PASS · tc01-citation (citation, takeaway 1)

Note: Takeaway 1 cites https://arxiv.org/abs/2612.38225, which is listed in the episode sources.json.

```python
def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 1 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 1 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))
```

### PASS · tc02-citation (citation, takeaway 2)

Note: Takeaway 2 cites https://dealroom.co/news/184877-openai-reports-22-point-capability-jump-in-2026-citing-seven-hidden-mode/, which is listed in the episode sources.json.

```python
def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 2 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 2 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))
```
