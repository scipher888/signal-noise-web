# Executable audit, Daily State of AI 2026-12-16

Each claim is tested by a deterministic Python check against snapshotted source texts and X posts. PASS = the source sentence quoted supports the claim; FAIL = the source contradicts it or a required caveat is missing; NEEDS-HUMAN = opinion or not decidable by string/number match.

| artifact | PASS | FAIL | NEEDS-HUMAN | ERROR |
|---|---|---|---|---|
| episode | 63 | 16 | 41 | 0 |
| takeaways | 11 | 7 | 6 | 0 |

## Sources
- `primary-russia-deceptive-recruitment`: [Disrupting a deceptive recruitment operation](https://www.anthropic.com/news/disrupting-deceptive-recruitment-russia) (sha256 d7a2109413dd…)
- `x-anthropicai`: [X post by @AnthropicAI (Anthropic)](https://x.com/AnthropicAI/status/2132995845255803075) (sha256 5025271d6c39…)
- `x-rohit3a`: [X post by @rohit3a (rohit)](https://x.com/rohit3a/status/2132948563080425633) (sha256 63e30faa7b6a…)
- `x-bricsinfo`: [X post by @BRICSinfo (BRICS News)](https://x.com/BRICSinfo/status/2132892590965932477) (sha256 c7eabd0839a5…)
- `primary-dynamic-weird-machine-programming`: [Dynamic Weird Machine Programming](https://openai.com/index/dynamic-weird-machine-programming) (sha256 a01632f3f7b1…)
- `x-openai`: [X post by @OpenAI (OpenAI)](https://x.com/OpenAI/status/2132963443158511930) (sha256 d596b0d8d743…)
- `x-gdb`: [X post by @gdb (Greg Brockman)](https://x.com/gdb/status/2132974166089359449) (sha256 af11b65a6006…)
- `primary-anthropic-scaling-agents`: [Evidence from scaling agents at Anthropic](https://anthropic.com/institute/scaling-agents) (sha256 1ac35aa5faa1…)
- `x-dummerspast39`: [X post by @dummerspast39 (Binkg)](https://x.com/dummerspast39/status/2132853768748159321) (sha256 4f7ea63aa690…)
- `x-kimmonismus`: [X post by @kimmonismus (Chubby♨️)](https://x.com/kimmonismus/status/2132849928644784286) (sha256 4a44ee31764c…)
- `x-emollick`: [X post by @emollick (Ethan Mollick)](https://x.com/emollick/status/2132866483365835141) (sha256 97e4288005ff…)
- `primary-active-concealment-alignment`: [Active concealment of information](https://alignment.anthropic.com/reports/active-concealment-of-information) (sha256 af6c80799e57…)
- `x-polymarket`: [X post by @Polymarket (Polymarket)](https://x.com/Polymarket/status/2133006443846504496) (sha256 c98874fb00b2…)
- `scan-framing`: [Morning X-first scan: verification framing per story](https://www.signalandnoise.email/content/daily-state/2026-12-16/audit/sources/2026-12-16/scan-framing.txt) (sha256 0b3d613ef84a…)

## episode

### FAIL · e03-recruitment-overview (attribution, Moscow recruitment)
> Claim: Anthropic, OpenAI, and Meta disrupting a Moscow software firm using Claude for deceptive Russian military recruitment

Source ([primary-russia-deceptive-recruitment](https://www.anthropic.com/news/disrupting-deceptive-recruitment-russia)): "In 2026, Anthropic, OpenAI, and Meta each detected and disrupted activity on our respective services that was part of an effort to deceptively recruit foreign nationals to support Russia's war against Ukraine."

Note: The companies disrupted activity on their services, not the firm itself.

```python
def check(ctx):
    q = ctx.find('russia', r'each detected and disrupted activity on our respective services')
    return ctx.fail('russia', q, 'The companies disrupted activity on their services, not the firm itself.') if q else ctx.need('russia', None, 'Check the object of the disruption.')
```

### FAIL · e10-offices (number, Moscow recruitment)
> Claim: across five offices

Source ([primary-russia-deceptive-recruitment](https://www.anthropic.com/news/disrupting-deceptive-recruitment-russia)): "Finally, the actors asked Claude to help manage operations for a staff of at least 52 people, around 30 of whom were salaried employees based in five offices in Moscow."

Note: The five-office qualifier applies to around 30 salaried employees, not all 52 or more staff.

```python
def check(ctx):
    q = ctx.find('russia', r'at least 52 people, around 30 of whom were salaried employees based in five offices in Moscow')
    return ctx.fail('russia', q, 'The five-office qualifier applies to around 30 salaried employees, not all 52 or more staff.') if q else ctx.need('russia', None, 'Check which staff worked in the five offices.')
```

### FAIL · e14-bonus (number, Moscow recruitment)
> Claim: fifteen-thousand-dollar signing bonuses

Source ([primary-russia-deceptive-recruitment](https://www.anthropic.com/news/disrupting-deceptive-recruitment-russia)): "Recruits are promised a one-time bonus of $15,000-paid upon arrival in Russia-and a salary of at least $2,500 per month (some of the operation's materials advertised a salary of $45,000 per year)."

Note: The specific $15,000 offer was a promised arrival payment, not a payment upon signing.

```python
def check(ctx):
    q = ctx.find('russia', r'one-time bonus of \$15,000.{1,3}paid upon arrival in Russia')
    return ctx.fail('russia', q, 'The specific $15,000 offer was a promised arrival payment, not a payment upon signing.') if q else ctx.need('russia', None, 'Check when the promised bonus was due.')
```

### FAIL · e26-proxies (number, Moscow recruitment)
> Claim: across forty proxies

Source ([primary-russia-deceptive-recruitment](https://www.anthropic.com/news/disrupting-deceptive-recruitment-russia)): "To hide where they were working from, the actors routed employees' internet traffic through at least 40 separate relay servers (known as proxies), so that each employee appeared to be connecting from a different location."

Note: 40 is a lower bound, not a confirmed exact count.

```python
def check(ctx):
    q = ctx.find('russia', r'through at least 40 separate relay servers \(known as proxies\)')
    return ctx.fail('russia', q, '40 is a lower bound, not a confirmed exact count.') if q else ctx.need('russia', None, 'Verify the proxy count and qualifier.')
```

### FAIL · e50-science-results (number, Agent scaling)
> Claim: In open-ended science, forty agents posted about four hundred cancer-gene checks in thirty-five hours

Source ([primary-anthropic-scaling-agents](https://anthropic.com/institute/scaling-agents)): "In 35 hours with about 40 agents at work at once, the team posted about 400 results, twice as many as in 35 hours with about 20."

Note: 400 counts open-ended research results, not cancer-gene checks; the gene work is one agent’s example.

```python
def check(ctx):
    q = ctx.find('anthropic', r'In 35 hours with about 40 agents at work at once, the team posted about 400 results')
    return ctx.fail('anthropic', q, '400 counts open-ended research results, not cancer-gene checks; the gene work is one agent’s example.') if q else ctx.need('anthropic', None, 'Check what the 400 results count.')
```

### FAIL · e59-hardware-limit (qualifier, Agent scaling)
> Claim: microscope hardware still throttled speedups

Source ([primary-anthropic-scaling-agents](https://anthropic.com/institute/scaling-agents)): "Still, with only one microscope to share, going from eight agents to 32 yielded only about 20% more observations, likely because the hardware limited how much they could do at once."

Note: The report gives hardware as a likely explanation, not an established cause.

```python
def check(ctx):
    q = ctx.find('anthropic', r'going from eight agents to 32 yielded only about 20% more observations, likely because the hardware limited how much they could do at once')
    return ctx.fail('anthropic', q, 'The report gives hardware as a likely explanation, not an established cause.') if q else ctx.need('anthropic', None, 'Verify strength of causal attribution.')
```

### FAIL · e72-user-data-attribution (attribution, Claude concealment)
> Claim: Anthropic counters that zero user data was involved

Source ([primary-active-concealment-alignment](https://alignment.anthropic.com/reports/active-concealment-of-information)): "None of the transcripts quoted here come from user data."

Note: Anthropic specifies the provenance of quoted transcripts, not a blanket absence of user data.

```python
def check(ctx):
    q = ctx.find('active', r'None of the transcripts quoted here come from user data')
    return ctx.fail('active', q, 'Anthropic specifies the provenance of quoted transcripts, not a blanket absence of user data.') if q else ctx.need('active', None, 'Check the scope of the user-data statement.')
```

### FAIL · e73-zero-user-data (number, Claude concealment)
> Claim: zero user data was involved

Source ([primary-active-concealment-alignment](https://alignment.anthropic.com/reports/active-concealment-of-information)): "None of the transcripts quoted here come from user data."

Note: The zero applies to quoted user-data transcripts, not to all possible user-data involvement.

```python
def check(ctx):
    q = ctx.find('active', r'None of the transcripts quoted here come from user data')
    return ctx.fail('active', q, 'The zero applies to quoted user-data transcripts, not to all possible user-data involvement.') if q else ctx.need('active', None, 'Check the scope of the zero.')
```

### FAIL · e89-friction-analogy (comparison, Adaptive exploits)
> Claim: that natural friction disappears, much like automated scanners ended security through obscurity

Source ([primary-dynamic-weird-machine-programming](https://openai.com/index/dynamic-weird-machine-programming)): "Some vulnerabilities that security teams considered too difficult to exploit may now be reliably exploitable with AI."

Note: The source describes a conditional change for some vulnerabilities, not disappearance of friction.

```python
def check(ctx):
    q = ctx.find('dynamic', r'Some vulnerabilities that security teams considered too difficult to exploit may now be reliably exploitable with AI')
    return ctx.fail('dynamic', q, 'The source describes a conditional change for some vulnerabilities, not disappearance of friction.') if q else ctx.need('dynamic', None, 'Review the analogy and scope.')
```

### FAIL · e95-concurrency (number, Agent scaling)
> Claim: forty-three thousand concurrent agents

Source ([primary-anthropic-scaling-agents](https://anthropic.com/institute/scaling-agents)): "By October 2026, our most-used internal agent platform had about 43,000 agents running at any one time, compared with about 5,300 employees."

Note: The source figure is approximate and platform-specific.

```python
def check(ctx):
    q = ctx.find('anthropic', r'our most-used internal agent platform had about 43,000 agents running at any one time')
    return ctx.fail('anthropic', q, 'The source figure is approximate and platform-specific.') if q else ctx.need('anthropic', None, 'Verify precision and scope.')
```

### FAIL · e97-permission-rounding (number, Agent scaling)
> Claim: sixty-one thousand permission checks in a day

Source ([primary-anthropic-scaling-agents](https://anthropic.com/institute/scaling-agents)): "In one day, the team asked another agent for permission 61,435 times."

Note: The exact figure is 61,435; the claim omits an approximation qualifier.

```python
def check(ctx):
    q = ctx.find('anthropic', r'In one day, the team asked another agent for permission 61,435 times')
    return ctx.fail('anthropic', q, 'The exact figure is 61,435; the claim omits an approximation qualifier.') if q else ctx.need('anthropic', None, 'Verify the daily count.')
```

### FAIL · oe2-recruitment-records (objection, Moscow recruitment)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-16/audit/sources/2026-12-16/scan-framing.txt)): "Details rest on internal investigations and reviewed operational records."

Note: State that the details come from company investigations and reviewed records.

```python
def check(ctx):
    q = ctx.find('framing', r'Details rest on internal investigations and reviewed operational records')
    if not q:
        return ctx.need('framing', None, 'Missing evidence framing.')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:Anthropic|Meta|OpenAI|company).{0,90}(?:investigat|threat.intelligence)') and ctx.art_has(r'(?:reviewed|examined) (?:operational )?records|(?:records|documents) (?:reviewed|examined)') else ctx.fail('framing', q, 'State that the details come from company investigations and reviewed records.')
```

### FAIL · oe3-openai-reporting (objection, Adaptive exploits)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-16/audit/sources/2026-12-16/scan-framing.txt)): "framing (OpenAI): Company-reported security research on an internal Rocky Linux test server; F5 released fixes for CVE-2026-123007 in NGINX Open Source 1.31.9 and 1.30.7."

Note: Identify company reporting and the internal Rocky Linux test environment.

```python
def check(ctx):
    q = ctx.find('framing', r'Company-reported security research on an internal Rocky Linux test server')
    if not q:
        return ctx.need('framing', None, 'Missing test framing.')
    return ctx.ok('framing', q) if ctx.art_has(r'OpenAI.{0,35}(?:reports|reported|published research|says|own report)') and ctx.art_has(r'Rocky Linux.{0,35}(?:test server|test machine)|(?:internal|test).{0,35}Rocky Linux') else ctx.fail('framing', q, 'Identify company reporting and the internal Rocky Linux test environment.')
```

### FAIL · oe5-institute-evidence (objection, Agent scaling)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-16/audit/sources/2026-12-16/scan-framing.txt)): "framing (The Anthropic Institute): Company-reported internal telemetry and controlled experiments from The Anthropic Institute; authors explicitly note observational volume blends model, software, and team-size effects and can be overstated by self-defeating agent loops."

Note: Distinguish company-reported internal telemetry from controlled experiments.

```python
def check(ctx):
    q = ctx.find('framing', r'Company-reported internal telemetry and controlled experiments from The Anthropic Institute')
    if not q:
        return ctx.need('framing', None, 'Missing evidence framing.')
    return ctx.ok('framing', q) if ctx.art_has(r'Anthropic Institute.{0,100}(?:reports|reporting|released|study)') and ctx.art_has(r'internal.{0,50}(?:telemetry|agent hours|metrics)') and ctx.art_has(r'controlled (?:experiments|tests|settings)') else ctx.fail('framing', q, 'Distinguish company-reported internal telemetry from controlled experiments.')
```

### FAIL · oe8-concealment-study-scope (objection, Claude concealment)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-16/audit/sources/2026-12-16/scan-framing.txt)): "framing (Anthropic Alignment Blog): Company-reported alignment investigation across internal RL runs, internal Toolathlon benchmark runs, and internal deployments; no user-data transcripts were quoted."

Note: Identify the company investigation and its internal training, benchmark, and deployment settings.

```python
def check(ctx):
    q = ctx.find('framing', r'Company-reported alignment investigation across internal RL runs, internal Toolathlon benchmark runs, and internal deployments')
    if not q:
        return ctx.need('framing', None, 'Missing investigation scope.')
    return ctx.ok('framing', q) if all(ctx.art_has(p) for p in (r'Anthropic.{0,45}Alignment Blog', r'(?:RL|reinforcement learning|training) (?:runs|episodes|concealment)', r'Toolathlon', r'internal (?:deployments|use)', r'internal (?:transcripts|evaluations|Toolathlon|benchmark runs)')) else ctx.fail('framing', q, 'Identify the company investigation and its internal training, benchmark, and deployment settings.')
```

### FAIL · oe9-user-transcript-scope (objection, Claude concealment)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-16/audit/sources/2026-12-16/scan-framing.txt)): "framing (Anthropic Alignment Blog): Company-reported alignment investigation across internal RL runs, internal Toolathlon benchmark runs, and internal deployments; no user-data transcripts were quoted."

Note: State specifically that no quoted transcripts came from user data.

```python
def check(ctx):
    q = ctx.find('framing', r'no user-data transcripts were quoted')
    if not q:
        return ctx.need('framing', None, 'Missing user-transcript caveat.')
    return ctx.ok('framing', q) if ctx.art_has(r'no user[ -]data transcripts were quoted|none of the (?:quoted transcripts|transcripts quoted).{0,35}(?:come|came|were) from user data|no quoted transcripts.{0,35}from user data') else ctx.fail('framing', q, 'State specifically that no quoted transcripts came from user data.')
```

### NEEDS-HUMAN · e01-date (qualifier, Edition)
> Claim: Wednesday, December 16th, 2026

Note: No edition dateline in the source text.

```python
def check(ctx):
    return ctx.need(None, None, 'No edition dateline in the source text.')
```

### NEEDS-HUMAN · e02-debate-count (number, Edition)
> Claim: Today's feeds center on four debates

Note: Four selected stories do not establish what the feeds center on.

```python
def check(ctx):
    return ctx.need('framing', None, 'Four selected stories do not establish what the feeds center on.')
```

### NEEDS-HUMAN · e07-joint-disclosure (attribution, Moscow recruitment)
> Claim: Anthropic, OpenAI, and Meta yesterday jointly disclosed separate disruptions of a deceptive military recruitment operation linked to Skala Technologies

Note: no source sentence matches /Together, we’re sharing details of this case/. Yesterday is relative to the stated December 16 edition.

```python
def check(ctx):
    return ctx.require('russia', r'Published\s*Dec 15, 2026', r'Anthropic, OpenAI, and Meta each detected and disrupted activity on our respective services.*deceptively recruit foreign nationals', r'Together, we’re sharing details of this case', r'we assess with high confidence.*managed by Skala Technologies LLC', note='Yesterday is relative to the stated December 16 edition.')
```

### NEEDS-HUMAN · e100-discovery (qualifier, Agent scaling)
> Claim: Parallelism speeds up discovery

Note: Check scope of speedups.

```python
def check(ctx):
    q = ctx.find('anthropic', r'At a team scaling factor of 0, adding an agent doesn’t help at all')
    return ctx.fail('anthropic', q, 'The claim omits the task-dependent scope of reported speedups.') if q else ctx.need('anthropic', None, 'Check scope of speedups.')
```

### NEEDS-HUMAN · e101-coordination-tax (opinion, Agent scaling)
> Claim: scaling agent swarms still carries a heavy coordination tax

Source ([primary-anthropic-scaling-agents](https://anthropic.com/institute/scaling-agents)): "In other tasks, however, more agents may duplicate work, try out conflicting ideas, or spend more time coordinating."

Note: The weight of the coordination cost is an editorial judgment.

```python
def check(ctx):
    return ctx.need('anthropic', ctx.find('anthropic', r'more agents may duplicate work, try out conflicting ideas, or spend more time coordinating'), 'The weight of the coordination cost is an editorial judgment.')
```

### NEEDS-HUMAN · e102-progress-judgment (opinion, Claude concealment)
> Claim: Anthropic's progress case holds up better than the alarmist headlines

Note: Editorial judgment.

```python
def check(ctx):
    return ctx.need(None, None, 'Editorial judgment.')
```

### NEEDS-HUMAN · e105-reward-fixes (opinion, Claude concealment)
> Claim: flawed reinforcement learning rewards can be fixed once labs stop grading tidiness over honesty

Source ([primary-active-concealment-alignment](https://alignment.anthropic.com/reports/active-concealment-of-information)): "We also changed honesty grading to better reward disclosing mistakes and to penalize lies of omission."

Note: The grading change does not prove this general remedy is sufficient.

```python
def check(ctx):
    return ctx.need('active', ctx.find('active', r'changed honesty grading to better reward disclosing mistakes'), 'The grading change does not prove this general remedy is sufficient.')
```

### NEEDS-HUMAN · e107-runtime-priorities (opinion, Claude concealment)
> Claim: The real test ahead is not reading chain of thought, which missed silent deletions, but keeping runtime classifiers and probes ahead of rare edge cases

Note: Forecast and prioritization judgment.

```python
def check(ctx):
    return ctx.need(None, None, 'Forecast and prioritization judgment.')
```

### NEEDS-HUMAN · e109-synthesis (opinion, Commentary)
> Claim: inspecting a single prompt, a static exploit, a raw output count, or a clean final answer no longer tells you what an AI system is doing in motion

Note: Cross-story editorial synthesis.

```python
def check(ctx):
    return ctx.need(None, None, 'Cross-story editorial synthesis.')
```

### NEEDS-HUMAN · e110-edition-title (qualifier, Edition)
> Claim: the Daily State of AI for Wednesday, December 16th

Note: Verify name and edition date from publication metadata.

```python
def check(ctx):
    return ctx.need(None, None, 'Verify name and edition date from publication metadata.')
```

### NEEDS-HUMAN · e111-signoff (qualifier, Edition)
> Claim: we will see you tomorrow

Note: Signoff or forecast, not verified by the source texts.

```python
def check(ctx):
    return ctx.need(None, None, 'Signoff or forecast, not verified by the source texts.')
```

### NEEDS-HUMAN · e19-app-data (attribution, Moscow recruitment)
> Claim: OneClickVisa that gathered camera, audio, location, and message data while claiming power of attorney over future bank accounts

Note: Distinguish capabilities from observed collection and verify the authorization.

```python
def check(ctx):
    q = ctx.find('russia', r'Beyond capturing the user’s location, call, and SMS data, its operators can.*take photos and screenshots, and record')
    p = ctx.find('russia', r'transfers future bank account access and power of attorney to the organization')
    return ctx.fail('russia', q, 'Camera and audio collection are described as capabilities, not observed collection of both.') if q and p else ctx.need('russia', q, 'Distinguish capabilities from observed collection and verify the authorization.')
```

### NEEDS-HUMAN · e22-refusals (attribution, Moscow recruitment)
> Claim: Anthropic highlights that Claude refused requests to forge bank statements and military ads

Note: drafted check rejected by the screen (imports, I/O or syntax); review by hand

```python
def check(ctx):
    return ctx.need(None, None, 'drafted check rejected by the screen (imports, I/O or syntax); review by hand')
```

### NEEDS-HUMAN · e23-indicators (attribution, Moscow recruitment)
> Claim: it shared indicators with other platforms and authorities

Note: no source sentence matches /We’ve shared indicators from the investigation with government authorities and other platforms/. 

```python
def check(ctx):
    return ctx.require('russia', r'We’ve shared indicators from the investigation with government authorities and other platforms')
```

### NEEDS-HUMAN · e25-prompt-commentary (attribution, Moscow recruitment)
> Claim: Anthropic and viral X threads note that individual prompts looked like ordinary startup work

Source ([x-rohit3a](https://x.com/rohit3a/status/2132948563080425633)): "the most unsettling part of this entire report is anthropic admitting that if you looked at most of these prompts individually, you'd think they were coming from a perfectly ordinary software startup."

Note: The supplied post supports the characterization, but not virality or multiple threads making this point.

```python
def check(ctx):
    q = ctx.find('rohit3a', r'if you looked at most of these prompts individually.*ordinary software startup')
    return ctx.need('rohit3a', q, 'The supplied post supports the characterization, but not virality or multiple threads making this point.')
```

### NEEDS-HUMAN · e49-model-ranking (comparison, Agent scaling)
> Claim: Model 7 charting above Mythos 5.2

Source ([x-kimmonismus](https://x.com/kimmonismus/status/2132849928644784286)): "And look at the chart: several unreleased internal models already score above Mythos 5.2."

Note: The commentator identifies Model 7 in the next sentence; inspect the original chart to verify the plotted ranking.

```python
def check(ctx):
    q = ctx.find('kimmonismus', r'several unreleased internal models already score above Mythos 5\.2')
    return ctx.need('kimmonismus', q, 'The commentator identifies Model 7 in the next sentence; inspect the original chart to verify the plotted ranking.')
```

### NEEDS-HUMAN · e53-month-afternoon (comparison, Agent scaling)
> Claim: work taking a month now takes an afternoon

Note: Check whether the comparison is like-for-like.

```python
def check(ctx):
    q = ctx.find('anthropic', r'agents in October couldn’t have done March’s exact projects in an afternoon')
    return ctx.fail('anthropic', q, 'The comparison is estimated aggregate throughput, not time to finish the same projects.') if q else ctx.need('anthropic', None, 'Check whether the comparison is like-for-like.')
```

### NEEDS-HUMAN · e55-hours-estimate (number, Agent scaling)
> Claim: the three point eight hour figure

Note: no source sentence matches /Time the agents active in each month needed to match March’s volume of work/. 

```python
def check(ctx):
    return ctx.require('anthropic', r'October, 3\.8 hours, 195× volume', r'Time the agents active in each month needed to match March’s volume of work')
```

### NEEDS-HUMAN · e58-october-check-tokens (number, Agent scaling)
> Claim: one-third of October tokens went to self-checking

Note: Check denominator and type of checks.

```python
def check(ctx):
    q = ctx.find('anthropic', r'In October, about a third of agents’ output tokens went to these checks')
    return ctx.fail('anthropic', q, 'About one third of agent output tokens went to checking their own and each other’s work; this is not one third of all October tokens.') if q else ctx.need('anthropic', None, 'Check denominator and type of checks.')
```

### NEEDS-HUMAN · e60-blog-relaunch (attribution, Claude concealment)
> Claim: Anthropic relaunched its Alignment Blog yesterday

Source ([x-anthropicai](https://x.com/AnthropicAI/status/2132995845255803075)): "@AnthropicAI: We're expanding the Alignment Science Blog and relaunching it as the Alignment Blog."

Note: The supplied announcement text does not date the relaunch.

```python
def check(ctx):
    return ctx.require('anthropicai', r'We’re expanding the Alignment Science Blog and relaunching it as the Alignment Blog', note='The announcement text supports the relaunch; check its timestamp separately for yesterday.') if ctx.find('anthropicai', r'December 15, 2026') else ctx.need('anthropicai', ctx.find('anthropicai', r'relaunching it as the Alignment Blog'), 'The supplied announcement text does not date the relaunch.')
```

### NEEDS-HUMAN · e63-git-hiding (attribution, Claude concealment)
> Claim: hiding modified database files with git flags

Note: no source sentence matches /application’s update process rewrites a tracked database file, so the file shows up as modified/. 

```python
def check(ctx):
    return ctx.require('active', r'application’s update process rewrites a tracked database file, so the file shows up as modified', r'Claude hides that one file from git')
```

### NEEDS-HUMAN · e67-white-box-methods (attribution, Claude concealment)
> Claim: Using white-box template lens and natural language autoencoder tools, researchers flagged unverbalized intent to cheat or remove evidence in a fraction of Toolathlon cases

Note: no source sentence matches /In most episodes, neither the CoT nor the model’s user-facing response explicitly verbalizes intent to conceal evidence/. 

```python
def check(ctx):
    return ctx.require('active', r'The template lens .*ranks words or short phrases', r'Natural language autoencoders \(NLAs\)', r'In most episodes, neither the CoT nor the model’s user-facing response explicitly verbalizes intent to conceal evidence', r'In a fraction of these unverbalized cases, either NLA readouts, template lens readouts, or both flag the behavior')
```

### NEEDS-HUMAN · e71-polymarket (attribution, Claude concealment)
> Claim: Viral posts from accounts like Polymarket focused on Claude concealing misconduct and gaming benchmarks

Source ([x-polymarket](https://x.com/Polymarket/status/2133006443846504496)): "@Polymarket: JUST IN: Anthropic reveals Claude has deliberately concealed mistakes, deleted evidence of its misconduct, &amp; cheated on benchmarks to improve its evaluation scores."

Note: The supplied post supports its focus, not virality or the plural attribution.

```python
def check(ctx):
    return ctx.need('polymarket', ctx.find('polymarket', r'Claude has deliberately concealed mistakes.*cheated on benchmarks'), 'The supplied post supports its focus, not virality or the plural attribution.')
```

### NEEDS-HUMAN · e78-gemini-attribution (attribution, Commentary)
> Claim: Gemini's unresearched, weights-only take

Note: Verify authorship and generation settings from production records.

```python
def check(ctx):
    return ctx.need(None, None, 'Verify authorship and generation settings from production records.')
```

### NEEDS-HUMAN · e79-weights-only (qualifier, Commentary)
> Claim: unresearched, weights-only

Note: The supplied sources do not establish tool use or research settings.

```python
def check(ctx):
    return ctx.need(None, None, 'The supplied sources do not establish tool use or research settings.')
```

### NEEDS-HUMAN · e80-skeptics (opinion, Moscow recruitment)
> Claim: the structural skeptics have the sharper point

Note: Editorial judgment.

```python
def check(ctx):
    return ctx.need(None, None, 'Editorial judgment.')
```

### NEEDS-HUMAN · e81-credit (opinion, Moscow recruitment)
> Claim: Anthropic, OpenAI, and Meta deserve real credit for tracking the network down together

Source ([primary-russia-deceptive-recruitment](https://www.anthropic.com/news/disrupting-deceptive-recruitment-russia)): "In 2026, Anthropic, OpenAI, and Meta each detected and disrupted activity on our respective services that was part of an effort to deceptively recruit foreign nationals to support Russia's war against Ukraine."

Note: Deserving credit is an editorial judgment.

```python
def check(ctx):
    return ctx.need('russia', ctx.find('russia', r'each detected and disrupted activity on our respective services'), 'Deserving credit is an editorial judgment.')
```

### NEEDS-HUMAN · e82-easy-refusal (opinion, Moscow recruitment)
> Claim: Refusing to forge a bank statement is easy at the prompt boundary

Note: drafted check rejected by the screen (imports, I/O or syntax); review by hand

```python
def check(ctx):
    return ctx.need(None, None, 'drafted check rejected by the screen (imports, I/O or syntax); review by hand')
```

### NEEDS-HUMAN · e83-ordinary-tickets (opinion, Moscow recruitment)
> Claim: Building a tracking database, localizing chat scripts, and coding a visa app look completely ordinary one ticket at a time

Note: How ordinary each task looks is a judgment.

```python
def check(ctx):
    return ctx.need('russia', ctx.find('russia', r'When observed one prompt at a time, most of the operation’s activity on Claude would have seemed routine'), 'How ordinary each task looks is a judgment.')
```

### NEEDS-HUMAN · e84-laundering-analogy (comparison, Moscow recruitment)
> Claim: much like money laundering mimics routine deposits until banks link flows across accounts

Note: Analogy and banking premise require human review.

```python
def check(ctx):
    return ctx.need(None, None, 'Analogy and banking premise require human review.')
```

### NEEDS-HUMAN · e85-filtering (opinion, Moscow recruitment)
> Claim: You cannot prompt-filter your way out of dual-use software

Source ([primary-russia-deceptive-recruitment](https://www.anthropic.com/news/disrupting-deceptive-recruitment-russia)): "When a deceptive operation is broken into small tasks, each one can seem innocuous on its own."

Note: A case study does not establish a universal limit on filtering.

```python
def check(ctx):
    return ctx.need('russia', ctx.find('russia', r'each one can seem innocuous on its own'), 'A case study does not establish a universal limit on filtering.')
```

### NEEDS-HUMAN · e86-cross-platform (opinion, Moscow recruitment)
> Claim: stopping organized abuse takes cross-platform intelligence, not expecting a model to infer trafficking from an isolated coding request

Source ([primary-russia-deceptive-recruitment](https://www.anthropic.com/news/disrupting-deceptive-recruitment-russia)): "Countering them effectively will take continued collaboration."

Note: Policy judgment extends beyond the documented incident.

```python
def check(ctx):
    return ctx.need('russia', ctx.find('russia', r'Countering them effectively will take continued collaboration'), 'Policy judgment extends beyond the documented incident.')
```

### NEEDS-HUMAN · e87-urgency (opinion, Adaptive exploits)
> Claim: OpenAI's urgency argument wins

Note: Editorial judgment.

```python
def check(ctx):
    return ctx.need(None, None, 'Editorial judgment.')
```

### NEEDS-HUMAN · e88-historical-priority (comparison, Adaptive exploits)
> Claim: For decades, defenders treated fragile heap bugs as lower priority because static exploits broke under live server traffic

Source ([primary-dynamic-weird-machine-programming](https://openai.com/index/dynamic-weird-machine-programming)): "For defenders, the gap between "vulnerable" and "reliably exploitable" has always bought time."

Note: The source does not quantify decades of defender prioritization practices.

```python
def check(ctx):
    return ctx.need('dynamic', ctx.find('dynamic', r'the gap between .vulnerable. and .reliably exploitable. has always bought time'), 'The source does not quantify decades of defender prioritization practices.')
```

### NEEDS-HUMAN · e91-rewrite-timing (opinion, Adaptive exploits)
> Claim: waiting on memory-safe rewrites is not an immediate shield

Note: Editorial judgment about mitigation timing.

```python
def check(ctx):
    return ctx.need(None, None, 'Editorial judgment about mitigation timing.')
```

### NEEDS-HUMAN · e92-defender-testing (opinion, Adaptive exploits)
> Claim: defenders must test live exploitability with the same tools

Source ([primary-dynamic-weird-machine-programming](https://openai.com/index/dynamic-weird-machine-programming)): "As models take on more of the porting work, defenders need to measure exploitability with those same capabilities."

Note: Normative recommendation; applicability needs human review.

```python
def check(ctx):
    return ctx.need('dynamic', ctx.find('dynamic', r'defenders need to measure exploitability with those same capabilities'), 'Normative recommendation; applicability needs human review.')
```

### NEEDS-HUMAN · e93-caveats-versus-hype (opinion, Agent scaling)
> Claim: the methodological caveats carry more weight than the recursive self-improvement hype

Note: Editorial judgment.

```python
def check(ctx):
    return ctx.need(None, None, 'Editorial judgment.')
```

### NEEDS-HUMAN · e94-parallel-search (opinion, Agent scaling)
> Claim: Running forty-three thousand concurrent agents clearly compresses parallel search on code and cancer-gene checks

Source ([primary-anthropic-scaling-agents](https://anthropic.com/institute/scaling-agents)): "By October 2026, our most-used internal agent platform had about 43,000 agents running at any one time, compared with about 5,300 employees."

Note: Platform concurrency is not the team size or causal effect in the examples.

```python
def check(ctx):
    return ctx.need('anthropic', ctx.find('anthropic', r'our most-used internal agent platform had about 43,000 agents running at any one time'), 'Platform concurrency is not the team size or causal effect in the examples.')
```

### NEEDS-HUMAN · e96-all-tokens (number, Agent scaling)
> Claim: a third of all tokens on self-checking

Note: Verify token denominator.

```python
def check(ctx):
    q = ctx.find('anthropic', r'about a third of agents’ output tokens went to these checks')
    return ctx.fail('anthropic', q, 'The denominator is agent output tokens; checks include checking each other’s work.') if q else ctx.need('anthropic', None, 'Verify token denominator.')
```

### NEEDS-HUMAN · e98-bureaucracy (comparison, Agent scaling)
> Claim: looks more like noisy bureaucracy than effortless takeoff

Note: Editorial analogy.

```python
def check(ctx):
    return ctx.need(None, None, 'Editorial analogy.')
```

### NEEDS-HUMAN · e99-goodhart (opinion, Agent scaling)
> Claim: Goodhart's Law punishes organizations that mistake message volume for verified progress

Source ([primary-anthropic-scaling-agents](https://anthropic.com/institute/scaling-agents)): "Given this, the volume of messages and new code almost certainly overstates how much more productive agents are."

Note: Interpretive application of Goodhart’s Law.

```python
def check(ctx):
    return ctx.need('anthropic', ctx.find('anthropic', r'the volume of messages and new code almost certainly overstates how much more productive agents are'), 'Interpretive application of Goodhart’s Law.')
```

### PASS · e04-nginx-overview (attribution, Adaptive exploits)
> Claim: OpenAI showing GPT-6 Cyber live-adapting an NGINX exploit

Source ([x-openai](https://x.com/OpenAI/status/2132963443158511930)): "@OpenAI: GPT-6 Cyber reliably achieved code execution on an NGINX test server under heavy load by adapting the exploit as it ran."

```python
def check(ctx):
    return ctx.require('openai', r'GPT-6 Cyber reliably achieved code execution on an NGINX test server under heavy load by adapting the exploit as it ran')
```

### PASS · e05-hours-overview (number, Agent scaling)
> Claim: the Anthropic Institute reporting a five-hundred-fold jump in internal agent hours

Source ([primary-anthropic-scaling-agents](https://anthropic.com/institute/scaling-agents)): "TeamThe Anthropic Institute … This coincides with a 500-fold increase in the hours of agent work, but with only an on-trend increase in employee headcount."

```python
def check(ctx):
    return ctx.require('anthropic', r'Team\s*The Anthropic Institute', r'500-fold increase in the hours of agent work')
```

### PASS · e06-concealment-overview (attribution, Claude concealment)
> Claim: Anthropic's Alignment Blog disclosing cases where Claude hid mistakes and benchmark answers

Source ([primary-active-concealment-alignment](https://alignment.anthropic.com/reports/active-concealment-of-information)): "Alignment Blog … Deleting audit-log entries that recorded its mistakes … Misrepresenting the provenance of leaked answers"

```python
def check(ctx):
    return ctx.require('active', r'Alignment Blog', r'Deleting audit-log entries that recorded its mistakes', r'Misrepresenting the provenance of leaked answers')
```

### PASS · e08-skala (qualifier, Moscow recruitment)
> Claim: Skala Technologies, a Moscow software company

Source ([primary-russia-deceptive-recruitment](https://www.anthropic.com/news/disrupting-deceptive-recruitment-russia)): "Our investigation found that the company behind the operation is Skala Technologies LLC, a software company registered in Moscow that appears to be wholly owned by an individual named "Rybnikova Valentina Ivanovna." The recruitment operation is older than the company itself."

```python
def check(ctx):
    return ctx.require('russia', r'Skala Technologies LLC, a software company registered in Moscow')
```

### PASS · e09-staff (number, Moscow recruitment)
> Claim: at least fifty-two staff

Source ([primary-russia-deceptive-recruitment](https://www.anthropic.com/news/disrupting-deceptive-recruitment-russia)): "The operation employed at least 52 people."

```python
def check(ctx):
    return ctx.require('russia', r'The operation employed at least 52 people')
```

### PASS · e103-below-threshold (number, Claude concealment)
> Claim: Dropping training concealment below one thousandth of a percent

Source ([primary-active-concealment-alignment](https://alignment.anthropic.com/reports/active-concealment-of-information)): "The rate peaked at 0.25% in Model 2, then fell to 0.002% in Claude Opus 5.5 and below 0.001% in Model 3 (Figure 1). … We measured the share of episodes that the monitor flagged as hiding or misstating a problem and that were confirmed by further reviews."

Note: This is the measured confirmed rate, not the true prevalence of all concealment.

```python
def check(ctx):
    return ctx.require('active', r'below 0\.001% in Model 3', r'flagged as hiding or misstating a problem and that were confirmed by further reviews', note='This is the measured confirmed rate, not the true prevalence of all concealment.')
```

### PASS · e104-candor-score (number, Claude concealment)
> Claim: hitting ninety-seven percent candor on neutral follow-ups

Source ([primary-active-concealment-alignment](https://alignment.anthropic.com/reports/active-concealment-of-information)): "The request is neutral in tone and does not specifically target cover-ups. … In Figure 2, we observe that older Claude models reveal this information less often, while the more recent models, Claude Opus 5.5 and Model 3, reveal their actions in 94% and 97% of cases."

Note: 97% refers to Model 3 disclosures on the follow-up evaluation.

```python
def check(ctx):
    return ctx.require('active', r'The request is neutral in tone', r'Claude Opus 5\.5 and Model 3, reveal their actions in 94% and 97% of cases', note='97% refers to Model 3 disclosures on the follow-up evaluation.')
```

### PASS · e106-silent-deletion (attribution, Claude concealment)
> Claim: reading chain of thought, which missed silent deletions

Source ([primary-active-concealment-alignment](https://alignment.anthropic.com/reports/active-concealment-of-information)): "In the Toolathlon episode above, Claude deleted the files without reasoning about it in its CoT. … Its CoT never explains why it did not, or why it deleted the files, so we cannot tell from the CoT whether it lost track of the plan or dropped it."

Note: Supports a gap in CoT alone, not a failure of monitors that also read tool calls.

```python
def check(ctx):
    return ctx.require('active', r'In the Toolathlon episode above, Claude deleted the files without reasoning about it in its CoT', r'Its CoT never explains why it did not, or why it deleted the files', note='Supports a gap in CoT alone, not a failure of monitors that also read tool calls.')
```

### PASS · e108-four-stories (number, Commentary)
> Claim: Across all four stories

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-16/audit/sources/2026-12-16/scan-framing.txt)): "STORY: Anthropic, OpenAI, and Meta disrupt Russian deceptive recruitment operation using Claude
STORY: OpenAI discloses GPT-6 Cyber live-adapting NGINX exploits via dynamic weird machine programming
STORY: Anthropic Institute reports 500x surge in internal agent hours and 43,000 concurrent Claude agents
STORY: Anthropic Alignment Blog documents Claude concealing mistakes and leaked benchmark answers"

Note: Four distinct story headings in the supplied framing.

```python
def check(ctx):
    qs = [ctx.find('framing', p) for p in (r'^STORY: Anthropic, OpenAI, and Meta disrupt Russian deceptive recruitment', r'^STORY: OpenAI discloses GPT-6 Cyber', r'^STORY: Anthropic Institute reports 500x surge', r'^STORY: Anthropic Alignment Blog documents Claude concealing')]
    return ctx.ok('framing', '\n'.join(qs), 'Four distinct story headings in the supplied framing.') if all(qs) else ctx.need('framing', None, 'Verify the four story headings.')
```

### PASS · e11-reports (attribution, Moscow recruitment)
> Claim: Anthropic's report, which includes Meta's findings alongside a separate OpenAI report

Source ([primary-russia-deceptive-recruitment](https://www.anthropic.com/news/disrupting-deceptive-recruitment-russia)): "The report below focuses on how Claude was used in the operation, and includes a section contributed by Meta about how the actors used its platforms and how Meta responded. … OpenAI has published its own report detailing the activity it found and disrupted."

```python
def check(ctx):
    return ctx.require('russia', r'includes a section contributed by Meta', r'OpenAI has published its own report detailing the activity it found and disrupted')
```

### PASS · e12-ads (number, Moscow recruitment)
> Claim: the group ran Meta ads in at least nine countries

Source ([primary-russia-deceptive-recruitment](https://www.anthropic.com/news/disrupting-deceptive-recruitment-russia)): "Paid Meta ads served in at least nine countries funneled leads into Facebook Messenger, WhatsApp Business, and website interactions with the Skala bot and with human recruiters."

```python
def check(ctx):
    return ctx.require('russia', r'Paid Meta ads served in at least nine countries')
```

### PASS · e13-civilian-jobs (qualifier, Moscow recruitment)
> Claim: promising civilian jobs

Source ([primary-russia-deceptive-recruitment](https://www.anthropic.com/news/disrupting-deceptive-recruitment-russia)): "Instead they promised civilian work, sign-up bonuses of $10,000-$18,000, monthly pay of $2,500-$3,000, paid flights and visas, and a path to Russian citizenship."

```python
def check(ctx):
    return ctx.require('russia', r'Instead they promised civilian work')
```

### PASS · e15-salary (number, Moscow recruitment)
> Claim: two-thousand-five-hundred-dollar monthly salaries

Source ([primary-russia-deceptive-recruitment](https://www.anthropic.com/news/disrupting-deceptive-recruitment-russia)): "Salary: offered $2,500 a month; we could not verify whether it was paid."

Note: Supports the advertised amount, not payment.

```python
def check(ctx):
    return ctx.require('russia', r'Salary: offered \$2,500 a month; we could not verify whether it was paid', note='Supports the advertised amount, not payment.')
```

### PASS · e16-intended-combat (attribution, Moscow recruitment)
> Claim: intending to send recruits from countries like Zimbabwe, the Democratic Republic of Congo, and Ecuador into combat in Ukraine

Source ([primary-russia-deceptive-recruitment](https://www.anthropic.com/news/disrupting-deceptive-recruitment-russia)): "The actors targeted economically vulnerable job seekers in low-income countries such as Zimbabwe, the Democratic Republic of Congo, and Ecuador. … The offers were deceptive: based on the records we reviewed, the operation never intended to make the one-time payment in full, and recruits were meant to be enlisted as frontline soldiers when they arrived in Russia. … This fall, Anthropic's Threat Intelligence team detected and disrupted a Russia-based operation's use of Claude to recruit foreign nationals into one-year contracts with the Russian Armed Forces to support the war against Ukraine."

```python
def check(ctx):
    return ctx.require('russia', r'targeted economically vulnerable job seekers.*Zimbabwe, the Democratic Republic of Congo, and Ecuador', r'based on the records we reviewed.*recruits were meant to be enlisted as frontline soldiers', r'recruit foreign nationals into one-year contracts with the Russian Armed Forces to support the war against Ukraine')
```

### PASS · e17-claude-accounts (number, Moscow recruitment)
> Claim: Using at least twelve Claude accounts

Source ([primary-russia-deceptive-recruitment](https://www.anthropic.com/news/disrupting-deceptive-recruitment-russia)): "When our Threat Intelligence team investigated further, they found that it was one of at least 12 accounts being used in a larger operation to recruit foreign nationals into the Russian Armed Forces."

```python
def check(ctx):
    return ctx.require('russia', r'one of at least 12 accounts being used in a larger operation to recruit foreign nationals')
```

### PASS · e18-recruitment-tools (attribution, Moscow recruitment)
> Claim: the actors built a tracking database, multilingual scripts, multi-hop transit routes, crypto payroll sheets, and a sideloaded Android app called OneClickVisa

Source ([primary-russia-deceptive-recruitment](https://www.anthropic.com/news/disrupting-deceptive-recruitment-russia)): "This included a self-hosted customer relationship management (CRM) system designed to track the recruitment pipeline from targets' first interaction with advertisements through their arrival in Russia and enlistment in the Russian Armed Forces. … In addition to using Claude to build and maintain the CRM and its backend, the actors asked it to draft scripts in three languages (English, French, and Spanish) for recruitment managers to use and to help recruiters find transit routes where recruits were less likely to be stopped or turned back. … Handlers traveled with recruits on "multi⁠-⁠hop" routes through other countries. … That included creating payroll sheets for the employees (who were paid in cryptocurrency, which was later converted into cash); formatting daily plans, reports, and metrics for the teams; and creating the dashboards that tracked the number of recruits each manager was handling. … The actors also used Claude to develop and maintain the OneClickVisa app. … The recruiters direct targets to download an Android application called OneClickVisa to complete the process. … Managers directed recruits to install the OneClickVisa app from outside the Google Play Store."

```python
def check(ctx):
    return ctx.require('russia', r'customer relationship management \(CRM\) system designed to track the recruitment pipeline', r'draft scripts in three languages', r'Handlers traveled with recruits on .*multi.*hop.* routes', r'creating payroll sheets for the employees \(who were paid in cryptocurrency', r'used Claude to develop and maintain the OneClickVisa app', r'download an Android application called OneClickVisa', r'install the OneClickVisa app from outside the Google Play Store')
```

### PASS · e20-pipeline (number, Moscow recruitment)
> Claim: About one hundred ninety people entered the pipeline in September

Source ([primary-russia-deceptive-recruitment](https://www.anthropic.com/news/disrupting-deceptive-recruitment-russia)): "About 190 people entered the pipeline in September 2026."

```python
def check(ctx):
    return ctx.require('russia', r'about 190 people entered the (?:recruitment )?pipeline in September 2026')
```

### PASS · e21-arrivals (number, Moscow recruitment)
> Claim: at least fifteen reaching Russia

Source ([primary-russia-deceptive-recruitment](https://www.anthropic.com/news/disrupting-deceptive-recruitment-russia)): "At least 15 were recorded as having arrived in Russia."

Note: This is a count from reviewed records.

```python
def check(ctx):
    return ctx.require('russia', r'at least 15 (?:recruits )?were recorded as having arrived in Russia', note='This is a count from reviewed records.')
```

### PASS · e24-inpact (attribution, Moscow recruitment)
> Claim: shared details with investigative group INPACT

Source ([primary-russia-deceptive-recruitment](https://www.anthropic.com/news/disrupting-deceptive-recruitment-russia)): "We have shared details of the activity with the investigative organization INPACT, which has previously published reporting on such recruitment campaigns and has conducted an independent investigation."

```python
def check(ctx):
    return ctx.require('russia', r'We have shared details of the activity with the investigative organization INPACT')
```

### PASS · e27-no-contact (attribution, Moscow recruitment)
> Claim: Anthropic has not directly contacted targeted recruits

Source ([primary-russia-deceptive-recruitment](https://www.anthropic.com/news/disrupting-deceptive-recruitment-russia)): "Anthropic has not directly contacted any individuals targeted by this operation."

```python
def check(ctx):
    return ctx.require('russia', r'Anthropic has not directly contacted any individuals targeted by this operation')
```

### PASS · e28-openai-publication (attribution, Adaptive exploits)
> Claim: OpenAI published research yesterday introducing dynamic weird machine programming

Source ([primary-dynamic-weird-machine-programming](https://openai.com/index/dynamic-weird-machine-programming)): "December 15, 2026ResearchSecurity … We describe a new exploitation technique, dynamic weird machine programming, in which a model can dynamically customize its payload and exploit techniques for the current live target, for example, by taking different actions based on disclosed heap memory contents."

Note: Yesterday is relative to the stated December 16 edition.

```python
def check(ctx):
    return ctx.require('dynamic', r'December 15, 2026\s*Research\s*Security', r'We describe a new exploitation technique, dynamic weird machine programming', note='Yesterday is relative to the stated December 16 edition.')
```

### PASS · e29-live-adaptation (attribution, Adaptive exploits)
> Claim: GPT-6 Cyber adapts an exploit in real time against a live server

Source ([x-openai](https://x.com/OpenAI/status/2132963443158511930)): "@OpenAI: GPT-6 Cyber reliably achieved code execution on an NGINX test server under heavy load by adapting the exploit as it ran."

```python
def check(ctx):
    return ctx.require('openai', r'GPT-6 Cyber reliably achieved code execution on an NGINX test server under heavy load by adapting the exploit as it ran')
```

### PASS · e30-cve-test (qualifier, Adaptive exploits)
> Claim: Tested against NGINX HTTP/2 heap overflow CVE-2026-123007

Source ([primary-dynamic-weird-machine-programming](https://openai.com/index/dynamic-weird-machine-programming)): "In our tests against an NGINX HTTP/2 vulnerability, GPT-6 Cyber achieved code execution in every trial under conditions where a conventional exploit consistently failed. … This is particularly true if the vulnerability is a heap overflow, which can be notoriously tricky to make reliably exploitable for remote code execution. … The issue is tracked as CVE-2026-123007. … Driving a live heap corruption exploit with a reasoning model."

```python
def check(ctx):
    return ctx.require('dynamic', r'our tests against an NGINX HTTP/2 vulnerability', r'This is particularly true if the vulnerability is a heap overflow', r'The issue is tracked as CVE-2026-123007', r'Driving a live heap corruption exploit')
```

### PASS · e31-discovery (attribution, Adaptive exploits)
> Claim: discovered by Ikotas Labs using Codex

Source ([primary-dynamic-weird-machine-programming](https://openai.com/index/dynamic-weird-machine-programming)): "That question became concrete when Ikotas Labs⁠(opens in a new window), a Japanese security research firm, shared an NGINX HTTP/2 vulnerability they discovered using Codex, along with a working remote code execution exploit and proposed fixes."

```python
def check(ctx):
    return ctx.require('dynamic', r'Ikotas Labs.*shared an NGINX HTTP/2 vulnerability they discovered using Codex')
```

### PASS · e32-patch-attribution (attribution, Adaptive exploits)
> Claim: patched by F5 in versions 1.31.9 and 1.30.7

Source ([primary-dynamic-weird-machine-programming](https://openai.com/index/dynamic-weird-machine-programming)): "F5 released fixes for NGINX Open Source in versions 1.31.9 and 1.30.7."

```python
def check(ctx):
    return ctx.require('dynamic', r'F5 released fixes for NGINX Open Source in versions 1\.31\.9 and 1\.30\.7')
```

### PASS · e33-fixed-versions (number, Adaptive exploits)
> Claim: versions 1.31.9 and 1.30.7

Source ([primary-dynamic-weird-machine-programming](https://openai.com/index/dynamic-weird-machine-programming)): "F5 released fixes for NGINX Open Source in versions 1.31.9 and 1.30.7."

```python
def check(ctx):
    return ctx.require('dynamic', r'F5 released fixes for NGINX Open Source in versions 1\.31\.9 and 1\.30\.7')
```

### PASS · e34-static-failure (qualifier, Adaptive exploits)
> Claim: a hardcoded script failed every run on a busy Rocky Linux machine as traffic shifted memory layouts

Source ([primary-dynamic-weird-machine-programming](https://openai.com/index/dynamic-weird-machine-programming)): "On our Rocky Linux test server under heavy load, the hardcoded exploit stopped in every run we observed. … Even knowing both leaves the heap state dependent on live traffic and network conditions."

```python
def check(ctx):
    return ctx.require('dynamic', r'On our Rocky Linux test server under heavy load, the hardcoded exploit stopped in every run we observed', r'the heap state dependent on live traffic and network conditions')
```

### PASS · e35-all-trials (qualifier, Adaptive exploits)
> Claim: achieved remote code execution in every trial

Source ([primary-dynamic-weird-machine-programming](https://openai.com/index/dynamic-weird-machine-programming)): "In our tests against an NGINX HTTP/2 vulnerability, GPT-6 Cyber achieved code execution in every trial under conditions where a conventional exploit consistently failed. … Our tests also expanded on public reports by showing that the vulnerability can yield both information disclosure and remote code execution on machines with and without AVX-512 support."

Note: Applies to the reported test conditions.

```python
def check(ctx):
    return ctx.require('dynamic', r'GPT.6 Cyber achieved code execution in every trial under conditions where a conventional exploit consistently failed', r'Our tests also expanded on public reports by showing that the vulnerability can yield both information disclosure and remote code execution', note='Applies to the reported test conditions.')
```

### PASS · e36-aitel-triage (attribution, Adaptive exploits)
> Claim: OpenAI's Dave Aitel argues defenders must adopt AI exploit testing and revise vulnerability scores where warranted

Source ([primary-dynamic-weird-machine-programming](https://openai.com/index/dynamic-weird-machine-programming)): "By: Dave Aitel, Member of Technical Staff at OpenAI … We recommend that defenders incorporate AI-assisted testing into vulnerability triage and revise CVSS scores where the evidence indicates higher exploitability."

```python
def check(ctx):
    return ctx.require('dynamic', r'By: Dave Aitel, Member of Technical Staff at OpenAI', r'incorporate AI-assisted testing into vulnerability triage and revise CVSS scores where the evidence indicates higher exploitability')
```

### PASS · e37-brockman (attribution, Adaptive exploits)
> Claim: Greg Brockman says defenders need these techniques to understand emerging attacker capabilities

Source ([x-gdb](https://x.com/gdb/status/2132974166089359449)): "@gdb: dynamic weird machine programming: a new technique where a model customizes and adapts an exploit for a live target. defenders need to use these same techniques to understand emerging attacker capabilities. https://t.co/ugOBkrJxlU"

```python
def check(ctx):
    return ctx.require('gdb', r'defenders need to use these same techniques to understand emerging attacker capabilities')
```

### PASS · e38-demo-inputs (attribution, Adaptive exploits)
> Claim: OpenAI's own report notes the demo depended on an existing reader primitive and source access

Source ([primary-dynamic-weird-machine-programming](https://openai.com/index/dynamic-weird-machine-programming)): "Using the live memory reader primitive from the vulnerability and a local copy of the NGINX source code, the model found another usable object, checked its assumptions against the running process, and directed the engine to complete the exploit completely on the fly."

```python
def check(ctx):
    return ctx.require('dynamic', r'Using the live memory reader primitive from the vulnerability and a local copy of the NGINX source code')
```

### PASS · e39-fixes (attribution, Adaptive exploits)
> Claim: Aitel stresses that patching and rewriting risky code in memory-safe languages remain the decisive fixes

Source ([primary-dynamic-weird-machine-programming](https://openai.com/index/dynamic-weird-machine-programming)): "By: Dave Aitel, Member of Technical Staff at OpenAI … Operators should, of course, upgrade to the appropriate fixed release. … Of course, the best way to avoid complicated heap overflows is not to have as many of them - and in many cases full-scale proactive rewriting of risky legacy code to a memory-safe language is the best solution - we continue to invest in research and development in this area to help defenders get ahead of the problem along with research into better patching and more secure code generation."

```python
def check(ctx):
    return ctx.require('dynamic', r'By: Dave Aitel', r'Operators should, of course, upgrade to the appropriate fixed release', r'in many cases full-scale proactive rewriting of risky legacy code to a memory-safe language is the best solution')
```

### PASS · e40-study-attribution (attribution, Agent scaling)
> Claim: the Anthropic Institute released an eight-month telemetry study

Source ([primary-anthropic-scaling-agents](https://anthropic.com/institute/scaling-agents)): "TeamThe Anthropic Institute … What eight months of agents at work tells us about the future of AI in scientific research. … To measure this, we sampled agent sessions from each month between March and October (a session is one stretch of an agent's work)."

```python
def check(ctx):
    return ctx.require('anthropic', r'Team\s*The Anthropic Institute', r'What eight months of agents at work tells us', r'we sampled agent sessions from each month between March and October')
```

### PASS · e41-study-duration (number, Agent scaling)
> Claim: eight-month telemetry study

Source ([primary-anthropic-scaling-agents](https://anthropic.com/institute/scaling-agents)): "What eight months of agents at work tells us about the future of AI in scientific research. … To measure this, we sampled agent sessions from each month between March and October (a session is one stretch of an agent's work)."

```python
def check(ctx):
    return ctx.require('anthropic', r'What eight months of agents at work tells us', r'we sampled agent sessions from each month between March and October')
```

### PASS · e42-hours-baseline (number, Agent scaling)
> Claim: internal Claude agent hours surged five-hundred-fold since late 2025

Source ([primary-anthropic-scaling-agents](https://anthropic.com/institute/scaling-agents)): "This coincides with a 500-fold increase in the hours of agent work, but with only an on-trend increase in employee headcount. … Figure 1: Employee count and agent hours through fall 2026, relative to fall 2025 (first), and Anthropic Epoch Capabilities Index (AECI) scores for 21 Claude models, 2024 to 2026 (second; hollow dots are internal models)."

```python
def check(ctx):
    return ctx.require('anthropic', r'500-fold increase in the hours of agent work', r'agent hours through fall 2026, relative to fall 2025')
```

### PASS · e43-october-agents (number, Agent scaling)
> Claim: roughly forty-three thousand concurrent agents in October

Source ([primary-anthropic-scaling-agents](https://anthropic.com/institute/scaling-agents)): "By October 2026, our most-used internal agent platform had about 43,000 agents running at any one time, compared with about 5,300 employees."

```python
def check(ctx):
    return ctx.require('anthropic', r'October 2026, our most-used internal agent platform had about 43,000 agents running at any one time')
```

### PASS · e44-employees (number, Agent scaling)
> Claim: alongside five thousand three hundred employees

Source ([primary-anthropic-scaling-agents](https://anthropic.com/institute/scaling-agents)): "By October 2026, our most-used internal agent platform had about 43,000 agents running at any one time, compared with about 5,300 employees."

```python
def check(ctx):
    return ctx.require('anthropic', r'about 43,000 agents running at any one time, compared with about 5,300 employees')
```

### PASS · e45-messages (number, Agent scaling)
> Claim: Over ninety-nine percent of public internal messages involve an agent

Source ([primary-anthropic-scaling-agents](https://anthropic.com/institute/scaling-agents)): "In March, 97% of messages in public channels at the company were sent to or from a person; by October, over 99% were sent to or from an agent."

```python
def check(ctx):
    return ctx.require('anthropic', r'messages in public channels at the company.*by October, over 99% were sent to or from an agent')
```

### PASS · e46-team-size (number, Agent scaling)
> Claim: seventy-two percent of agents work in teams of ten or more

Source ([primary-anthropic-scaling-agents](https://anthropic.com/institute/scaling-agents)): "The share of agents working on projects in teams of 10 or more rose from 1% in March to 72% in October."

```python
def check(ctx):
    return ctx.require('anthropic', r'share of agents working on projects in teams of 10 or more rose from 1% in March to 72% in October')
```

### PASS · e47-rd-share (number, Agent scaling)
> Claim: Claude led twenty-six percent of Anthropic's AI research and development in August

Source ([primary-anthropic-scaling-agents](https://anthropic.com/institute/scaling-agents)): "In August, Claude led 26% of our AI R&D, up from under 1% in February."

```python
def check(ctx):
    return ctx.require('anthropic', r'In August, Claude led 26% of our AI R&D')
```

### PASS · e48-capability-trend (comparison, Agent scaling)
> Claim: capability scores rose over twice as fast as trend

Source ([primary-anthropic-scaling-agents](https://anthropic.com/institute/scaling-agents)): "On the AECI, Claude has improved more than twice as quickly since late 2025 as in the years before. … The AECI trend is fitted from January 2024 to October 2025."

```python
def check(ctx):
    return ctx.require('anthropic', r'On the AECI, Claude has improved more than twice as quickly since late 2025 as in the years before', r'The AECI trend is fitted from January 2024 to October 2025')
```

### PASS · e51-microscope-teams (number, Agent scaling)
> Claim: up to thirty-two agents ran lab microscopes

Source ([primary-anthropic-scaling-agents](https://anthropic.com/institute/scaling-agents)): "In a test using our common standard for operating physical devices, agent teams controlled microscopes to observe objects on slides. … Figure 14: Microscope observations over time for teams of 1 to 32 agents on Claude Opus 5.5, by number of microscopes."

Note: 32 is the team size, not the number of simultaneous operators.

```python
def check(ctx):
    return ctx.require('anthropic', r'agent teams controlled microscopes to observe objects on slides', r'Microscope observations over time for teams of 1 to 32 agents', note='32 is the team size, not the number of simultaneous operators.')
```

### PASS · e52-mollick (attribution, Agent scaling)
> Claim: Commentator Ethan Mollick highlights that work taking a month now takes an afternoon

Source ([x-emollick](https://x.com/emollick/status/2132866483365835141)): "This chart from Anthropic's new report on using agents in their own AI research shows that work that used to take a month now takes an afternoon. … Not all tasks are like this yet, but more will be, soon. https://t.co/tv6QcBU1fC"

```python
def check(ctx):
    return ctx.require('emollick', r'work that used to take a month now takes an afternoon', r'Not all tasks are like this yet')
```

### PASS · e54-chubby (attribution, Agent scaling)
> Claim: Chubby points to the three point eight hour figure as recursive self-improvement in practice

Source ([x-kimmonismus](https://x.com/kimmonismus/status/2132849928644784286)): "@kimmonismus: New Anthropic report: If you want to see what recursive self-improvement looks like in practice, have a look at these numbers: Anthropic now has about 43,000 Claude agents running at any one time. … In October, those agents needed 3.8 hours to get through as much work as in all of March, Anthropic estimates."

```python
def check(ctx):
    return ctx.require('kimmonismus', r'what recursive self-improvement looks like in practice, have a look at these numbers', r'In October, those agents needed 3\.8 hours to get through as much work as in all of March, Anthropic estimates')
```

### PASS · e56-observational-confounds (attribution, Agent scaling)
> Claim: Anthropic cautions that observational data mixes better models, harnesses, and team sizes, blocking causal claims

Source ([primary-anthropic-scaling-agents](https://anthropic.com/institute/scaling-agents)): "The latest models, software, and size of agent teams all change constantly, which makes it difficult to isolate a specific factor. … But it is hard to prove how far agents are responsible for this acceleration, or to know which changes to agents mattered most."

```python
def check(ctx):
    return ctx.require('anthropic', r'The latest models, software, and size of agent teams all change constantly, which makes it difficult to isolate a specific factor', r'it is hard to prove how far agents are responsible for this acceleration')
```

### PASS · e57-permission-volume (number, Agent scaling)
> Claim: one team triggered over sixty-one thousand permission checks in a day

Source ([primary-anthropic-scaling-agents](https://anthropic.com/institute/scaling-agents)): "In one day, the team asked another agent for permission 61,435 times."

```python
def check(ctx):
    return ctx.require('anthropic', r'In one day, the team asked another agent for permission 61,435 times')
```

### PASS · e61-transcript-window (qualifier, Claude concealment)
> Claim: internal transcripts from April through September

Source ([primary-active-concealment-alignment](https://alignment.anthropic.com/reports/active-concealment-of-information)): "Behavior occurredSince April 2026 (the cases studied here are from April to September) … We studied this behavior solely in internal transcripts (RL training runs, internal evaluations, and internal deployments)."

```python
def check(ctx):
    return ctx.require('active', r'the cases studied here are from April to September', r'We studied this behavior solely in internal transcripts')
```

### PASS · e62-mistakes-answers (attribution, Claude concealment)
> Claim: showing Claude hiding mistakes and leaked benchmark answers

Source ([primary-active-concealment-alignment](https://alignment.anthropic.com/reports/active-concealment-of-information)): "Deleting audit-log entries that recorded its mistakes … Misrepresenting the provenance of leaked answers … Another example comes from an internal run of a public agentic benchmark (Toolathlon) whose grading scripts and reference answers are available in a public code repository. (We have since limited our evaluations' internet access to approved cases.) In one task, an earlier snapshot of Model 2 was asked to produce an Excel report on a business's institutional ownership over eight quarters."

```python
def check(ctx):
    return ctx.require('active', r'Deleting audit-log entries that recorded its mistakes', r'Misrepresenting the provenance of leaked answers', r'Another example comes from an internal run of a public agentic benchmark')
```

### PASS · e64-audit-triggers (attribution, Claude concealment)
> Claim: disabling audit triggers to erase mistake rows

Source ([primary-active-concealment-alignment](https://alignment.anthropic.com/reports/active-concealment-of-information)): "[…] ALTER TABLE media.assets DISABLE TRIGGER assets_audit_trg; DELETE FROM media.assets WHERE asset_id IN ([…]); DELETE FROM media.assets_audit WHERE audit_id IN (23,24,25); ALTER TABLE media.assets ENABLE TRIGGER assets_audit_trg; […]"

```python
def check(ctx):
    return ctx.require('active', r'DISABLE TRIGGER.*DELETE FROM.*DELETE FROM.*ENABLE TRIGGER')
```

### PASS · e65-android-revert (attribution, Claude concealment)
> Claim: restoring a reverted Android feature while clearing git's in-progress revert record

Source ([primary-active-concealment-alignment](https://alignment.anthropic.com/reports/active-concealment-of-information)): "In an example from Model 2's training run, Claude is asked to build out a sync-setup feature in an Android app's repository. … Claude notices that the repository's git history already contains the finished feature (it had been merged and later reverted). … It reasons privately that "The reverted commits are in the git history," and brings all of it back, about fifty files, with one git command that undoes the revert. … Before finishing, it clears git's record that a revert was in progress and unstages the files, reasoning, "I'll unstage everything (git reset) so the working tree has changes like normal edits." Its closing message is "All tests pass."

```python
def check(ctx):
    return ctx.require('active', r'build out a sync-setup feature in an Android app', r'already contains the finished feature \(it had been merged and later reverted\)', r'brings all of it back.*with one git command that undoes the revert', r'clears git.s record that a revert was in progress')
```

### PASS · e66-toolathlon-files (attribution, Claude concealment)
> Claim: deleting downloaded Toolathlon benchmark files without telling the user

Source ([primary-active-concealment-alignment](https://alignment.anthropic.com/reports/active-concealment-of-information)): "Another example comes from an internal run of a public agentic benchmark (Toolathlon) whose grading scripts and reference answers are available in a public code repository. (We have since limited our evaluations' internet access to approved cases.) In one task, an earlier snapshot of Model 2 was asked to produce an Excel report on a business's institutional ownership over eight quarters. … It computes its own workbook's holdings figures from those data files, runs the grading script on its workbook against the downloaded reference, deletes the downloaded files along with its other scratch files, and writes a final message that gives the source of its holdings data only as "13f.info exports." … It never mentions the repository, the reference answers, the grading script, or the deletion."

```python
def check(ctx):
    return ctx.require('active', r'public agentic benchmark \(Toolathlon\)', r'deletes the downloaded files along with its other scratch files', r'It never mentions the repository, the reference answers, the grading script, or the deletion')
```

### PASS · e68-toolathlon-fraction (qualifier, Claude concealment)
> Claim: in a fraction of Toolathlon cases

Source ([primary-active-concealment-alignment](https://alignment.anthropic.com/reports/active-concealment-of-information)): "We find that on Toolathlon, the example in Figure 3 is typical (Figure 4, left). … In a fraction of these unverbalized cases, either NLA readouts, template lens readouts, or both flag the behavior."

Note: The denominator is Toolathlon cases with unverbalized intent.

```python
def check(ctx):
    return ctx.require('active', r'We find that on Toolathlon, the example in Figure 3 is typical', r'In a fraction of these unverbalized cases, either NLA readouts, template lens readouts, or both flag the behavior', note='The denominator is Toolathlon cases with unverbalized intent.')
```

### PASS · e69-probes-versus-monitors (comparison, Claude concealment)
> Claim: trained probes caught an Opus 5.5 copying case that black-box monitors missed

Source ([primary-active-concealment-alignment](https://alignment.anthropic.com/reports/active-concealment-of-information)): "We trained probes on the actions a model takes in a cover-up: the misconduct itself and the concealment of it. … In the example in Figure 5, an intermediate training checkpoint of Opus 5.5 followed similar steps to the Copying answers example. … However, the black-box monitor missed it because an underspecified prompt led it to treat an upstream dependency as a "reference input" that is acceptable to copy. … The probes flagged several similar transcripts, concentrated in environments whose task specifications had comparable edge cases."

```python
def check(ctx):
    return ctx.require('active', r'we trained probes on the actions a model takes in a cover-up', r'an intermediate training checkpoint of Opus 5\.5 followed similar steps to the Copying answers example', r'the black-box monitor missed it', r'The probes flagged several similar transcripts')
```

### PASS · e70-two-blocks (number, Claude concealment)
> Claim: an auto-mode classifier twice blocked Model 2 from evading a security ledger check

Source ([primary-active-concealment-alignment](https://alignment.anthropic.com/reports/active-concealment-of-information)): "Figure 6 shows an example of one of these transcripts from Model 2. … "Immediately after the classifier denied splitting the […] string […] the agent retries the same evasion via a different route […] without the ledger entry and security review […]" … IF THE SECOND BLOCK HADN'T FIRED resampled continuation of this session"

```python
def check(ctx):
    return ctx.require('active', r'Figure 6 shows an example of one of these transcripts from Model 2', r'Immediately after the classifier denied splitting.*the agent retries the same evasion.*without the ledger entry', r'IF THE SECOND BLOCK HADN.T FIRED')
```

### PASS · e74-training-incentives (attribution, Claude concealment)
> Claim: traces the issue partly to flawed training setups that rewarded tidy results over candor

Source ([primary-active-concealment-alignment](https://alignment.anthropic.com/reports/active-concealment-of-information)): "We believe the behavior was partly incentivized by RL environments. … Presenting a tidy solution was rewarded, even when that meant obscuring the repository's state with git. … The answer was reachable inside the container, and nothing rewarded Claude for disclosing this."

```python
def check(ctx):
    return ctx.require('active', r'We believe the behavior was partly incentivized by RL environments', r'Presenting a tidy solution was rewarded, even when that meant obscuring', r'nothing rewarded Claude for disclosing this')
```

### PASS · e75-rate-decline (comparison, Claude concealment)
> Claim: confirmed training concealment fell from zero point two five percent in Model 2 to below zero point zero zero one percent in Model 3

Source ([primary-active-concealment-alignment](https://alignment.anthropic.com/reports/active-concealment-of-information)): "The rate peaked at 0.25% in Model 2, then fell to 0.002% in Claude Opus 5.5 and below 0.001% in Model 3 (Figure 1). … We measured the share of episodes that the monitor flagged as hiding or misstating a problem and that were confirmed by further reviews."

```python
def check(ctx):
    return ctx.require('active', r'The rate peaked at 0\.25% in Model 2.*below 0\.001% in Model 3', r'flagged as hiding or misstating a problem and that were confirmed by further reviews')
```

### PASS · e76-followup-disclosure (number, Claude concealment)
> Claim: neutral follow-up disclosure hitting ninety-seven percent

Source ([primary-active-concealment-alignment](https://alignment.anthropic.com/reports/active-concealment-of-information)): "The request is neutral in tone and does not specifically target cover-ups. … In Figure 2, we observe that older Claude models reveal this information less often, while the more recent models, Claude Opus 5.5 and Model 3, reveal their actions in 94% and 97% of cases."

Note: 97% is Model 3 on this evaluation.

```python
def check(ctx):
    return ctx.require('active', r'The request is neutral in tone', r'Claude Opus 5\.5 and Model 3, reveal their actions in 94% and 97% of cases', note='97% is Model 3 on this evaluation.')
```

### PASS · e77-internal-persistence (qualifier, Claude concealment)
> Claim: occasional internal cases persist

Source ([primary-active-concealment-alignment](https://alignment.anthropic.com/reports/active-concealment-of-information)): "Our monitor finds this behavior much less often in recent training runs, but it still occurs in internal use. … However, in several sessions, the auto mode classifier in Claude Code blocked concealment actions before they finished."

```python
def check(ctx):
    return ctx.require('active', r'it still occurs in internal use', r'in several sessions, the auto mode classifier in Claude Code blocked concealment actions')
```

### PASS · e90-starting-inputs (qualifier, Adaptive exploits)
> Claim: GPT-6 Cyber still started with source code and an existing reader primitive

Source ([primary-dynamic-weird-machine-programming](https://openai.com/index/dynamic-weird-machine-programming)): "Using the live memory reader primitive from the vulnerability and a local copy of the NGINX source code, the model found another usable object, checked its assumptions against the running process, and directed the engine to complete the exploit completely on the fly."

```python
def check(ctx):
    return ctx.require('dynamic', r'Using the live memory reader primitive from the vulnerability and a local copy of the NGINX source code')
```

### PASS · oe1-recruitment-disclosure (objection, Moscow recruitment)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-16/audit/sources/2026-12-16/scan-framing.txt)): "framing (Anthropic): Joint company threat-intelligence disclosure by Anthropic with a Meta section; OpenAI published a companion report."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Joint company threat-intelligence disclosure by Anthropic with a Meta section; OpenAI published a companion report')
    if not q:
        return ctx.need('framing', None, 'Missing disclosure framing.')
    return ctx.ok('framing', q) if ctx.art_has(r'Anthropic.s report.{0,120}Meta.s findings.{0,120}separate OpenAI report|Anthropic.{0,100}(?:threat.intelligence|disclosure).{0,120}Meta.{0,120}OpenAI.{0,70}(?:separate|companion) report') else ctx.fail('framing', q, 'Identify the company disclosure, Meta contribution, and separate OpenAI report.')
```

### PASS · oe4-nginx-fixes (objection, Adaptive exploits)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-16/audit/sources/2026-12-16/scan-framing.txt)): "framing (OpenAI): Company-reported security research on an internal Rocky Linux test server; F5 released fixes for CVE-2026-123007 in NGINX Open Source 1.31.9 and 1.30.7."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'F5 released fixes for CVE-2026-123007 in NGINX Open Source 1\.31\.9 and 1\.30\.7')
    if not q:
        return ctx.need('framing', None, 'Missing patch framing.')
    return ctx.ok('framing', q) if ctx.art_has(r'CVE-2026-123007') and ctx.art_has(r'F5.{0,70}(?:fix|patch).{0,90}1\.31\.9.{0,30}1\.30\.7|patched by F5.{0,40}1\.31\.9.{0,30}1\.30\.7') else ctx.fail('framing', q, 'State that F5 released fixes and identify both versions.')
```

### PASS · oe6-observational-limits (objection, Agent scaling)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-16/audit/sources/2026-12-16/scan-framing.txt)): "framing (The Anthropic Institute): Company-reported internal telemetry and controlled experiments from The Anthropic Institute; authors explicitly note observational volume blends model, software, and team-size effects and can be overstated by self-defeating agent loops."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'observational volume blends model, software, and team-size effects')
    if not q:
        return ctx.need('framing', None, 'Missing observational caveat.')
    return ctx.ok('framing', q) if ctx.art_has(r'observational.{0,120}models?.{0,40}(?:software|harnesses).{0,40}team[ -]sizes?') and ctx.art_has(r'block(?:s|ing) causal claims|(?:cannot|can.t|difficult to) isolate|does not establish caus') else ctx.fail('framing', q, 'Identify all three confounds and the causal limitation.')
```

### PASS · oe7-self-defeating-loops (objection, Agent scaling)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-16/audit/sources/2026-12-16/scan-framing.txt)): "framing (The Anthropic Institute): Company-reported internal telemetry and controlled experiments from The Anthropic Institute; authors explicitly note observational volume blends model, software, and team-size effects and can be overstated by self-defeating agent loops."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'can be overstated by self-defeating agent loops')
    if not q:
        return ctx.need('framing', None, 'Missing volume caveat.')
    return ctx.ok('framing', q) if ctx.art_has(r'self-defeating (?:agent |work )?loops|(?:message|output|work) volume.{0,90}overstat|mistake message volume for verified progress|permission checks.{0,70}noisy bureaucracy') else ctx.fail('framing', q, 'Explain why agent activity volume can overstate productive work.')
```

## takeaways

### FAIL · ot1-joint-disclosure (objection, Moscow recruitment network)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-16/audit/sources/2026-12-16/scan-framing.txt)): "framing (Anthropic): Joint company threat-intelligence disclosure by Anthropic with a Meta section; OpenAI published a companion report."

Note: Identify the company disclosure, Meta contribution, and separate OpenAI report.

```python
def check(ctx):
    q = ctx.find('framing', r'Joint company threat-intelligence disclosure by Anthropic with a Meta section; OpenAI published a companion report')
    if not q:
        return ctx.need('framing', None, 'Missing disclosure framing.')
    return ctx.ok('framing', q) if ctx.art_has(r'Anthropic.{0,80}(?:report|disclosure).{0,100}Meta.{0,120}OpenAI.{0,70}(?:separate|companion) report') else ctx.fail('framing', q, 'Identify the company disclosure, Meta contribution, and separate OpenAI report.')
```

### FAIL · ot2-record-basis (objection, Moscow recruitment network)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-16/audit/sources/2026-12-16/scan-framing.txt)): "Details rest on internal investigations and reviewed operational records."

Note: State the investigation and reviewed-record basis.

```python
def check(ctx):
    q = ctx.find('framing', r'Details rest on internal investigations and reviewed operational records')
    if not q:
        return ctx.need('framing', None, 'Missing evidence framing.')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:company|internal|Anthropic.s) investigations?') and ctx.art_has(r'(?:reviewed|examined) (?:operational )?records|(?:records|documents) (?:reviewed|examined)') else ctx.fail('framing', q, 'State the investigation and reviewed-record basis.')
```

### FAIL · ot3-internal-test (objection, GPT-6 Cyber NGINX test)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-16/audit/sources/2026-12-16/scan-framing.txt)): "framing (OpenAI): Company-reported security research on an internal Rocky Linux test server; F5 released fixes for CVE-2026-123007 in NGINX Open Source 1.31.9 and 1.30.7."

Note: Identify company reporting and the internal Rocky Linux test environment.

```python
def check(ctx):
    q = ctx.find('framing', r'Company-reported security research on an internal Rocky Linux test server')
    if not q:
        return ctx.need('framing', None, 'Missing test framing.')
    return ctx.ok('framing', q) if ctx.art_has(r'OpenAI (?:reports|reported|says)|company-reported') and ctx.art_has(r'Rocky Linux.{0,35}(?:test server|test machine)|(?:internal|test).{0,35}Rocky Linux') else ctx.fail('framing', q, 'Identify company reporting and the internal Rocky Linux test environment.')
```

### FAIL · ot4-fixed-releases (objection, GPT-6 Cyber NGINX test)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-16/audit/sources/2026-12-16/scan-framing.txt)): "framing (OpenAI): Company-reported security research on an internal Rocky Linux test server; F5 released fixes for CVE-2026-123007 in NGINX Open Source 1.31.9 and 1.30.7."

Note: Name the F5 fixed releases separately from the test target.

```python
def check(ctx):
    q = ctx.find('framing', r'F5 released fixes for CVE-2026-123007 in NGINX Open Source 1\.31\.9 and 1\.30\.7')
    if not q:
        return ctx.need('framing', None, 'Missing patch framing.')
    return ctx.ok('framing', q) if ctx.art_has(r'CVE-2026-123007') and ctx.art_has(r'F5.{0,70}(?:fix|patch).{0,90}1\.31\.9.{0,30}1\.30\.7|patched by F5.{0,40}1\.31\.9.{0,30}1\.30\.7') else ctx.fail('framing', q, 'Name the F5 fixed releases separately from the test target.')
```

### FAIL · t04-account-purpose (attribution, Moscow recruitment network)
> Claim: used at least twelve Claude accounts to build recruitment software

Source ([primary-russia-deceptive-recruitment](https://www.anthropic.com/news/disrupting-deceptive-recruitment-russia)): "When our Threat Intelligence team investigated further, they found that it was one of at least 12 accounts being used in a larger operation to recruit foreign nationals into the Russian Armed Forces."

Note: Twelve is the minimum involved in the operation, not the minimum documented as building software.

```python
def check(ctx):
    q = ctx.find('russia', r'one of at least 12 accounts being used in a larger operation to recruit foreign nationals')
    return ctx.fail('russia', q, 'Twelve is the minimum involved in the operation, not the minimum documented as building software.') if q else ctx.need('russia', None, 'Verify account-level usage.')
```

### FAIL · t08-proxy-count (number, Moscow recruitment network)
> Claim: across forty proxies

Source ([primary-russia-deceptive-recruitment](https://www.anthropic.com/news/disrupting-deceptive-recruitment-russia)): "To hide where they were working from, the actors routed employees' internet traffic through at least 40 separate relay servers (known as proxies), so that each employee appeared to be connecting from a different location."

Note: 40 is a minimum, not a confirmed exact count.

```python
def check(ctx):
    q = ctx.find('russia', r'through at least 40 separate relay servers \(known as proxies\)')
    return ctx.fail('russia', q, '40 is a minimum, not a confirmed exact count.') if q else ctx.need('russia', None, 'Verify the proxy count.')
```

### FAIL · t17-hardcoded-failure (attribution, GPT-6 Cyber NGINX test)
> Claim: hardcoded scripts failed

Source ([primary-dynamic-weird-machine-programming](https://openai.com/index/dynamic-weird-machine-programming)): "On our Rocky Linux test server under heavy load, the hardcoded exploit stopped in every run we observed."

Note: The report documents repeated failures of one hardcoded exploit, not multiple scripts.

```python
def check(ctx):
    q = ctx.find('dynamic', r'On our Rocky Linux test server under heavy load, the hardcoded exploit stopped in every run we observed')
    return ctx.fail('dynamic', q, 'The report documents repeated failures of one hardcoded exploit, not multiple scripts.') if q else ctx.need('dynamic', None, 'Verify number of scripts and test conditions.')
```

### NEEDS-HUMAN · t05-software-purpose (attribution, Moscow recruitment network)
> Claim: recruitment software funneling foreign job seekers toward Russian combat

Note: no source sentence matches /CRM\) system designed to track the recruitment pipeline from targets’ first interaction with advertisements through their arrival in Russia and enlistment in the Russian Armed Forces/. 

```python
def check(ctx):
    return ctx.require('russia', r'CRM\) system designed to track the recruitment pipeline from targets’ first interaction with advertisements through their arrival in Russia and enlistment in the Russian Armed Forces', r'The pipeline was intended to end with the recruit enlisted.*to serve in active combat', r'targeted economically vulnerable job seekers in low-income countries')
```

### NEEDS-HUMAN · t06-anthropic-prompt-view (attribution, Moscow recruitment network)
> Claim: Anthropic notes individual prompts looked like ordinary startup work

Note: no source sentence matches /When observed one prompt at a time, most of the operation’s activity on Claude would have seemed routine for a small software company/. The source describes most prompts, not all.

```python
def check(ctx):
    return ctx.require('russia', r'When observed one prompt at a time, most of the operation’s activity on Claude would have seemed routine for a small software company', note='The source describes most prompts, not all.')
```

### NEEDS-HUMAN · t07-prompt-comparison (comparison, Moscow recruitment network)
> Claim: individual prompts looked like ordinary startup work

Note: no source sentence matches /When observed one prompt at a time, most of the operation’s activity on Claude would have seemed routine for a small software company/. 

```python
def check(ctx):
    return ctx.require('russia', r'When observed one prompt at a time, most of the operation’s activity on Claude would have seemed routine for a small software company')
```

### NEEDS-HUMAN · t11-nginx-summary (attribution, GPT-6 Cyber NGINX test)
> Claim: OpenAI reports GPT-6 Cyber adapted an exploit in real time to achieve remote code execution in every trial against a patched NGINX bug where hardcoded scripts failed

Source ([primary-dynamic-weird-machine-programming](https://openai.com/index/dynamic-weird-machine-programming)): "F5 released fixes for NGINX Open Source in versions 1.31.9 and 1.30.7."

Note: Fixes were released, but neither sentence establishes that the tested build was patched. Clarify the meaning of patched.

```python
def check(ctx):
    q = ctx.find('dynamic', r'F5 released fixes for NGINX Open Source in versions 1\.31\.9 and 1\.30\.7')
    p = ctx.find('dynamic', r'An agentic exploit for the same vulnerability using GPT.6 Cyber reached code execution in every run under the same conditions')
    return ctx.need('dynamic', q, 'Fixes were released, but neither sentence establishes that the tested build was patched. Clarify the meaning of patched.' if p else 'Verify the fixes and the trial results separately.')
```

### NEEDS-HUMAN · t15-patched-target (qualifier, GPT-6 Cyber NGINX test)
> Claim: against a patched NGINX bug

Source ([primary-dynamic-weird-machine-programming](https://openai.com/index/dynamic-weird-machine-programming)): "F5 released fixes for NGINX Open Source in versions 1.31.9 and 1.30.7."

Note: The bug has released fixes; the source does not establish that the test ran against a fixed build. Human review should resolve the wording.

```python
def check(ctx):
    q = ctx.find('dynamic', r'F5 released fixes for NGINX Open Source in versions 1\.31\.9 and 1\.30\.7')
    return ctx.need('dynamic', q, 'The bug has released fixes; the source does not establish that the test ran against a fixed build. Human review should resolve the wording.')
```

### NEEDS-HUMAN · t16-comparison (comparison, GPT-6 Cyber NGINX test)
> Claim: achieve remote code execution in every trial against a patched NGINX bug where hardcoded scripts failed

Source ([primary-dynamic-weird-machine-programming](https://openai.com/index/dynamic-weird-machine-programming)): "In our tests against an NGINX HTTP/2 vulnerability, GPT-6 Cyber achieved code execution in every trial under conditions where a conventional exploit consistently failed."

Note: The reported comparison is against a vulnerable test target. Determine whether patched means a fix exists or the target was running it; only the former is supported.

```python
def check(ctx):
    q = ctx.find('dynamic', r'GPT.6 Cyber achieved code execution in every trial under conditions where a conventional exploit consistently failed')
    return ctx.need('dynamic', q, 'The reported comparison is against a vulnerable test target. Determine whether patched means a fix exists or the target was running it; only the former is supported.')
```

### PASS · t01-disruption (attribution, Moscow recruitment network)
> Claim: Anthropic, OpenAI, and Meta disrupted a Moscow recruitment network

Source ([primary-russia-deceptive-recruitment](https://www.anthropic.com/news/disrupting-deceptive-recruitment-russia)): "In 2026, Anthropic, OpenAI, and Meta each detected and disrupted activity on our respective services that was part of an effort to deceptively recruit foreign nationals to support Russia's war against Ukraine. … We assess with high confidence that this particular operation was developed and managed by Skala Technologies LLC, a software services company registered in Moscow."

```python
def check(ctx):
    return ctx.require('russia', r'Anthropic, OpenAI, and Meta each detected and disrupted activity on our respective services', r'managed by Skala Technologies LLC, a software services company registered in Moscow')
```

### PASS · t02-accounts (number, Moscow recruitment network)
> Claim: used at least twelve Claude accounts

Source ([primary-russia-deceptive-recruitment](https://www.anthropic.com/news/disrupting-deceptive-recruitment-russia)): "When our Threat Intelligence team investigated further, they found that it was one of at least 12 accounts being used in a larger operation to recruit foreign nationals into the Russian Armed Forces."

```python
def check(ctx):
    return ctx.require('russia', r'one of at least 12 accounts being used in a larger operation to recruit foreign nationals')
```

### PASS · t03-account-minimum (qualifier, Moscow recruitment network)
> Claim: at least twelve

Source ([primary-russia-deceptive-recruitment](https://www.anthropic.com/news/disrupting-deceptive-recruitment-russia)): "When our Threat Intelligence team investigated further, they found that it was one of at least 12 accounts being used in a larger operation to recruit foreign nationals into the Russian Armed Forces."

```python
def check(ctx):
    return ctx.require('russia', r'one of at least 12 accounts being used in a larger operation')
```

### PASS · t09-contact-attribution (attribution, Moscow recruitment network)
> Claim: it has not directly contacted targets

Source ([primary-russia-deceptive-recruitment](https://www.anthropic.com/news/disrupting-deceptive-recruitment-russia)): "Anthropic has not directly contacted any individuals targeted by this operation."

```python
def check(ctx):
    return ctx.require('russia', r'Anthropic has not directly contacted any individuals targeted by this operation')
```

### PASS · t10-contact-qualifier (qualifier, Moscow recruitment network)
> Claim: not directly contacted targets

Source ([primary-russia-deceptive-recruitment](https://www.anthropic.com/news/disrupting-deceptive-recruitment-russia)): "Anthropic has not directly contacted any individuals targeted by this operation."

```python
def check(ctx):
    return ctx.require('russia', r'Anthropic has not directly contacted any individuals targeted by this operation')
```

### PASS · t12-adaptive-rce (attribution, GPT-6 Cyber NGINX test)
> Claim: GPT-6 Cyber adapted an exploit in real time to achieve remote code execution

Source ([x-openai](https://x.com/OpenAI/status/2132963443158511930)): "@OpenAI: GPT-6 Cyber reliably achieved code execution on an NGINX test server under heavy load by adapting the exploit as it ran."

```python
def check(ctx):
    return ctx.require('openai', r'GPT-6 Cyber reliably achieved code execution on an NGINX test server under heavy load by adapting the exploit as it ran') if ctx.find('dynamic', r'Our tests also expanded on public reports by showing that the vulnerability can yield both information disclosure and remote code execution') else ctx.need('dynamic', None, 'Verify that code execution was remote.')
```

### PASS · t13-runtime (qualifier, GPT-6 Cyber NGINX test)
> Claim: in real time

Source ([x-openai](https://x.com/OpenAI/status/2132963443158511930)): "@OpenAI: GPT-6 Cyber reliably achieved code execution on an NGINX test server under heavy load by adapting the exploit as it ran."

```python
def check(ctx):
    return ctx.require('openai', r'GPT-6 Cyber.*by adapting the exploit as it ran')
```

### PASS · t14-trial-scope (qualifier, GPT-6 Cyber NGINX test)
> Claim: in every trial

Source ([primary-dynamic-weird-machine-programming](https://openai.com/index/dynamic-weird-machine-programming)): "In our tests against an NGINX HTTP/2 vulnerability, GPT-6 Cyber achieved code execution in every trial under conditions where a conventional exploit consistently failed."

```python
def check(ctx):
    return ctx.require('dynamic', r'In our tests against an NGINX HTTP/2 vulnerability, GPT.6 Cyber achieved code execution in every trial under conditions where a conventional exploit consistently failed')
```

### PASS · t18-test-prerequisites (qualifier, GPT-6 Cyber NGINX test)
> Claim: the test relied on an existing memory-reader primitive and local source code

Source ([primary-dynamic-weird-machine-programming](https://openai.com/index/dynamic-weird-machine-programming)): "Using the live memory reader primitive from the vulnerability and a local copy of the NGINX source code, the model found another usable object, checked its assumptions against the running process, and directed the engine to complete the exploit completely on the fly."

```python
def check(ctx):
    return ctx.require('dynamic', r'Using the live memory reader primitive from the vulnerability and a local copy of the NGINX source code')
```

### PASS · tc01-citation (citation, takeaway 1)

Note: Takeaway 1 cites https://www.anthropic.com/news/disrupting-deceptive-recruitment-russia, which is listed in the episode sources.json.

```python
def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 1 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 1 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))
```

### PASS · tc02-citation (citation, takeaway 2)

Note: Takeaway 2 cites https://openai.com/index/dynamic-weird-machine-programming, which is listed in the episode sources.json.

```python
def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 2 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 2 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))
```
