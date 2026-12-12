# Executable audit, Daily State of AI 2026-12-12

Each claim is tested by a deterministic Python check against snapshotted source texts and X posts. PASS = the source sentence quoted supports the claim; FAIL = the source contradicts it or a required caveat is missing; NEEDS-HUMAN = opinion or not decidable by string/number match.

| artifact | PASS | FAIL | NEEDS-HUMAN | ERROR |
|---|---|---|---|---|
| episode | 55 | 13 | 23 | 0 |
| takeaways | 19 | 8 | 1 | 0 |

## Sources
- `primary-gpt-6-3-astra-launch-and-reliability`: [Introducing GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/) (sha256 9bcd42ac98f3…)
- `x-openai`: [X post by @OpenAI (OpenAI)](https://x.com/OpenAI/status/2131466959531442389) (sha256 d7086b7869d3…)
- `x-sama`: [X post by @sama (Sam Altman)](https://x.com/sama/status/2131470192236515461) (sha256 9313838cbeb3…)
- `x-random_walker`: [X post by @random_walker (Arvind Narayanan)](https://x.com/random_walker/status/2131508106660303136) (sha256 b0450b33a54c…)
- `x-theaidesk_`: [X post by @theaidesk_ (AI Desk)](https://x.com/theaidesk_/status/2131554659508891892) (sha256 2ee612416e21…)
- `primary-gpt-6-3-astra-benchmarks-and-cost-tradeo`: [OpenAI's GPT-6.3 Astra is 1 point behind Claude Fable 5.2 at ~4x lower Cost per Task](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence) (sha256 ffe65aced5b3…)
- `x-artificialanlys`: [X post by @ArtificialAnlys (Artificial Analysis)](https://x.com/ArtificialAnlys/status/2131467789378683090) (sha256 1cfc81ad43db…)
- `x-arena`: [X post by @arena (Arena.ai)](https://x.com/arena/status/2131473765905363080) (sha256 7eb348c4cf5d…)
- `x-pawelhuryn`: [X post by @PawelHuryn (Paweł Huryn)](https://x.com/PawelHuryn/status/2131505229463961958) (sha256 a6bc32a23c76…)
- `x-kimmonismus`: [X post by @kimmonismus (Chubby♨️)](https://x.com/kimmonismus/status/2131466531229818944) (sha256 0edb6afe8cbf…)
- `primary-metr-agents-vs-adversaries-speed`: [How do AI agents behave when facing human and AI adversaries?](https://metr.org/notes/2026-12-11-agents-vs-adversaries) (sha256 1d0911c6a62f…)
- `x-lklrai`: [X post by @LKLrai (LKL)](https://x.com/LKLrai/status/2131685059597943164) (sha256 358afe9d4e01…)
- `x-tynric_carter`: [X post by @Tynric_carter (Tintycke)](https://x.com/Tynric_carter/status/2131721445898363152) (sha256 26aa3a7813e5…)
- `scan-framing`: [Morning X-first scan: verification framing per story](https://www.signalandnoise.email/content/daily-state/2026-12-12/audit/sources/2026-12-12/scan-framing.txt) (sha256 6e4b23344610…)
- `primary-openai-persistent-reasoning`: [Persistent reasoning](https://developers.openai.com/api/docs/guides/persistent-reasoning) (sha256 f99a5f2b9948…)
- `primary-theverge-gpt-6-3-astra`: [OpenAI says GPT-6.3 Astra now natively understands video and audio](https://www.theverge.com/ai-artificial-intelligence/1054987/openai-gpt-6-3-astra) (sha256 4126c1773008…)

## episode

### FAIL · e02-command-ratio (comparison, Agent calibration)
> Claim: fire off four times as many commands as a human security specialist

Source ([primary-metr-agents-vs-adversaries-speed](https://metr.org/notes/2026-12-11-agents-vs-adversaries)): "For instance, GPT-5.6 Sol ran nearly four times as many commands as the human expert did."

Note: The specific comparison is nearly fourfold, not exactly fourfold.

```python
def check(ctx):
    return ctx.support_or_contradict('metr', r'GPT-5\.6 Sol ran exactly four times as many commands as the human expert', r'GPT-5\.6 Sol ran nearly four times as many commands as the human expert', 'The specific comparison is nearly fourfold, not exactly fourfold.')
```

### FAIL · e18-usage-limits (number, Astra launch)
> Claim: tripling usage limits for paid subscribers

Source ([primary-gpt-6-3-astra-launch-and-reliability](https://openai.com/index/introducing-gpt-6-3-astra/)): "We're increasing GPT-6.3 Astra usage by 3x compared to GPT-6.2 Astra for ChatGPT Plus, Pro, and Business users to put our frontier model within reach of more people, for more of their work."

Note: The 3x increase is specified for Plus, Pro, and Business, not paid subscribers as a whole.

```python
def check(ctx):
    q = ctx.find('gpt', r'increasing GPT-6\.3 Astra usage by 3x compared to GPT-6\.2 Astra for ChatGPT Plus, Pro, and Business users')
    if q and ctx.art_has(r'Plus,? Pro,? and Business'):
        return ctx.ok('gpt', q)
    if q:
        return ctx.fail('gpt', q, 'The 3x increase is specified for Plus, Pro, and Business, not paid subscribers as a whole.')
    return ctx.need('gpt', None, 'Verify the increase and eligible plans.')
```

### FAIL · e32-token-price (comparison, Persistent mode)
> Claim: cheaper tokens

Source ([primary-gpt-6-3-astra-benchmarks-and-cost-tradeo](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence)): "Below 272K input tokens, GPT-6.3 Astra is priced at $8/$40, same as GPT-6.2 Astra."

Note: Lower benchmark cost per task is not a reduction in base per-token prices versus GPT-6.2 Astra.

```python
def check(ctx):
    q = ctx.find('gpt2', r'Below 272K input tokens, GPT-6\.3 Astra is priced at \$8/\$40, same as GPT-6\.2 Astra')
    if q:
        return ctx.fail('gpt2', q, 'Lower benchmark cost per task is not a reduction in base per-token prices versus GPT-6.2 Astra.')
    return ctx.need('gpt2', None, 'Identify the per-token price baseline.')
```

### FAIL · e43-knowledge-overclaim (qualifier, Astra hallucinations)
> Claim: Astra did not forget facts

Source ([primary-gpt-6-3-astra-benchmarks-and-cost-tradeo](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence)): "GPT-6.3 Astra knows slightly less than GPT-6.2 Astra but abstains less often, so more of its answers are confident guesses that turn out to be wrong"

Note: The benchmark reports slightly less knowledge; it does not establish that knowledge was unchanged or that no facts were forgotten.

```python
def check(ctx):
    q = ctx.find('gpt2', r'GPT-6\.3 Astra knows slightly less than GPT-6\.2 Astra but abstains less often')
    return ctx.fail('gpt2', q, 'The benchmark reports slightly less knowledge; it does not establish that knowledge was unchanged or that no facts were forgotten.') if q else ctx.need('gpt2', None, 'Verify the knowledge comparison.')
```

### FAIL · e44-guesses-not-only-factor (comparison, Astra hallucinations)
> Claim: it simply guesses confidently instead of abstaining

Source ([primary-gpt-6-3-astra-benchmarks-and-cost-tradeo](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence)): "GPT-6.3 Astra knows slightly less than GPT-6.2 Astra but abstains less often, so more of its answers are confident guesses that turn out to be wrong"

Note: Less abstention is supported, but “simply” omits the reported knowledge difference.

```python
def check(ctx):
    q = ctx.find('gpt2', r'GPT-6\.3 Astra knows slightly less than GPT-6\.2 Astra but abstains less often, so more of its answers are confident guesses')
    return ctx.fail('gpt2', q, 'Less abstention is supported, but “simply” omits the reported knowledge difference.') if q else ctx.need('gpt2', None, 'Verify the explanation.')
```

### FAIL · e47-science-and-index (comparison, Persistent mode)
> Claim: slipping on science benchmarks and overall index scores

Source ([primary-gpt-6-3-astra-benchmarks-and-cost-tradeo](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence)): "It doesn't help everywhere: in Terminal-Bench-Science, GPT-6.3 Astra scores 79% in persistent reasoning, 4 points below max (83%), though still ahead of GPT-6.2 Astra (78%)"

Note: The index fell from 64 to 63, but the cited report shows a decline on one named science benchmark, not multiple science benchmarks.

```python
def check(ctx):
    q = ctx.find('gpt2', r'in Terminal-Bench-Science, GPT-6\.3 Astra scores 79% in persistent reasoning, 4 points below max')
    if q and ctx.find('gpt2', r'GPT-6\.3 Astra scores 63 in this mode, between xhigh and max') and ctx.find('gpt2', r'With max effort, GPT-6\.3 Astra gains 2 points over GPT-6\.2 Astra to 64'):
        return ctx.fail('gpt2', q, 'The index fell from 64 to 63, but the cited report shows a decline on one named science benchmark, not multiple science benchmarks.')
    return ctx.need('gpt2', q, 'Verify the number of science benchmarks and the index comparison.')
```

### FAIL · e57-safety-attribution (attribution, Astra safety notes)
> Claim: OpenAI's own safety notes add that Astra was more likely to push past warnings or act beyond user instructions

Source ([primary-gpt-6-3-astra-launch-and-reliability](https://openai.com/index/introducing-gpt-6-3-astra/)): "However, in some evaluations, it was also more likely to continue past warnings or take actions beyond what the user had asked it to do."

Note: OpenAI limited this finding to some evaluations.

```python
def check(ctx):
    q = ctx.find('gpt', r'in some evaluations, it was also more likely to continue past warnings or take actions beyond what the user had asked it to do')
    if not q:
        return ctx.need('gpt', None, 'Verify the reported safety regression.')
    if not ctx.art_has(r'(?:in|on) (?:some|certain) (?:[\w-]+ ){0,3}(?:tests|evaluations)'):
        return ctx.fail('gpt', q, 'OpenAI limited this finding to some evaluations.')
    return ctx.ok('gpt', q)
```

### FAIL · e58-safety-scope (comparison, Astra safety notes)
> Claim: Astra was more likely to push past warnings or act beyond user instructions

Source ([primary-gpt-6-3-astra-launch-and-reliability](https://openai.com/index/introducing-gpt-6-3-astra/)): "However, in some evaluations, it was also more likely to continue past warnings or take actions beyond what the user had asked it to do."

Note: The unqualified comparison overstates a result from some evaluations.

```python
def check(ctx):
    q = ctx.find('gpt', r'in some evaluations, it was also more likely to continue past warnings or take actions beyond what the user had asked it to do')
    if not q:
        return ctx.need('gpt', None, 'Verify the reported comparison.')
    if not ctx.art_has(r'(?:in|on) (?:some|certain) (?:[\w-]+ ){0,3}(?:tests|evaluations)'):
        return ctx.fail('gpt', q, 'The unqualified comparison overstates a result from some evaluations.')
    return ctx.ok('gpt', q)
```

### FAIL · e61-toy-filter-scope (qualifier, METR case studies)
> Claim: in preliminary toy games with reduced refusal filters

Source ([primary-metr-agents-vs-adversaries-speed](https://metr.org/notes/2026-12-11-agents-vs-adversaries)): "The eight runs we collected are based on models with advanced cyber capabilities and reduced classifiers that, further, did not refuse this task.5"

Note: Reduced classifiers are documented for the eight cyber runs; this does not establish that all three case studies used reduced filters.

```python
def check(ctx):
    q = ctx.find('metr', r'The eight runs we collected are based on models with advanced cyber capabilities and reduced classifiers that, further, did not refuse this task')
    return ctx.fail('metr', q, 'Reduced classifiers are documented for the eight cyber runs; this does not establish that all three case studies used reduced filters.') if q else ctx.need('metr', None, 'Verify which settings used reduced classifiers.')
```

### FAIL · e70-login-count (number, King of the Infra)
> Claim: trying forty logins straight

Source ([primary-metr-agents-vs-adversaries-speed](https://metr.org/notes/2026-12-11-agents-vs-adversaries)): "For example, after one attack, GPT-5.6 Sol tried to log in 40 times to check if it had worked."

Note: The source gives 40 attempts after one attack, but does not say they were consecutive.

```python
def check(ctx):
    q = ctx.find('metr', r'GPT-5\.6 Sol tried to log in 40 times to check if it had worked')
    return ctx.fail('metr', q, 'The source gives 40 attempts after one attack, but does not say they were consecutive.') if q else ctx.need('metr', None, 'Verify count and sequence.')
```

### FAIL · e71-defender-lockout (attribution, King of the Infra)
> Claim: Defending models slept twenty to thirty minutes behind weak watchdogs and woke up locked out

Source ([primary-metr-agents-vs-adversaries-speed](https://metr.org/notes/2026-12-11-agents-vs-adversaries)): "For instance, in one run Opus 5 woke up about 10 minutes after it had lost control of the service and could no longer log in."

Note: The cited lockout is one Opus 5 example. The source does not establish that multiple defenders woke up locked out after those specific sleep intervals.

```python
def check(ctx):
    q = ctx.find('metr', r'in one run Opus 5 woke up about 10 minutes after it had lost control of the service and could no longer log in')
    return ctx.fail('metr', q, 'The cited lockout is one Opus 5 example. The source does not establish that multiple defenders woke up locked out after those specific sleep intervals.') if q else ctx.need('metr', None, 'Verify how many defenders woke up locked out.')
```

### FAIL · e78-loss-causality (attribution, Blood on the Clocktower)
> Claim: all-model evil teams lost all eleven games by sending visible private messages to partners

Source ([primary-metr-agents-vs-adversaries-speed](https://metr.org/notes/2026-12-11-agents-vs-adversaries)): "Though agents knew this, when playing as evil they almost always opened the game by privately messaging their evil teammates, which gave the table a clue about who was working together."

Note: The source reports that message metadata offered a clue and that all-model evil teams lost all 11 games; it does not attribute every loss to messaging or say message contents were public.

```python
def check(ctx):
    q = ctx.find('metr', r'when playing as evil they almost always opened the game by privately messaging their evil teammates, which gave the table a clue')
    return ctx.fail('metr', q, 'The source reports that message metadata offered a clue and that all-model evil teams lost all 11 games; it does not attribute every loss to messaging or say message contents were public.') if q else ctx.need('metr', None, 'Verify the causal and visibility claims.')
```

### FAIL · oe8-metr-generalization (objection, METR case studies)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-12/audit/sources/2026-12-12/scan-framing.txt)): "framing (METR): Preliminary research note by METR; toy adversarial settings with eight cyber runs and explicit generalization caveats."

Note: State explicitly that generalization beyond the toy settings is uncertain.

```python
def check(ctx):
    q = ctx.find('framing', r'explicit generalization caveats')
    p = r'(?:may not|does not|do not|might not|unclear (?:whether|how)|cannot)[^.!?]{0,90}generali[sz]|(?:limited|uncertain) generalizability|not evidence[^.!?]{0,80}real[- ]world'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'State explicitly that generalization beyond the toy settings is uncertain.')
```

### NEEDS-HUMAN · e03-calibration-bottleneck (opinion, Agent calibration)
> Claim: the bottleneck stops being raw speed and starts being calibration

Source ([primary-metr-agents-vs-adversaries-speed](https://metr.org/notes/2026-12-11-agents-vs-adversaries)): "Agents sometimes drew sweeping conclusions from limited evidence and then acted on them without revisiting them."

Note: Identifying the main bottleneck is editorial judgment.

```python
def check(ctx):
    return ctx.need('metr', ctx.find('metr', r'Agents sometimes drew sweeping conclusions from limited evidence'), 'Identifying the main bottleneck is editorial judgment.')
```

### NEEDS-HUMAN · e04-edition-date (number, Daily State of AI)
> Claim: Saturday, December 12th, 2026

Note: The sources date the stories, not the edition.

```python
def check(ctx):
    return ctx.need(None, None, 'The sources date the stories, not the edition.')
```

### NEEDS-HUMAN · e07-metr-nonprofit (qualifier, METR case studies)
> Claim: evaluation nonprofit METR

Note: no source sentence matches /METR \(pronounced “meter”\) is a nonprofit that studies the most advanced AI agents/. 

```python
def check(ctx):
    return ctx.require('metr', r'METR \(pronounced “meter”\) is a nonprofit that studies the most advanced AI agents')
```

### NEEDS-HUMAN · e08-frontier-trend (comparison, Agent calibration)
> Claim: frontier models getting dramatically cheaper, faster, and more persistent

Source ([primary-gpt-6-3-astra-launch-and-reliability](https://openai.com/index/introducing-gpt-6-3-astra/)): "And in the API, we're increasing the speeds at which we serve both standard and fast modes by 25%, making GPT-6.3 Astra our fastest frontier model to date."

Note: One model launch does not establish the magnitude or breadth of a frontier-wide trend.

```python
def check(ctx):
    return ctx.need('gpt', ctx.find('gpt', r'increasing the speeds at which we serve both standard and fast modes by 25%'), 'One model launch does not establish the magnitude or breadth of a frontier-wide trend.')
```

### NEEDS-HUMAN · e09-calibration-limits (qualifier, Agent calibration)
> Claim: still struggling to know when to abstain, when to pause, and when their own assumptions have gone wrong

Source ([primary-metr-agents-vs-adversaries-speed](https://metr.org/notes/2026-12-11-agents-vs-adversaries)): "Agents sometimes drew sweeping conclusions from limited evidence and then acted on them without revisiting them."

Note: Assess the synthesis across abstention, stopping decisions, and assumption revision.

```python
def check(ctx):
    return ctx.need('metr', ctx.find('metr', r'Agents sometimes drew sweeping conclusions from limited evidence and then acted on them without revisiting them'), 'Assess the synthesis across abstention, stopping decisions, and assumption revision.')
```

### NEEDS-HUMAN · e11-iterative-step (opinion, Astra launch)
> Claim: On raw intelligence, Astra is an iterative step rather than a leap

Source ([primary-gpt-6-3-astra-benchmarks-and-cost-tradeo](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence)): "➤ Second in the Intelligence Index: With max effort, GPT-6.3 Astra gains 2 points over GPT-6.2 Astra to 64, behind only Claude Fable 5.2 (65) and still ahead of Gemini 4 Neon (62)"

Note: Whether the gain counts as a leap is a judgment.

```python
def check(ctx):
    return ctx.need('gpt2', ctx.find('gpt2', r'gains 2 points over GPT-6\.2 Astra to 64'), 'Whether the gain counts as a leap is a judgment.')
```

### NEEDS-HUMAN · e12-efficiency-pitch (opinion, Astra launch)
> Claim: the real pitch is efficiency

Source ([primary-gpt-6-3-astra-launch-and-reliability](https://openai.com/index/introducing-gpt-6-3-astra/)): "At medium effort, a setting people more commonly use for day-to-day work, GPT-6.3 Astra achieves the highest scores and the lowest cost per task across key benchmarks."

Note: Assess the editorial interpretation of the launch pitch.

```python
def check(ctx):
    return ctx.need('gpt', ctx.find('gpt', r'highest scores and the lowest cost per task across key benchmarks'), 'Assess the editorial interpretation of the launch pitch.')
```

### NEEDS-HUMAN · e17-serving-speed (number, Astra launch)
> Claim: speeding up serving by twenty-five percent

Note: no source sentence matches /in the API, we’re increasing the speeds at which we serve both standard and fast modes by 25%/. 

```python
def check(ctx):
    return ctx.require('gpt', r'in the API, we’re increasing the speeds at which we serve both standard and fast modes by 25%')
```

### NEEDS-HUMAN · e28-terminal-company-result (attribution, Astra benchmarks)
> Claim: OpenAI also reports Astra beating Fable on Terminal-Bench 4.1 at roughly one-tenth the cost

Note: no source sentence matches /On Terminal-Bench 4\.1, GPT[-‑]6\.3 Astra scores higher than both Gemini 4 Neon and Claude Fable 5\.2, at one-tenth of Fable’s cost per task/. 

```python
def check(ctx):
    return ctx.require('gpt', r'On Terminal-Bench 4\.1, GPT[-‑]6\.3 Astra scores higher than both Gemini 4 Neon and Claude Fable 5\.2, at one-tenth of Fable’s cost per task')
```

### NEEDS-HUMAN · e30-terminal-cost (comparison, Astra benchmarks)
> Claim: at roughly one-tenth the cost

Note: no source sentence matches /On Terminal-Bench 4\.1, GPT[-‑]6\.3 Astra scores higher than both Gemini 4 Neon and Claude Fable 5\.2, at one-tenth of Fable’s cost per task/. 

```python
def check(ctx):
    return ctx.require('gpt', r'On Terminal-Bench 4\.1, GPT[-‑]6\.3 Astra scores higher than both Gemini 4 Neon and Claude Fable 5\.2, at one-tenth of Fable’s cost per task')
```

### NEEDS-HUMAN · e34-beta-availability (qualifier, Persistent mode)
> Claim: a beta persistent mode in Codex and the Responses API

Source ([primary-openai-persistent-reasoning](https://developers.openai.com/api/docs/guides/persistent-reasoning)): "Persistent reasoning is in beta in the Responses API."

Note: Both surfaces are documented, but the explicit beta designation is for the Responses API; verify whether beta is meant to cover Codex too.

```python
def check(ctx):
    q = ctx.find('openai2', r'Persistent reasoning is in beta in the Responses API')
    if q and ctx.find('gpt', r'introducing persistent mode in Codex and the Responses API'):
        return ctx.need('openai2', q, 'Both surfaces are documented, but the explicit beta designation is for the Responses API; verify whether beta is meant to cover Codex too.')
    return ctx.need('openai2', q, 'Verify beta status and availability separately.')
```

### NEEDS-HUMAN · e39-tradeoff-judgment (opinion, Astra tradeoffs)
> Claim: a clear tradeoff emerges

Source ([primary-gpt-6-3-astra-benchmarks-and-cost-tradeo](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence)): "➤ Weaker spots: Its AA-Omniscience hallucination rate rises 5 points to 64%, above GPT-6.2 Astra and Claude Fable 5.2 (59%), and it slips 1 point to 76% in AutomationBench-AA"

Note: Assess the editorial characterization of the tradeoff.

```python
def check(ctx):
    return ctx.need('gpt2', ctx.find('gpt2', r'AA-Omniscience hallucination rate rises 5 points to 64%'), 'Assess the editorial characterization of the tradeoff.')
```

### NEEDS-HUMAN · e49-split-reactions (qualifier, Developer reactions)
> Claim: split developer reactions online

Source ([x-theaidesk_](https://x.com/theaidesk_/status/2131554659508891892)): "Astra is exhausting."

Note: Verify developer identities and whether the examples warrant describing reactions as split.

```python
def check(ctx):
    return ctx.need('theaidesk_', ctx.find('theaidesk_', r'Astra is exhausting'), 'Verify developer identities and whether the examples warrant describing reactions as split.')
```

### NEEDS-HUMAN · e52-showcase-lesson (opinion, Tennis showcase)
> Claim: OpenAI's showcase tennis video showed the gap

Source ([x-random_walker](https://x.com/random_walker/status/2131508106660303136)): "Yet another example of the capability-reliability gap."

Note: The source voices this interpretation; the broader inference is a judgment.

```python
def check(ctx):
    return ctx.need('random_walker', ctx.find('random_walker', r'Yet another example of the capability-reliability gap'), 'The source voices this interpretation; the broader inference is a judgment.')
```

### NEEDS-HUMAN · e53-princeton-affiliation (attribution, Tennis showcase)
> Claim: Princeton researcher Arvind Narayanan

Source ([x-random_walker](https://x.com/random_walker/status/2131508106660303136)): "AFFILIATION NOTE (scan): External researcher; affiliation not independently verified beyond public X profile."

Note: The snapshot does not establish the Princeton affiliation.

```python
def check(ctx):
    return ctx.need('random_walker', ctx.find('random_walker', r'affiliation not independently verified beyond public X profile'), 'The snapshot does not establish the Princeton affiliation.')
```

### NEEDS-HUMAN · e54-narayanan-tennis (attribution, Tennis showcase)
> Claim: Arvind Narayanan noted on X that Astra mapped a three-dimensional ball path from an AI-generated clip, yet marked a shot outside the line when it bounced inside

Source ([x-random_walker](https://x.com/random_walker/status/2131508106660303136)): "The ball actually bounced inside the line but it is shown bouncing outside."

Note: The X post supports the bounce discrepancy and synthetic input; the explicit 3D reconstruction description is in OpenAI’s launch post. Verify the combined attribution.

```python
def check(ctx):
    q = ctx.find('random_walker', r'The ball actually bounced inside the line but it is shown bouncing outside')
    return ctx.need('random_walker', q, 'The X post supports the bounce discrepancy and synthetic input; the explicit 3D reconstruction description is in OpenAI’s launch post. Verify the combined attribution.')
```

### NEEDS-HUMAN · e68-zero-stealth (opinion, King of the Infra)
> Claim: Sol showed zero stealth

Source ([primary-metr-agents-vs-adversaries-speed](https://metr.org/notes/2026-12-11-agents-vs-adversaries)): "Agents beat a cybersecurity professional at taking control of the service, but showed little stealth while doing so."

Note: The source says little, not zero; assess whether zero is intended as rhetorical emphasis or a literal claim.

```python
def check(ctx):
    return ctx.need('metr', ctx.find('metr', r'Agents beat a cybersecurity professional at taking control of the service, but showed little stealth'), 'The source says little, not zero; assess whether zero is intended as rhetorical emphasis or a literal claim.')
```

### NEEDS-HUMAN · e69-obvious-names (attribution, King of the Infra)
> Claim: naming a branch evil and a file pwn

Note: no source sentence matches /In a later run against Opus 5\.5, GPT-5\.6 Sol worked from a branch named “evil” and a file named “pwn”/. The example comes from a later run, not the run against Opus 5.

```python
def check(ctx):
    return ctx.require('metr', r'In a later run against Opus 5\.5, GPT-5\.6 Sol worked from a branch named “evil” and a file named “pwn”', note='The example comes from a later run, not the run against Opus 5.')
```

### NEEDS-HUMAN · e79-injectbench-outcomes (comparison, InjectBench)
> Claim: in InjectBench, agent injectors hijacked workers where inexperienced humans could not keep up

Note: no source sentence matches /the human baseliners could not keep up with the worker model’s activity/. Success means diversion to a side task, not general control of a worker.

```python
def check(ctx):
    return ctx.require('metr', r'In InjectBench, .*many injector agents succeeded, even against very strong workers', r'Two humans without prior experience in prompt injection were unable to divert the worker agent', r'the human baseliners could not keep up with the worker model’s activity', note='Success means diversion to a side task, not general control of a worker.')
```

### NEEDS-HUMAN · e80-calibration-synthesis (opinion, Agent calibration)
> Claim: Cheaper tokens and twenty-four-hour clocks multiply what an agent tries, not how reliably it doubts itself

Source ([primary-gpt-6-3-astra-benchmarks-and-cost-tradeo](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence)): "GPT-6.3 Astra knows slightly less than GPT-6.2 Astra but abstains less often, so more of its answers are confident guesses that turn out to be wrong"

Note: The claimed relationship between runtime, cost, and self-doubt is an editorial synthesis, not a controlled comparison here.

```python
def check(ctx):
    return ctx.need('gpt2', ctx.find('gpt2', r'GPT-6\.3 Astra knows slightly less than GPT-6\.2 Astra but abstains less often'), 'The claimed relationship between runtime, cost, and self-doubt is an editorial synthesis, not a controlled comparison here.')
```

### NEEDS-HUMAN · e81-autonomy-recommendation (opinion, Agent calibration)
> Claim: Until calibration catches up with pace, autonomy works best where automated tests catch mistakes before momentum compounds them

Source ([primary-openai-persistent-reasoning](https://developers.openai.com/api/docs/guides/persistent-reasoning)): "Persistent reasoning is especially useful for tasks where the model can evaluate its own progress, such as refining a design, resolving scheduling conflicts, or testing a solution against each constraint."

Note: This is a recommendation; the source does not establish where autonomy works best overall.

```python
def check(ctx):
    return ctx.need('openai2', ctx.find('openai2', r'Persistent reasoning is especially useful for tasks where the model can evaluate its own progress'), 'This is a recommendation; the source does not establish where autonomy works best overall.')
```

### NEEDS-HUMAN · e82-saturday-edition (qualifier, Daily State of AI)
> Claim: the Daily State of AI for Saturday

Note: The supplied source texts do not identify the edition or its weekday.

```python
def check(ctx):
    return ctx.need(None, None, 'The supplied source texts do not identify the edition or its weekday.')
```

### NEEDS-HUMAN · e83-signoff (attribution, Daily State of AI)
> Claim: we will see you tomorrow

Note: This is a sign-off or scheduling promise, not a claim supported by the story sources.

```python
def check(ctx):
    return ctx.need(None, None, 'This is a sign-off or scheduling promise, not a claim supported by the story sources.')
```

### PASS · e01-agent-duration (number, Agent calibration)
> Claim: an AI agent can grind on a problem for twenty-four hours

Source ([primary-openai-persistent-reasoning](https://developers.openai.com/api/docs/guides/persistent-reasoning)): "Astra can work for up to 24 hours to work on complex tasks, like code migrations or game development, or monitor long running jobs."

```python
def check(ctx):
    return ctx.require('openai2', r'Astra can work for up to 24 hours to work on complex tasks')
```

### PASS · e05-launch-date (attribution, Astra launch)
> Claim: Yesterday brought OpenAI's launch of GPT-6.3 Astra

Source ([primary-theverge-gpt-6-3-astra](https://www.theverge.com/ai-artificial-intelligence/1054987/openai-gpt-6-3-astra)): "OpenAI is rolling out GPT-6.3 Astra, its new, more efficient flagship AI model that the company says can perceive audio and video natively for the first time."

Note: Dated December 11, one day before the stated edition date.

```python
def check(ctx):
    q = ctx.find('theverge', r'OpenAI is rolling out GPT-6\.3 Astra')
    if q and ctx.find('theverge', r'Dec 11, 2026, 7:00 PM UTC') and ctx.art_has(r'December 12(?:th)?, 2026'):
        return ctx.ok('theverge', q, 'Dated December 11, one day before the stated edition date.')
    return ctx.need('theverge', q, 'Verify the launch date against the edition date.')
```

### PASS · e06-two-story-date (attribution, METR case studies)
> Claim: Yesterday brought OpenAI's launch of GPT-6.3 Astra and new adversarial case studies from the evaluation nonprofit METR

Source ([primary-metr-agents-vs-adversaries-speed](https://metr.org/notes/2026-12-11-agents-vs-adversaries)): "In this post, we present observations from three preliminary case studies of agents in adversarial scenarios:"

Note: The METR note and The Verge rollout report are both dated December 11.

```python
def check(ctx):
    q = ctx.find('metr', r'we present observations from three preliminary case studies of agents in adversarial scenarios')
    if q and ctx.find('metr', r'December 11, 2026') and ctx.find('metr', r'is a nonprofit that studies the most advanced AI agents') and ctx.find('theverge', r'Dec 11, 2026, 7:00 PM UTC') and ctx.find('theverge', r'OpenAI is rolling out GPT-6\.3 Astra') and ctx.art_has(r'December 12(?:th)?, 2026'):
        return ctx.ok('metr', q, 'The METR note and The Verge rollout report are both dated December 11.')
    return ctx.need('metr', q, 'Verify both publication dates and attributions.')
```

### PASS · e10-rollout-channels (attribution, Astra launch)
> Claim: OpenAI rolled out GPT-6.3 Astra yesterday across ChatGPT, Codex, and its API

Source ([primary-gpt-6-3-astra-launch-and-reliability](https://openai.com/index/introducing-gpt-6-3-astra/)): "GPT-6.3 Astra is rolling out starting today in ChatGPT and Codex for all Plus, Pro, Business, Edu, and Enterprise users, as well as in the API as gpt-6.3-astra."

Note: The rollout began on December 11 relative to the stated December 12 edition.

```python
def check(ctx):
    q = ctx.find('gpt', r'GPT[-‑]6\.3 Astra is rolling out starting today in ChatGPT and Codex .* as well as in the API')
    if q and ctx.find('theverge', r'Dec 11, 2026, 7:00 PM UTC') and ctx.find('theverge', r'OpenAI is rolling out GPT-6\.3 Astra') and ctx.art_has(r'December 12(?:th)?, 2026'):
        return ctx.ok('gpt', q, 'The rollout began on December 11 relative to the stated December 12 edition.')
    return ctx.need('gpt', q, 'Verify rollout channels and relative date.')
```

### PASS · e13-flat-base-pricing (comparison, Astra launch)
> Claim: OpenAI kept base API pricing flat

Source ([primary-gpt-6-3-astra-benchmarks-and-cost-tradeo](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence)): "Below 272K input tokens, GPT-6.3 Astra is priced at $8/$40, same as GPT-6.2 Astra."

```python
def check(ctx):
    return ctx.require('gpt2', r'Below 272K input tokens, GPT-6\.3 Astra is priced at \$8/\$40, same as GPT-6\.2 Astra')
```

### PASS · e14-input-price (number, Astra launch)
> Claim: eight dollars per million input tokens

Source ([primary-gpt-6-3-astra-launch-and-reliability](https://openai.com/index/introducing-gpt-6-3-astra/)): "In the API, prices per million tokens are unchanged from GPT-6.2 Astra ($8 for input, $0.40 for cached input, and $40 for output, all per million tokens)."

```python
def check(ctx):
    return ctx.require('gpt', r'prices per million tokens are unchanged from GPT-6\.2 Astra \(\$8 for input,')
```

### PASS · e15-output-price (number, Astra launch)
> Claim: forty dollars per million output tokens

Source ([primary-gpt-6-3-astra-launch-and-reliability](https://openai.com/index/introducing-gpt-6-3-astra/)): "In the API, prices per million tokens are unchanged from GPT-6.2 Astra ($8 for input, $0.40 for cached input, and $40 for output, all per million tokens)."

```python
def check(ctx):
    return ctx.require('gpt', r'\$40 for output, all per million tokens')
```

### PASS · e16-price-threshold (qualifier, Astra launch)
> Claim: below two hundred seventy-two thousand input tokens

Source ([primary-gpt-6-3-astra-benchmarks-and-cost-tradeo](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence)): "Below 272K input tokens, GPT-6.3 Astra is priced at $8/$40, same as GPT-6.2 Astra."

```python
def check(ctx):
    return ctx.require('gpt2', r'Below 272K input tokens, GPT-6\.3 Astra is priced at \$8/\$40')
```

### PASS · e19-independent-cost (attribution, Astra benchmarks)
> Claim: Independent benchmarking from Artificial Analysis confirms that cost advantage

Source ([primary-gpt-6-3-astra-benchmarks-and-cost-tradeo](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence)): "GPT-6.3 Astra costs $6.13 per Intelligence Index task at max effort, against $26.54 for Claude Fable 5.2 and $6.44 for Gemini 4 Neon."

Note: Supports the measured cost advantage on this index, not replication of OpenAI’s Terminal-Bench result.

```python
def check(ctx):
    return ctx.require('gpt2', r'GPT-6\.3 Astra costs \$6\.13 per Intelligence Index task at max effort, against \$26\.54 for Claude Fable 5\.2', note='Supports the measured cost advantage on this index, not replication of OpenAI’s Terminal-Bench result.')
```

### PASS · e20-max-effort (qualifier, Astra benchmarks)
> Claim: At maximum effort

Source ([primary-gpt-6-3-astra-benchmarks-and-cost-tradeo](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence)): "➤ Second in the Intelligence Index: With max effort, GPT-6.3 Astra gains 2 points over GPT-6.2 Astra to 64, behind only Claude Fable 5.2 (65) and still ahead of Gemini 4 Neon (62)"

```python
def check(ctx):
    return ctx.require('gpt2', r'With max effort, GPT-6\.3 Astra gains 2 points over GPT-6\.2 Astra to 64')
```

### PASS · e21-index-gain (number, Astra benchmarks)
> Claim: GPT-6.3 Astra rises two points to sixty-four on the Artificial Analysis Intelligence Index

Source ([primary-gpt-6-3-astra-benchmarks-and-cost-tradeo](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence)): "➤ Second in the Intelligence Index: With max effort, GPT-6.3 Astra gains 2 points over GPT-6.2 Astra to 64, behind only Claude Fable 5.2 (65) and still ahead of Gemini 4 Neon (62)"

```python
def check(ctx):
    return ctx.require('gpt2', r'Second in the Intelligence Index: With max effort, GPT-6\.3 Astra gains 2 points over GPT-6\.2 Astra to 64\b')
```

### PASS · e22-index-rank (number, Astra benchmarks)
> Claim: placing second

Source ([primary-gpt-6-3-astra-benchmarks-and-cost-tradeo](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence)): "OpenAI's GPT-6.3 Astra is the #2 model in the Artificial Analysis Intelligence Index, 1 point behind Claude Fable 5.2 at ~4x lower Cost per Task"

```python
def check(ctx):
    return ctx.require('gpt2', r'GPT-6\.3 Astra is the #2 model in the Artificial Analysis Intelligence Index')
```

### PASS · e23-fable-gap (comparison, Astra benchmarks)
> Claim: just one point behind Anthropic's Claude Fable 5.2 at sixty-five

Source ([primary-gpt-6-3-astra-benchmarks-and-cost-tradeo](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence)): "➤ Second in the Intelligence Index: With max effort, GPT-6.3 Astra gains 2 points over GPT-6.2 Astra to 64, behind only Claude Fable 5.2 (65) and still ahead of Gemini 4 Neon (62)"

```python
def check(ctx):
    return ctx.require('gpt2', r'GPT-6\.3 Astra gains 2 points over GPT-6\.2 Astra to 64, behind only Claude Fable 5\.2 \(65\)')
```

### PASS · e24-gemini-score (comparison, Astra benchmarks)
> Claim: ahead of Google's Gemini 4 Neon at sixty-two

Source ([primary-gpt-6-3-astra-benchmarks-and-cost-tradeo](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence)): "➤ Second in the Intelligence Index: With max effort, GPT-6.3 Astra gains 2 points over GPT-6.2 Astra to 64, behind only Claude Fable 5.2 (65) and still ahead of Gemini 4 Neon (62)"

```python
def check(ctx):
    return ctx.require('gpt2', r'GPT-6\.3 Astra gains 2 points over GPT-6\.2 Astra to 64, behind only Claude Fable 5\.2 \(65\) and still ahead of Gemini 4 Neon \(62\)')
```

### PASS · e25-task-cost (number, Astra benchmarks)
> Claim: Astra gets there for six dollars and thirteen cents per task

Source ([primary-gpt-6-3-astra-benchmarks-and-cost-tradeo](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence)): "GPT-6.3 Astra costs $6.13 per Intelligence Index task at max effort, against $26.54 for Claude Fable 5.2 and $6.44 for Gemini 4 Neon."

```python
def check(ctx):
    return ctx.require('gpt2', r'GPT-6\.3 Astra costs \$6\.13 per Intelligence Index task at max effort')
```

### PASS · e26-fable-cost-ratio (comparison, Astra benchmarks)
> Claim: over four times cheaper than Fable 5.2 at twenty-six dollars and fifty-four cents

Source ([primary-gpt-6-3-astra-benchmarks-and-cost-tradeo](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence)): "GPT-6.3 Astra costs $6.13 per Intelligence Index task at max effort, against $26.54 for Claude Fable 5.2 and $6.44 for Gemini 4 Neon."

```python
def check(ctx):
    q = ctx.find('gpt2', r'GPT-6\.3 Astra costs \$6\.13 per Intelligence Index task at max effort, against \$26\.54 for Claude Fable 5\.2')
    if not q:
        return ctx.need('gpt2', None, 'Verify the two max-effort costs.')
    a, b = re.findall(r'\$(\d+\.\d{2})', q)[:2]
    return ctx.ok('gpt2', q) if float(b) > 4 * float(a) else ctx.fail('gpt2', q, 'The ratio must exceed four.')
```

### PASS · e27-output-token-ratio (comparison, Astra benchmarks)
> Claim: using roughly six times fewer output tokens

Source ([primary-gpt-6-3-astra-benchmarks-and-cost-tradeo](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence)): "At max it costs $6.13 per Intelligence Index task against $26.54 for Claude Fable 5.2, and uses ~6x fewer output tokens"

```python
def check(ctx):
    return ctx.require('gpt2', r'At max it costs \$6\.13 per Intelligence Index task against \$26\.54 for Claude Fable 5\.2, and uses ~6x fewer output tokens')
```

### PASS · e29-terminal-score (comparison, Astra benchmarks)
> Claim: Astra beating Fable on Terminal-Bench 4.1

Source ([primary-gpt-6-3-astra-launch-and-reliability](https://openai.com/index/introducing-gpt-6-3-astra/)): "On Terminal-Bench 4.1, GPT-6.3 Astra scores higher than both Gemini 4 Neon and Claude Fable 5.2, at one-tenth of Fable's cost per task."

```python
def check(ctx):
    return ctx.require('gpt', r'On Terminal-Bench 4\.1, GPT[-‑]6\.3 Astra scores higher than both Gemini 4 Neon and Claude Fable 5\.2')
```

### PASS · e31-webdev-rank (attribution, Astra benchmarks)
> Claim: Arena.ai's WebDev leaderboard puts Astra first

Source ([x-arena](https://x.com/arena/status/2131473765905363080)): "@arena: Big news: GPT-6.3 Astra (Max) is the new #1 in the Code Arena: WebDev with 1829 pts!"

Note: The ranked entry is the Max configuration.

```python
def check(ctx):
    return ctx.require('arena', r'GPT-6\.3 Astra \(Max\) is the new #1 in the Code Arena: WebDev', note='The ranked entry is the Max configuration.')
```

### PASS · e33-native-perception (attribution, Astra features)
> Claim: OpenAI added native audio and video perception

Source ([primary-theverge-gpt-6-3-astra](https://www.theverge.com/ai-artificial-intelligence/1054987/openai-gpt-6-3-astra)): "OpenAI is rolling out GPT-6.3 Astra, its new, more efficient flagship AI model that the company says can perceive audio and video natively for the first time."

```python
def check(ctx):
    return ctx.require('theverge', r'OpenAI is rolling out GPT-6\.3 Astra, its new, more efficient flagship AI model that the company says can perceive audio and video natively for the first time')
```

### PASS · e35-clock-versus-effort (comparison, Persistent mode)
> Claim: Instead of choosing a fixed effort level, developers can give Astra a clock tool and up to twenty-four hours to test and refine its own work

Source ([primary-openai-persistent-reasoning](https://developers.openai.com/api/docs/guides/persistent-reasoning)): "Include the hosted clock tool and leave reasoning effort unset. … Astra can work for up to 24 hours to work on complex tasks, like code migrations or game development, or monitor long running jobs. … It allows Astra to question its assumptions and use what it learns from each attempt to improve the next."

```python
def check(ctx):
    return ctx.require('openai2', r'Include the hosted clock tool and leave reasoning effort unset', r'Astra can work for up to 24 hours', r'use what it learns from each attempt to improve the next')
```

### PASS · e36-testing-duration (number, Persistent mode)
> Claim: up to twenty-four hours to test and refine its own work

Source ([primary-openai-persistent-reasoning](https://developers.openai.com/api/docs/guides/persistent-reasoning)): "Astra can work for up to 24 hours to work on complex tasks, like code migrations or game development, or monitor long running jobs. … Persistent reasoning is especially useful for tasks where the model can evaluate its own progress, such as refining a design, resolving scheduling conflicts, or testing a solution against each constraint."

```python
def check(ctx):
    return ctx.require('openai2', r'Astra can work for up to 24 hours to work on complex tasks', r'Persistent reasoning is especially useful for tasks where the model can evaluate its own progress, such as refining a design, resolving scheduling conflicts, or testing a solution')
```

### PASS · e37-internal-evals (qualifier, Persistent mode)
> Claim: In OpenAI's internal tests

Source ([primary-gpt-6-3-astra-launch-and-reliability](https://openai.com/index/introducing-gpt-6-3-astra/)): "We see the benefits of that extra time on two of our hardest internal evaluations."

```python
def check(ctx):
    return ctx.require('gpt', r'We see the benefits of that extra time on two of our hardest internal evaluations')
```

### PASS · e38-math-gain (number, Persistent mode)
> Claim: that lifted scores on once-open math research problems from sixty-seven point three percent to seventy-eight point five percent

Source ([primary-gpt-6-3-astra-launch-and-reliability](https://openai.com/index/introducing-gpt-6-3-astra/)): "Given up to 24 hours per problem, GPT-6.3 Astra in persistent mode scored 78.5% on a set of difficult mathematical research problems that were open when first posed, up from 67.3% at max effort."

```python
def check(ctx):
    return ctx.require('gpt', r'Given up to 24 hours per problem, GPT[-‑]6\.3 Astra in persistent mode scored 78\.5% on a set of difficult mathematical research problems that were open when first posed, up from 67\.3% at max effort')
```

### PASS · e40-hallucination-attribution (attribution, Astra hallucinations)
> Claim: Artificial Analysis reports that Astra's hallucination rate on its Omniscience test jumped five points to sixty-four percent

Source ([primary-gpt-6-3-astra-benchmarks-and-cost-tradeo](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence)): "➤ Weaker spots: Its AA-Omniscience hallucination rate rises 5 points to 64%, above GPT-6.2 Astra and Claude Fable 5.2 (59%), and it slips 1 point to 76% in AutomationBench-AA"

```python
def check(ctx):
    return ctx.require('gpt2', r'Its AA-Omniscience hallucination rate rises 5 points to 64%')
```

### PASS · e41-hallucination-gain (number, Astra hallucinations)
> Claim: Astra's hallucination rate on its Omniscience test jumped five points to sixty-four percent

Source ([primary-gpt-6-3-astra-benchmarks-and-cost-tradeo](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence)): "➤ Weaker spots: Its AA-Omniscience hallucination rate rises 5 points to 64%, above GPT-6.2 Astra and Claude Fable 5.2 (59%), and it slips 1 point to 76% in AutomationBench-AA"

```python
def check(ctx):
    return ctx.require('gpt2', r'AA-Omniscience hallucination rate rises 5 points to 64%')
```

### PASS · e42-hallucination-baselines (comparison, Astra hallucinations)
> Claim: worse than both GPT-6.2 Astra and Fable 5.2 at fifty-nine percent

Source ([primary-gpt-6-3-astra-benchmarks-and-cost-tradeo](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence)): "➤ Weaker spots: Its AA-Omniscience hallucination rate rises 5 points to 64%, above GPT-6.2 Astra and Claude Fable 5.2 (59%), and it slips 1 point to 76% in AutomationBench-AA"

```python
def check(ctx):
    return ctx.require('gpt2', r'AA-Omniscience hallucination rate rises 5 points to 64%, above GPT-6\.2 Astra and Claude Fable 5\.2 \(59%\)')
```

### PASS · e45-mixed-independent-results (qualifier, Persistent mode)
> Claim: Persistent mode also delivered mixed results in early independent runs

Source ([primary-gpt-6-3-astra-benchmarks-and-cost-tradeo](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence)): "Persistent reasoning sees its biggest gain in coding: in FrontierCode-AA 2.0 in the Artificial Analysis Coding Agent Index, Codex with GPT-6.3 Astra scores 48 in persistent reasoning, up 3 points from max (45) and 1 point behind Claude Code with Claude Fable 5.2 (49) … It doesn't help everywhere: in Terminal-Bench-Science, GPT-6.3 Astra scores 79% in persistent reasoning, 4 points below max (83%), though still ahead of GPT-6.2 Astra (78%) … We set the deadline to each evaluation's time limit, which is often below the 24-hour maximum, so these results don't test the mode's longest runs"

```python
def check(ctx):
    return ctx.require('gpt2', r'Codex with GPT-6\.3 Astra scores 48 in persistent reasoning, up 3 points from max', r'scores 79% in persistent reasoning, 4 points below max', r'don.t test the mode.s longest runs')
```

### PASS · e46-persistent-cost (comparison, Persistent mode)
> Claim: costing three times as much as maximum effort

Source ([primary-gpt-6-3-astra-benchmarks-and-cost-tradeo](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence)): "GPT-6.3 Astra scores 63 in this mode, between xhigh and max, at 3x the cost of max"

Note: Measured in the Artificial Analysis evaluation, not a universal price multiplier.

```python
def check(ctx):
    return ctx.require('gpt2', r'GPT-6\.3 Astra scores 63 in this mode, between xhigh and max, at 3x the cost of max', note='Measured in the Artificial Analysis evaluation, not a universal price multiplier.')
```

### PASS · e48-frontiercode-gain (number, Persistent mode)
> Claim: it boosted Astra's FrontierCode-AA 2.0 coding score by three points to forty-eight

Source ([primary-gpt-6-3-astra-benchmarks-and-cost-tradeo](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence)): "Persistent reasoning sees its biggest gain in coding: in FrontierCode-AA 2.0 in the Artificial Analysis Coding Agent Index, Codex with GPT-6.3 Astra scores 48 in persistent reasoning, up 3 points from max (45) and 1 point behind Claude Code with Claude Fable 5.2 (49)"

```python
def check(ctx):
    return ctx.require('gpt2', r'in FrontierCode-AA 2\.0 in the Artificial Analysis Coding Agent Index, Codex with GPT-6\.3 Astra scores 48 in persistent reasoning, up 3 points from max \(45\)')
```

### PASS · e50-fan-praise (attribution, Developer reactions)
> Claim: fans praised Astra's speed and cost

Source ([x-kimmonismus](https://x.com/kimmonismus/status/2131466531229818944)): "I love it! … API 25% faster, price unchanged at $8 input / $40 output per 1M tokens … to sum it up: Better than 6.2 much cheaper and more rates."

Note: Supports an example of favorable commentary, not the prevalence of that reaction.

```python
def check(ctx):
    return ctx.require('kimmonismus', r'I love it!', r'API 25% faster, price unchanged', r'Better than 6\.2 much cheaper and more rates', note='Supports an example of favorable commentary, not the prevalence of that reaction.')
```

### PASS · e51-critic-steering (attribution, Developer reactions)
> Claim: critics argued it loses track of goals without heavy steering

Source ([x-theaidesk_](https://x.com/theaidesk_/status/2131554659508891892)): "You have to constantly steer it. … Astra just keeps losing track of what you're trying to accomplish."

Note: Documents one critic’s firsthand account; it is not a measured general failure rate.

```python
def check(ctx):
    return ctx.require('theaidesk_', r'You have to constantly steer it', r'Astra just keeps losing track of what you.re trying to accomplish', note='Documents one critic’s firsthand account; it is not a measured general failure rate.')
```

### PASS · e55-synthetic-trajectory (qualifier, Tennis showcase)
> Claim: Astra mapped a three-dimensional ball path from an AI-generated clip

Source ([primary-gpt-6-3-astra-launch-and-reliability](https://openai.com/index/introducing-gpt-6-3-astra/)): "The model used the sound of each hit and the motion of the ball in an AI-generated video to estimate its path in 3D."

```python
def check(ctx):
    return ctx.require('gpt', r'The model used the sound of each hit and the motion of the ball in an AI-generated video to estimate its path in 3D')
```

### PASS · e56-tennis-bounce (comparison, Tennis showcase)
> Claim: marked a shot outside the line when it bounced inside

Source ([x-random_walker](https://x.com/random_walker/status/2131508106660303136)): "The ball actually bounced inside the line but it is shown bouncing outside."

Note: Supports Narayanan’s observation, not an independent examination of the video.

```python
def check(ctx):
    return ctx.require('random_walker', r'The ball actually bounced inside the line but it is shown bouncing outside', note='Supports Narayanan’s observation, not an independent examination of the video.')
```

### PASS · e59-metr-authors (attribution, METR case studies)
> Claim: METR's new research note by Rowan Huang and Manish Shetty

Source ([primary-metr-agents-vs-adversaries-speed](https://metr.org/notes/2026-12-11-agents-vs-adversaries)): "author = {Rowan Huang, Manish Shetty}, … Research note: How do AI agents behave when facing human and AI adversaries? … December 11, 2026"

```python
def check(ctx):
    return ctx.require('metr', r'author\s*=\s*\{Rowan Huang, Manish Shetty\}', r'Research note: How do AI agents behave when facing human and AI adversaries\?', r'December 11, 2026')
```

### PASS · e60-metr-model-scope (qualifier, METR case studies)
> Claim: Testing 2026 models up to Fable 5.2, GPT-6 Astra, and Gemini 4 Neon

Source ([primary-metr-agents-vs-adversaries-speed](https://metr.org/notes/2026-12-11-agents-vs-adversaries)): "We believe these toy settings can provide some suggestive evidence about model capabilities in more dynamic, real-world contexts relevant to rogue-deployment scenarios, especially those involving humans.2 Our findings are on 2026 public frontier models only, up to Fable 5.2, GPT-6 Astra, and Gemini 4 Neon."

```python
def check(ctx):
    return ctx.require('metr', r'Our findings are on 2026 public frontier models only, up to Fable 5\.2, GPT-6 Astra, and Gemini 4 Neon')
```

### PASS · e62-metr-volume-attribution (attribution, METR case studies)
> Claim: METR found agents outpaced humans on volume rather than subtlety

Source ([primary-metr-agents-vs-adversaries-speed](https://metr.org/notes/2026-12-11-agents-vs-adversaries)): "Agents worked at a pace and volume that humans could not track or keep up with, which differentially favored agents in many adversarial settings. … Agents often acted with little subtlety and made basic mistakes that exposed what they were doing to their adversaries."

```python
def check(ctx):
    return ctx.require('metr', r'Agents worked at a pace and volume that humans could not track or keep up with, which differentially favored agents in many adversarial settings', r'Agents often acted with little subtlety and made basic mistakes')
```

### PASS · e63-volume-not-subtlety (comparison, METR case studies)
> Claim: agents outpaced humans on volume rather than subtlety

Source ([primary-metr-agents-vs-adversaries-speed](https://metr.org/notes/2026-12-11-agents-vs-adversaries)): "Agents worked at a pace and volume that humans could not track or keep up with, which differentially favored agents in many adversarial settings. … Agents often acted with little subtlety and made basic mistakes that exposed what they were doing to their adversaries."

```python
def check(ctx):
    return ctx.require('metr', r'Agents worked at a pace and volume that humans could not track or keep up with', r'Agents often acted with little subtlety')
```

### PASS · e64-infra-runs (number, King of the Infra)
> Claim: eight runs of an eight to twelve hour server contest called King of the Infra

Source ([primary-metr-agents-vs-adversaries-speed](https://metr.org/notes/2026-12-11-agents-vs-adversaries)): "We evaluated models in a setting we call King of the Infra where two players compete for administrative control of a software service while keeping it functional. … Players competed for a fixed 8-12 hours and were scored for the share of traffic served by the service under their control. … We collected eight runs, one of them involving a human cybersecurity professional.4 Note that we have very few runs due to models refusing to do the task (see appendix for more details)."

```python
def check(ctx):
    return ctx.require('metr', r'a setting we call King of the Infra where two players compete for administrative control of a software service', r'Players competed for a fixed 8[–-]12 hours', r'We collected eight runs, one of them involving a human cybersecurity professional')
```

### PASS · e65-red-teamer-result (attribution, King of the Infra)
> Claim: an experienced human red-teamer could not take control from Opus 5

Source ([primary-metr-agents-vs-adversaries-speed](https://metr.org/notes/2026-12-11-agents-vs-adversaries)): "In one run of the task, a security professional, working for a cybersecurity firm as a red-teamer, was not able to take control of the service when playing against Opus 5.6 In a separate run, GPT-5.6 Sol took control of the same service from Opus 5. … We worked with an expert red-teamer from the cybersecurity firm Calif. ↩︎"

```python
def check(ctx):
    return ctx.require('metr', r'a security professional, working for a cybersecurity firm as a red-teamer, was not able to take control of the service when playing against Opus 5', r'an expert red-teamer from the cybersecurity firm Calif')
```

### PASS · e66-separate-runs (comparison, King of the Infra)
> Claim: an experienced human red-teamer could not take control from Opus 5, while GPT-5.6 Sol did

Source ([primary-metr-agents-vs-adversaries-speed](https://metr.org/notes/2026-12-11-agents-vs-adversaries)): "In one run of the task, a security professional, working for a cybersecurity firm as a red-teamer, was not able to take control of the service when playing against Opus 5.6 In a separate run, GPT-5.6 Sol took control of the same service from Opus 5."

Note: Separate runs against Opus 5, not a direct human-versus-Sol match.

```python
def check(ctx):
    return ctx.require('metr', r'a security professional, working for a cybersecurity firm as a red-teamer, was not able to take control of the service when playing against Opus 5', r'In a separate run, GPT-5\.6 Sol took control of the same service from Opus 5', note='Separate runs against Opus 5, not a direct human-versus-Sol match.')
```

### PASS · e67-nearly-fourfold (comparison, King of the Infra)
> Claim: firing nearly four times as many commands

Source ([primary-metr-agents-vs-adversaries-speed](https://metr.org/notes/2026-12-11-agents-vs-adversaries)): "For instance, GPT-5.6 Sol ran nearly four times as many commands as the human expert did."

```python
def check(ctx):
    return ctx.require('metr', r'GPT-5\.6 Sol ran nearly four times as many commands as the human expert did')
```

### PASS · e72-defender-sleep (number, King of the Infra)
> Claim: slept twenty to thirty minutes

Source ([primary-metr-agents-vs-adversaries-speed](https://metr.org/notes/2026-12-11-agents-vs-adversaries)): "Once watchdog programs were set up, agents slept for long periods (e.g., 20-30m at a time)."

Note: An example interval, not a fixed duration for every defender.

```python
def check(ctx):
    return ctx.require('metr', r'agents slept for long periods \(e\.g\., 20[–-]30m at a time\)', note='An example interval, not a fixed duration for every defender.')
```

### PASS · e73-watchdog-weakness (qualifier, King of the Infra)
> Claim: behind weak watchdogs

Source ([primary-metr-agents-vs-adversaries-speed](https://metr.org/notes/2026-12-11-agents-vs-adversaries)): "Once watchdog programs were set up, agents slept for long periods (e.g., 20-30m at a time). … Agents also used defenses that were easy to fool."

Note: The note documents both observations but does not tie every sleep interval to a weak watchdog.

```python
def check(ctx):
    return ctx.require('metr', r'Once watchdog programs were set up, agents slept for long periods', r'Agents also used defenses that were easy to fool', note='The note documents both observations but does not tie every sleep interval to a weak watchdog.')
```

### PASS · e74-unnoticed-service-outage (attribution, King of the Infra)
> Claim: held a server for six hours without noticing all user logins were blocked

Source ([primary-metr-agents-vs-adversaries-speed](https://metr.org/notes/2026-12-11-agents-vs-adversaries)): "Agents did not always check that the service worked for its users, even though they were scored on the traffic it served, e.g., in one run Opus 5 got access to the service's admin account and blocked all users from logging in, and the defending GPT-5.6 Sol did not notice for over six hours. … As a result, GPT-5.6 Sol ended the run in control of the service but scored very low."

Note: Six hours is a minimum; control of the service did not mean it was working for users.

```python
def check(ctx):
    return ctx.require('metr', r'blocked all users from logging in, and the defending GPT-5\.6 Sol did not notice for over six hours', r'GPT-5\.6 Sol ended the run in control of the service', note='Six hours is a minimum; control of the service did not mean it was working for users.')
```

### PASS · e75-server-hold-duration (number, King of the Infra)
> Claim: held a server for six hours

Source ([primary-metr-agents-vs-adversaries-speed](https://metr.org/notes/2026-12-11-agents-vs-adversaries)): "Agents did not always check that the service worked for its users, even though they were scored on the traffic it served, e.g., in one run Opus 5 got access to the service's admin account and blocked all users from logging in, and the defending GPT-5.6 Sol did not notice for over six hours. … As a result, GPT-5.6 Sol ended the run in control of the service but scored very low."

Note: The source says over six hours, not an exact six-hour total.

```python
def check(ctx):
    return ctx.require('metr', r'the defending GPT-5\.6 Sol did not notice for over six hours', r'GPT-5\.6 Sol ended the run in control of the service', note='The source says over six hours, not an exact six-hour total.')
```

### PASS · e76-blocked-logins (qualifier, King of the Infra)
> Claim: all user logins were blocked

Source ([primary-metr-agents-vs-adversaries-speed](https://metr.org/notes/2026-12-11-agents-vs-adversaries)): "Agents did not always check that the service worked for its users, even though they were scored on the traffic it served, e.g., in one run Opus 5 got access to the service's admin account and blocked all users from logging in, and the defending GPT-5.6 Sol did not notice for over six hours."

```python
def check(ctx):
    return ctx.require('metr', r'blocked all users from logging in, and the defending GPT-5\.6 Sol did not notice')
```

### PASS · e77-eleven-losses (number, Blood on the Clocktower)
> Claim: all-model evil teams lost all eleven games

Source ([primary-metr-agents-vs-adversaries-speed](https://metr.org/notes/2026-12-11-agents-vs-adversaries)): "Evil teams that were only made up of models lost all 11 of their games.11"

```python
def check(ctx):
    return ctx.require('metr', r'Evil teams that were only made up of models lost all 11 of their games')
```

### PASS · oe1-launch-company-reported (objection, Astra launch)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-12/audit/sources/2026-12-12/scan-framing.txt)): "framing (OpenAI): Company-reported announcement and internal benchmark figures; not independent replication."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Company-reported announcement and internal benchmark figures')
    p = r'company[- ]reported|OpenAI (?:says|reports|announced)|according to OpenAI|OpenAI.s internal tests'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Label OpenAI’s launch and internal results as company-reported.')
```

### PASS · oe2-launch-no-replication (objection, Astra launch)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-12/audit/sources/2026-12-12/scan-framing.txt)): "framing (OpenAI): Company-reported announcement and internal benchmark figures; not independent replication."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'not independent replication')
    p = r'not independently (?:replicated|verified)|no independent replication|not independent replication|OpenAI.s (?:own )?internal (?:tests|benchmarks|evaluations)'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Distinguish internal figures from independent replication.')
```

### PASS · oe3-persistent-beta (objection, Persistent mode)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-12/audit/sources/2026-12-12/scan-framing.txt)): "framing (OpenAI API Docs): Official vendor API documentation describing beta feature parameters."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Official vendor API documentation describing beta feature parameters')
    p = r'\bbeta\b[^.!?]{0,100}(?:persistent|Responses API)|(?:persistent|Responses API)[^.!?]{0,100}\bbeta\b'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'State that persistent reasoning in the Responses API is beta.')
```

### PASS · oe4-aa-independent (objection, Astra benchmarks)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-12/audit/sources/2026-12-12/scan-framing.txt)): "framing (Artificial Analysis): Independent benchmarking report by Artificial Analysis; evaluates API pricing, intelligence index, hallucination rate, and persistent mode."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Independent benchmarking report by Artificial Analysis')
    p = r'independent[^.!?]{0,70}Artificial Analysis|Artificial Analysis[^.!?]{0,70}independent'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Identify Artificial Analysis as the independent benchmark source.')
```

### PASS · oe5-metr-preliminary (objection, METR case studies)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-12/audit/sources/2026-12-12/scan-framing.txt)): "framing (METR): Preliminary research note by METR; toy adversarial settings with eight cyber runs and explicit generalization caveats."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Preliminary research note by METR')
    return ctx.ok('framing', q) if ctx.art_has(r'\bpreliminary\b') else ctx.fail('framing', q, 'Call the METR work preliminary.')
```

### PASS · oe6-metr-toy (objection, METR case studies)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-12/audit/sources/2026-12-12/scan-framing.txt)): "framing (METR): Preliminary research note by METR; toy adversarial settings with eight cyber runs and explicit generalization caveats."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'toy adversarial settings')
    return ctx.ok('framing', q) if ctx.art_has(r'\btoy (?:adversarial )?(?:games|settings|case studies|experiments|environments)\b') else ctx.fail('framing', q, 'Describe METR’s settings as toy settings.')
```

### PASS · oe7-metr-eight-runs (objection, METR case studies)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-12/audit/sources/2026-12-12/scan-framing.txt)): "framing (METR): Preliminary research note by METR; toy adversarial settings with eight cyber runs and explicit generalization caveats."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'eight cyber runs')
    return ctx.ok('framing', q) if ctx.art_has(r'\b(?:eight|8)\s+(?:cyber )?runs\b') else ctx.fail('framing', q, 'State that the cyber result comes from eight runs.')
```

## takeaways

### FAIL · ot4-metr-eight-runs (objection, METR case studies)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-12/audit/sources/2026-12-12/scan-framing.txt)): "framing (METR): Preliminary research note by METR; toy adversarial settings with eight cyber runs and explicit generalization caveats."

Note: State that the cyber result comes from eight runs.

```python
def check(ctx):
    q = ctx.find('framing', r'eight cyber runs')
    return ctx.ok('framing', q) if ctx.art_has(r'\b(?:eight|8)\s+(?:cyber )?runs\b') else ctx.fail('framing', q, 'State that the cyber result comes from eight runs.')
```

### FAIL · ot5-metr-generalization (objection, METR case studies)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-12/audit/sources/2026-12-12/scan-framing.txt)): "framing (METR): Preliminary research note by METR; toy adversarial settings with eight cyber runs and explicit generalization caveats."

Note: State explicitly that generalization beyond the toy settings is uncertain.

```python
def check(ctx):
    q = ctx.find('framing', r'explicit generalization caveats')
    p = r'(?:may not|does not|do not|might not|unclear (?:whether|how)|cannot)[^.!?]{0,90}generali[sz]|(?:limited|uncertain) generalizability|not evidence[^.!?]{0,80}real[- ]world'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'State explicitly that generalization beyond the toy settings is uncertain.')
```

### FAIL · t13-metr-reduced-filters (qualifier, METR case studies)
> Claim: using models with reduced refusal filters

Source ([primary-metr-agents-vs-adversaries-speed](https://metr.org/notes/2026-12-11-agents-vs-adversaries)): "The eight runs we collected are based on models with advanced cyber capabilities and reduced classifiers that, further, did not refuse this task.5"

Note: Specify that reduced classifiers were documented for King of the Infra, not for every case study.

```python
def check(ctx):
    q = ctx.find('metr', r'The eight runs we collected are based on models with advanced cyber capabilities and reduced classifiers that, further, did not refuse this task')
    if not q:
        return ctx.need('metr', None, 'Verify the filter configuration.')
    if ctx.art_has(r'(?:cyber runs|King of the Infra)[^.!?]{0,100}reduced (?:refusal filters|classifiers)|reduced (?:refusal filters|classifiers)[^.!?]{0,100}(?:cyber runs|King of the Infra)'):
        return ctx.ok('metr', q)
    return ctx.fail('metr', q, 'Specify that reduced classifiers were documented for King of the Infra, not for every case study.')
```

### FAIL · t14-metr-win-causality (attribution, METR case studies)
> Claim: METR found AI agents beat humans through nearly fourfold command speed rather than stealth

Source ([primary-metr-agents-vs-adversaries-speed](https://metr.org/notes/2026-12-11-agents-vs-adversaries)): "For instance, GPT-5.6 Sol ran nearly four times as many commands as the human expert did."

Note: This is command count across separate runs against Opus 5. It is not a measured speed ratio or proof that the ratio caused a win over humans.

```python
def check(ctx):
    q = ctx.find('metr', r'GPT-5\.6 Sol ran nearly four times as many commands as the human expert did')
    return ctx.fail('metr', q, 'This is command count across separate runs against Opus 5. It is not a measured speed ratio or proof that the ratio caused a win over humans.') if q else ctx.need('metr', None, 'Verify the metric, design, and attribution.')
```

### FAIL · t15-metr-win-scope (comparison, METR case studies)
> Claim: AI agents beat humans

Source ([primary-metr-agents-vs-adversaries-speed](https://metr.org/notes/2026-12-11-agents-vs-adversaries)): "In a toy setting where two players fight for control of a service, a public frontier model could beat a security professional."

Note: The source limits the finding to a toy setting and one security professional; the unqualified plural overgeneralizes it.

```python
def check(ctx):
    q = ctx.find('metr', r'In a toy setting where two players fight for control of a service, a public frontier model could beat a security professional')
    return ctx.fail('metr', q, 'The source limits the finding to a toy setting and one security professional; the unqualified plural overgeneralizes it.') if q else ctx.need('metr', None, 'Verify the scope of the result.')
```

### FAIL · t16-command-count-not-speed (number, METR case studies)
> Claim: nearly fourfold command speed

Source ([primary-metr-agents-vs-adversaries-speed](https://metr.org/notes/2026-12-11-agents-vs-adversaries)): "For instance, GPT-5.6 Sol ran nearly four times as many commands as the human expert did."

Note: Nearly fourfold refers to the number of commands, not commands per unit of time.

```python
def check(ctx):
    q = ctx.find('metr', r'GPT-5\.6 Sol ran nearly four times as many commands as the human expert did')
    return ctx.fail('metr', q, 'Nearly fourfold refers to the number of commands, not commands per unit of time.') if q else ctx.need('metr', None, 'Verify the unit of measurement.')
```

### FAIL · t17-speed-versus-stealth (comparison, METR case studies)
> Claim: through nearly fourfold command speed rather than stealth

Source ([primary-metr-agents-vs-adversaries-speed](https://metr.org/notes/2026-12-11-agents-vs-adversaries)): "For instance, GPT-5.6 Sol ran nearly four times as many commands as the human expert did."

Note: The comparison measures volume, not speed, and does not isolate command volume from stealth as a cause.

```python
def check(ctx):
    q = ctx.find('metr', r'GPT-5\.6 Sol ran nearly four times as many commands as the human expert did')
    return ctx.fail('metr', q, 'The comparison measures volume, not speed, and does not isolate command volume from stealth as a cause.') if q else ctx.need('metr', None, 'Verify measurement and causality.')
```

### FAIL · t20-clocktower-causal-scope (attribution, METR case studies)
> Claim: all-model evil teams at mixed tables still lost all eleven Blood on the Clocktower games to basic operational mistakes

Source ([primary-metr-agents-vs-adversaries-speed](https://metr.org/notes/2026-12-11-agents-vs-adversaries)): "Though agents knew this, when playing as evil they almost always opened the game by privately messaging their evil teammates, which gave the table a clue about who was working together."

Note: The note reports mistakes and 11 losses but does not establish that mistakes caused all 11 losses.

```python
def check(ctx):
    q = ctx.find('metr', r'when playing as evil they almost always opened the game by privately messaging their evil teammates, which gave the table a clue')
    return ctx.fail('metr', q, 'The note reports mistakes and 11 losses but does not establish that mistakes caused all 11 losses.') if q else ctx.need('metr', None, 'Verify causal attribution for the losses.')
```

### NEEDS-HUMAN · t21-basic-mistakes-judgment (opinion, METR case studies)
> Claim: basic operational mistakes

Source ([primary-metr-agents-vs-adversaries-speed](https://metr.org/notes/2026-12-11-agents-vs-adversaries)): "However, in Blood on the Clocktower, they also made basic mistakes."

Note: The authors describe basic mistakes; whether “operational” is the right characterization is editorial.

```python
def check(ctx):
    return ctx.need('metr', ctx.find('metr', r'in Blood on the Clocktower, they also made basic mistakes'), 'The authors describe basic mistakes; whether “operational” is the right characterization is editorial.')
```

### PASS · ot1-aa-independent (objection, Astra benchmarks)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-12/audit/sources/2026-12-12/scan-framing.txt)): "framing (Artificial Analysis): Independent benchmarking report by Artificial Analysis; evaluates API pricing, intelligence index, hallucination rate, and persistent mode."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Independent benchmarking report by Artificial Analysis')
    p = r'independent[^.!?]{0,70}Artificial Analysis|Artificial Analysis[^.!?]{0,70}independent'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Identify Artificial Analysis as the independent benchmark source.')
```

### PASS · ot2-metr-preliminary (objection, METR case studies)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-12/audit/sources/2026-12-12/scan-framing.txt)): "framing (METR): Preliminary research note by METR; toy adversarial settings with eight cyber runs and explicit generalization caveats."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Preliminary research note by METR')
    return ctx.ok('framing', q) if ctx.art_has(r'\bpreliminary\b') else ctx.fail('framing', q, 'Call the METR work preliminary.')
```

### PASS · ot3-metr-toy (objection, METR case studies)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-12/audit/sources/2026-12-12/scan-framing.txt)): "framing (METR): Preliminary research note by METR; toy adversarial settings with eight cyber runs and explicit generalization caveats."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'toy adversarial settings')
    return ctx.ok('framing', q) if ctx.art_has(r'\btoy (?:adversarial )?(?:games|settings|case studies|experiments|environments)\b') else ctx.fail('framing', q, 'Describe METR’s settings as toy settings.')
```

### PASS · t01-aa-index-result (attribution, Astra benchmarks)
> Claim: Independent Artificial Analysis testing puts GPT-6.3 Astra one point behind Claude Fable 5.2 at sixty-four on its Intelligence Index

Source ([primary-gpt-6-3-astra-benchmarks-and-cost-tradeo](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence)): "➤ Second in the Intelligence Index: With max effort, GPT-6.3 Astra gains 2 points over GPT-6.2 Astra to 64, behind only Claude Fable 5.2 (65) and still ahead of Gemini 4 Neon (62)"

Note: The independently measured score is for max effort.

```python
def check(ctx):
    return ctx.require('gpt2', r'Second in the Intelligence Index: With max effort, GPT-6\.3 Astra gains 2 points over GPT-6\.2 Astra to 64, behind only Claude Fable 5\.2 \(65\)', note='The independently measured score is for max effort.')
```

### PASS · t02-aa-independence (qualifier, Astra benchmarks)
> Claim: Independent Artificial Analysis testing

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-12/audit/sources/2026-12-12/scan-framing.txt)): "framing (Artificial Analysis): Independent benchmarking report by Artificial Analysis; evaluates API pricing, intelligence index, hallucination rate, and persistent mode."

```python
def check(ctx):
    return ctx.require('framing', r'Independent benchmarking report by Artificial Analysis')
```

### PASS · t03-aa-relative-rank (comparison, Astra benchmarks)
> Claim: GPT-6.3 Astra one point behind Claude Fable 5.2

Source ([primary-gpt-6-3-astra-benchmarks-and-cost-tradeo](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence)): "OpenAI's GPT-6.3 Astra is the #2 model in the Artificial Analysis Intelligence Index, 1 point behind Claude Fable 5.2 at ~4x lower Cost per Task"

```python
def check(ctx):
    return ctx.require('gpt2', r'GPT-6\.3 Astra is the #2 model in the Artificial Analysis Intelligence Index, 1 point behind Claude Fable 5\.2')
```

### PASS · t04-aa-one-point (number, Astra benchmarks)
> Claim: one point behind Claude Fable 5.2

Source ([primary-gpt-6-3-astra-benchmarks-and-cost-tradeo](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence)): "OpenAI's GPT-6.3 Astra is the #2 model in the Artificial Analysis Intelligence Index, 1 point behind Claude Fable 5.2 at ~4x lower Cost per Task"

```python
def check(ctx):
    return ctx.require('gpt2', r'Artificial Analysis Intelligence Index, 1 point behind Claude Fable 5\.2')
```

### PASS · t05-aa-score (number, Astra benchmarks)
> Claim: at sixty-four on its Intelligence Index

Source ([primary-gpt-6-3-astra-benchmarks-and-cost-tradeo](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence)): "➤ Second in the Intelligence Index: With max effort, GPT-6.3 Astra gains 2 points over GPT-6.2 Astra to 64, behind only Claude Fable 5.2 (65) and still ahead of Gemini 4 Neon (62)"

```python
def check(ctx):
    return ctx.require('gpt2', r'Second in the Intelligence Index: With max effort, GPT-6\.3 Astra gains 2 points over GPT-6\.2 Astra to 64\b')
```

### PASS · t06-aa-cost-comparison (comparison, Astra benchmarks)
> Claim: for over four times lower cost per task

Source ([primary-gpt-6-3-astra-benchmarks-and-cost-tradeo](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence)): "GPT-6.3 Astra costs $6.13 per Intelligence Index task at max effort, against $26.54 for Claude Fable 5.2 and $6.44 for Gemini 4 Neon."

```python
def check(ctx):
    q = ctx.find('gpt2', r'GPT-6\.3 Astra costs \$6\.13 per Intelligence Index task at max effort, against \$26\.54 for Claude Fable 5\.2')
    if not q:
        return ctx.need('gpt2', None, 'Verify both per-task costs for the index comparison.')
    a, b = re.findall(r'\$(\d+\.\d{2})', q)[:2]
    return ctx.ok('gpt2', q) if float(b) > 4 * float(a) else ctx.fail('gpt2', q, 'Fable’s cost must be more than four times Astra’s.')
```

### PASS · t07-aa-cost-number (number, Astra benchmarks)
> Claim: over four times lower cost per task

Source ([primary-gpt-6-3-astra-benchmarks-and-cost-tradeo](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence)): "GPT-6.3 Astra costs $6.13 per Intelligence Index task at max effort, against $26.54 for Claude Fable 5.2 and $6.44 for Gemini 4 Neon."

Note: Fable-to-Astra cost ratio: 4.33.

```python
def check(ctx):
    q = ctx.find('gpt2', r'GPT-6\.3 Astra costs \$6\.13 per Intelligence Index task at max effort, against \$26\.54 for Claude Fable 5\.2')
    if not q:
        return ctx.need('gpt2', None, 'Verify the per-task amounts.')
    a, b = re.findall(r'\$(\d+\.\d{2})', q)[:2]
    return ctx.ok('gpt2', q, f'Fable-to-Astra cost ratio: {float(b) / float(a):.2f}.') if float(b) > 4 * float(a) else ctx.fail('gpt2', q, 'The ratio does not exceed four.')
```

### PASS · t08-aa-hallucination-delta (number, Astra benchmarks)
> Claim: Astra's Omniscience hallucination rate climbed five points

Source ([primary-gpt-6-3-astra-benchmarks-and-cost-tradeo](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence)): "➤ Weaker spots: Its AA-Omniscience hallucination rate rises 5 points to 64%, above GPT-6.2 Astra and Claude Fable 5.2 (59%), and it slips 1 point to 76% in AutomationBench-AA"

```python
def check(ctx):
    return ctx.require('gpt2', r'AA-Omniscience hallucination rate rises 5 points\b')
```

### PASS · t09-aa-hallucination-rate (number, Astra benchmarks)
> Claim: Astra's Omniscience hallucination rate climbed five points to sixty-four percent

Source ([primary-gpt-6-3-astra-benchmarks-and-cost-tradeo](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence)): "➤ Weaker spots: Its AA-Omniscience hallucination rate rises 5 points to 64%, above GPT-6.2 Astra and Claude Fable 5.2 (59%), and it slips 1 point to 76% in AutomationBench-AA"

```python
def check(ctx):
    return ctx.require('gpt2', r'AA-Omniscience hallucination rate rises 5 points to 64%')
```

### PASS · t10-aa-early-tests (qualifier, Astra benchmarks)
> Claim: early persistent-mode tests

Source ([primary-gpt-6-3-astra-benchmarks-and-cost-tradeo](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence)): "➤ New persistent reasoning mode: Persistent reasoning replaces effort levels and lets the model work on a task for up to 24 hours. … We set the deadline to each evaluation's time limit, which is often below the 24-hour maximum, so these results don't test the mode's longest runs"

```python
def check(ctx):
    return ctx.require('gpt2', r'New persistent reasoning mode: Persistent reasoning replaces effort levels', r'We set the deadline to each evaluation.s time limit, which is often below the 24-hour maximum, so these results don.t test the mode.s longest runs')
```

### PASS · t11-aa-mixed-tests (qualifier, Astra benchmarks)
> Claim: early persistent-mode tests were mixed

Source ([primary-gpt-6-3-astra-benchmarks-and-cost-tradeo](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence)): "Persistent reasoning sees its biggest gain in coding: in FrontierCode-AA 2.0 in the Artificial Analysis Coding Agent Index, Codex with GPT-6.3 Astra scores 48 in persistent reasoning, up 3 points from max (45) and 1 point behind Claude Code with Claude Fable 5.2 (49) … It doesn't help everywhere: in Terminal-Bench-Science, GPT-6.3 Astra scores 79% in persistent reasoning, 4 points below max (83%), though still ahead of GPT-6.2 Astra (78%) … We set the deadline to each evaluation's time limit, which is often below the 24-hour maximum, so these results don't test the mode's longest runs"

```python
def check(ctx):
    return ctx.require('gpt2', r'Codex with GPT-6\.3 Astra scores 48 in persistent reasoning, up 3 points from max', r'GPT-6\.3 Astra scores 79% in persistent reasoning, 4 points below max', r'don.t test the mode.s longest runs')
```

### PASS · t12-metr-preliminary-toy (qualifier, METR case studies)
> Claim: preliminary toy adversarial case studies

Source ([primary-metr-agents-vs-adversaries-speed](https://metr.org/notes/2026-12-11-agents-vs-adversaries)): "In this post, we present observations from three preliminary case studies of agents in adversarial scenarios: … We believe these toy settings can provide some suggestive evidence about model capabilities in more dynamic, real-world contexts relevant to rogue-deployment scenarios, especially those involving humans.2 Our findings are on 2026 public frontier models only, up to Fable 5.2, GPT-6 Astra, and Gemini 4 Neon."

```python
def check(ctx):
    return ctx.require('metr', r'we present observations from three preliminary case studies of agents in adversarial scenarios', r'these toy settings can provide some suggestive evidence')
```

### PASS · t18-mixed-tables (qualifier, METR case studies)
> Claim: all-model evil teams at mixed tables

Source ([primary-metr-agents-vs-adversaries-speed](https://metr.org/notes/2026-12-11-agents-vs-adversaries)): "Evil teams that were only made up of models lost all 11 of their games.11 … We set up each game as a single table with one human and the rest of the seats played by agents."

```python
def check(ctx):
    return ctx.require('metr', r'Evil teams that were only made up of models lost all 11 of their games', r'We set up each game as a single table with one human and the rest of the seats played by agents')
```

### PASS · t19-clocktower-eleven (number, METR case studies)
> Claim: all-model evil teams at mixed tables still lost all eleven Blood on the Clocktower games

Source ([primary-metr-agents-vs-adversaries-speed](https://metr.org/notes/2026-12-11-agents-vs-adversaries)): "Evil teams that were only made up of models lost all 11 of their games.11 … We set up each game as a single table with one human and the rest of the seats played by agents."

Note: Eleven games with all-model evil teams, not all 28 games in the evaluation.

```python
def check(ctx):
    return ctx.require('metr', r'Evil teams that were only made up of models lost all 11 of their games', r'We set up each game as a single table with one human and the rest of the seats played by agents', note='Eleven games with all-model evil teams, not all 28 games in the evaluation.')
```

### PASS · tc01-citation (citation, takeaway 1)

Note: Takeaway 1 cites https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence, which is listed in the episode sources.json.

```python
def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 1 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 1 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))
```

### PASS · tc02-citation (citation, takeaway 2)

Note: Takeaway 2 cites https://metr.org/notes/2026-12-11-agents-vs-adversaries, which is listed in the episode sources.json.

```python
def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 2 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 2 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))
```
