# Executable audit, Daily State of AI 2026-12-31

Each claim is tested by a deterministic Python check against snapshotted source texts and X posts. PASS = the source sentence quoted supports the claim; FAIL = the source contradicts it or a required caveat is missing; NEEDS-HUMAN = opinion or not decidable by string/number match.

| artifact | PASS | FAIL | NEEDS-HUMAN | ERROR |
|---|---|---|---|---|
| episode | 81 | 10 | 53 | 0 |
| takeaways | 13 | 3 | 4 | 0 |

## Sources
- `primary-spacex-tesla-claude-cutoff`: [Tesla lost Claude AI for days after SpaceX used it to train Grok: report](https://electrek.co/2026/12/30/tesla-claude-access-spacex-grok-training/) (sha256 b8e5090e4050…)
- `x-synthwavedd`: [X post by @synthwavedd (leo 🐾)](https://x.com/synthwavedd/status/2138305556473319664) (sha256 3a7766f1b37f…)
- `x-starplatinum_`: [X post by @StarPlatinum_ (StarPlatinum)](https://x.com/StarPlatinum_/status/2138302234307752107) (sha256 033373b1f054…)
- `x-kimmonismus`: [X post by @kimmonismus (Chubby♨️)](https://x.com/kimmonismus/status/2138305950477881835) (sha256 a9ec101eca2c…)
- `x-ric_rtp`: [X post by @Ric_RTP (Ricardo)](https://x.com/Ric_RTP/status/2138327815506334154) (sha256 186450637e65…)
- `x-houseofyogi`: [X post by @Houseofyogi (Yogi)](https://x.com/Houseofyogi/status/2138308094727799210) (sha256 15189a38531d…)
- `primary-gemini-breach-fbi-amodei-security`: [Google’s Gemini AI code breach is being investigated by the FBI](https://www.theverge.com/tech/1063534/google-gemini-hydrogen-carbon-ai-code-theft-fbi) (sha256 8e6eb12b5dae…)
- `x-darioamodei`: [X post by @DarioAmodei (Dario Amodei)](https://x.com/DarioAmodei/status/2138418069097906601) (sha256 cca67adc6975…)
- `x-superalesha`: [X post by @superalesha (Alexey Fateev)](https://x.com/superalesha/status/2138432482727116916) (sha256 eb16e16ccee4…)
- `x-natolambert`: [X post by @natolambert (Nathan Lambert)](https://x.com/natolambert/status/2138387031772328426) (sha256 b643deace59e…)
- `x-liolio67671`: [X post by @liolio67671 (Lily)](https://x.com/liolio67671/status/2138311512636977350) (sha256 61c5476b940a…)
- `primary-anthropic-privacy-lawsuit-sift`: [Anthropic Claude Desktop Privacy Class Action Complaint (N.D. Cal. No. 3:26-cv-17205)](https://www.hallattorneys.com/dockets/anthropic) (sha256 059775adabdd…)
- `primary-anthropic-privacy-lawsuit-sift-1`: [Raw Claude Desktop Cache Evidence: Sift Science (s-cdn.anthropic.com)](https://github.com/DavidBellamy/claude-sift-beacon-evidence) (sha256 2eaa1a4e77a7…)
- `x-layton_gott`: [X post by @Layton_Gott (Layton Gott)](https://x.com/Layton_Gott/status/2138324506456273399) (sha256 a5a186004f8a…)
- `x-theprofinvestor`: [X post by @TheProfInvestor (Prof)](https://x.com/TheProfInvestor/status/2138308904522240316) (sha256 493e792eb566…)
- `x-gadi_neelesh`: [X post by @gadi_neelesh (Neelesh)](https://x.com/gadi_neelesh/status/2138594130121101567) (sha256 5be80bf8006c…)
- `primary-ramp-deepseek-security-audit`: [Cheap, open-source models are a cost-effective option for enterprise cybersecurity](https://ramp.com/data/open-source-models-for-enterprise-cybersecurity) (sha256 afc2f91c88ba…)
- `x-polymarketmoney`: [X post by @PolymarketMoney (Polymarket Money)](https://x.com/PolymarketMoney/status/2138277174163726759) (sha256 ed0603a3ede0…)
- `scan-framing`: [Morning X-first scan: verification framing per story](https://www.signalandnoise.email/content/daily-state/2026-12-31/audit/sources/2026-12-31/scan-framing.txt) (sha256 8aa7eec87a72…)

## episode

### FAIL · e123-pricing-opinion (opinion, Ramp audit)
> Claim: Frontier labs cannot price security tooling at a steep premium when a hosted open model sweeps three times the codebase on the same budget

Source ([primary-ramp-deepseek-security-audit](https://ramp.com/data/open-source-models-for-enterprise-cybersecurity)): "DeepSeek identified 3 times as many potential vulnerabilities."

Note: The pricing prediction is opinion, but its factual premise substitutes three times the code coverage for three times the potential findings.

```python
def check(ctx):
    q = ctx.find('ramp', r'DeepSeek identified 3 times as many potential vulnerabilities')
    return ctx.fail('ramp', q, 'The pricing prediction is opinion, but its factual premise substitutes three times the code coverage for three times the potential findings.') if q else ctx.need('ramp', None, 'Pricing prediction requires judgment; factual premise not verified.')
```

### FAIL · e124-code-coverage-ratio (comparison, Ramp audit)
> Claim: a hosted open model sweeps three times the codebase on the same budget

Source ([primary-ramp-deepseek-security-audit](https://ramp.com/data/open-source-models-for-enterprise-cybersecurity)): "DeepSeek identified 3 times as many potential vulnerabilities."

Note: The ratio is for potential vulnerabilities, not the amount of code scanned.

```python
def check(ctx):
    q = ctx.find('ramp', r'DeepSeek identified 3 times as many potential vulnerabilities')
    return ctx.fail('ramp', q, 'The ratio is for potential vulnerabilities, not the amount of code scanned.') if q else ctx.need('ramp', None, 'No coverage ratio established.')
```

### FAIL · e24-exit-notice (number, Grok distillation)
> Claim: ninety-day exit windows opening early next year

Source ([x-ric_rtp](https://x.com/Ric_RTP/status/2138327815506334154)): "After that, either side can cancel on 90 days' notice."

Note: Ninety days is the required notice, not the length of an exit window.

```python
def check(ctx):
    q = ctx.find('ric_rtp', r'either side can cancel on 90 days\x27 notice')
    return ctx.fail('ric_rtp', q, 'Ninety days is the required notice, not the length of an exit window.') if q else ctx.need('ric_rtp', None, 'Cancellation terms not found.')
```

### FAIL · e28-beta-exemption (qualifier, Grok distillation)
> Claim: a two-hundred-dollar weekly cap exempting Grok

Source ([primary-spacex-tesla-claude-cutoff](https://electrek.co/2026/12/30/tesla-claude-access-spacex-grok-training/)): "The cap applied to models from Anthropic, OpenAI, and Google, but not to beta versions of Grok."

Note: The reported exemption is specifically for beta versions of Grok.

```python
def check(ctx):
    q = ctx.find('spacex', r'but not to beta versions of Grok')
    return ctx.fail('spacex', q, 'The reported exemption is specifically for beta versions of Grok.') if q else ctx.need('spacex', None, 'Exemption wording not found.')
```

### FAIL · e49-value-of-lead (attribution, Gemini breach)
> Claim: arguing democracies lose their lead if models can be stolen

Source ([x-darioamodei](https://x.com/DarioAmodei/status/2138418069097906601)): "I continue to believe that democracies must stay ahead of autocracies in AI development, but I agree with critics who say that having a lead is pointless if IP and models can simply be stolen."

Note: The post says a lead would be pointless, not that the lead necessarily disappears.

```python
def check(ctx):
    q = ctx.find('darioamodei', r'having a lead is pointless if IP and models can simply be stolen')
    return ctx.fail('darioamodei', q, 'The post says a lead would be pointless, not that the lead necessarily disappears.') if q else ctx.need('darioamodei', None, 'Original argument not found.')
```

### FAIL · oe12-ramp-internal-benchmark (objection, Ramp audit)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-31/audit/sources/2026-12-31/scan-framing.txt)): "framing (Ramp Economics Lab): Company-reported internal benchmark by Ramp (CISO Eli Block and Lead Economist Ara Kharazian) on one critical infrastructure repository; not independent replication."

Note: Identify this as Ramp’s company-reported internal benchmark.

```python
def check(ctx):
    q = ctx.find('framing', r'Company-reported internal benchmark by Ramp')
    r = r'(?:Ramp(?: Economics Lab)?(?:.s)? (?:own|internal|in-house) (?:benchmark|test|audit)|(?:company-reported|internal|in-house) (?:Ramp )?(?:benchmark|test|audit).{0,70}Ramp|Ramp (?:reported|says) (?:it|its team|its lab) (?:ran|tested|gave))'
    return ctx.ok('framing', q) if ctx.art_has(r) else ctx.fail('framing', q, 'Identify this as Ramp’s company-reported internal benchmark.')
```

### FAIL · oe14-ramp-not-replicated (objection, Ramp audit)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-31/audit/sources/2026-12-31/scan-framing.txt)): "framing (Ramp Economics Lab): Company-reported internal benchmark by Ramp (CISO Eli Block and Lead Economist Ara Kharazian) on one critical infrastructure repository; not independent replication."

Note: Do not present the internal benchmark as independently replicated.

```python
def check(ctx):
    q = ctx.find('framing', r'not independent replication')
    r = r'(?:Ramp|DeepSeek|benchmark).{0,220}(?:not independently replicated|no independent replication|not (?:an? )?independent replication|has yet to be independently replicated)'
    return ctx.ok('framing', q) if ctx.art_has(r) else ctx.fail('framing', q, 'Do not present the internal benchmark as independently replicated.')
```

### FAIL · oe2-employee-sourcing (objection, Grok distillation)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-31/audit/sources/2026-12-31/scan-framing.txt)): "framing (Electrek): Secondary reporting (Electrek summarizing The New York Times) citing current and former employees; SpaceX, Tesla, and Anthropic declined comment or did not respond."

Note: Disclose the Times’ current and former employee sourcing.

```python
def check(ctx):
    q = ctx.find('framing', r'citing current and former employees')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:citing|based on|spoke (?:with|to)|according to) current and former (?:employees|staff)') else ctx.fail('framing', q, 'Disclose the Times’ current and former employee sourcing.')
```

### FAIL · oe3-company-nonresponse (objection, Grok distillation)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-31/audit/sources/2026-12-31/scan-framing.txt)): "framing (Electrek): Secondary reporting (Electrek summarizing The New York Times) citing current and former employees; SpaceX, Tesla, and Anthropic declined comment or did not respond."

Note: Carry the three companies’ comment status on the Times report.

```python
def check(ctx):
    q = ctx.find('framing', r'SpaceX, Tesla, and Anthropic declined comment or did not respond')
    r = r'(?:SpaceX and Tesla (?:did not|didn.t|never) respond.{0,100}Anthropic declined (?:to comment|comment)|SpaceX,? Tesla,? and Anthropic (?:declined (?:to )?comment or did not respond|did not comment|didn.t comment))'
    return ctx.ok('framing', q) if ctx.art_has(r) else ctx.fail('framing', q, 'Carry the three companies’ comment status on the Times report.')
```

### FAIL · oe7-law-firm-docket (objection, Claude telemetry)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-31/audit/sources/2026-12-31/scan-framing.txt)): "framing (Hall Attorneys): Law firm docket page for a proposed class action; complaint contains allegations only with no judicial findings."

Note: Identify the law firm docket as the filing source.

```python
def check(ctx):
    q = ctx.find('framing', r'Law firm docket page for a proposed class action')
    return ctx.ok('framing', q) if ctx.art_has(r'Hall Attorneys|law firm(?:.s)? docket') else ctx.fail('framing', q, 'Identify the law firm docket as the filing source.')
```

### NEEDS-HUMAN · e01-briefing-date (number, Daily briefing)
> Claim: Thursday, December thirty-first, twenty twenty-six

Note: The snapshot URL dates the scan but the source text does not establish the briefing date and weekday.

```python
def check(ctx):
    return ctx.need('framing', None, 'The snapshot URL dates the scan but the source text does not establish the briefing date and weekday.')
```

### NEEDS-HUMAN · e03-times-report (attribution, Grok distillation)
> Claim: a New York Times report that SpaceX used Claude to train Grok

Note: no source sentence matches /SpaceX engineers had been secretly using Anthropic’s AI models to train Grok/. 

```python
def check(ctx):
    return ctx.require('spacex', r'according to a new report from The New York Times', r'SpaceX engineers had been secretly using Anthropic’s AI models to train Grok', r'Tesla lost access to Claude after SpaceX used it to train Grok: report')
```

### NEEDS-HUMAN · e06-ramp-comparison (comparison, Ramp audit)
> Claim: a Ramp security audit comparing DeepSeek against frontier labs

Note: no source sentence matches /We gave three models \$1,000 each to scan one of Ramp’s critical infrastructure code repositories/. 

```python
def check(ctx):
    return ctx.require('ramp', r'We gave three models \$1,000 each to scan one of Ramp’s critical infrastructure code repositories', r'DeepSeek identified 3 times as many potential vulnerabilities', r'OpenAI and Anthropic’s models ran out of budget')
```

### NEEDS-HUMAN · e07-electrek-nyt-duration (attribution, Grok distillation)
> Claim: a New York Times investigation covered by Electrek reports SpaceX engineers spent over a year using Anthropic's Claude to train Grok

Note: no source sentence matches /The Times reports, citing current and former employees, that SpaceX used Anthropic’s models to improve Grok for more than a year/. 

```python
def check(ctx):
    return ctx.require('spacex', r'Fred Lambert \| Dec 30 2026', r'The Times reports, citing current and former employees, that SpaceX used Anthropic’s models to improve Grok for more than a year', r'Tesla lost access to Claude after SpaceX used it to train Grok: report')
```

### NEEDS-HUMAN · e08-over-a-year (number, Grok distillation)
> Claim: spent over a year using Anthropic's Claude to train Grok

Note: no source sentence matches /The Times reports, citing current and former employees, that SpaceX used Anthropic’s models to improve Grok for more than a year/. 

```python
def check(ctx):
    return ctx.require('spacex', r'The Times reports, citing current and former employees, that SpaceX used Anthropic’s models to improve Grok for more than a year', r'Tesla lost access to Claude after SpaceX used it to train Grok: report')
```

### NEEDS-HUMAN · e100-stronger-argument (opinion, Grok distillation)
> Claim: Anthropic and Tesla shareholders have the stronger argument

Source ([primary-spacex-tesla-claude-cutoff](https://electrek.co/2026/12/30/tesla-claude-access-spacex-grok-training/)): "He couldn't get the merger done, but Tesla shareholders are getting the downside of it anyway."

Note: Which argument is stronger is editorial judgment.

```python
def check(ctx):
    return ctx.need('spacex', ctx.find('spacex', r'Tesla shareholders are getting the downside of it anyway'), 'Which argument is stronger is editorial judgment.')
```

### NEEDS-HUMAN · e101-industry-copying (opinion, Grok distillation)
> Claim: Musk's point about industry copying holds a grain of truth

Source ([x-ric_rtp](https://x.com/Ric_RTP/status/2138327815506334154)): "And Elon has said under oath that this kind of copying is standard practice across the industry."

Note: The source supports the attribution, not the editorial evaluation.

```python
def check(ctx):
    return ctx.need('ric_rtp', ctx.find('ric_rtp', r'Elon has said under oath that this kind of copying is standard practice'), 'The source supports the attribution, not the editorial evaluation.')
```

### NEEDS-HUMAN · e102-commercial-line (opinion, Grok distillation)
> Claim: Training a rival coding model on a supplier's outputs through proxy workarounds crosses a clear commercial line

Note: The commercial judgment is editorial; the underlying conduct is reported, not adjudicated here.

```python
def check(ctx):
    return ctx.need('spacex', ctx.find('spacex', r'Anthropic’s terms of service don’t allow it'), 'The commercial judgment is editorial; the underlying conduct is reported, not adjudicated here.')
```

### NEEDS-HUMAN · e103-revenue-anchor (qualifier, Grok distillation)
> Claim: that supplier anchors your compute revenue

Source ([x-ric_rtp](https://x.com/Ric_RTP/status/2138327815506334154)): "SpaceX's last quarterly filing shows one unnamed client, labeled "Customer B," brought in 34.5% of its revenue."

Note: Reported share is of total revenue; whether it anchors compute revenue requires judgment and segment data.

```python
def check(ctx):
    return ctx.need('ric_rtp', ctx.find('ric_rtp', r'Customer B.*34\.5% of its revenue'), 'Reported share is of total revenue; whether it anchors compute revenue requires judgment and segment data.')
```

### NEEDS-HUMAN · e104-tools-lost (attribution, Grok distillation)
> Claim: Tesla engineers lose tools they rely on because a sibling company broke terms

Note: Source qualifier not found.

```python
def check(ctx):
    q = ctx.find('spacex', r'If the Times is right, SpaceX broke Anthropic’s rules to improve Grok')
    return ctx.fail('spacex', q, 'The source makes the rule breach conditional on the Times account; the claim states it as settled fact.') if q else ctx.need('spacex', None, 'Source qualifier not found.')
```

### NEEDS-HUMAN · e105-governance (opinion, Grok distillation)
> Claim: public-company governance breaks down

Source ([primary-spacex-tesla-claude-cutoff](https://electrek.co/2026/12/30/tesla-claude-access-spacex-grok-training/)): "Tesla is a public company with its own shareholders."

Note: Governance judgment, not a finding in the source.

```python
def check(ctx):
    return ctx.need('spacex', ctx.find('spacex', r'Tesla is a public company with its own shareholders'), 'Governance judgment, not a finding in the source.')
```

### NEEDS-HUMAN · e106-manufacturer-analogy (comparison, Grok distillation)
> Claim: Like a manufacturer caught reverse-engineering its biggest customer's engine while steering its own mechanics toward an unfinished prototype, that entanglement creates self-inflicted damage

Note: Rhetorical analogy and judgment, not a literal factual comparison.

```python
def check(ctx):
    return ctx.need(None, None, 'Rhetorical analogy and judgment, not a literal factual comparison.')
```

### NEEDS-HUMAN · e107-policy-winner (opinion, Gemini breach)
> Claim: critics like Alexey Fateev win the policy debate

Source ([x-superalesha](https://x.com/superalesha/status/2138432482727116916)): "In effect big incumbents win by default because they control the government"

Note: Who wins the debate is editorial judgment.

```python
def check(ctx):
    return ctx.need('superalesha', ctx.find('superalesha', r'In effect big incumbents win by default'), 'Who wins the debate is editorial judgment.')
```

### NEEDS-HUMAN · e108-model-theft-concern (opinion, Gemini breach)
> Claim: Amodei's concern about model theft is real

Source ([x-darioamodei](https://x.com/DarioAmodei/status/2138418069097906601)): "I continue to believe that democracies must stay ahead of autocracies in AI development, but I agree with critics who say that having a lead is pointless if IP and models can simply be stolen."

Note: The post expresses concern; sincerity or the merits of the concern require judgment.

```python
def check(ctx):
    return ctx.need('darioamodei', ctx.find('darioamodei', r'having a lead is pointless if IP and models can simply be stolen'), 'The post expresses concern; sincerity or the merits of the concern require judgment.')
```

### NEEDS-HUMAN · e109-policy-timing (qualifier, Gemini breach)
> Claim: Tying research compute to federal security standards days after a competitor's breach

Source ([x-superalesha](https://x.com/superalesha/status/2138432482727116916)): "First: he could not even wait 48 hours after this week's hacks to beg Washington for government COMPUTE CAPS and more power!"

Note: Fateev asserts this timing and interprets the proposal as federal standards; the supplied Amodei post does not establish both details directly.

```python
def check(ctx):
    return ctx.need('superalesha', ctx.find('superalesha', r'could not even wait 48 hours after this week\x27s hacks'), 'Fateev asserts this timing and interprets the proposal as federal standards; the supplied Amodei post does not establish both details directly.')
```

### NEEDS-HUMAN · e11-january-revocation (attribution, Grok distillation)
> Claim: Anthropic cut off xAI in January

Note: no source sentence matches /Anthropic revokes xAI’s access in January 2026/. X summary of NYT reporting.

```python
def check(ctx):
    return ctx.require('starplatinum_', r'Anthropic revokes xAI’s access in January 2026', note='X summary of NYT reporting.')
```

### NEEDS-HUMAN · e110-regulatory-moat (comparison, Gemini breach)
> Claim: looks far more like regulatory moat-building than neutral defense

Source ([x-superalesha](https://x.com/superalesha/status/2138432482727116916)): "In practice: only labs which can comply with federal security standards will be able to raise money."

Note: Interpretation of policy motives and effects.

```python
def check(ctx):
    return ctx.need('superalesha', ctx.find('superalesha', r'only labs which can comply with federal security standards'), 'Interpretation of policy motives and effects.')
```

### NEEDS-HUMAN · e111-banking-telecom-history (comparison, Gemini breach)
> Claim: Across banking and telecom history, compliance hurdles built around incumbent scale routinely freeze out smaller challengers

Note: No supplied banking or telecom evidence establishes this historical generalization.

```python
def check(ctx):
    return ctx.need(None, None, 'No supplied banking or telecom evidence establishes this historical generalization.')
```

### NEEDS-HUMAN · e112-lambert-defense-opinion (opinion, Gemini breach)
> Claim: Nathan Lambert's intuition points to a sturdier defense: protect operational recipes and tacit know-how rather than turning security into a licensing gate that locks out open research

Source ([x-natolambert](https://x.com/natolambert/status/2138387031772328426)): "@natolambert: The advantage: building the supply chain, recipe, and tacit knowledge that is hard to steal in it's entirety."

Note: Comparative policy judgment; the licensing-gate implication is not Lambert’s stated conclusion.

```python
def check(ctx):
    return ctx.need('natolambert', ctx.find('natolambert', r'building the supply chain, recipe, and tacit knowledge'), 'Comparative policy judgment; the licensing-gate implication is not Lambert’s stated conclusion.')
```

### NEEDS-HUMAN · e113-moral-high-ground (opinion, Claude telemetry)
> Claim: users hold the moral high ground regardless of how the court rules

Note: Moral judgment independent of legal findings.

```python
def check(ctx):
    return ctx.need(None, None, 'Moral judgment independent of legal findings.')
```

### NEEDS-HUMAN · e114-court-outcome-qualifier (qualifier, Claude telemetry)
> Claim: regardless of how the court rules

Source ([primary-anthropic-privacy-lawsuit-sift](https://www.hallattorneys.com/dockets/anthropic)): "The complaint contains allegations only; no findings have been made and no class has been certified."

Note: This qualifies a moral opinion; it does not assert a court outcome.

```python
def check(ctx):
    return ctx.need('anthropic', ctx.find('anthropic', r'no findings have been made'), 'This qualifies a moral opinion; it does not assert a court outcome.')
```

### NEEDS-HUMAN · e115-legal-fine-print (qualifier, Claude telemetry)
> Claim: Even when a subprocessor sits in legal fine print

Source ([primary-anthropic-privacy-lawsuit-sift-1](https://github.com/DavidBellamy/claude-sift-beacon-evidence)): "Context: Anthropic lists Sift on its public Subprocessor List for "Fraud and abuse detection." What these raw files demonstrate is (1) first-party CNAME cloaking behind s-cdn.anthropic.com, and (2) that Sift's default page-view beacon received plaintext private conversation titles (including a personal health query) tied directly to a Claude account UUID, chat URL, and ~75 hardware/browser fingerprint parameters."

Note: The listing is reported; whether it constitutes legal fine print is editorial.

```python
def check(ctx):
    return ctx.need('anthropic2', ctx.find('anthropic2', r'Anthropic lists Sift on its public Subprocessor List'), 'The listing is reported; whether it constitutes legal fine print is editorial.')
```

### NEEDS-HUMAN · e116-confidentiality-promise (opinion, Claude telemetry)
> Claim: loading tracking beacons through first-party subdomains that carry private conversation titles breaks the promise of a confidential workspace

Source ([primary-anthropic-privacy-lawsuit-sift-1](https://github.com/DavidBellamy/claude-sift-beacon-evidence)): "Context: Anthropic lists Sift on its public Subprocessor List for "Fraud and abuse detection." What these raw files demonstrate is (1) first-party CNAME cloaking behind s-cdn.anthropic.com, and (2) that Sift's default page-view beacon received plaintext private conversation titles (including a personal health query) tied directly to a Claude account UUID, chat URL, and ~75 hardware/browser fingerprint parameters."

Note: The interpretation of a confidentiality promise is editorial; the sample is user-published evidence.

```python
def check(ctx):
    return ctx.need('anthropic2', ctx.find('anthropic2', r'beacon received plaintext private conversation titles'), 'The interpretation of a confidentiality promise is editorial; the sample is user-published evidence.')
```

### NEEDS-HUMAN · e117-developer-churn-frequency (qualifier, Claude telemetry)
> Claim: Developers rarely abandon a favorite coding tool over one misstep

Source ([x-layton_gott](https://x.com/Layton_Gott/status/2138324506456273399)): "@Layton_Gott: i'm very excited to announce i've finally left Anthropic for good..."

Note: One departure does not establish frequency across developers.

```python
def check(ctx):
    return ctx.need('layton_gott', ctx.find('layton_gott', r'finally left Anthropic for good'), 'One departure does not establish frequency across developers.')
```

### NEEDS-HUMAN · e118-churn-causation (opinion, Claude telemetry)
> Claim: they defect when silent client telemetry collides with rigid usage rules and opaque bans

Source ([x-layton_gott](https://x.com/Layton_Gott/status/2138324506456273399)): "between the whole spyware situation, intentionally weakening responses without telling users and everything they've done recently to restrict AI research, i genuinely cannot stand this company anymore."

Note: A personal explanation does not establish generalized churn causation.

```python
def check(ctx):
    return ctx.need('layton_gott', ctx.find('layton_gott', r'between the whole spyware situation'), 'A personal explanation does not establish generalized churn causation.')
```

### NEEDS-HUMAN · e119-trust-aphorism (comparison, Claude telemetry)
> Claim: Software trust takes years to earn and one leaked beacon to fracture

Note: Rhetorical comparison, not a measured timeframe.

```python
def check(ctx):
    return ctx.need(None, None, 'Rhetorical comparison, not a measured timeframe.')
```

### NEEDS-HUMAN · e120-economic-takeaway-opinion (opinion, Ramp audit)
> Claim: I lean strongly toward Ramp's economic takeaway, with one operational caveat

Source ([primary-ramp-deepseek-security-audit](https://ramp.com/data/open-source-models-for-enterprise-cybersecurity)): "Most firms will continue to use frontier models, but open-source models will function as an effective cap on what frontier model companies can charge."

Note: Editorial endorsement.

```python
def check(ctx):
    return ctx.need('ramp', ctx.find('ramp', r'open-source models will function as an effective cap'), 'Editorial endorsement.')
```

### NEEDS-HUMAN · e121-competence-threshold (qualifier, Ramp audit)
> Claim: Once open-weight models clear a baseline competence threshold

Source ([primary-ramp-deepseek-security-audit](https://ramp.com/data/open-source-models-for-enterprise-cybersecurity)): "But for companies operating on a fixed budget, open-source models work better."

Note: No baseline or threshold is defined or measured in the source.

```python
def check(ctx):
    return ctx.need('ramp', ctx.find('ramp', r'for companies operating on a fixed budget, open-source models work better'), 'No baseline or threshold is defined or measured in the source.')
```

### NEEDS-HUMAN · e122-token-economics (comparison, Ramp audit)
> Claim: token economics beats marginal frontier quality in high-volume work like repository scanning

Note: One fixed-budget benchmark does not decide the broader per-token and high-volume claim.

```python
def check(ctx):
    return ctx.need('ramp', ctx.find('ramp', r'We gave three models \$1,000 each to scan one of Ramp’s critical infrastructure code repositories'), 'One fixed-budget benchmark does not decide the broader per-token and high-volume claim.')
```

### NEEDS-HUMAN · e125-isolation-discipline (opinion, Ramp audit)
> Claim: running open weights safely on isolated servers demands engineering discipline that smaller organizations often lack

Source ([primary-ramp-deepseek-security-audit](https://ramp.com/data/open-source-models-for-enterprise-cybersecurity)): "This setup comes with additional costs and technical overhead and may not work for everyone."

Note: The engineering judgment and the claim about smaller organizations are not measured.

```python
def check(ctx):
    return ctx.need('ramp', ctx.find('ramp', r'This setup comes with additional costs and technical overhead'), 'The engineering judgment and the claim about smaller organizations are not measured.')
```

### NEEDS-HUMAN · e126-small-org-capacity (qualifier, Ramp audit)
> Claim: smaller organizations often lack

Source ([primary-ramp-deepseek-security-audit](https://ramp.com/data/open-source-models-for-enterprise-cybersecurity)): "This setup comes with additional costs and technical overhead and may not work for everyone."

Note: The source does not identify organization size or quantify how often capability is lacking.

```python
def check(ctx):
    return ctx.need('ramp', ctx.find('ramp', r'may not work for everyone'), 'The source does not identify organization size or quantify how often capability is lacking.')
```

### NEEDS-HUMAN · e127-industrial-plumbing (opinion, Closing commentary)
> Claim: frontier AI shedding its mystique and settling into hard-nosed industrial plumbing

Note: Editorial metaphor.

```python
def check(ctx):
    return ctx.need(None, None, 'Editorial metaphor.')
```

### NEEDS-HUMAN · e128-customer-retention (opinion, Closing commentary)
> Claim: commercial boundaries, client privacy, and unit economics decide who keeps customers

Note: Editorial synthesis and causal generalization, not a measured retention result.

```python
def check(ctx):
    return ctx.need(None, None, 'Editorial synthesis and causal generalization, not a measured retention result.')
```

### NEEDS-HUMAN · e129-closing-date (number, Daily briefing)
> Claim: Thursday, December thirty-first

Note: The supplied source text does not state the briefing date and weekday.

```python
def check(ctx):
    return ctx.need('framing', None, 'The supplied source text does not state the briefing date and weekday.')
```

### NEEDS-HUMAN · e130-tomorrow-signoff (attribution, Daily briefing)
> Claim: we will see you tomorrow

Note: Sign-off and future publication promise; no schedule is supplied.

```python
def check(ctx):
    return ctx.need(None, None, 'Sign-off and future publication promise; no schedule is supplied.')
```

### NEEDS-HUMAN · e14-november-complaint (attribution, Grok distillation)
> Claim: Anthropic's November complaint

Note: no source sentence matches /Last month, Anthropic’s leaders complained to SpaceX/. 

```python
def check(ctx):
    return ctx.require('spacex', r'Fred Lambert \| Dec 30 2026', r'Last month, Anthropic’s leaders complained to SpaceX')
```

### NEEDS-HUMAN · e15-spacex-disabled-access (attribution, Grok distillation)
> Claim: SpaceX disabled Claude for SpaceX and Tesla

Note: no source sentence matches /SpaceX then shut off access for its own employees, and Tesla’s employees lost it too/. 

```python
def check(ctx):
    return ctx.require('spacex', r'SpaceX then shut off access for its own employees, and Tesla’s employees lost it too')
```

### NEEDS-HUMAN · e46-security-in-january (attribution, Gemini breach)
> Claim: is shifting top researchers to security in January

Note: no source sentence matches /we’ve been reallocating some of our best capabilities staff to security over the last few months/. January is a planned acceleration of an existing shift.

```python
def check(ctx):
    return ctx.require('darioamodei', r'we’ve been reallocating some of our best capabilities staff to security over the last few months', r'We plan to increase this prioritization even further in January', note='January is a planned acceleration of an existing shift.')
```

### NEEDS-HUMAN · e52-immediate-pushback (attribution, Gemini breach)
> Claim: Critics pushed back immediately on Amodei's policy pitch

Source ([x-superalesha](https://x.com/superalesha/status/2138432482727116916)): "Second, read the very last sentence of his post."

Note: The snapshot establishes a response by one critic, not multiple critics or the delay after Amodei’s post.

```python
def check(ctx):
    return ctx.need('superalesha', ctx.find('superalesha', r'read the very last sentence of his post'), 'The snapshot establishes a response by one critic, not multiple critics or the delay after Amodei’s post.')
```

### NEEDS-HUMAN · e56-timing-speculation (attribution, Gemini breach)
> Claim: Unverified X posts also speculated about timing overlap with Anthropic's telemetry test without direct evidence

Source ([x-liolio67671](https://x.com/liolio67671/status/2138311512636977350)): "AFFILIATION NOTE (scan): Unverified rumor/speculation on X; presented strictly as discourse context, not fact."

Note: One supplied post juxtaposes the dates and asks a question; multiple posts making this link are not established.

```python
def check(ctx):
    return ctx.need('liolio67671', ctx.find('liolio67671', r'Unverified rumor/speculation on X'), 'One supplied post juxtaposes the dates and asks a question; multiple posts making this link are not established.')
```

### NEEDS-HUMAN · e59-legal-technical-escalation (attribution, Claude telemetry)
> Claim: Anthropic's desktop telemetry backlash escalated legally and technically over the last twenty-four hours

Source ([primary-anthropic-privacy-lawsuit-sift](https://www.hallattorneys.com/dockets/anthropic)): "1 · Filed December 30, 2026"

Note: Filing date is known; the publication time of the cache evidence and a common 24-hour window are not established.

```python
def check(ctx):
    return ctx.need('anthropic', ctx.find('anthropic', r'Filed December 30, 2026'), 'Filing date is known; the publication time of the cache evidence and a common 24-hour window are not established.')
```

### NEEDS-HUMAN · e60-twenty-four-hours (number, Claude telemetry)
> Claim: over the last twenty-four hours

Source ([primary-anthropic-privacy-lawsuit-sift](https://www.hallattorneys.com/dockets/anthropic)): "1 · Filed December 30, 2026"

Note: A calendar date does not establish a rolling 24-hour window.

```python
def check(ctx):
    return ctx.need('anthropic', ctx.find('anthropic', r'Filed December 30, 2026'), 'A calendar date does not establish a rolling 24-hour window.')
```

### NEEDS-HUMAN · e76-trust-critique (attribution, Claude telemetry)
> Claim: Critics argue covert tracking and uneven rules break trust

Source ([x-layton_gott](https://x.com/Layton_Gott/status/2138324506456273399)): "between the whole spyware situation, intentionally weakening responses without telling users and everything they've done recently to restrict AI research, i genuinely cannot stand this company anymore."

Note: The sources give individual criticisms; whether this is a fair synthesis of critics’ trust argument requires judgment.

```python
def check(ctx):
    return ctx.need('layton_gott', ctx.find('layton_gott', r'between the whole spyware situation'), 'The sources give individual criticisms; whether this is a fair synthesis of critics’ trust argument requires judgment.')
```

### NEEDS-HUMAN · e78-umber-finch-response (attribution, Claude telemetry)
> Claim: the company says its patched Umber Finch test never read chats and deleted collected records

Source ([x-gadi_neelesh](https://x.com/gadi_neelesh/status/2138594130121101567)): "• Anthropic says it was a fraud prevention test affecting fewer than 10% of personal desktop accounts."

Note: The supplied summary does not establish the patch, no-chat-read statement, or deletion of records.

```python
def check(ctx):
    return ctx.need('gadi_neelesh', ctx.find('gadi_neelesh', r'Anthropic says it was a fraud prevention test affecting fewer than 10%'), 'The supplied summary does not establish the patch, no-chat-read statement, or deletion of records.')
```

### NEEDS-HUMAN · e79-never-read-chats (qualifier, Claude telemetry)
> Claim: never read chats

Source ([x-gadi_neelesh](https://x.com/gadi_neelesh/status/2138594130121101567)): "• Anthropic says it was a fraud prevention test affecting fewer than 10% of personal desktop accounts."

Note: No supplied company statement confirms this about Umber Finch. The separate Sift sample cannot answer it.

```python
def check(ctx):
    return ctx.need('gadi_neelesh', ctx.find('gadi_neelesh', r'Anthropic says it was a fraud prevention test'), 'No supplied company statement confirms this about Umber Finch. The separate Sift sample cannot answer it.')
```

### NEEDS-HUMAN · e80-audit-revival (attribution, Ramp audit)
> Claim: a viral Polymarket Money X post revived a December twenty-first Ramp Economics Lab audit comparing DeepSeek against OpenAI and Anthropic

Source ([x-polymarketmoney](https://x.com/PolymarketMoney/status/2138277174163726759)): "@PolymarketMoney: BREAKING: DeepSeek finds 34 security flaws in a $1,000 test, compared with 10 for OpenAI and 8 for Anthropic."

Note: The post repeats the comparison; the snapshots do not establish virality or renewed attention caused by the post.

```python
def check(ctx):
    return ctx.need('polymarketmoney', ctx.find('polymarketmoney', r'DeepSeek finds 34 security flaws.*10 for OpenAI and 8 for Anthropic'), 'The post repeats the comparison; the snapshots do not establish virality or renewed attention caused by the post.')
```

### NEEDS-HUMAN · e81-viral-post (qualifier, Ramp audit)
> Claim: viral Polymarket Money X post

Source ([x-polymarketmoney](https://x.com/PolymarketMoney/status/2138277174163726759)): "@PolymarketMoney: BREAKING: DeepSeek finds 34 security flaws in a $1,000 test, compared with 10 for OpenAI and 8 for Anthropic."

Note: No impression, sharing, or other reach data establish virality.

```python
def check(ctx):
    return ctx.need('polymarketmoney', ctx.find('polymarketmoney', r'@PolymarketMoney:'), 'No impression, sharing, or other reach data establish virality.')
```

### NEEDS-HUMAN · e83-three-model-vendors (comparison, Ramp audit)
> Claim: comparing DeepSeek against OpenAI and Anthropic

Note: no source sentence matches /OpenAI and Anthropic’s models ran out of budget/. 

```python
def check(ctx):
    return ctx.require('ramp', r'We gave three models \$1,000 each', r'DeepSeek identified 3 times as many potential vulnerabilities', r'OpenAI and Anthropic’s models ran out of budget')
```

### NEEDS-HUMAN · e84-ramp-budget-and-repo (attribution, Ramp audit)
> Claim: Ramp gave each model one thousand dollars to scan a critical code repository

Note: no source sentence matches /We gave three models \$1,000 each to scan one of Ramp’s critical infrastructure code repositories/. 

```python
def check(ctx):
    return ctx.require('ramp', r'We gave three models \$1,000 each to scan one of Ramp’s critical infrastructure code repositories')
```

### NEEDS-HUMAN · e86-findings-and-budget (attribution, Ramp audit)
> Claim: Ramp's article reports DeepSeek found three times as many potential flaws plus more high-severity issues before OpenAI and Anthropic exhausted their budgets

Note: Budget timing not found.

```python
def check(ctx):
    q = ctx.find('ramp', r'OpenAI and Anthropic’s models ran out of budget before they could complete the task')
    return ctx.fail('ramp', q, 'The budget cutoff precedes the competitors’ completion; Ramp does not establish that DeepSeek reached its totals before that cutoff.') if q else ctx.need('ramp', None, 'Budget timing not found.')
```

### NEEDS-HUMAN · e89-order-of-findings (qualifier, Ramp audit)
> Claim: before OpenAI and Anthropic exhausted their budgets

Note: Budget cutoff statement not found.

```python
def check(ctx):
    q = ctx.find('ramp', r'OpenAI and Anthropic’s models ran out of budget before they could complete the task')
    return ctx.fail('ramp', q, 'The source orders budget exhaustion relative to task completion, not relative to DeepSeek’s findings.') if q else ctx.need('ramp', None, 'Budget cutoff statement not found.')
```

### NEEDS-HUMAN · e94-per-token-quality (comparison, Ramp audit)
> Claim: OpenAI and Anthropic models remain stronger per token for security work

Note: Underlying comparison not found.

```python
def check(ctx):
    q = ctx.find('ramp', r'OpenAI and Anthropic’s frontier models are still the best models for cybersecurity')
    return ctx.fail('ramp', q, 'The article states a qualitative advantage, not a measured per-token advantage; the scan annotation is not benchmark data.') if q else ctx.need('ramp', None, 'Underlying comparison not found.')
```

### NEEDS-HUMAN · e99-gemini-commentary-method (qualifier, Gemini commentary)
> Claim: Gemini's unresearched, weights-only take

Note: No source documents the commentary model’s inputs, research process, or configuration.

```python
def check(ctx):
    return ctx.need(None, None, 'No source documents the commentary model’s inputs, research process, or configuration.')
```

### PASS · e02-four-debates (number, Daily briefing)
> Claim: Today's feeds center on four debates

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-31/audit/sources/2026-12-31/scan-framing.txt)): "STORY: SpaceX and Tesla Cut Off From Claude Over Grok Distillation Report … STORY: FBI Investigates Gemini 4 Breach as Dario Amodei Pushes Compute-Linked Security Rules … STORY: Anthropic Faces Privacy Class Action and Sift Beacon Evidence Over Claude Desktop Telemetry … STORY: Ramp $1,000 Security Audit Finds DeepSeek Scans 3x More Flaws Than Frontier Labs"

Note: Four topics in this scan, not a count of all topics across the feeds.

```python
def check(ctx):
    return ctx.require('framing', r'^STORY: SpaceX and Tesla', r'^STORY: FBI Investigates Gemini', r'^STORY: Anthropic Faces Privacy', r'^STORY: Ramp \$1,000', note='Four topics in this scan, not a count of all topics across the feeds.')
```

### PASS · e04-fbi-policy (attribution, Gemini breach)
> Claim: FBI involvement in the Gemini four breach alongside Dario Amodei's security policy pitch

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-31/audit/sources/2026-12-31/scan-framing.txt)): "STORY: FBI Investigates Gemini 4 Breach as Dario Amodei Pushes Compute-Linked Security Rules … framing (The Verge): The Verge summarizing Google's disclosure blog and SEC filing alongside Financial Times reporting on an FBI investigation; extent of stolen code remains unconfirmed."

```python
def check(ctx):
    return ctx.require('framing', r'^STORY: FBI Investigates Gemini 4 Breach as Dario Amodei Pushes Compute-Linked Security Rules', r'Financial Times reporting on an FBI investigation')
```

### PASS · e05-lawsuit-cache (attribution, Claude telemetry)
> Claim: a class action lawsuit and cache evidence over Claude Desktop telemetry

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-31/audit/sources/2026-12-31/scan-framing.txt)): "framing (Hall Attorneys): Law firm docket page for a proposed class action; complaint contains allegations only with no judicial findings. … framing (GitHub (DavidBellamy)): User-published GitHub repository of extracted macOS Chromium Simple Cache files; not independently verified. … STORY: Anthropic Faces Privacy Class Action and Sift Beacon Evidence Over Claude Desktop Telemetry"

```python
def check(ctx):
    return ctx.require('framing', r'Law firm docket page for a proposed class action', r'User-published GitHub repository of extracted macOS Chromium Simple Cache files', r'^STORY: Anthropic Faces Privacy Class Action and Sift Beacon Evidence Over Claude Desktop Telemetry')
```

### PASS · e09-million-target (number, Grok distillation)
> Claim: targeting one million coding examples

Source ([x-ric_rtp](https://x.com/Ric_RTP/status/2138327815506334154)): "One project aimed to pull 1 million step-by-step coding examples out of Claude."

```python
def check(ctx):
    return ctx.require('ric_rtp', r'One project aimed to pull 1 million step-by-step coding examples out of Claude')
```

### PASS · e10-hundred-thousand (number, Grok distillation)
> Claim: gathering roughly one hundred thousand before stopping

Source ([x-ric_rtp](https://x.com/Ric_RTP/status/2138327815506334154)): "One project aimed to pull 1 million step-by-step coding examples out of Claude. … It got to roughly 100,000 before it stopped."

```python
def check(ctx):
    return ctx.require('ric_rtp', r'One project aimed to pull 1 million step-by-step coding examples out of Claude', r'It got to roughly 100,000 before it stopped')
```

### PASS · e12-february-acquisition (attribution, Grok distillation)
> Claim: SpaceX bought xAI in February

Source ([x-starplatinum_](https://x.com/StarPlatinum_/status/2138302234307752107)): "- SpaceX acquires xAI in February"

Note: Electrek gives a relative date; the explicit month is from the X summary.

```python
def check(ctx):
    return ctx.require('starplatinum_', r'SpaceX acquires xAI in February', note='Electrek gives a relative date; the explicit month is from the X summary.')
```

### PASS · e13-alleged-proxies (attribution, Grok distillation)
> Claim: engineers allegedly used personal accounts and proxies like Blackbox AI

Source ([x-synthwavedd](https://x.com/synthwavedd/status/2138305556473319664)): "According to a new NYT report released today: … - xAI repeatedly found new ways to circumvent Anthropic's anti-distillation measures, like using personal accounts and API proxies like Blackbox AI"

```python
def check(ctx):
    return ctx.require('synthwavedd', r'According to a new NYT report', r'using personal accounts and API proxies like Blackbox AI')
```

### PASS · e16-tesla-restored (number, Grok distillation)
> Claim: Tesla regained access within days

Source ([primary-spacex-tesla-claude-cutoff](https://electrek.co/2026/12/30/tesla-claude-access-spacex-grok-training/)): "Tesla got its access back a few days later."

```python
def check(ctx):
    return ctx.require('spacex', r'Tesla got its access back a few days later')
```

### PASS · e17-permanent-cutoff (qualifier, Grok distillation)
> Claim: Grok trainers stay permanently cut off

Source ([primary-spacex-tesla-claude-cutoff](https://electrek.co/2026/12/30/tesla-claude-access-spacex-grok-training/)): "The SpaceX engineers who worked on training Grok are permanently cut off, and Anthropic now has the right to audit how SpaceX uses its models, according to the report."

```python
def check(ctx):
    return ctx.require('spacex', r'The SpaceX engineers who worked on training Grok are permanently cut off')
```

### PASS · e18-audit-rights (attribution, Grok distillation)
> Claim: Anthropic gained audit rights

Source ([primary-spacex-tesla-claude-cutoff](https://electrek.co/2026/12/30/tesla-claude-access-spacex-grok-training/)): "The SpaceX engineers who worked on training Grok are permanently cut off, and Anthropic now has the right to audit how SpaceX uses its models, according to the report."

```python
def check(ctx):
    return ctx.require('spacex', r'Anthropic now has the right to audit how SpaceX uses its models, according to the report')
```

### PASS · e19-electrek-compute-payment (attribution, Grok distillation)
> Claim: Electrek notes Anthropic expects to pay SpaceX three billion dollars monthly for compute

Source ([primary-spacex-tesla-claude-cutoff](https://electrek.co/2026/12/30/tesla-claude-access-spacex-grok-training/)): "SpaceX has its own reasons to stay on good terms with Anthropic. … The AI company expects to pay it $3 billion a month to rent computing power, according to the Times."

```python
def check(ctx):
    return ctx.require('spacex', r'SpaceX has its own reasons to stay on good terms with Anthropic', r'The AI company expects to pay it \$3 billion a month to rent computing power, according to the Times')
```

### PASS · e20-three-billion-monthly (number, Grok distillation)
> Claim: three billion dollars monthly for compute

Source ([primary-spacex-tesla-claude-cutoff](https://electrek.co/2026/12/30/tesla-claude-access-spacex-grok-training/)): "The AI company expects to pay it $3 billion a month to rent computing power, according to the Times."

```python
def check(ctx):
    return ctx.require('spacex', r'expects to pay it \$3 billion a month to rent computing power')
```

### PASS · e21-bloomberg-filings (attribution, Grok distillation)
> Claim: X commentators citing Bloomberg and filings cite roughly five billion dollars last quarter and up to one hundred twenty point five billion dollars through twenty twenty-nine

Source ([x-ric_rtp](https://x.com/Ric_RTP/status/2138327815506334154)): "@Ric_RTP: Elon Musk got caught secretly copying Claude to build Grok, and it could cost him serious business. … SpaceX's last quarterly filing shows one unnamed client, labeled "Customer B," brought in 34.5% of its revenue. … Bloomberg reported that Customer B is Anthropic. … So Anthropic's share works out to roughly $5 billion. … Anthropic's IPO filing says it could pay SpaceX up to $120.5 billion through 2029, or about $3.1 billion a month once all the capacity is delivered."

Note: The quarterly amount is an estimate derived by this commentator.

```python
def check(ctx):
    return ctx.require('ric_rtp', r'@Ric_RTP:', r'last quarterly filing shows one unnamed client', r'Bloomberg reported that Customer B is Anthropic', r'Anthropic’s share works out to roughly \$5 billion|Anthropic\x27s share works out to roughly \$5 billion', r'IPO filing says it could pay SpaceX up to \$120\.5 billion through 2029', note='The quarterly amount is an estimate derived by this commentator.')
```

### PASS · e22-five-billion-quarter (number, Grok distillation)
> Claim: roughly five billion dollars last quarter

Source ([x-ric_rtp](https://x.com/Ric_RTP/status/2138327815506334154)): "Anthropic paid SpaceX about $5 billion last quarter, more than SpaceX's entire profit, and in January it can walk away on 90 days' notice. … So Anthropic's share works out to roughly $5 billion."

Note: Commentator estimate, not a separately disclosed payment.

```python
def check(ctx):
    return ctx.require('ric_rtp', r'Anthropic paid SpaceX about \$5 billion last quarter', r'share works out to roughly \$5 billion', note='Commentator estimate, not a separately disclosed payment.')
```

### PASS · e23-maximum-through-2029 (number, Grok distillation)
> Claim: up to one hundred twenty point five billion dollars through twenty twenty-nine

Source ([x-ric_rtp](https://x.com/Ric_RTP/status/2138327815506334154)): "Anthropic's IPO filing says it could pay SpaceX up to $120.5 billion through 2029, or about $3.1 billion a month once all the capacity is delivered."

```python
def check(ctx):
    return ctx.require('ric_rtp', r'could pay SpaceX up to \$120\.5 billion through 2029')
```

### PASS · e25-lambert-shareholders (attribution, Grok distillation)
> Claim: Electrek's Fred Lambert argues Tesla shareholders took the hit

Source ([primary-spacex-tesla-claude-cutoff](https://electrek.co/2026/12/30/tesla-claude-access-spacex-grok-training/)): "Fred Lambert | Dec 30 2026 - 8:08 am PT … He couldn't get the merger done, but Tesla shareholders are getting the downside of it anyway."

```python
def check(ctx):
    return ctx.require('spacex', r'Fred Lambert \| Dec 30 2026', r'Tesla shareholders are getting the downside of it anyway')
```

### PASS · e26-xai-investment (number, Grok distillation)
> Claim: putting two billion dollars into xAI

Source ([primary-spacex-tesla-claude-cutoff](https://electrek.co/2026/12/30/tesla-claude-access-spacex-grok-training/)): "It invested $2 billion in xAI, the company behind Grok, in January."

```python
def check(ctx):
    return ctx.require('spacex', r'It invested \$2 billion in xAI, the company behind Grok, in January')
```

### PASS · e27-weekly-cap (number, Grok distillation)
> Claim: a two-hundred-dollar weekly cap

Source ([primary-spacex-tesla-claude-cutoff](https://electrek.co/2026/12/30/tesla-claude-access-spacex-grok-training/)): "In July, Tesla capped employee AI spending at $200 a week unless they get approval to go over."

```python
def check(ctx):
    return ctx.require('spacex', r'Tesla capped employee AI spending at \$200 a week unless they get approval to go over')
```

### PASS · e29-engineer-preference (comparison, Grok distillation)
> Claim: engineers prefer Claude

Source ([primary-spacex-tesla-claude-cutoff](https://electrek.co/2026/12/30/tesla-claude-access-spacex-grok-training/)): "Four people familiar with the matter said Tesla engineers mostly preferred Claude."

Note: Reported preference among Tesla engineers, not unanimity or a claim about engineers generally.

```python
def check(ctx):
    return ctx.require('spacex', r'Four people familiar with the matter said Tesla engineers mostly preferred Claude', note='Reported preference among Tesla engineers, not unanimity or a claim about engineers generally.')
```

### PASS · e30-neelesh-musk (attribution, Grok distillation)
> Claim: Neelesh's X summary reports Musk said he cut Anthropic off over data ownership and Tesla signed a long-term deal

Source ([x-gadi_neelesh](https://x.com/gadi_neelesh/status/2138594130121101567)): "@gadi_neelesh: 🚨 Anthropic is ending 2026 with arguably the messiest PR crisis in AI. … • Elon Musk disputed the account, saying: "They did not cut us off, I cut them off." … • He attributed the disagreement to data ownership and said Tesla subsequently signed a long-term agreement with Anthropic."

```python
def check(ctx):
    return ctx.require('gadi_neelesh', r'@gadi_neelesh:', r'Elon Musk disputed the account, saying: .They did not cut us off, I cut them off', r'He attributed the disagreement to data ownership and said Tesla subsequently signed a long-term agreement with Anthropic')
```

### PASS · e31-tesla-long-term-deal (attribution, Grok distillation)
> Claim: Tesla signed a long-term deal

Source ([x-gadi_neelesh](https://x.com/gadi_neelesh/status/2138594130121101567)): "• He attributed the disagreement to data ownership and said Tesla subsequently signed a long-term agreement with Anthropic."

Note: Supports the statement as attributed to Musk in the preceding clause, not independent confirmation.

```python
def check(ctx):
    return ctx.require('gadi_neelesh', r'said Tesla subsequently signed a long-term agreement with Anthropic', note='Supports the statement as attributed to Musk in the preceding clause, not independent confirmation.')
```

### PASS · e32-information-scoop (attribution, Grok distillation)
> Claim: commentators note The Information broke distillation months ago

Source ([x-houseofyogi](https://x.com/Houseofyogi/status/2138308094727799210)): "The Information broke the Claude distillation story nearly seven fucking months ago."

Note: One supplied commentator makes this claim; the original report is not supplied.

```python
def check(ctx):
    return ctx.require('houseofyogi', r'The Information broke the Claude distillation story nearly seven .*months ago', note='One supplied commentator makes this claim; the original report is not supplied.')
```

### PASS · e33-compute-announcements (qualifier, Grok distillation)
> Claim: no compute cuts are announced

Source ([x-houseofyogi](https://x.com/Houseofyogi/status/2138308094727799210)): "Neither company has announced any changes to their $120 billion compute agreements."

Note: Supports this as the commentator’s account, not a comprehensive search of announcements.

```python
def check(ctx):
    return ctx.require('houseofyogi', r'Neither company has announced any changes to their \$120 billion compute agreements', note='Supports this as the commentator’s account, not a comprehensive search of announcements.')
```

### PASS · e34-pirated-book-settlement (attribution, Grok distillation)
> Claim: Anthropic paid one point five billion dollars to settle pirated-book claims

Source ([x-ric_rtp](https://x.com/Ric_RTP/status/2138327815506334154)): "But Anthropic isn't walking in with clean hands either: … It paid $1.5 billion to settle claims that it trained Claude on pirated books, after a federal judge found it had downloaded more than 7 million books it "knew had been pirated.""

```python
def check(ctx):
    return ctx.require('ric_rtp', r'But Anthropic isn\x27t walking in with clean hands either', r'It paid \$1\.5 billion to settle claims that it trained Claude on pirated books')
```

### PASS · e35-settlement-amount (number, Grok distillation)
> Claim: one point five billion dollars to settle pirated-book claims

Source ([x-ric_rtp](https://x.com/Ric_RTP/status/2138327815506334154)): "It paid $1.5 billion to settle claims that it trained Claude on pirated books, after a federal judge found it had downloaded more than 7 million books it "knew had been pirated.""

```python
def check(ctx):
    return ctx.require('ric_rtp', r'paid \$1\.5 billion to settle claims that it trained Claude on pirated books')
```

### PASS · e36-google-disclosure (attribution, Gemini breach)
> Claim: Google's disclosure of the December twenty-fourth and twenty-fifth intrusion

Source ([primary-gemini-breach-fbi-amodei-security](https://www.theverge.com/tech/1063534/google-gemini-hydrogen-carbon-ai-code-theft-fbi)): "The attack took place on December 24th and 25th, according to a blog post published by Google yesterday, with the company reporting "a cyber intrusion into a standalone cloud testing environment hosting Gemini models." Google said that "copies of code" from its Gemini 4 Hydrogen and Gemini 4 Carbon models were obtained by the infiltrator by exploiting a vulnerability using Google employee credentials."

```python
def check(ctx):
    return ctx.require('gemini', r'The attack took place on December 24th and 25th, according to a blog post published by Google')
```

### PASS · e37-intrusion-dates (number, Gemini breach)
> Claim: December twenty-fourth and twenty-fifth intrusion

Source ([primary-gemini-breach-fbi-amodei-security](https://www.theverge.com/tech/1063534/google-gemini-hydrogen-carbon-ai-code-theft-fbi)): "The attack took place on December 24th and 25th, according to a blog post published by Google yesterday, with the company reporting "a cyber intrusion into a standalone cloud testing environment hosting Gemini models." Google said that "copies of code" from its Gemini 4 Hydrogen and Gemini 4 Carbon models were obtained by the infiltrator by exploiting a vulnerability using Google employee credentials."

```python
def check(ctx):
    return ctx.require('gemini', r'The attack took place on December 24th and 25th')
```

### PASS · e38-fbi-report-chain (attribution, Gemini breach)
> Claim: The Verge reports via the Financial Times that the FBI is investigating hackers

Source ([primary-gemini-breach-fbi-amodei-security](https://www.theverge.com/tech/1063534/google-gemini-hydrogen-carbon-ai-code-theft-fbi)): "The FBI is reportedly investigating the cyberattack against Google that enabled hackers to steal code from two recently released Gemini AI models. … Citing "a person familiar with the matter," the Financial Times reports that Google is working with the agency to resolve the incident, though the extent of what was stolen from the Gemini 4 Hydrogen and Carbon models remains unconfirmed."

```python
def check(ctx):
    return ctx.require('gemini', r'The FBI is reportedly investigating the cyberattack against Google', r'the Financial Times reports that Google is working with the agency to resolve the incident')
```

### PASS · e39-code-and-credentials (attribution, Gemini breach)
> Claim: hackers who used employee credentials to copy code from Gemini four Hydrogen and Gemini four Carbon

Source ([primary-gemini-breach-fbi-amodei-security](https://www.theverge.com/tech/1063534/google-gemini-hydrogen-carbon-ai-code-theft-fbi)): "The attack took place on December 24th and 25th, according to a blog post published by Google yesterday, with the company reporting "a cyber intrusion into a standalone cloud testing environment hosting Gemini models." Google said that "copies of code" from its Gemini 4 Hydrogen and Gemini 4 Carbon models were obtained by the infiltrator by exploiting a vulnerability using Google employee credentials."

```python
def check(ctx):
    return ctx.require('gemini', r'Google said that .copies of code. from its Gemini 4 Hydrogen and Gemini 4 Carbon models were obtained .*using Google employee credentials')
```

### PASS · e40-standalone-testing (qualifier, Gemini breach)
> Claim: in a standalone testing environment

Source ([primary-gemini-breach-fbi-amodei-security](https://www.theverge.com/tech/1063534/google-gemini-hydrogen-carbon-ai-code-theft-fbi)): "The attack took place on December 24th and 25th, according to a blog post published by Google yesterday, with the company reporting "a cyber intrusion into a standalone cloud testing environment hosting Gemini models." Google said that "copies of code" from its Gemini 4 Hydrogen and Gemini 4 Carbon models were obtained by the infiltrator by exploiting a vulnerability using Google employee credentials."

```python
def check(ctx):
    return ctx.require('gemini', r'a cyber intrusion into a standalone cloud testing environment hosting Gemini models')
```

### PASS · e41-material-sec-filing (attribution, Gemini breach)
> Claim: Google called the breach material in an SEC filing

Source ([primary-gemini-breach-fbi-amodei-security](https://www.theverge.com/tech/1063534/google-gemini-hydrogen-carbon-ai-code-theft-fbi)): "The company described the attack as "material cybersecurity incidents" in its SEC filing."

```python
def check(ctx):
    return ctx.require('gemini', r'The company described the attack as .material cybersecurity incidents. in its SEC filing')
```

### PASS · e42-weights-unconfirmed (qualifier, Gemini breach)
> Claim: without confirming whether weights were taken

Source ([primary-gemini-breach-fbi-amodei-security](https://www.theverge.com/tech/1063534/google-gemini-hydrogen-carbon-ai-code-theft-fbi)): "Citing "a person familiar with the matter," the Financial Times reports that Google is working with the agency to resolve the incident, though the extent of what was stolen from the Gemini 4 Hydrogen and Carbon models remains unconfirmed. … In the absence of detailed information on what was stolen, speculation has spread on X and Reddit that the hack could be as serious as the theft of Gemini model weights."

```python
def check(ctx):
    return ctx.require('gemini', r'extent of what was stolen from the Gemini 4 Hydrogen and Carbon models remains unconfirmed', r'speculation has spread on X and Reddit that the hack could be as serious as the theft of Gemini model weights')
```

### PASS · e43-online-speculation (attribution, Gemini breach)
> Claim: prompting online speculation

Source ([primary-gemini-breach-fbi-amodei-security](https://www.theverge.com/tech/1063534/google-gemini-hydrogen-carbon-ai-code-theft-fbi)): "In the absence of detailed information on what was stolen, speculation has spread on X and Reddit that the hack could be as serious as the theft of Gemini model weights."

```python
def check(ctx):
    return ctx.require('gemini', r'In the absence of detailed information on what was stolen, speculation has spread on X and Reddit')
```

### PASS · e44-amodei-role (attribution, Gemini breach)
> Claim: Anthropic chief executive Dario Amodei

Source ([x-darioamodei](https://x.com/DarioAmodei/status/2138418069097906601)): "@DarioAmodei: Anthropic is making security its top priority in the new year-we've been reallocating some of our best capabilities staff to security over the last few months (as I wrote in We Must Pace the Frontier, Part 2) and have made a lot of progress already. … AFFILIATION NOTE (scan): CEO of Anthropic; direct corporate policy statement, not independent analysis."

```python
def check(ctx):
    return ctx.require('darioamodei', r'@DarioAmodei:', r'AFFILIATION NOTE \(scan\): CEO of Anthropic')
```

### PASS · e45-amodei-no-compromise (attribution, Gemini breach)
> Claim: Dario Amodei posted on X that Anthropic avoided compromise

Source ([x-darioamodei](https://x.com/DarioAmodei/status/2138418069097906601)): "@DarioAmodei: Anthropic is making security its top priority in the new year-we've been reallocating some of our best capabilities staff to security over the last few months (as I wrote in We Must Pace the Frontier, Part 2) and have made a lot of progress already. … We have avoided being compromised by this week's attacks, but who resists an attack and who falls prey to one can involve a lot of luck, and we know that our security needs to get much, much stronger in the near future."

```python
def check(ctx):
    return ctx.require('darioamodei', r'@DarioAmodei:', r'We have avoided being compromised by this week\x27s attacks')
```

### PASS · e47-development-slowdown (qualifier, Gemini breach)
> Claim: even if it slows models

Source ([x-darioamodei](https://x.com/DarioAmodei/status/2138418069097906601)): "I believe the right response is to greatly ramp up our investment in security, even if it slows down model development."

Note: Refers to development pace, not inference speed.

```python
def check(ctx):
    return ctx.require('darioamodei', r'greatly ramp up our investment in security, even if it slows down model development', note='Refers to development pace, not inference speed.')
```

### PASS · e48-compute-legislation (attribution, Gemini breach)
> Claim: broadly backs legislation tying AI research compute to clear security milestones or standards

Source ([x-darioamodei](https://x.com/DarioAmodei/status/2138418069097906601)): "Anthropic is also broadly supportive of legislation which ties the amount of available AI R&D compute to clear security milestones or standards, as a way of incentivizing stronger security across the industry."

```python
def check(ctx):
    return ctx.require('darioamodei', r'Anthropic is also broadly supportive of legislation which ties the amount of available AI R&D compute to clear security milestones or standards')
```

### PASS · e50-lambert-attribution (attribution, Gemini breach)
> Claim: researcher Nathan Lambert noted that supply chains, recipes, and tacit knowledge remain harder to steal than weights

Source ([x-natolambert](https://x.com/natolambert/status/2138387031772328426)): "@natolambert: The advantage: building the supply chain, recipe, and tacit knowledge that is hard to steal in it's entirety. … AFFILIATION NOTE (scan): AI researcher (Allen Institute for AI); independent technical perspective. … Yes, model weights can be stolen today, but many of the details needed to build the next LLM well are hard to steal and incredibly valuable. https://t.co/yzfje9aeMl"

```python
def check(ctx):
    return ctx.require('natolambert', r'@natolambert:', r'AI researcher \(Allen Institute for AI\)', r'building the supply chain, recipe, and tacit knowledge that is hard to steal', r'model weights can be stolen today, but many of the details needed to build the next LLM well are hard to steal')
```

### PASS · e51-operational-knowledge (comparison, Gemini breach)
> Claim: supply chains, recipes, and tacit knowledge remain harder to steal than weights

Source ([x-natolambert](https://x.com/natolambert/status/2138387031772328426)): "@natolambert: The advantage: building the supply chain, recipe, and tacit knowledge that is hard to steal in it's entirety. … Yes, model weights can be stolen today, but many of the details needed to build the next LLM well are hard to steal and incredibly valuable. https://t.co/yzfje9aeMl"

Note: Lambert’s qualitative contrast, not a measured finding.

```python
def check(ctx):
    return ctx.require('natolambert', r'building the supply chain, recipe, and tacit knowledge that is hard to steal', r'model weights can be stolen today, but many of the details needed to build the next LLM well are hard to steal', note='Lambert’s qualitative contrast, not a measured finding.')
```

### PASS · e53-fateev-critique (attribution, Gemini breach)
> Claim: Commentator Alexey Fateev accused him of reversing his recent opposition to compute caps right after a rival's hack to lock out startups and open-weight labs

Source ([x-superalesha](https://x.com/superalesha/status/2138432482727116916)): "@superalesha: This is disgusting … Third, this is an about face from just 30 days ago where in Part 2 of his essay he argued AGAINST hard compute caps. … But now that Google DeepMind gets hacked, he is suddenly willing to weaponize Congress against everyone … And therefore small labs, startups, and open weights models will be doomed … You just want the government to ban everyone else from competing with Anthropic"

Note: Accusation, not verified intent or policy effect.

```python
def check(ctx):
    return ctx.require('superalesha', r'@superalesha:', r'about face from just 30 days ago', r'argued AGAINST hard compute caps', r'now that Google DeepMind gets hacked', r'small labs, startups, and open weights models will be doomed', r'ban everyone else from competing with Anthropic', note='Accusation, not verified intent or policy effect.')
```

### PASS · e54-after-rival-hack (qualifier, Gemini breach)
> Claim: right after a rival's hack

Source ([x-superalesha](https://x.com/superalesha/status/2138432482727116916)): "First: he could not even wait 48 hours after this week's hacks to beg Washington for government COMPUTE CAPS and more power! … But now that Google DeepMind gets hacked, he is suddenly willing to weaponize Congress against everyone"

Note: Supports the timing as alleged by Fateev.

```python
def check(ctx):
    return ctx.require('superalesha', r'could not even wait 48 hours after this week\x27s hacks', r'now that Google DeepMind gets hacked', note='Supports the timing as alleged by Fateev.')
```

### PASS · e55-fateev-examples (attribution, Gemini breach)
> Claim: citing Anthropic's April Claude Code npm leak and desktop fingerprinting

Source ([x-superalesha](https://x.com/superalesha/status/2138432482727116916)): "I am just going to leave this here: Anthropic was caught shipping hidden user fingerprinters in Claude Desktop and iOS apps this week. … And before that they leaked 512,000 lines of Claude Code on npm in April and had a $1.5 billion settlement with authors over the 482,460 pirated books they used to train their models (the largest copyright settlement in history)"

```python
def check(ctx):
    return ctx.require('superalesha', r'hidden user fingerprinters in Claude Desktop', r'leaked 512,000 lines of Claude Code on npm in April')
```

### PASS · e57-unverified-x (qualifier, Gemini breach)
> Claim: Unverified X posts

Source ([x-liolio67671](https://x.com/liolio67671/status/2138311512636977350)): "AFFILIATION NOTE (scan): Unverified rumor/speculation on X; presented strictly as discourse context, not fact."

Note: Supports the qualifier for this post; does not establish multiple posts.

```python
def check(ctx):
    return ctx.require('liolio67671', r'Unverified rumor/speculation on X; presented strictly as discourse context, not fact', note='Supports the qualifier for this post; does not establish multiple posts.')
```

### PASS · e58-no-direct-evidence (qualifier, Gemini breach)
> Claim: without direct evidence

Source ([x-liolio67671](https://x.com/liolio67671/status/2138311512636977350)): "@liolio67671: I have a theory nobody wants to say out loud: Anthropic stole Gemini 4. … But just one question: did that unlucky Google employee have Claude Desktop on their computer or not? … AFFILIATION NOTE (scan): Unverified rumor/speculation on X; presented strictly as discourse context, not fact."

Note: The supplied post asserts a theory and asks a question rather than documenting a connection.

```python
def check(ctx):
    return ctx.require('liolio67671', r'I have a theory nobody wants to say out loud', r'did that unlucky Google employee have Claude Desktop on their computer or not', r'presented strictly as discourse context, not fact', note='The supplied post asserts a theory and asks a question rather than documenting a connection.')
```

### PASS · e61-boswell-filing (attribution, Claude telemetry)
> Claim: A proposed fifty-six-page federal class action lawsuit, Boswell versus Anthropic, was filed in Northern California on December thirtieth over Claude Desktop tracking

Source ([primary-anthropic-privacy-lawsuit-sift](https://www.hallattorneys.com/dockets/anthropic)): "Anthropic Claude Desktop Privacy Class Action Complaint (N.D. … N.D. Cal. · No. 3:26-cv-17205 · ECF No. 1 · Filed December 30, 2026 … Boswell v. Anthropic, PBC · 56 pages … The complaint contains allegations only; no findings have been made and no class has been certified."

```python
def check(ctx):
    return ctx.require('anthropic', r'Anthropic Claude Desktop Privacy Class Action Complaint', r'N\.D\. Cal\. · No\. 3:26-cv-17205 · ECF No\. 1 · Filed December 30, 2026', r'Boswell v\. Anthropic, PBC · 56 pages', r'no class has been certified')
```

### PASS · e62-complaint-pages (number, Claude telemetry)
> Claim: fifty-six-page federal class action lawsuit

Source ([primary-anthropic-privacy-lawsuit-sift](https://www.hallattorneys.com/dockets/anthropic)): "Boswell v. Anthropic, PBC · 56 pages … Anthropic Claude Desktop Privacy Class Action Complaint (N.D. … 3:26-cv-17205) | Hall Attorneys"

```python
def check(ctx):
    return ctx.require('anthropic', r'Boswell v\. Anthropic, PBC · 56 pages', r'Claude Desktop Privacy Class Action Complaint', r'3:26-cv-17205')
```

### PASS · e63-filing-date (number, Claude telemetry)
> Claim: on December thirtieth

Source ([primary-anthropic-privacy-lawsuit-sift](https://www.hallattorneys.com/dockets/anthropic)): "1 · Filed December 30, 2026"

```python
def check(ctx):
    return ctx.require('anthropic', r'Filed December 30, 2026')
```

### PASS · e64-allegations-only (qualifier, Claude telemetry)
> Claim: its claims remain unproven allegations

Source ([primary-anthropic-privacy-lawsuit-sift](https://www.hallattorneys.com/dockets/anthropic)): "The complaint contains allegations only; no findings have been made and no class has been certified."

```python
def check(ctx):
    return ctx.require('anthropic', r'The complaint contains allegations only; no findings have been made')
```

### PASS · e65-no-certified-class (qualifier, Claude telemetry)
> Claim: no class certified

Source ([primary-anthropic-privacy-lawsuit-sift](https://www.hallattorneys.com/dockets/anthropic)): "The complaint contains allegations only; no findings have been made and no class has been certified."

```python
def check(ctx):
    return ctx.require('anthropic', r'no class has been certified')
```

### PASS · e66-bellamy-published-cache (attribution, Claude telemetry)
> Claim: developer David Bellamy published raw macOS Claude Desktop cache files on GitHub

Source ([primary-anthropic-privacy-lawsuit-sift-1](https://github.com/DavidBellamy/claude-sift-beacon-evidence)): "GitHub - DavidBellamy/claude-sift-beacon-evidence · GitHub … Unedited Chromium Simple Cache (*_0) files extracted from macOS Claude Desktop (~/Library/Application Support/Claude/Cache/Cache_Data) showing third-party fraud tracker Sift Science loaded via CNAME cloaking (s-cdn.anthropic.com → b-0.hexagon-cdn.com) and receiving plaintext private chat titles alongside account UUIDs and device fingerprints."

```python
def check(ctx):
    return ctx.require('anthropic2', r'GitHub - DavidBellamy/claude-sift-beacon-evidence', r'Unedited Chromium Simple Cache .*files extracted from macOS Claude Desktop')
```

### PASS · e67-sift-cname (attribution, Claude telemetry)
> Claim: allegedly showing third-party fraud vendor Sift Science loaded behind Anthropic's subdomain via CNAME cloaking

Source ([primary-anthropic-privacy-lawsuit-sift-1](https://github.com/DavidBellamy/claude-sift-beacon-evidence)): "Unedited Chromium Simple Cache (*_0) files extracted from macOS Claude Desktop (~/Library/Application Support/Claude/Cache/Cache_Data) showing third-party fraud tracker Sift Science loaded via CNAME cloaking (s-cdn.anthropic.com → b-0.hexagon-cdn.com) and receiving plaintext private chat titles alongside account UUIDs and device fingerprints."

Note: Repository author’s account, not independent verification.

```python
def check(ctx):
    return ctx.require('anthropic2', r'third-party fraud tracker Sift Science loaded via CNAME cloaking \(s-cdn\.anthropic\.com', note='Repository author’s account, not independent verification.')
```

### PASS · e68-september-beacon (attribution, Claude telemetry)
> Claim: A September beacon sample allegedly sent plaintext private chat titles

Source ([primary-anthropic-privacy-lawsuit-sift-1](https://github.com/DavidBellamy/claude-sift-beacon-evidence)): "Raw HTTP/1.1 200 beacon response (2026-09-11 20:46:34 GMT) from https://s-cdn.anthropic.com/images/497750.gif carrying t=B12%20and%20pins%20and%20needles%20relief%20-%20Claude, /chat/<uuid>, account/session IDs (ui, uu, S), ~75 fingerprint params, 1×1 GIF89a body, and embedded Sift Science, Inc. … Context: Anthropic lists Sift on its public Subprocessor List for "Fraud and abuse detection." What these raw files demonstrate is (1) first-party CNAME cloaking behind s-cdn.anthropic.com, and (2) that Sift's default page-view beacon received plaintext private conversation titles (including a personal health query) tied directly to a Claude account UUID, chat URL, and ~75 hardware/browser fingerprint parameters."

```python
def check(ctx):
    return ctx.require('anthropic2', r'beacon response \(2026-09-11', r'beacon received plaintext private conversation titles')
```

### PASS · e69-health-query (qualifier, Claude telemetry)
> Claim: including a personal query about vitamin B twelve and pins and needles

Source ([primary-anthropic-privacy-lawsuit-sift-1](https://github.com/DavidBellamy/claude-sift-beacon-evidence)): "Context: Anthropic lists Sift on its public Subprocessor List for "Fraud and abuse detection." What these raw files demonstrate is (1) first-party CNAME cloaking behind s-cdn.anthropic.com, and (2) that Sift's default page-view beacon received plaintext private conversation titles (including a personal health query) tied directly to a Claude account UUID, chat URL, and ~75 hardware/browser fingerprint parameters. … Raw HTTP/1.1 200 beacon response (2026-09-11 20:46:34 GMT) from https://s-cdn.anthropic.com/images/497750.gif carrying t=B12%20and%20pins%20and%20needles%20relief%20-%20Claude, /chat/<uuid>, account/session IDs (ui, uu, S), ~75 fingerprint params, 1×1 GIF89a body, and embedded Sift Science, Inc."

```python
def check(ctx):
    return ctx.require('anthropic2', r'including a personal health query', r'B12%20and%20pins%20and%20needles%20relief')
```

### PASS · e70-ids-and-fingerprints (qualifier, Claude telemetry)
> Claim: alongside account identifiers and roughly seventy-five fingerprint parameters

Source ([primary-anthropic-privacy-lawsuit-sift-1](https://github.com/DavidBellamy/claude-sift-beacon-evidence)): "Context: Anthropic lists Sift on its public Subprocessor List for "Fraud and abuse detection." What these raw files demonstrate is (1) first-party CNAME cloaking behind s-cdn.anthropic.com, and (2) that Sift's default page-view beacon received plaintext private conversation titles (including a personal health query) tied directly to a Claude account UUID, chat URL, and ~75 hardware/browser fingerprint parameters."

```python
def check(ctx):
    return ctx.require('anthropic2', r'tied directly to a Claude account UUID, chat URL, and ~75 hardware/browser fingerprint parameters')
```

### PASS · e71-parameter-count (number, Claude telemetry)
> Claim: roughly seventy-five fingerprint parameters

Source ([primary-anthropic-privacy-lawsuit-sift-1](https://github.com/DavidBellamy/claude-sift-beacon-evidence)): "Context: Anthropic lists Sift on its public Subprocessor List for "Fraud and abuse detection." What these raw files demonstrate is (1) first-party CNAME cloaking behind s-cdn.anthropic.com, and (2) that Sift's default page-view beacon received plaintext private conversation titles (including a personal health query) tied directly to a Claude account UUID, chat URL, and ~75 hardware/browser fingerprint parameters."

```python
def check(ctx):
    return ctx.require('anthropic2', r'~75 (?:hardware/browser fingerprint parameters|fingerprint params)')
```

### PASS · e72-body-absent (attribution, Claude telemetry)
> Claim: Bellamy notes message body text was absent

Source ([primary-anthropic-privacy-lawsuit-sift-1](https://github.com/DavidBellamy/claude-sift-beacon-evidence)): "GitHub - DavidBellamy/claude-sift-beacon-evidence · GitHub … Message body text was not in this beacon."

Note: Limited to the sample beacon.

```python
def check(ctx):
    return ctx.require('anthropic2', r'GitHub - DavidBellamy/claude-sift-beacon-evidence', r'Message body text was not in this beacon', note='Limited to the sample beacon.')
```

### PASS · e73-independent-verification (attribution, Claude telemetry)
> Claim: commentators stress independent verification is still needed

Source ([x-gadi_neelesh](https://x.com/gadi_neelesh/status/2138594130121101567)): "• The findings require independent verification, but the published sample dates back to September."

Note: One supplied commentator explicitly says this; the scan separately notes the material has not been independently verified.

```python
def check(ctx):
    return ctx.require('gadi_neelesh', r'The findings require independent verification', note='One supplied commentator explicitly says this; the scan separately notes the material has not been independently verified.')
```

### PASS · e74-gott-switch (attribution, Claude telemetry)
> Claim: Paying user Layton Gott also drew attention leaving Claude for OpenAI and Google over telemetry, strict guardrails, and research limits

Source ([x-layton_gott](https://x.com/Layton_Gott/status/2138324506456273399)): "AFFILIATION NOTE (scan): Paying Claude user announcing churn; personal experience. … @Layton_Gott: i'm very excited to announce i've finally left Anthropic for good... … obviously they still have great models now but the "guardrails" they've put in place have gotten absolutely unbearable. … between the whole spyware situation, intentionally weakening responses without telling users and everything they've done recently to restrict AI research, i genuinely cannot stand this company anymore. … as far as what i'm switching to, i just upgraded my $100 OpenAI plan to the $200 plan. … i also have about 2 months left of Google's $20 plan at $5/month. once that's over i plan on upgrading to the $100 Google plan and dropping back down to the $100 OpenAI plan."

Note: Supports the departure and stated reasons; does not measure public attention.

```python
def check(ctx):
    return ctx.require('layton_gott', r'Paying Claude user announcing churn', r'finally left Anthropic for good', r'guardrails.*absolutely unbearable', r'between the whole spyware situation.*restrict AI research', r'upgraded my \$100 OpenAI plan to the \$200 plan', r'Google\x27s \$20 plan', note='Supports the departure and stated reasons; does not measure public attention.')
```

### PASS · e75-internal-exemption (qualifier, Claude telemetry)
> Claim: while internal models stay exempt

Source ([x-layton_gott](https://x.com/Layton_Gott/status/2138324506456273399)): "especially considering they've already admitted to intentionally limiting those capabilities in their publicly released models while exempting their own internal research models."

Note: Attributed to Gott and scoped to research capabilities, not all rules.

```python
def check(ctx):
    return ctx.require('layton_gott', r'intentionally limiting those capabilities in their publicly released models while exempting their own internal research models', note='Attributed to Gott and scoped to research capabilities, not all rules.')
```

### PASS · e77-sift-subprocessor (attribution, Claude telemetry)
> Claim: Sift Science is listed on its public Subprocessor List for fraud detection

Source ([primary-anthropic-privacy-lawsuit-sift-1](https://github.com/DavidBellamy/claude-sift-beacon-evidence)): "Context: Anthropic lists Sift on its public Subprocessor List for "Fraud and abuse detection." What these raw files demonstrate is (1) first-party CNAME cloaking behind s-cdn.anthropic.com, and (2) that Sift's default page-view beacon received plaintext private conversation titles (including a personal health query) tied directly to a Claude account UUID, chat URL, and ~75 hardware/browser fingerprint parameters."

Note: Reported by the repository author; the list itself is not supplied.

```python
def check(ctx):
    return ctx.require('anthropic2', r'Anthropic lists Sift on its public Subprocessor List for .Fraud and abuse detection', note='Reported by the repository author; the list itself is not supplied.')
```

### PASS · e82-ramp-date (number, Ramp audit)
> Claim: December twenty-first Ramp Economics Lab audit

Source ([primary-ramp-deepseek-security-audit](https://ramp.com/data/open-source-models-for-enterprise-cybersecurity)): "Back to Ramp Economics Lab … December 21, 2026 … We gave three models $1,000 each to scan one of Ramp's critical infrastructure code repositories."

```python
def check(ctx):
    return ctx.require('ramp', r'Back to Ramp Economics Lab', r'December 21, 2026', r'We gave three models \$1,000 each to scan')
```

### PASS · e85-budget-per-model (number, Ramp audit)
> Claim: each model one thousand dollars

Source ([primary-ramp-deepseek-security-audit](https://ramp.com/data/open-source-models-for-enterprise-cybersecurity)): "We gave three models $1,000 each to scan one of Ramp's critical infrastructure code repositories."

```python
def check(ctx):
    return ctx.require('ramp', r'We gave three models \$1,000 each')
```

### PASS · e87-potential-flaw-ratio (number, Ramp audit)
> Claim: three times as many potential flaws

Source ([primary-ramp-deepseek-security-audit](https://ramp.com/data/open-source-models-for-enterprise-cybersecurity)): "DeepSeek identified 3 times as many potential vulnerabilities."

```python
def check(ctx):
    return ctx.require('ramp', r'DeepSeek identified 3 times as many potential vulnerabilities')
```

### PASS · e88-high-severity-count (comparison, Ramp audit)
> Claim: more high-severity issues

Source ([primary-ramp-deepseek-security-audit](https://ramp.com/data/open-source-models-for-enterprise-cybersecurity)): "DeepSeek also found more high-severity vulnerabilities."

```python
def check(ctx):
    return ctx.require('ramp', r'DeepSeek also found more high-severity vulnerabilities')
```

### PASS · e90-polymarket-breakdown (attribution, Ramp audit)
> Claim: Polymarket Money broke down as thirty-four flaws for DeepSeek versus ten for OpenAI and eight for Anthropic

Source ([x-polymarketmoney](https://x.com/PolymarketMoney/status/2138277174163726759)): "@PolymarketMoney: BREAKING: DeepSeek finds 34 security flaws in a $1,000 test, compared with 10 for OpenAI and 8 for Anthropic."

Note: Aggregator’s figures; not independently verified counts.

```python
def check(ctx):
    return ctx.require('polymarketmoney', r'@PolymarketMoney: BREAKING: DeepSeek finds 34 security flaws in a \$1,000 test, compared with 10 for OpenAI and 8 for Anthropic', note='Aggregator’s figures; not independently verified counts.')
```

### PASS · e91-exact-flaw-counts (number, Ramp audit)
> Claim: thirty-four flaws for DeepSeek versus ten for OpenAI and eight for Anthropic

Source ([x-polymarketmoney](https://x.com/PolymarketMoney/status/2138277174163726759)): "@PolymarketMoney: BREAKING: DeepSeek finds 34 security flaws in a $1,000 test, compared with 10 for OpenAI and 8 for Anthropic."

Note: Matches the X post, not a count established by the supplied Ramp article.

```python
def check(ctx):
    return ctx.require('polymarketmoney', r'DeepSeek finds 34 security flaws in a \$1,000 test, compared with 10 for OpenAI and 8 for Anthropic', note='Matches the X post, not a count established by the supplied Ramp article.')
```

### PASS · e92-price-ceiling (attribution, Ramp audit)
> Claim: Ramp argues cheap open-weight models put a ceiling on what frontier labs can charge for cybersecurity

Source ([primary-ramp-deepseek-security-audit](https://ramp.com/data/open-source-models-for-enterprise-cybersecurity)): "Cost-sensitive businesses can switch to open-source models for many tasks, including cybersecurity. … Most firms will continue to use frontier models, but open-source models will function as an effective cap on what frontier model companies can charge."

```python
def check(ctx):
    return ctx.require('ramp', r'Cost-sensitive businesses can switch to open-source models for many tasks, including cybersecurity', r'open-source models will function as an effective cap on what frontier model companies can charge')
```

### PASS · e93-omitted-caveats (comparison, Ramp audit)
> Claim: Ramp's report includes caveats omitted on X

Source ([primary-ramp-deepseek-security-audit](https://ramp.com/data/open-source-models-for-enterprise-cybersecurity)): "This setup comes with additional costs and technical overhead and may not work for everyone."

Note: Deployment overhead is in the report, not in the cited X post.

```python
def check(ctx):
    q = ctx.find('ramp', r'This setup comes with additional costs and technical overhead and may not work for everyone')
    if q and ctx.find('polymarketmoney', r'omits Ramp\x27s caveats about U\.S\.-hosted deployment overhead') and ctx.absent('polymarketmoney', r'^(?!AFFILIATION NOTE).*?(?:technical overhead|additional costs|with limitations on the tools)'):
        return ctx.ok('ramp', q, 'Deployment overhead is in the report, not in the cited X post.')
    return ctx.need('ramp', q, 'Could not establish the omission for the cited post.')
```

### PASS · e95-misalignment-risk (qualifier, Ramp audit)
> Claim: open models carry misalignment risks

Source ([primary-ramp-deepseek-security-audit](https://ramp.com/data/open-source-models-for-enterprise-cybersecurity)): "Still, firms should note that open-source models come with other risks, including misalignment and odd behavior."

```python
def check(ctx):
    return ctx.require('ramp', r'open-source models come with other risks, including misalignment and odd behavior')
```

### PASS · e96-us-hosting (attribution, Ramp audit)
> Claim: Ramp ran DeepSeek on United States hosted servers with restricted tools

Source ([primary-ramp-deepseek-security-audit](https://ramp.com/data/open-source-models-for-enterprise-cybersecurity)): "We used a version of DeepSeek hosted entirely on servers in the U.S., with limitations on the tools available to the model."

```python
def check(ctx):
    return ctx.require('ramp', r'We used a version of DeepSeek hosted entirely on servers in the U\.S\., with limitations on the tools available to the model')
```

### PASS · e97-tool-limitations (qualifier, Ramp audit)
> Claim: with restricted tools

Source ([primary-ramp-deepseek-security-audit](https://ramp.com/data/open-source-models-for-enterprise-cybersecurity)): "We used a version of DeepSeek hosted entirely on servers in the U.S., with limitations on the tools available to the model."

```python
def check(ctx):
    return ctx.require('ramp', r'with limitations on the tools available to the model')
```

### PASS · e98-deployment-overhead (qualifier, Ramp audit)
> Claim: adding technical overhead that may not suit every organization

Source ([primary-ramp-deepseek-security-audit](https://ramp.com/data/open-source-models-for-enterprise-cybersecurity)): "This setup comes with additional costs and technical overhead and may not work for everyone."

```python
def check(ctx):
    return ctx.require('ramp', r'This setup comes with additional costs and technical overhead and may not work for everyone')
```

### PASS · oe1-secondary-reporting (objection, Grok distillation)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-31/audit/sources/2026-12-31/scan-framing.txt)): "framing (Electrek): Secondary reporting (Electrek summarizing The New York Times) citing current and former employees; SpaceX, Tesla, and Anthropic declined comment or did not respond."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Secondary reporting \(Electrek summarizing The New York Times\)')
    r = r'(?:Electrek.{0,80}(?:summari[sz]|cover|cit|via|report).{0,45}(?:New York Times|NYT)|(?:New York Times|NYT).{0,90}(?:covered|summari[sz]ed|reported) by Electrek)'
    return ctx.ok('framing', q) if ctx.art_has(r) else ctx.fail('framing', q, 'Identify Electrek as secondary to the Times.')
```

### PASS · oe10-user-published-cache (objection, Claude telemetry)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-31/audit/sources/2026-12-31/scan-framing.txt)): "framing (GitHub (DavidBellamy)): User-published GitHub repository of extracted macOS Chromium Simple Cache files; not independently verified."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'User-published GitHub repository of extracted macOS Chromium Simple Cache files')
    r = r'(?:Bellamy|developer|user).{0,80}(?:published|posted|uploaded).{0,90}(?:cache|GitHub)|user-published GitHub'
    return ctx.ok('framing', q) if ctx.art_has(r) else ctx.fail('framing', q, 'Identify the cache evidence as user-published.')
```

### PASS · oe11-cache-not-verified (objection, Claude telemetry)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-31/audit/sources/2026-12-31/scan-framing.txt)): "framing (GitHub (DavidBellamy)): User-published GitHub repository of extracted macOS Chromium Simple Cache files; not independently verified."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'not independently verified')
    r = r'(?:Bellamy|Sift|cache|beacon|telemetry).{0,220}(?:not independently verified|independent verification is still needed|requires? independent verification)'
    return ctx.ok('framing', q) if ctx.art_has(r) else ctx.fail('framing', q, 'State that the cache interpretation has not been independently verified.')
```

### PASS · oe13-single-repository (objection, Ramp audit)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-31/audit/sources/2026-12-31/scan-framing.txt)): "framing (Ramp Economics Lab): Company-reported internal benchmark by Ramp (CISO Eli Block and Lead Economist Ara Kharazian) on one critical infrastructure repository; not independent replication."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'on one critical infrastructure repository')
    r = r'\b(?:one|a single|a) (?:of Ramp.s )?critical (?:infrastructure )?(?:code )?repositor(?:y|ies)\b'
    return ctx.ok('framing', q) if ctx.art_has(r) else ctx.fail('framing', q, 'State that the test used one critical repository.')
```

### PASS · oe4-google-company-disclosure (objection, Gemini breach)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-31/audit/sources/2026-12-31/scan-framing.txt)): "framing (The Verge): The Verge summarizing Google's disclosure blog and SEC filing alongside Financial Times reporting on an FBI investigation; extent of stolen code remains unconfirmed."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'The Verge summarizing Google\x27s disclosure blog and SEC filing')
    r = r'(?:Google(?:.s)?\b.{0,100}(?:disclosure|blog|said|reported)|company.reported.{0,50}(?:Google|Gemini))'
    return ctx.ok('framing', q) if ctx.art_has(r) and ctx.art_has(r'\bSEC filing\b') else ctx.fail('framing', q, 'Identify Google’s company disclosure and SEC filing as sources.')
```

### PASS · oe5-fbi-secondary-report (objection, Gemini breach)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-31/audit/sources/2026-12-31/scan-framing.txt)): "framing (The Verge): The Verge summarizing Google's disclosure blog and SEC filing alongside Financial Times reporting on an FBI investigation; extent of stolen code remains unconfirmed."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Financial Times reporting on an FBI investigation')
    r = r'(?:The Verge.{0,100}Financial Times|Financial Times.{0,100}The Verge).{0,120}FBI|FBI.{0,120}(?:The Verge.{0,100}Financial Times|Financial Times.{0,100}The Verge)'
    return ctx.ok('framing', q) if ctx.art_has(r) else ctx.fail('framing', q, 'Attribute the reported FBI investigation to the Verge/Financial Times reporting chain.')
```

### PASS · oe6-breach-extent-unconfirmed (objection, Gemini breach)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-31/audit/sources/2026-12-31/scan-framing.txt)): "framing (The Verge): The Verge summarizing Google's disclosure blog and SEC filing alongside Financial Times reporting on an FBI investigation; extent of stolen code remains unconfirmed."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'extent of stolen code remains unconfirmed')
    r = r'(?:(?:extent|scope|what was (?:taken|stolen)|(?:model )?weights).{0,75}(?:unconfirmed|unclear|unknown|not confirmed)|(?:without confirming|has not confirmed|hasn.t confirmed) whether (?:model )?weights were (?:taken|stolen))'
    return ctx.ok('framing', q) if ctx.art_has(r) else ctx.fail('framing', q, 'Make clear the extent of theft or whether weights were taken remains unconfirmed.')
```

### PASS · oe8-proposed-class (objection, Claude telemetry)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-31/audit/sources/2026-12-31/scan-framing.txt)): "framing (Hall Attorneys): Law firm docket page for a proposed class action; complaint contains allegations only with no judicial findings."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'proposed class action')
    r = r'proposed[^.!?]{0,75}class action|putative class action|no class (?:has been |was )?certified'
    return ctx.ok('framing', q) if ctx.art_has(r) else ctx.fail('framing', q, 'Say the class action is proposed or that no class is certified.')
```

### PASS · oe9-allegations-no-findings (objection, Claude telemetry)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-31/audit/sources/2026-12-31/scan-framing.txt)): "framing (Hall Attorneys): Law firm docket page for a proposed class action; complaint contains allegations only with no judicial findings."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'complaint contains allegations only with no judicial findings')
    r = r'unproven allegations|allegations only|no (?:judicial )?findings|allegations.{0,60}not (?:established|proven)'
    return ctx.ok('framing', q) if ctx.art_has(r) else ctx.fail('framing', q, 'Identify complaint claims as unproven allegations, not findings.')
```

## takeaways

### FAIL · ot2-employee-sourcing (objection, Claude access)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-31/audit/sources/2026-12-31/scan-framing.txt)): "framing (Electrek): Secondary reporting (Electrek summarizing The New York Times) citing current and former employees; SpaceX, Tesla, and Anthropic declined comment or did not respond."

Note: Disclose the Times’ current and former employee sourcing.

```python
def check(ctx):
    q = ctx.find('framing', r'citing current and former employees')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:citing|based on|spoke (?:with|to)|according to) current and former (?:employees|staff)') else ctx.fail('framing', q, 'Disclose the Times’ current and former employee sourcing.')
```

### FAIL · ot3-company-nonresponse (objection, Claude access)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-31/audit/sources/2026-12-31/scan-framing.txt)): "framing (Electrek): Secondary reporting (Electrek summarizing The New York Times) citing current and former employees; SpaceX, Tesla, and Anthropic declined comment or did not respond."

Note: Carry the three companies’ comment status on the Times report.

```python
def check(ctx):
    q = ctx.find('framing', r'SpaceX, Tesla, and Anthropic declined comment or did not respond')
    r = r'(?:SpaceX and Tesla (?:did not|didn.t|never) respond.{0,100}Anthropic declined (?:to comment|comment)|SpaceX,? Tesla,? and Anthropic (?:declined (?:to )?comment or did not respond|did not comment|didn.t comment))'
    return ctx.ok('framing', q) if ctx.art_has(r) else ctx.fail('framing', q, 'Carry the three companies’ comment status on the Times report.')
```

### FAIL · ot4-google-company-disclosure (objection, Gemini code breach)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-31/audit/sources/2026-12-31/scan-framing.txt)): "framing (The Verge): The Verge summarizing Google's disclosure blog and SEC filing alongside Financial Times reporting on an FBI investigation; extent of stolen code remains unconfirmed."

Note: Identify Google’s company disclosure and SEC filing as sources.

```python
def check(ctx):
    q = ctx.find('framing', r'The Verge summarizing Google\x27s disclosure blog and SEC filing')
    r = r'(?:Google(?:.s)?\b.{0,100}(?:disclosure|blog|said|reported)|company.reported.{0,50}(?:Google|Gemini))'
    return ctx.ok('framing', q) if ctx.art_has(r) and ctx.art_has(r'\bSEC filing\b') else ctx.fail('framing', q, 'Identify Google’s company disclosure and SEC filing as sources.')
```

### NEEDS-HUMAN · t02-times-cutoff (attribution, Claude access)
> Claim: A New York Times report covered by Electrek says SpaceX disabled Claude for SpaceX and Tesla

Note: no source sentence matches /SpaceX then shut off access for its own employees, and Tesla’s employees lost it too/. 

```python
def check(ctx):
    return ctx.require('spacex', r'according to a new report from The New York Times', r'SpaceX then shut off access for its own employees, and Tesla’s employees lost it too', r'Tesla lost Claude AI for days after SpaceX used it to train Grok: report \| Electrek')
```

### NEEDS-HUMAN · t03-november-cutoff (attribution, Claude access)
> Claim: SpaceX disabled Claude for SpaceX and Tesla in November

Note: no source sentence matches /SpaceX then shut off access for its own employees, and Tesla’s employees lost it too/. 

```python
def check(ctx):
    return ctx.require('spacex', r'SpaceX then shut off access for its own employees, and Tesla’s employees lost it too', r'The access was cut in November')
```

### NEEDS-HUMAN · t04-alleged-distillation (qualifier, Claude access)
> Claim: over alleged Grok distillation

Note: no source sentence matches /The Times reports, citing current and former employees, that SpaceX used Anthropic’s models to improve Grok/. 

```python
def check(ctx):
    return ctx.require('spacex', r'The Times reports, citing current and former employees, that SpaceX used Anthropic’s models to improve Grok', r'Training one AI model on another’s answers is called distillation', r'Anthropic’s leaders complained to SpaceX', r'SpaceX then shut off access')
```

### NEEDS-HUMAN · t12-weights-not-confirmed (qualifier, Gemini code breach)
> Claim: Google has not confirmed whether model weights were taken

Note: no source sentence matches /Google didn’t respond to The Verge’s request for comment on exactly what was taken/. 

```python
def check(ctx):
    return ctx.require('gemini', r'extent of what was stolen from the Gemini 4 Hydrogen and Carbon models remains unconfirmed', r'speculation has spread on X and Reddit that the hack could be as serious as the theft of Gemini model weights', r'Google didn’t respond to The Verge’s request for comment on exactly what was taken')
```

### PASS · ot1-secondary-reporting (objection, Claude access)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-31/audit/sources/2026-12-31/scan-framing.txt)): "framing (Electrek): Secondary reporting (Electrek summarizing The New York Times) citing current and former employees; SpaceX, Tesla, and Anthropic declined comment or did not respond."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Secondary reporting \(Electrek summarizing The New York Times\)')
    r = r'(?:Electrek.{0,80}(?:summari[sz]|cover|cit|via|report).{0,45}(?:New York Times|NYT)|(?:New York Times|NYT).{0,90}(?:covered|summari[sz]ed|reported) by Electrek)'
    return ctx.ok('framing', q) if ctx.art_has(r) else ctx.fail('framing', q, 'Identify Electrek as secondary to the Times.')
```

### PASS · ot5-fbi-secondary-report (objection, Gemini code breach)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-31/audit/sources/2026-12-31/scan-framing.txt)): "framing (The Verge): The Verge summarizing Google's disclosure blog and SEC filing alongside Financial Times reporting on an FBI investigation; extent of stolen code remains unconfirmed."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Financial Times reporting on an FBI investigation')
    r = r'(?:The Verge.{0,100}Financial Times|Financial Times.{0,100}The Verge).{0,120}FBI|FBI.{0,120}(?:The Verge.{0,100}Financial Times|Financial Times.{0,100}The Verge)'
    return ctx.ok('framing', q) if ctx.art_has(r) else ctx.fail('framing', q, 'Attribute the reported FBI investigation to the Verge/Financial Times reporting chain.')
```

### PASS · ot6-breach-extent-unconfirmed (objection, Gemini code breach)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-31/audit/sources/2026-12-31/scan-framing.txt)): "framing (The Verge): The Verge summarizing Google's disclosure blog and SEC filing alongside Financial Times reporting on an FBI investigation; extent of stolen code remains unconfirmed."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'extent of stolen code remains unconfirmed')
    r = r'(?:(?:extent|scope|what was (?:taken|stolen)|(?:model )?weights).{0,75}(?:unconfirmed|unclear|unknown|not confirmed)|(?:without confirming|has not confirmed|hasn.t confirmed) whether (?:model )?weights were (?:taken|stolen))'
    return ctx.ok('framing', q) if ctx.art_has(r) else ctx.fail('framing', q, 'Make clear the extent of theft or whether weights were taken remains unconfirmed.')
```

### PASS · t01-report-chain (attribution, Claude access)
> Claim: A New York Times report covered by Electrek

Source ([primary-spacex-tesla-claude-cutoff](https://electrek.co/2026/12/30/tesla-claude-access-spacex-grok-training/)): "Tesla's engineers lost access to Anthropic's Claude for a few days last month because of SpaceX, according to a new report from The New York Times. … Tesla lost Claude AI for days after SpaceX used it to train Grok: report | Electrek"

```python
def check(ctx):
    return ctx.require('spacex', r'according to a new report from The New York Times', r'Tesla lost Claude AI for days after SpaceX used it to train Grok: report \| Electrek')
```

### PASS · t05-tesla-restoration (attribution, Claude access)
> Claim: Tesla regained access within days

Source ([primary-spacex-tesla-claude-cutoff](https://electrek.co/2026/12/30/tesla-claude-access-spacex-grok-training/)): "Tesla got its access back a few days later."

```python
def check(ctx):
    return ctx.require('spacex', r'Tesla got its access back a few days later')
```

### PASS · t06-days-to-restore (qualifier, Claude access)
> Claim: within days

Source ([primary-spacex-tesla-claude-cutoff](https://electrek.co/2026/12/30/tesla-claude-access-spacex-grok-training/)): "Tesla got its access back a few days later."

```python
def check(ctx):
    return ctx.require('spacex', r'Tesla got its access back a few days later')
```

### PASS · t07-musk-dispute (attribution, Claude access)
> Claim: Elon Musk reportedly disputed the account

Source ([x-gadi_neelesh](https://x.com/gadi_neelesh/status/2138594130121101567)): "• The New York Times reported that SpaceX secretly used Claude to improve Grok for over a year. … • Elon Musk disputed the account, saying: "They did not cut us off, I cut them off.""

```python
def check(ctx):
    return ctx.require('gadi_neelesh', r'The New York Times reported that SpaceX secretly used Claude to improve Grok', r'Elon Musk disputed the account, saying: .They did not cut us off, I cut them off')
```

### PASS · t08-dispute-qualifier (qualifier, Claude access)
> Claim: reportedly

Source ([x-gadi_neelesh](https://x.com/gadi_neelesh/status/2138594130121101567)): "• Elon Musk disputed the account, saying: "They did not cut us off, I cut them off." … AFFILIATION NOTE (scan): Independent X thread summarizing recent filings and developer claims."

Note: The supplied evidence is a secondary account, not Musk’s original statement.

```python
def check(ctx):
    return ctx.require('gadi_neelesh', r'Elon Musk disputed the account, saying:', r'Independent X thread summarizing recent filings and developer claims', note='The supplied evidence is a secondary account, not Musk’s original statement.')
```

### PASS · t09-verge-ft-breach (attribution, Gemini code breach)
> Claim: The Verge reports via the Financial Times that the FBI is investigating the December breach of Google's Gemini four Hydrogen and Carbon code

Source ([primary-gemini-breach-fbi-amodei-security](https://www.theverge.com/tech/1063534/google-gemini-hydrogen-carbon-ai-code-theft-fbi)): "The FBI is reportedly investigating the cyberattack against Google that enabled hackers to steal code from two recently released Gemini AI models. … Citing "a person familiar with the matter," the Financial Times reports that Google is working with the agency to resolve the incident, though the extent of what was stolen from the Gemini 4 Hydrogen and Carbon models remains unconfirmed. … The attack took place on December 24th and 25th, according to a blog post published by Google yesterday, with the company reporting "a cyber intrusion into a standalone cloud testing environment hosting Gemini models." Google said that "copies of code" from its Gemini 4 Hydrogen and Gemini 4 Carbon models were obtained by the infiltrator by exploiting a vulnerability using Google employee credentials."

```python
def check(ctx):
    return ctx.require('gemini', r'The FBI is reportedly investigating the cyberattack against Google', r'the Financial Times reports that Google is working with the agency.*Gemini 4 Hydrogen and Carbon', r'The attack took place on December 24th and 25th', r'copies of code. from its Gemini 4 Hydrogen and Gemini 4 Carbon models were obtained')
```

### PASS · t10-fbi-investigating (attribution, Gemini code breach)
> Claim: the FBI is investigating the December breach of Google's Gemini four Hydrogen and Carbon code

Source ([primary-gemini-breach-fbi-amodei-security](https://www.theverge.com/tech/1063534/google-gemini-hydrogen-carbon-ai-code-theft-fbi)): "The FBI is reportedly investigating the cyberattack against Google that enabled hackers to steal code from two recently released Gemini AI models. … The attack took place on December 24th and 25th, according to a blog post published by Google yesterday, with the company reporting "a cyber intrusion into a standalone cloud testing environment hosting Gemini models." Google said that "copies of code" from its Gemini 4 Hydrogen and Gemini 4 Carbon models were obtained by the infiltrator by exploiting a vulnerability using Google employee credentials."

Note: Supports investigation as reported, not as independently confirmed.

```python
def check(ctx):
    return ctx.require('gemini', r'The FBI is reportedly investigating the cyberattack against Google', r'The attack took place on December 24th and 25th', r'copies of code. from its Gemini 4 Hydrogen and Gemini 4 Carbon models were obtained', note='Supports investigation as reported, not as independently confirmed.')
```

### PASS · t11-december-code-scope (qualifier, Gemini code breach)
> Claim: the December breach of Google's Gemini four Hydrogen and Carbon code

Source ([primary-gemini-breach-fbi-amodei-security](https://www.theverge.com/tech/1063534/google-gemini-hydrogen-carbon-ai-code-theft-fbi)): "The attack took place on December 24th and 25th, according to a blog post published by Google yesterday, with the company reporting "a cyber intrusion into a standalone cloud testing environment hosting Gemini models." Google said that "copies of code" from its Gemini 4 Hydrogen and Gemini 4 Carbon models were obtained by the infiltrator by exploiting a vulnerability using Google employee credentials."

```python
def check(ctx):
    return ctx.require('gemini', r'The attack took place on December 24th and 25th', r'Google said that .copies of code. from its Gemini 4 Hydrogen and Gemini 4 Carbon models were obtained')
```

### PASS · tc01-citation (citation, takeaway 1)

Note: Takeaway 1 cites https://electrek.co/2026/12/30/tesla-claude-access-spacex-grok-training/, which is listed in the episode sources.json.

```python
def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 1 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 1 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))
```

### PASS · tc02-citation (citation, takeaway 2)

Note: Takeaway 2 cites https://www.theverge.com/tech/1063534/google-gemini-hydrogen-carbon-ai-code-theft-fbi, which is listed in the episode sources.json.

```python
def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 2 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 2 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))
```
