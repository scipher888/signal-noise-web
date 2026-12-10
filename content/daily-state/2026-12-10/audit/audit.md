# Executable audit, Daily State of AI 2026-12-10

Each claim is tested by a deterministic Python check against snapshotted source texts and X posts. PASS = the source sentence quoted supports the claim; FAIL = the source contradicts it or a required caveat is missing; NEEDS-HUMAN = opinion or not decidable by string/number match.

| artifact | PASS | FAIL | NEEDS-HUMAN | ERROR |
|---|---|---|---|---|
| episode | 61 | 2 | 22 | 0 |
| takeaways | 16 | 1 | 2 | 0 |

## Sources
- `primary-openai-chatgpt-codex-energy-water-report`: [How much water and electricity does AI use?](https://openai.com/index/how-much-water-and-electricity-does-ai-use/) (sha256 e986b5b4b7c2…)
- `x-openai`: [X post by @OpenAI (OpenAI)](https://x.com/OpenAI/status/2130769873542205743) (sha256 295c8c79f768…)
- `x-emollick`: [X post by @emollick (Ethan Mollick)](https://x.com/emollick/status/2130775776727335120) (sha256 ca8c1722a703…)
- `scan-framing`: [Morning X-first scan: verification framing per story](https://www.signalandnoise.email/content/daily-state/2026-12-10/audit/sources/2026-12-10/scan-framing.txt) (sha256 2752391d18d1…)

## episode

### FAIL · e34-evaporation-tradeoff (comparison, Cooling tradeoff)
> Claim: evaporative cooling consumes more water in order to use less electricity

Source ([primary-openai-chatgpt-codex-energy-water-report](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)): "Others cool through evaporation, which consumes water but can use less electricity."

Note: The source says evaporation can use less electricity, not that the saving is assured or the purpose in every case.

```python
def check(ctx):
    q = ctx.find('openai', r'cool through evaporation, which consumes water but can use less electricity')
    if q:
        return ctx.fail('openai', q, 'The source says evaporation can use less electricity, not that the saving is assured or the purpose in every case.')
    return ctx.need('openai', None, 'Cooling tradeoff wording not found.')
```

### FAIL · e77-owned-campus-plans (attribution, Campus commitments)
> Claim: OpenAI says future owned campuses will publish custom water plans and actual usage

Source ([primary-openai-chatgpt-codex-energy-water-report](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)): "Under our National Community Compact⁠(opens in a new window), every future data center we own and operate will have a custom water plan, and we'll report the actual amount of water we use publicly."

Note: OpenAI promises to have plans and publish usage, not to publish the plans; the commitment is for sites it owns and operates.

```python
def check(ctx):
    q = ctx.find('openai', r'every future data center we own and operate will have a custom water plan, and we.ll report the actual amount of water we use publicly')
    if q:
        return ctx.fail('openai', q, 'OpenAI promises to have plans and publish usage, not to publish the plans; the commitment is for sites it owns and operates.')
    return ctx.need('openai', None, 'Commitment wording not found.')
```

### NEEDS-HUMAN · e01-different-planets (opinion, Early estimates)
> Claim: the answers sound like they come from different planets

Note: Subjective characterization.

```python
def check(ctx):
    return ctx.need(None, None, 'Subjective characterization.')
```

### NEEDS-HUMAN · e06-report-release (attribution, Report release)
> Claim: Yesterday, OpenAI published a technical report explaining why those estimates sit so far apart, and where the real resource costs actually hide

Note: Publication date, publisher, or explanation not established.

```python
def check(ctx):
    for alias, pattern in [('openai', r'December 9, 2026'), ('openai2', r'we’ve published a full technical report on the energy, water, and greenhouse gas emissions'), ('openai', r'different studies measure different things'), ('openai', r'indirect use.*?water power plants consume')]:
        if not ctx.find(alias, pattern):
            return ctx.need(alias, None, 'Publication date, publisher, or explanation not established.')
    return ctx.ok('openai2', ctx.find('openai2', r'we’ve published a full technical report'), 'OpenAI’s December 9 companion article explains the measurement differences and indirect costs; yesterday is relative to the December 10 edition.')
```

### NEEDS-HUMAN · e07-edition-date (number, Edition date)
> Claim: Thursday, December 10th, 2026

Note: The date is in the snapshot URL, not an edition-date sentence in the source text.

```python
def check(ctx):
    return ctx.need('framing', None, 'The date is in the snapshot URL, not an edition-date sentence in the source text.')
```

### NEEDS-HUMAN · e08-company-scope (attribution, Report scope)
> Claim: OpenAI's own company-reported analysis of ChatGPT and Codex traffic from July 2026

Note: drafted check rejected by the screen (imports, I/O or syntax); review by hand

```python
def check(ctx):
    return ctx.need(None, None, 'drafted check rejected by the screen (imports, I/O or syntax); review by hand')
```

### NEEDS-HUMAN · e12-detail-opinion (opinion, Report scope)
> Claim: unusually detailed

Note: No objective benchmark for unusual detail.

```python
def check(ctx):
    return ctx.need(None, None, 'No objective benchmark for unusual detail.')
```

### NEEDS-HUMAN · e13-distribution-scope (qualifier, Report scope)
> Claim: breaking out median, average, and ninetieth percentile figures from real requests

Note: drafted check rejected by the screen (imports, I/O or syntax); review by hand

```python
def check(ctx):
    return ctx.need(None, None, 'drafted check rejected by the screen (imports, I/O or syntax); review by hand')
```

### NEEDS-HUMAN · e26-debate-overblown (opinion, Interpreting medians)
> Claim: If you stop at those medians, the resource debate looks overblown

Note: Editorial judgment.

```python
def check(ctx):
    return ctx.need(None, None, 'Editorial judgment.')
```

### NEEDS-HUMAN · e27-biggest-gap (comparison, Indirect water)
> Claim: The biggest gap sits between direct and indirect water

Source ([primary-openai-chatgpt-codex-energy-water-report](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)): "And because each median is separate rather than different pieces of the same query, they shouldn't be added together."

Note: Biggest requires a defined set of comparisons and a common metric.

```python
def check(ctx):
    return ctx.need('openai', ctx.find('openai', r'each median is separate'), 'Biggest requires a defined set of comparisons and a common metric.')
```

### NEEDS-HUMAN · e35-striking-gap (opinion, Heavy workloads)
> Claim: Just as striking is the gap between routine chats and heavy workloads

Note: Whether the gap is striking is subjective.

```python
def check(ctx):
    return ctx.need(None, None, 'Whether the gap is striking is subjective.')
```

### NEEDS-HUMAN · e40-rare-average (comparison, Heavy workloads)
> Claim: An average rarely sits above the ninetieth percentile

Source ([primary-openai-chatgpt-codex-energy-water-report](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)): "This brings the average up, in some cases even above the 90th percentile."

Note: The source does not establish how often this happens across distributions.

```python
def check(ctx):
    return ctx.need('openai', ctx.find('openai', r'in some cases even above the 90th percentile'), 'The source does not establish how often this happens across distributions.')
```

### NEEDS-HUMAN · e42-codebase-overhaul (qualifier, Heavy workloads)
> Claim: like asking Codex to overhaul a codebase

Note: no source sentence matches /If you’re overhauling code, you’re going to use far more resources than if you’re asking ChatGPT for recipe advice/. 

```python
def check(ctx):
    return ctx.require('openai', r'ChatGPT or Codex query depends on the query', r'If you’re overhauling code, you’re going to use far more resources than if you’re asking ChatGPT for recipe advice')
```

### NEEDS-HUMAN · e43-compute-versus-power (comparison, Heavy workloads)
> Claim: burns far more compute than a quick prompt

Source ([primary-openai-chatgpt-codex-energy-water-report](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)): "The median and average electricity numbers are far apart because a small share of long, demanding jobs, like asking Codex to select a leading drug candidate based on lab data, use a lot more power than the typical query."

Note: Reported power or resource use is not a direct measure of compute.

```python
def check(ctx):
    return ctx.need('openai', ctx.find('openai', r'use a lot more power than the typical query'), 'Reported power or resource use is not a direct measure of compute.')
```

### NEEDS-HUMAN · e48-wharton-professor (attribution, Efficiency comparisons)
> Claim: Wharton professor Ethan Mollick

Source ([x-emollick](https://x.com/emollick/status/2130775776727335120)): "AFFILIATION NOTE (scan): Independent academic commentator (@emollick, Wharton); interpreting OpenAI's company-reported figures without independent replication."

Note: Wharton affiliation is stated; professor title is not.

```python
def check(ctx):
    return ctx.need('emollick', ctx.find('emollick', r'Independent academic commentator \(@emollick, Wharton\)'), 'Wharton affiliation is stated; professor title is not.')
```

### NEEDS-HUMAN · e49-full-mollick-attribution (attribution, Efficiency comparisons)
> Claim: On X, Wharton professor Ethan Mollick, interpreting OpenAI's numbers without independent replication, noted that a median of zero point three three watt-hours sits right where language models were two years ago and roughly matches a 2009 Google search, even though today's models do far more inference work per request

Source ([x-emollick](https://x.com/emollick/status/2130775776727335120)): "AFFILIATION NOTE (scan): Independent academic commentator (@emollick, Wharton); interpreting OpenAI's company-reported figures without independent replication."

Note: The attributed comparisons are supported; the professor title is not stated.

```python
def check(ctx):
    q = ctx.find('emollick', r'median query of 0\.33 Wh is exactly where LLMs were two years ago.*?Google search back in 2009.*?a lot more inference per query')
    affiliation = ctx.find('emollick', r'Wharton.*?without independent replication')
    if not q or not affiliation:
        return ctx.need('emollick', q or affiliation, 'Comparison or replication caveat not established.')
    if not ctx.find('emollick', r'\bprofessor\b'):
        return ctx.need('emollick', affiliation, 'The attributed comparisons are supported; the professor title is not stated.')
    return ctx.ok('emollick', q, affiliation)
```

### NEEDS-HUMAN · e61-rules-of-thumb (opinion, Interpreting estimates)
> Claim: early rules of thumb miss in both directions

Source ([primary-openai-chatgpt-codex-energy-water-report](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)): "The short answer is that different studies measure different things."

Note: The estimates need comparable workloads and accounting boundaries.

```python
def check(ctx):
    return ctx.need('openai', ctx.find('openai', r'different studies measure different things'), 'The estimates need comparable workloads and accounting boundaries.')
```

### NEEDS-HUMAN · e62-bottle-outdated (opinion, Interpreting estimates)
> Claim: Comparing a routine chat prompt to pouring out a water bottle is outdated

Source ([primary-openai-chatgpt-codex-energy-water-report](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)): "Early on, some estimates suggested that generating a single 100-word email used the equivalent of a bottle of water⁠(opens in a new window), or that creating a five-second AI video used as much electricity as running a microwave⁠(opens in a new window) for more than an hour."

Note: Outdated is an editorial conclusion across different workloads and scopes.

```python
def check(ctx):
    return ctx.need('openai', ctx.find('openai', r'100-word email used the equivalent of a bottle of water'), 'Outdated is an editorial conclusion across different workloads and scopes.')
```

### NEEDS-HUMAN · e63-heavy-tail (qualifier, Interpreting estimates)
> Claim: focusing only on medians hides the heavy tail of multi-step coding and reasoning tasks

Source ([primary-openai-chatgpt-codex-energy-water-report](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)): "The median and average electricity numbers are far apart because a small share of long, demanding jobs, like asking Codex to select a leading drug candidate based on lab data, use a lot more power than the typical query."

Note: The source supports a high-use tail and gives examples, but does not establish its composition by task category.

```python
def check(ctx):
    return ctx.need('openai', ctx.find('openai', r'a small share of long, demanding jobs'), 'The source supports a high-use tail and gives examples, but does not establish its composition by task category.')
```

### NEEDS-HUMAN · e65-deserves-credit (opinion, Report exclusions)
> Claim: OpenAI also deserves credit for naming what the study leaves out

Note: Whether OpenAI deserves credit is editorial judgment.

```python
def check(ctx):
    return ctx.need(None, None, 'Whether OpenAI deserves credit is editorial judgment.')
```

### NEEDS-HUMAN · e76-real-test (opinion, Campus impacts)
> Claim: That local view is the real test ahead

Note: Editorial judgment about which evidence matters most.

```python
def check(ctx):
    return ctx.need(None, None, 'Editorial judgment about which evidence matters most.')
```

### NEEDS-HUMAN · e80-future-audits (qualifier, Independent audits)
> Claim: Until independent audits track those local footprints alongside power-plant demand

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-10/audit/sources/2026-12-10/scan-framing.txt)): "framing (OpenAI): Company-reported technical analysis covering a sample of over a quarter of OpenAI inference capacity in July 2026; not independent third-party replication."

Note: This is a proposed condition for future evidence; the source does not establish the scope of future audits.

```python
def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'not independent third-party replication'), 'This is a proposed condition for future evidence; the source does not establish the scope of future audits.')
```

### NEEDS-HUMAN · e81-starting-line (opinion, Independent audits)
> Claim: per-query medians are only the starting line

Note: Editorial assessment of evidentiary sufficiency.

```python
def check(ctx):
    return ctx.need(None, None, 'Editorial assessment of evidentiary sufficiency.')
```

### NEEDS-HUMAN · e82-sign-off (attribution, Edition sign-off)
> Claim: we will see you tomorrow

Note: Sign-off and future publication are not established by the sources.

```python
def check(ctx):
    return ctx.need(None, None, 'Sign-off and future publication are not established by the sources.')
```

### PASS · e02-email-estimate (attribution, Early estimates)
> Claim: One early estimate claimed a short email cost a bottle of water

Source ([primary-openai-chatgpt-codex-energy-water-report](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)): "Early on, some estimates suggested that generating a single 100-word email used the equivalent of a bottle of water⁠(opens in a new window), or that creating a five-second AI video used as much electricity as running a microwave⁠(opens in a new window) for more than an hour."

```python
def check(ctx):
    return ctx.require('openai', r'Early on, some estimates suggested that generating a single 100-word email used the equivalent of a bottle of water')
```

### PASS · e03-five-drop-estimate (attribution, Early estimates)
> Claim: Another claimed five drops

Source ([primary-openai-chatgpt-codex-energy-water-report](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)): "More recently, AI companies have published much smaller numbers, like five drops of water⁠(opens in a new window) for a typical prompt."

Note: This is a later company estimate for a typical prompt, not another estimate for the same email.

```python
def check(ctx):
    return ctx.require('openai', r'More recently, AI companies have published much smaller numbers, like five drops of water.*?for a typical prompt', note='This is a later company estimate for a typical prompt, not another estimate for the same email.')
```

### PASS · e04-bottle (number, Early estimates)
> Claim: a bottle of water

Source ([primary-openai-chatgpt-codex-energy-water-report](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)): "Early on, some estimates suggested that generating a single 100-word email used the equivalent of a bottle of water⁠(opens in a new window), or that creating a five-second AI video used as much electricity as running a microwave⁠(opens in a new window) for more than an hour."

```python
def check(ctx):
    return ctx.require('openai', r'100-word email used the equivalent of a bottle of water')
```

### PASS · e05-drops (number, Early estimates)
> Claim: five drops

Source ([primary-openai-chatgpt-codex-energy-water-report](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)): "More recently, AI companies have published much smaller numbers, like five drops of water⁠(opens in a new window) for a typical prompt."

```python
def check(ctx):
    return ctx.require('openai', r'five drops of water.*?for a typical prompt')
```

### PASS · e09-study-month (number, Report scope)
> Claim: July 2026

Source ([primary-openai-chatgpt-codex-energy-water-report](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)): "That's why we wanted to put together our best estimate of how much water and electricity it actually took to answer a query in ChatGPT and Codex in July 2026, based on real requests and records from the data centers that handled them.1 We believe this is the first industry study to report both the water consumed at data centers and the water consumed to generate the electricity used to answer AI queries."

```python
def check(ctx):
    return ctx.require('openai', r'ChatGPT and Codex in July 2026')
```

### PASS · e10-quarter-capacity (number, Report scope)
> Claim: covering a little over a quarter of its inference capacity

Source ([primary-openai-chatgpt-codex-energy-water-report](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)): "Our data covers just over a quarter of our inference capacity."

```python
def check(ctx):
    return ctx.require('openai', r'Our data covers just over a quarter of our inference capacity')
```

### PASS · e11-not-audit (qualifier, Report scope)
> Claim: rather than an independent audit

Source ([x-openai](https://x.com/OpenAI/status/2130769873542205743)): "AFFILIATION NOTE (scan): First-party company account (@OpenAI); company-reported analysis rather than an independent audit."

```python
def check(ctx):
    return ctx.require('openai2', r'company-reported analysis rather than an independent audit')
```

### PASS · e14-median-definition (number, Median query)
> Claim: half of requests use less and half use more

Source ([primary-openai-chatgpt-codex-energy-water-report](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)): "That's why we're reporting three numbers for each measure: the median, or typical query (half used less, half used more); the average; and the 90th percentile, which includes some of the biggest queries."

```python
def check(ctx):
    return ctx.require('openai', r'the median, or typical query \(half used less, half used more\)')
```

### PASS · e15-median-qualifier (qualifier, Median query)
> Claim: For a median query

Source ([primary-openai-chatgpt-codex-energy-water-report](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)): "Median: 0.33 watt-hours, about as much as a TV uses in 15 seconds."

```python
def check(ctx):
    return ctx.require('openai', r'Median: 0\.33 watt-hours')
```

### PASS · e16-median-electricity (number, Median query)
> Claim: ChatGPT or Codex takes zero point three three watt-hours of electricity

Source ([primary-openai-chatgpt-codex-energy-water-report](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)): "It may sound obvious, but the amount of water and power it takes to answer a ChatGPT or Codex query depends on the query. … Median: 0.33 watt-hours, about as much as a TV uses in 15 seconds."

```python
def check(ctx):
    return ctx.require('openai', r'water and power it takes to answer a ChatGPT or Codex query', r'Median: 0\.33 watt-hours')
```

### PASS · e17-tv-seconds (comparison, Median query)
> Claim: about what a television uses in fifteen seconds

Source ([primary-openai-chatgpt-codex-energy-water-report](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)): "Median: 0.33 watt-hours, about as much as a TV uses in 15 seconds."

```python
def check(ctx):
    return ctx.require('openai', r'Median: 0\.33 watt-hours, about as much as a TV uses in 15 seconds')
```

### PASS · e18-direct-water (number, Median query)
> Claim: Direct water consumed at the data center is two thousandths of a milliliter

Source ([primary-openai-chatgpt-codex-energy-water-report](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)): "Water consumed at the data center: … Median: 0.002 milliliters, a drop about the size of a sesame seed."

```python
def check(ctx):
    return ctx.require('openai', r'Water consumed at the data center:', r'Median: 0\.002 milliliters, a drop about the size of a sesame seed')
```

### PASS · e19-sesame-drop (comparison, Median query)
> Claim: a drop about the size of a sesame seed

Source ([primary-openai-chatgpt-codex-energy-water-report](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)): "Median: 0.002 milliliters, a drop about the size of a sesame seed."

```python
def check(ctx):
    return ctx.require('openai', r'Median: 0\.002 milliliters, a drop about the size of a sesame seed')
```

### PASS · e20-us-emissions (qualifier, Median emissions)
> Claim: At United States sites

Source ([primary-openai-chatgpt-codex-energy-water-report](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)): "Indirect water and emissions are analyzed for U.S. sites only."

```python
def check(ctx):
    return ctx.require('openai', r'Indirect water and emissions are analyzed for U\.S\. sites only')
```

### PASS · e21-emissions-grams (number, Median emissions)
> Claim: that median query produces fifteen hundredths of a gram of carbon dioxide equivalent

Source ([primary-openai-chatgpt-codex-energy-water-report](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)): "Median: 0.15 grams of CO₂ equivalent, about what a gas-powered car emits driving two feet."

```python
def check(ctx):
    return ctx.require('openai', r'Median: 0\.15 grams of CO₂ equivalent')
```

### PASS · e22-car-two-feet (comparison, Median emissions)
> Claim: roughly what a gas car emits driving two feet

Source ([primary-openai-chatgpt-codex-energy-water-report](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)): "Median: 0.15 grams of CO₂ equivalent, about what a gas-powered car emits driving two feet."

```python
def check(ctx):
    return ctx.require('openai', r'Median: 0\.15 grams of CO₂ equivalent, about what a gas-powered car emits driving two feet')
```

### PASS · e23-openai-scale-estimate (attribution, Electricity at scale)
> Claim: OpenAI estimates a billion queries with that mix would use under three percent of what televisions in United States homes consume in one day

Source ([primary-openai-chatgpt-codex-energy-water-report](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)): "A hypothetical one billion queries, with the same mix as our study, would use less than 3% of the electricity that TVs in U.S. homes use on an average day.6"

```python
def check(ctx):
    return ctx.require('openai', r'A hypothetical one billion queries, with the same mix as our study, would use less than 3% of the electricity that TVs in U\.S\. homes use on an average day')
```

### PASS · e24-billion-mix (number, Electricity at scale)
> Claim: a billion queries with that mix

Source ([primary-openai-chatgpt-codex-energy-water-report](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)): "A hypothetical one billion queries, with the same mix as our study, would use less than 3% of the electricity that TVs in U.S. homes use on an average day.6"

```python
def check(ctx):
    return ctx.require('openai', r'A hypothetical one billion queries, with the same mix as our study')
```

### PASS · e25-under-three-percent (comparison, Electricity at scale)
> Claim: under three percent of what televisions in United States homes consume in one day

Source ([primary-openai-chatgpt-codex-energy-water-report](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)): "A hypothetical one billion queries, with the same mix as our study, would use less than 3% of the electricity that TVs in U.S. homes use on an average day.6"

```python
def check(ctx):
    return ctx.require('openai', r'less than 3% of the electricity that TVs in U\.S\. homes use on an average day')
```

### PASS · e28-first-study-attribution (attribution, Indirect water)
> Claim: OpenAI says this is the first industry study to measure both the water consumed at the data center and the water power plants use to generate the electricity

Source ([primary-openai-chatgpt-codex-energy-water-report](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)): "That's why we wanted to put together our best estimate of how much water and electricity it actually took to answer a query in ChatGPT and Codex in July 2026, based on real requests and records from the data centers that handled them.1 We believe this is the first industry study to report both the water consumed at data centers and the water consumed to generate the electricity used to answer AI queries."

Note: Supports OpenAI’s stated belief, not independently verified priority.

```python
def check(ctx):
    return ctx.require('openai', r'We believe this is the first industry study to report both the water consumed at data centers and the water consumed to generate the electricity used to answer AI queries', note='Supports OpenAI’s stated belief, not independently verified priority.')
```

### PASS · e29-first-study-comparison (comparison, Indirect water)
> Claim: first industry study to measure both the water consumed at the data center and the water power plants use to generate the electricity

Source ([primary-openai-chatgpt-codex-energy-water-report](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)): "That's why we wanted to put together our best estimate of how much water and electricity it actually took to answer a query in ChatGPT and Codex in July 2026, based on real requests and records from the data centers that handled them.1 We believe this is the first industry study to report both the water consumed at data centers and the water consumed to generate the electricity used to answer AI queries."

Note: The comparison is attributed to OpenAI in the enclosing sentence.

```python
def check(ctx):
    return ctx.require('openai', r'We believe this is the first industry study to report both the water consumed at data centers and the water consumed to generate the electricity', note='The comparison is attributed to OpenAI in the enclosing sentence.')
```

### PASS · e30-indirect-median (number, Indirect water)
> Claim: At United States sites, generating power for that median query consumes zero point nine one milliliters of water

Source ([primary-openai-chatgpt-codex-energy-water-report](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)): "Water consumed to generate electricity (U.S. sites only):2 … Median: 0.91 milliliters, about a fifth of a teaspoon."

```python
def check(ctx):
    return ctx.require('openai', r'Water consumed to generate electricity \(U\.S\. sites only\)', r'Median: 0\.91 milliliters, about a fifth of a teaspoon')
```

### PASS · e31-fifth-teaspoon (comparison, Indirect water)
> Claim: about a fifth of a teaspoon

Source ([primary-openai-chatgpt-codex-energy-water-report](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)): "Median: 0.91 milliliters, about a fifth of a teaspoon."

```python
def check(ctx):
    return ctx.require('openai', r'Median: 0\.91 milliliters, about a fifth of a teaspoon')
```

### PASS · e32-water-ratio (comparison, Indirect water)
> Claim: That indirect footprint is over four hundred fifty times larger than the sesame-seed drop at the data center itself

Source ([primary-openai-chatgpt-codex-energy-water-report](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)): "Median: 0.91 milliliters, about a fifth of a teaspoon."

Note: 0.91 divided by 0.002 is 455 using the reported rounded figures. Direct-water source: Median: 0.002 milliliters, a drop about the size of a sesame seed.

```python
def check(ctx):
    direct = ctx.find('openai', r'Median: 0\.002 milliliters, a drop about the size of a sesame seed')
    indirect = ctx.find('openai', r'Median: 0\.91 milliliters, about a fifth of a teaspoon')
    if not direct or not indirect:
        return ctx.need('openai', indirect or direct, 'Both reported medians are required.')
    return ctx.ok('openai', indirect, '0.91 divided by 0.002 is 455 using the reported rounded figures. Direct-water source: ' + direct)
```

### PASS · e33-closed-loop (qualifier, Cooling tradeoff)
> Claim: closed-loop cooling recirculates water with minimal ongoing loss

Source ([primary-openai-chatgpt-codex-energy-water-report](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)): "Some use closed-loop cooling, recirculating the same water with very little ongoing water consumption."

```python
def check(ctx):
    return ctx.require('openai', r'closed-loop cooling, recirculating the same water with very little ongoing water consumption')
```

### PASS · e36-heavy-median (number, Heavy workloads)
> Claim: the median query uses zero point three three watt-hours

Source ([primary-openai-chatgpt-codex-energy-water-report](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)): "Median: 0.33 watt-hours, about as much as a TV uses in 15 seconds."

```python
def check(ctx):
    return ctx.require('openai', r'Median: 0\.33 watt-hours')
```

### PASS · e37-heavy-p90 (number, Heavy workloads)
> Claim: the ninetieth percentile jumps to two point seven watt-hours

Source ([primary-openai-chatgpt-codex-energy-water-report](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)): "90th percentile: 2.7 watt-hours, about two minutes of TV."

```python
def check(ctx):
    return ctx.require('openai', r'90th percentile: 2\.7 watt-hours')
```

### PASS · e38-heavy-average (number, Heavy workloads)
> Claim: the overall average climbs even higher to two point nine watt-hours

Source ([primary-openai-chatgpt-codex-energy-water-report](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)): "Average: 2.9 watt-hours, a little over two minutes of TV. … 90th percentile: 2.7 watt-hours, about two minutes of TV."

```python
def check(ctx):
    return ctx.require('openai', r'Average: 2\.9 watt-hours', r'90th percentile: 2\.7 watt-hours')
```

### PASS · e39-tv-minutes (comparison, Heavy workloads)
> Claim: a bit over two minutes of television

Source ([primary-openai-chatgpt-codex-energy-water-report](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)): "Average: 2.9 watt-hours, a little over two minutes of TV."

```python
def check(ctx):
    return ctx.require('openai', r'Average: 2\.9 watt-hours, a little over two minutes of TV')
```

### PASS · e41-small-share (qualifier, Heavy workloads)
> Claim: a small share of long, demanding jobs

Source ([primary-openai-chatgpt-codex-energy-water-report](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)): "The median and average electricity numbers are far apart because a small share of long, demanding jobs, like asking Codex to select a leading drug candidate based on lab data, use a lot more power than the typical query."

```python
def check(ctx):
    return ctx.require('openai', r'a small share of long, demanding jobs.*?use a lot more power than the typical query')
```

### PASS · e44-nearly-ninefold (comparison, Heavy workloads)
> Claim: pulls the mean up nearly ninefold

Source ([primary-openai-chatgpt-codex-energy-water-report](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)): "Average: 2.9 watt-hours, a little over two minutes of TV."

Note: 2.9 / 0.33 is about 8.79, relative to the median, not a counterfactual mean. Median source: Median: 0.33 watt-hours, about as much as a TV uses in 15 seconds. Explanation: The median and average electricity numbers are far apart because a small share of long, demanding jobs, like asking Codex to select a leading drug candidate based on lab data, use a lot more power than the typical query.

```python
def check(ctx):
    mean = ctx.find('openai', r'Average: 2\.9 watt-hours')
    median = ctx.find('openai', r'Median: 0\.33 watt-hours')
    cause = ctx.find('openai', r'The median and average electricity numbers are far apart because a small share of long, demanding jobs')
    if not (mean and median and cause):
        return ctx.need('openai', mean, 'Need both electricity figures and the reported explanation.')
    return ctx.ok('openai', mean, '2.9 / 0.33 is about 8.79, relative to the median, not a counterfactual mean. Median source: ' + median + ' Explanation: ' + cause)
```

### PASS · e45-indirect-average (number, Heavy workloads)
> Claim: On indirect power-plant water, the average hits eleven milliliters

Source ([primary-openai-chatgpt-codex-energy-water-report](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)): "Water consumed to generate electricity (U.S. sites only):2 … Average: 11 milliliters, a little over two teaspoons."

```python
def check(ctx):
    return ctx.require('openai', r'Water consumed to generate electricity \(U\.S\. sites only\)', r'Average: 11 milliliters, a little over two teaspoons')
```

### PASS · e46-two-teaspoons (comparison, Heavy workloads)
> Claim: more than two teaspoons per query

Source ([primary-openai-chatgpt-codex-energy-water-report](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)): "Average: 11 milliliters, a little over two teaspoons."

```python
def check(ctx):
    return ctx.require('openai', r'Average: 11 milliliters, a little over two teaspoons')
```

### PASS · e47-software-gains (qualifier, Efficiency gains)
> Claim: software efficiency gains are real

Source ([primary-openai-chatgpt-codex-energy-water-report](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)): "From March to July, average electricity per query fell 27% and average water at the data center fell 49%, even though the average query used more tokens. … Most of that came from improvements to our software."

Note: Supported as a company-reported improvement, not independent confirmation.

```python
def check(ctx):
    return ctx.require('openai', r'average electricity per query fell 27% and average water at the data center fell 49%', r'Most of that came from improvements to our software', note='Supported as a company-reported improvement, not independent confirmation.')
```

### PASS · e50-mollick-replication (qualifier, Efficiency comparisons)
> Claim: interpreting OpenAI's numbers without independent replication

Source ([x-emollick](https://x.com/emollick/status/2130775776727335120)): "AFFILIATION NOTE (scan): Independent academic commentator (@emollick, Wharton); interpreting OpenAI's company-reported figures without independent replication."

```python
def check(ctx):
    return ctx.require('emollick', r'interpreting OpenAI.s company-reported figures without independent replication')
```

### PASS · e51-mollick-median (number, Efficiency comparisons)
> Claim: a median of zero point three three watt-hours

Source ([x-emollick](https://x.com/emollick/status/2130775776727335120)): "Surprisingly, the median query of 0.33 Wh is exactly where LLMs were two years ago (&amp; same as doing a Google search back in 2009), despite a lot more inference per query."

```python
def check(ctx):
    return ctx.require('emollick', r'median query of 0\.33 Wh')
```

### PASS · e52-two-years (comparison, Efficiency comparisons)
> Claim: sits right where language models were two years ago

Source ([x-emollick](https://x.com/emollick/status/2130775776727335120)): "Surprisingly, the median query of 0.33 Wh is exactly where LLMs were two years ago (&amp; same as doing a Google search back in 2009), despite a lot more inference per query."

```python
def check(ctx):
    return ctx.require('emollick', r'median query of 0\.33 Wh is exactly where LLMs were two years ago')
```

### PASS · e53-google-2009 (comparison, Efficiency comparisons)
> Claim: roughly matches a 2009 Google search

Source ([x-emollick](https://x.com/emollick/status/2130775776727335120)): "Surprisingly, the median query of 0.33 Wh is exactly where LLMs were two years ago (&amp; same as doing a Google search back in 2009), despite a lot more inference per query."

```python
def check(ctx):
    return ctx.require('emollick', r'median query of 0\.33 Wh.*?same as doing a Google search back in 2009')
```

### PASS · e54-more-inference (comparison, Efficiency comparisons)
> Claim: today's models do far more inference work per request

Source ([x-emollick](https://x.com/emollick/status/2130775776727335120)): "Surprisingly, the median query of 0.33 Wh is exactly where LLMs were two years ago (&amp; same as doing a Google search back in 2009), despite a lot more inference per query."

```python
def check(ctx):
    return ctx.require('emollick', r'LLMs were two years ago.*?despite a lot more inference per query')
```

### PASS · e55-efficiency-attribution (attribution, Efficiency gains)
> Claim: OpenAI reports that between March and July alone, average electricity per query fell twenty-seven percent and direct data-center water dropped forty-nine percent, mostly from software improvements even as the average query used more tokens

Source ([primary-openai-chatgpt-codex-energy-water-report](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)): "From March to July, average electricity per query fell 27% and average water at the data center fell 49%, even though the average query used more tokens. … Most of that came from improvements to our software."

```python
def check(ctx):
    return ctx.require('openai', r'From March to July, average electricity per query fell 27% and average water at the data center fell 49%, even though the average query used more tokens', r'Most of that came from improvements to our software')
```

### PASS · e56-march-july (qualifier, Efficiency gains)
> Claim: between March and July alone

Source ([primary-openai-chatgpt-codex-energy-water-report](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)): "From March to July, average electricity per query fell 27% and average water at the data center fell 49%, even though the average query used more tokens."

```python
def check(ctx):
    return ctx.require('openai', r'From March to July, average electricity per query fell 27% and average water at the data center fell 49%')
```

### PASS · e57-electricity-decline (number, Efficiency gains)
> Claim: average electricity per query fell twenty-seven percent

Source ([primary-openai-chatgpt-codex-energy-water-report](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)): "From March to July, average electricity per query fell 27% and average water at the data center fell 49%, even though the average query used more tokens."

```python
def check(ctx):
    return ctx.require('openai', r'average electricity per query fell 27%')
```

### PASS · e58-water-decline (number, Efficiency gains)
> Claim: direct data-center water dropped forty-nine percent

Source ([primary-openai-chatgpt-codex-energy-water-report](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)): "From March to July, average electricity per query fell 27% and average water at the data center fell 49%, even though the average query used more tokens."

Note: The decline is in average per-query use, not total water use.

```python
def check(ctx):
    return ctx.require('openai', r'average water at the data center fell 49%', note='The decline is in average per-query use, not total water use.')
```

### PASS · e59-software-cause (qualifier, Efficiency gains)
> Claim: mostly from software improvements

Source ([primary-openai-chatgpt-codex-energy-water-report](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)): "Most of that came from improvements to our software."

```python
def check(ctx):
    return ctx.require('openai', r'Most of that came from improvements to our software')
```

### PASS · e60-more-tokens (comparison, Efficiency gains)
> Claim: the average query used more tokens

Source ([primary-openai-chatgpt-codex-energy-water-report](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)): "From March to July, average electricity per query fell 27% and average water at the data center fell 49%, even though the average query used more tokens."

```python
def check(ctx):
    return ctx.require('openai', r'even though the average query used more tokens')
```

### PASS · e64-adoption-growth (qualifier, Interpreting estimates)
> Claim: total use can still grow as adoption expands

Source ([primary-openai-chatgpt-codex-energy-water-report](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)): "Of course total use can still grow as more people use our products and ask more of them."

```python
def check(ctx):
    return ctx.require('openai', r'total use can still grow as more people use our products and ask more of them')
```

### PASS · e66-headline-exclusions (qualifier, Report exclusions)
> Claim: The headline figures exclude API traffic, chip manufacturing, building data centers, and pretraining

Source ([primary-openai-chatgpt-codex-energy-water-report](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)): "The headline numbers don't include training (for one recent flagship model, pretraining works out to about 2.43 watt-hours per query so far, a figure that falls as the model serves more queries), API traffic, building data centers, or manufacturing chips."

```python
def check(ctx):
    return ctx.require('openai', r'The headline numbers don.t include training \(for one recent flagship model, pretraining.*?\), API traffic, building data centers, or manufacturing chips')
```

### PASS · e67-pretraining-figure (number, Pretraining costs)
> Claim: pretraining, which adds roughly two point four three watt-hours per query so far for a recent flagship model

Source ([primary-openai-chatgpt-codex-energy-water-report](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)): "The headline numbers don't include training (for one recent flagship model, pretraining works out to about 2.43 watt-hours per query so far, a figure that falls as the model serves more queries), API traffic, building data centers, or manufacturing chips."

Note: An amortized cost for one model, not a fixed increment to the reported inference median.

```python
def check(ctx):
    return ctx.require('openai', r'for one recent flagship model, pretraining works out to about 2\.43 watt-hours per query so far', note='An amortized cost for one model, not a fixed increment to the reported inference median.')
```

### PASS · e68-pretraining-model (qualifier, Pretraining costs)
> Claim: so far for a recent flagship model

Source ([primary-openai-chatgpt-codex-energy-water-report](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)): "The headline numbers don't include training (for one recent flagship model, pretraining works out to about 2.43 watt-hours per query so far, a figure that falls as the model serves more queries), API traffic, building data centers, or manufacturing chips."

```python
def check(ctx):
    return ctx.require('openai', r'for one recent flagship model, pretraining works out to about 2\.43 watt-hours per query so far')
```

### PASS · e69-pretraining-scale (comparison, Pretraining costs)
> Claim: before falling with scale

Source ([primary-openai-chatgpt-codex-energy-water-report](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)): "The headline numbers don't include training (for one recent flagship model, pretraining works out to about 2.43 watt-hours per query so far, a figure that falls as the model serves more queries), API traffic, building data centers, or manufacturing chips."

```python
def check(ctx):
    return ctx.require('openai', r'pretraining works out to about 2\.43 watt-hours per query so far, a figure that falls as the model serves more queries')
```

### PASS · e70-us-grid (qualifier, Grid accounting)
> Claim: Grid figures cover only the United States

Source ([primary-openai-chatgpt-codex-energy-water-report](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)): "Grid water and emissions are U.S.-only."

```python
def check(ctx):
    return ctx.require('openai', r'Grid water and emissions are U\.S\.-only')
```

### PASS · e71-local-grid-accounting (qualifier, Grid accounting)
> Claim: emissions reflect local grids rather than clean-energy purchases

Source ([primary-openai-chatgpt-codex-energy-water-report](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)): "Emissions reflect the local grid, not clean-energy purchases."

```python
def check(ctx):
    return ctx.require('openai', r'Emissions reflect the local grid, not clean-energy purchases')
```

### PASS · e72-google-emissions (number, Grid accounting)
> Claim: clean-energy purchases, which cut emissions eighty-nine percent on Google-hosted sites when counted

Source ([primary-openai-chatgpt-codex-energy-water-report](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)): "For Google sites, counting the renewable energy our providers buy lowers emissions by 89%."

Note: An accounting comparison, not a measured physical emissions reduction.

```python
def check(ctx):
    return ctx.require('openai', r'For Google sites, counting the renewable energy our providers buy lowers emissions by 89%', note='An accounting comparison, not a measured physical emissions reduction.')
```

### PASS · e73-google-sites (qualifier, Grid accounting)
> Claim: on Google-hosted sites when counted

Source ([primary-openai-chatgpt-codex-energy-water-report](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)): "For Google sites, counting the renewable energy our providers buy lowers emissions by 89%."

```python
def check(ctx):
    return ctx.require('openai', r'For Google sites, counting the renewable energy our providers buy lowers emissions by 89%')
```

### PASS · e74-rented-capacity (attribution, Campus impacts)
> Claim: OpenAI mostly rented capacity

Source ([primary-openai-chatgpt-codex-energy-water-report](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)): "Because we've rented capacity rather than built our own, we don't have that data."

```python
def check(ctx):
    return ctx.require('openai', r'we.ve rented capacity rather than built our own')
```

### PASS · e75-local-stress (qualifier, Campus impacts)
> Claim: Because OpenAI mostly rented capacity, the study cannot measure local grid or water stress at specific campuses

Source ([primary-openai-chatgpt-codex-energy-water-report](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)): "This study doesn't show our total footprint, or how any particular data center affects a community's water supply or grid. … Because we've rented capacity rather than built our own, we don't have that data."

```python
def check(ctx):
    return ctx.require('openai', r'This study doesn.t show our total footprint, or how any particular data center affects a community.s water supply or grid', r'Because we.ve rented capacity rather than built our own, we don.t have that data')
```

### PASS · e78-water-positive-sites (attribution, Campus commitments)
> Claim: partner campuses in Milam County, Texas and Port Washington, Wisconsin aiming to become water positive within five years

Source ([primary-openai-chatgpt-codex-energy-water-report](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)): "In Milam County, Texas, for example, OpenAI and SB Energy are aiming to become water positive within the first five years of operations by supporting local water conservation and restoration. … At Project Lighthouse in Port Washington, Wisconsin, Oracle and Vantage are trying to do the same."

Note: An aim, not a guarantee; Wisconsin is described by reference to the preceding Texas commitment.

```python
def check(ctx):
    return ctx.require('openai', r'In Milam County, Texas,.*?OpenAI and SB Energy are aiming to become water positive within the first five years of operations', r'At Project Lighthouse in Port Washington, Wisconsin, Oracle and Vantage are trying to do the same', note='An aim, not a guarantee; Wisconsin is described by reference to the preceding Texas commitment.')
```

### PASS · e79-five-years (number, Campus commitments)
> Claim: within five years

Source ([primary-openai-chatgpt-codex-energy-water-report](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)): "In Milam County, Texas, for example, OpenAI and SB Energy are aiming to become water positive within the first five years of operations by supporting local water conservation and restoration."

Note: The clock starts at operations, and the time frame is a goal.

```python
def check(ctx):
    return ctx.require('openai', r'aiming to become water positive within the first five years of operations', note='The clock starts at operations, and the time frame is a goal.')
```

### PASS · oe1-company-reported (objection, Report scope)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-10/audit/sources/2026-12-10/scan-framing.txt)): "framing (OpenAI): Company-reported technical analysis covering a sample of over a quarter of OpenAI inference capacity in July 2026; not independent third-party replication."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Company-reported technical analysis')
    if not ctx.art_has(r'\bcompany[- ]reported\b'):
        return ctx.fail('framing', q, 'Disclose that the study is company-reported.')
    return ctx.ok('framing', q)
```

### PASS · oe2-sample-scope (objection, Report scope)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-10/audit/sources/2026-12-10/scan-framing.txt)): "framing (OpenAI): Company-reported technical analysis covering a sample of over a quarter of OpenAI inference capacity in July 2026; not independent third-party replication."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'a sample of over a quarter of OpenAI inference capacity in July 2026')
    if not ctx.art_has(r'\bJuly 2026\b[^.!?]*\b(?:just |a little )?over a quarter of (?:its|OpenAI.s) inference capacity\b|\b(?:just |a little )?over a quarter of (?:its|OpenAI.s) inference capacity\b[^.!?]*\bJuly 2026\b'):
        return ctx.fail('framing', q, 'State the sampled capacity and month together.')
    return ctx.ok('framing', q)
```

### PASS · oe3-independent-verification (objection, Report scope)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-10/audit/sources/2026-12-10/scan-framing.txt)): "framing (OpenAI): Company-reported technical analysis covering a sample of over a quarter of OpenAI inference capacity in July 2026; not independent third-party replication."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'not independent third-party replication')
    if not ctx.art_has(r'\b(?:not|rather than|without|no)\s+(?:an?\s+)?independent\s+(?:third[- ]party\s+)?(?:replication|audit)\b'):
        return ctx.fail('framing', q, 'Disclose the lack of independent verification.')
    return ctx.ok('framing', q)
```

## takeaways

### FAIL · t14-exclusions (qualifier, Mollick commentary)
> Claim: OpenAI's headline figures still exclude pretraining, API traffic, hardware manufacturing, and local community impacts

Source ([primary-openai-chatgpt-codex-energy-water-report](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)): "The headline numbers don't include training (for one recent flagship model, pretraining works out to about 2.43 watt-hours per query so far, a figure that falls as the model serves more queries), API traffic, building data centers, or manufacturing chips."

Note: The source specifically excludes chip manufacturing; hardware manufacturing is broader. The local-impact limitation is supported: This study doesn't show our total footprint, or how any particular data center affects a community's water supply or grid.

```python
def check(ctx):
    q = ctx.find('openai', r'The headline numbers don.t include training \(for one recent flagship model, pretraining.*?\), API traffic, building data centers, or manufacturing chips')
    local = ctx.find('openai', r'This study doesn.t show our total footprint, or how any particular data center affects a community.s water supply or grid')
    if q and local:
        return ctx.fail('openai', q, 'The source specifically excludes chip manufacturing; hardware manufacturing is broader. The local-impact limitation is supported: ' + local)
    return ctx.need('openai', q or local, 'Could not establish the full exclusions list.')
```

### NEEDS-HUMAN · t02-quarter-scope (number, OpenAI resource use)
> Claim: covering just over a quarter of its July 2026 inference capacity

Note: drafted check rejected by the screen (imports, I/O or syntax); review by hand

```python
def check(ctx):
    return ctx.need(None, None, 'drafted check rejected by the screen (imports, I/O or syntax); review by hand')
```

### NEEDS-HUMAN · t10-wharton-title (attribution, Mollick commentary)
> Claim: Wharton professor Ethan Mollick

Source ([x-emollick](https://x.com/emollick/status/2130775776727335120)): "AFFILIATION NOTE (scan): Independent academic commentator (@emollick, Wharton); interpreting OpenAI's company-reported figures without independent replication."

Note: The source identifies the affiliation but not the professor title.

```python
def check(ctx):
    return ctx.need('emollick', ctx.find('emollick', r'Independent academic commentator \(@emollick, Wharton\)'), 'The source identifies the affiliation but not the professor title.')
```

### PASS · ot1-company-reported (objection, OpenAI resource use)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-10/audit/sources/2026-12-10/scan-framing.txt)): "framing (OpenAI): Company-reported technical analysis covering a sample of over a quarter of OpenAI inference capacity in July 2026; not independent third-party replication."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Company-reported technical analysis')
    if not ctx.art_has(r'\bcompany[- ]reported\b'):
        return ctx.fail('framing', q, 'Disclose that the study is company-reported.')
    return ctx.ok('framing', q)
```

### PASS · ot2-sample-scope (objection, OpenAI resource use)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-10/audit/sources/2026-12-10/scan-framing.txt)): "framing (OpenAI): Company-reported technical analysis covering a sample of over a quarter of OpenAI inference capacity in July 2026; not independent third-party replication."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'a sample of over a quarter of OpenAI inference capacity in July 2026')
    if not ctx.art_has(r'\bJuly 2026\b[^.!?]*\b(?:just |a little )?over a quarter\b[^.!?]*\binference capacity\b|\b(?:just |a little )?over a quarter\b[^.!?]*(?:\bJuly 2026\b[^.!?]*\binference capacity\b|\binference capacity\b[^.!?]*\bJuly 2026\b)'):
        return ctx.fail('framing', q, 'State the sampled capacity and month together.')
    return ctx.ok('framing', q)
```

### PASS · ot3-independent-verification (objection, OpenAI resource use)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-10/audit/sources/2026-12-10/scan-framing.txt)): "framing (OpenAI): Company-reported technical analysis covering a sample of over a quarter of OpenAI inference capacity in July 2026; not independent third-party replication."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'not independent third-party replication')
    if not ctx.art_has(r'\b(?:not|rather than|without|no)\s+(?:an?\s+)?independent\s+(?:third[- ]party\s+)?(?:replication|audit)\b'):
        return ctx.fail('framing', q, 'Disclose the lack of independent verification.')
    return ctx.ok('framing', q)
```

### PASS · t01-company-reported (qualifier, OpenAI resource use)
> Claim: company-reported study

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-10/audit/sources/2026-12-10/scan-framing.txt)): "framing (OpenAI): Company-reported technical analysis covering a sample of over a quarter of OpenAI inference capacity in July 2026; not independent third-party replication."

```python
def check(ctx):
    return ctx.require('framing', r'Company-reported technical analysis')
```

### PASS · t03-no-audit (qualifier, OpenAI resource use)
> Claim: without an independent audit

Source ([x-openai](https://x.com/OpenAI/status/2130769873542205743)): "AFFILIATION NOTE (scan): First-party company account (@OpenAI); company-reported analysis rather than an independent audit."

```python
def check(ctx):
    return ctx.require('openai2', r'company-reported analysis rather than an independent audit')
```

### PASS · t04-resource-summary (attribution, OpenAI resource use)
> Claim: OpenAI reports a median ChatGPT or Codex query uses 0.33 watt-hours and 0.002 milliliters of direct data-center water, while indirect U.S. power-plant water is 0.91 milliliters at the median and heavy jobs pull average electricity to 2.9 watt-hours

Source ([primary-openai-chatgpt-codex-energy-water-report](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)): "It may sound obvious, but the amount of water and power it takes to answer a ChatGPT or Codex query depends on the query. … Median: 0.33 watt-hours, about as much as a TV uses in 15 seconds. … Water consumed at the data center: … Median: 0.002 milliliters, a drop about the size of a sesame seed. … Water consumed to generate electricity (U.S. sites only):2 … Median: 0.91 milliliters, about a fifth of a teaspoon. … Average: 2.9 watt-hours, a little over two minutes of TV. … The median and average electricity numbers are far apart because a small share of long, demanding jobs, like asking Codex to select a leading drug candidate based on lab data, use a lot more power than the typical query."

Note: These are separate medians, not necessarily measurements from one request.

```python
def check(ctx):
    return ctx.require('openai', r'water and power it takes to answer a ChatGPT or Codex query', r'Median: 0\.33 watt-hours', r'Water consumed at the data center:', r'Median: 0\.002 milliliters', r'Water consumed to generate electricity \(U\.S\. sites only\)', r'Median: 0\.91 milliliters', r'Average: 2\.9 watt-hours', r'The median and average electricity numbers are far apart because a small share of long, demanding jobs', note='These are separate medians, not necessarily measurements from one request.')
```

### PASS · t05-electricity-median (number, OpenAI resource use)
> Claim: a median ChatGPT or Codex query uses 0.33 watt-hours

Source ([primary-openai-chatgpt-codex-energy-water-report](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)): "It may sound obvious, but the amount of water and power it takes to answer a ChatGPT or Codex query depends on the query. … Median: 0.33 watt-hours, about as much as a TV uses in 15 seconds."

```python
def check(ctx):
    return ctx.require('openai', r'water and power it takes to answer a ChatGPT or Codex query', r'Median: 0\.33 watt-hours')
```

### PASS · t06-electricity-direct-water (number, OpenAI resource use)
> Claim: a median ChatGPT or Codex query uses 0.33 watt-hours and 0.002 milliliters of direct data-center water

Source ([primary-openai-chatgpt-codex-energy-water-report](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)): "It may sound obvious, but the amount of water and power it takes to answer a ChatGPT or Codex query depends on the query. … Median: 0.33 watt-hours, about as much as a TV uses in 15 seconds. … Water consumed at the data center: … Median: 0.002 milliliters, a drop about the size of a sesame seed."

Note: Supported as separate metric medians, not as one observed query.

```python
def check(ctx):
    return ctx.require('openai', r'water and power it takes to answer a ChatGPT or Codex query', r'Median: 0\.33 watt-hours', r'Water consumed at the data center:', r'Median: 0\.002 milliliters', note='Supported as separate metric medians, not as one observed query.')
```

### PASS · t07-us-indirect-water (number, OpenAI resource use)
> Claim: indirect U.S. power-plant water is 0.91 milliliters at the median

Source ([primary-openai-chatgpt-codex-energy-water-report](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)): "Water consumed to generate electricity (U.S. sites only):2 … Median: 0.91 milliliters, about a fifth of a teaspoon."

```python
def check(ctx):
    return ctx.require('openai', r'Water consumed to generate electricity \(U\.S\. sites only\)', r'Median: 0\.91 milliliters')
```

### PASS · t08-heavy-jobs-mean (number, OpenAI resource use)
> Claim: heavy jobs pull average electricity to 2.9 watt-hours

Source ([primary-openai-chatgpt-codex-energy-water-report](https://openai.com/index/how-much-water-and-electricity-does-ai-use/)): "Average: 2.9 watt-hours, a little over two minutes of TV. … The median and average electricity numbers are far apart because a small share of long, demanding jobs, like asking Codex to select a leading drug candidate based on lab data, use a lot more power than the typical query."

```python
def check(ctx):
    return ctx.require('openai', r'Average: 2\.9 watt-hours', r'The median and average electricity numbers are far apart because a small share of long, demanding jobs')
```

### PASS · t09-no-replication (qualifier, Mollick commentary)
> Claim: without independent replication

Source ([x-emollick](https://x.com/emollick/status/2130775776727335120)): "AFFILIATION NOTE (scan): Independent academic commentator (@emollick, Wharton); interpreting OpenAI's company-reported figures without independent replication."

```python
def check(ctx):
    return ctx.require('emollick', r'interpreting OpenAI.s company-reported figures without independent replication')
```

### PASS · t11-mollick-summary (attribution, Mollick commentary)
> Claim: Ethan Mollick notes the 0.33 watt-hour median matches language models from two years ago despite heavier inference per request

Source ([x-emollick](https://x.com/emollick/status/2130775776727335120)): "Surprisingly, the median query of 0.33 Wh is exactly where LLMs were two years ago (&amp; same as doing a Google search back in 2009), despite a lot more inference per query."

```python
def check(ctx):
    return ctx.require('emollick', r'median query of 0\.33 Wh is exactly where LLMs were two years ago.*?despite a lot more inference per query')
```

### PASS · t12-historical-match (comparison, Mollick commentary)
> Claim: the 0.33 watt-hour median matches language models from two years ago

Source ([x-emollick](https://x.com/emollick/status/2130775776727335120)): "Surprisingly, the median query of 0.33 Wh is exactly where LLMs were two years ago (&amp; same as doing a Google search back in 2009), despite a lot more inference per query."

```python
def check(ctx):
    return ctx.require('emollick', r'median query of 0\.33 Wh is exactly where LLMs were two years ago')
```

### PASS · t13-inference-work (comparison, Mollick commentary)
> Claim: heavier inference per request

Source ([x-emollick](https://x.com/emollick/status/2130775776727335120)): "Surprisingly, the median query of 0.33 Wh is exactly where LLMs were two years ago (&amp; same as doing a Google search back in 2009), despite a lot more inference per query."

```python
def check(ctx):
    return ctx.require('emollick', r'LLMs were two years ago.*?despite a lot more inference per query')
```

### PASS · tc01-citation (citation, takeaway 1)

Note: Takeaway 1 cites https://openai.com/index/how-much-water-and-electricity-does-ai-use/, which is listed in the episode sources.json.

```python
def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 1 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 1 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))
```

### PASS · tc02-citation (citation, takeaway 2)

Note: Takeaway 2 cites https://x.com/emollick/status/2130775776727335120, which is listed in the episode sources.json.

```python
def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 2 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 2 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))
```
