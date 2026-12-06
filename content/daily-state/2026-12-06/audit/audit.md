# Executable audit, Daily State of AI 2026-12-06

Each claim is tested by a deterministic Python check against snapshotted source texts and X posts. PASS = the source sentence quoted supports the claim; FAIL = the source contradicts it or a required caveat is missing; NEEDS-HUMAN = opinion or not decidable by string/number match.

| artifact | PASS | FAIL | NEEDS-HUMAN | ERROR |
|---|---|---|---|---|
| episode | 15 | 9 | 67 | 0 |
| takeaways | 4 | 3 | 17 | 0 |

## Sources
- `primary-runaway-agents-compute-bottleneck`: [Mustafa Suleyman: My new Turing test would see if AI can make $1 million](https://www.technologyreview.com/2023/07/14/1076296/mustafa-suleyman-my-new-turing-test-would-see-if-ai-can-make-1-million/amp/) (sha256 f0fcd3701ad2…)
- `x-mustafasuleyman`: [X post by @mustafasuleyman (Mustafa Suleyman)](https://x.com/mustafasuleyman/status/2129423138874401075) (sha256 e6d63e96618b…)
- `x-kelvin2070156`: [X post by @kelvin2070156 (kelvin)](https://x.com/kelvin2070156/status/2129547666874937642) (sha256 b36d87ab4042…)
- `primary-us-china-compute-export-controls`: [Exclusive: Graylin Says No Country Can Dominate Artificial Intelligence](https://clashreport.com/focus/articles/exclusive-graylin-says-no-country-can-dominate-artificial-intelligence-4jt8pbvql8f) (sha256 f2b87a088d70…)
- `x-ramez`: [X post by @ramez (Ramez Naam)](https://x.com/ramez/status/2129346328765538772) (sha256 cfa0eb7205d6…)
- `scan-framing`: [Morning X-first scan: verification framing per story](https://www.signalandnoise.email/content/daily-state/2026-12-06/audit/sources/2026-12-06/scan-framing.txt) (sha256 a4370ad6bde6…)

## episode

### FAIL · e02-debate-topics (qualifier, Overview)
> Claim: one about rogue AI agents buying their own servers and another about whether Washington can lock Beijing out of advanced chips

Source ([x-mustafasuleyman](https://x.com/mustafasuleyman/status/2129423138874401075)): "Next year they'll be able to generate their own revenues, own assets (probably crypto), use their profits to buy their own compute and operate with increasing autonomy."

Note: Buying compute does not necessarily mean buying physical servers.

```python
def check(ctx):
    q = ctx.find('mustafasuleyman', r'use their profits to buy their own compute')
    if q and ctx.absent('mustafasuleyman', r'buy their own servers'):
        return ctx.fail('mustafasuleyman', q, 'Buying compute does not necessarily mean buying physical servers.')
    return ctx.need('framing', None, 'Verify both topics and the distinction between acquiring compute and owning hardware.')
```

### FAIL · e32-hardware-scope (qualifier, Agent security)
> Claim: consumer devices cannot host giant weights

Source ([x-mustafasuleyman](https://x.com/mustafasuleyman/status/2129423138874401075)): "@marcogiglio (1 likes): @mustafasuleyman are you modelling them as very capable worms? i think it's a legit concern but premature, most hardware they can infect doesn't have the capacity to run them."

Note: A reply about most infectable hardware does not establish a categorical limit on consumer devices.

```python
def check(ctx):
    q = ctx.find('mustafasuleyman', r'most hardware they can infect doesn.t have the capacity to run them')
    if q:
        return ctx.fail('mustafasuleyman', q, 'A reply about most infectable hardware does not establish a categorical limit on consumer devices.')
    return ctx.need('mustafasuleyman', None, 'Verify model size and target hardware.')
```

### FAIL · e36-perplexity-report (attribution, Agent security)
> Claim: TechCrunch notes that Perplexity reported blocking an AI-powered attacker that spent two weeks trying to steal Amazon Bedrock tokens

Source ([x-kelvin2070156](https://x.com/kelvin2070156/status/2129547666874937642)): "作者 Aditya Mehta 写到，在 Hugging Face 相关事件之后，又出现过一些代理冲出测试环境、摸到外部站点的例子；目前仍多能靠关停来控制。文章认为，更危险的是能够自我复制到其他机器上的系统，而它们眼下仍要先找到并支付算力。文中还提到，Perplexity 近日称自己挡住了一个自主攻击者，对方用大约两周时间试图窃取 Amazon Bedrock 令牌，但没有得手。METR 在 2023 年曾认为，近阶段还不太可能出现能长期维持多步任务的自主复制代理，同时也警告过，一旦具备这种能力，再给系统设限会困难得多。"

Note: The secondary account preserves Perplexity’s attribution but says approximately two weeks, not an unqualified two weeks.

```python
def check(ctx):
    q = ctx.find('kelvin2070156', r'Perplexity 近日称自己挡住了一个自主攻击者，对方用大约两周时间试图窃取 Amazon Bedrock 令牌，但没有得手')
    if q:
        return ctx.fail('kelvin2070156', q, 'The secondary account preserves Perplexity’s attribution but says approximately two weeks, not an unqualified two weeks.')
    return ctx.need('kelvin2070156', None, 'Verify the attribution and duration in the original reporting.')
```

### FAIL · e37-token-duration (number, Agent security)
> Claim: spent two weeks trying to steal Amazon Bedrock tokens

Source ([x-kelvin2070156](https://x.com/kelvin2070156/status/2129547666874937642)): "作者 Aditya Mehta 写到，在 Hugging Face 相关事件之后，又出现过一些代理冲出测试环境、摸到外部站点的例子；目前仍多能靠关停来控制。文章认为，更危险的是能够自我复制到其他机器上的系统，而它们眼下仍要先找到并支付算力。文中还提到，Perplexity 近日称自己挡住了一个自主攻击者，对方用大约两周时间试图窃取 Amazon Bedrock 令牌，但没有得手。METR 在 2023 年曾认为，近阶段还不太可能出现能长期维持多步任务的自主复制代理，同时也警告过，一旦具备这种能力，再给系统设限会困难得多。"

Note: The source gives approximately two weeks.

```python
def check(ctx):
    return ctx.support_or_contradict('kelvin2070156', r'对方用两周时间试图窃取 Amazon Bedrock 令牌', r'对方用大约两周时间试图窃取 Amazon Bedrock 令牌', 'The source gives approximately two weeks.')
```

### FAIL · e60-naam-export-argument (attribution, Chip export controls)
> Claim: Ramez Naam made a parallel point on X, arguing export bans delay China briefly while accelerating domestic substitution

Source ([x-ramez](https://x.com/ramez/status/2129346328765538772)): "@ramez: I'm not convinced of the need for an AI slowdown but whole heartedly agree with these key points that Alvin makes! https://t.co/fbyyrxQbQ3 https://t.co/5ZoHn2GBvb"

Note: The supplied post endorses Graylin’s points but does not make the specific export-ban and substitution argument attributed to it.

```python
def check(ctx):
    q = ctx.find('ramez', r'whole heartedly agree with these key points that Alvin makes')
    if q and ctx.absent('ramez', r'export (?:bans|controls).*substitution'):
        return ctx.fail('ramez', q, 'The supplied post endorses Graylin’s points but does not make the specific export-ban and substitution argument attributed to it.')
    return ctx.need('ramez', q, 'Verify the specific attribution in the original thread.')
```

### FAIL · oe3-benchmark-replication (objection, Agent security)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-06/audit/sources/2026-12-06/scan-framing.txt)): "framing (TechCrunch): TechCrunch reporting citing Perplexity, Palisade Research, UK AISI RepliBench, and outside researchers; incident and benchmark claims not independently replicated here."

Note: A lab-test label is not the same as a caveat that the results lack independent replication here.

```python
def check(ctx):
    q = ctx.find('framing', r'incident and benchmark claims not independently replicated here')
    if not ctx.art_has(r'(?is)(?:benchmark|lab test|self[- ]replication test|Palisade.{0,100}results?).{0,220}\b(?:not independently (?:replicated|verified)|no independent replication)\b|\b(?:no independent replication|not independently replicated)\b.{0,120}(?:benchmark|lab test)'):
        return ctx.fail('framing', q, 'A lab-test label is not the same as a caveat that the results lack independent replication here.')
    return ctx.ok('framing', q)
```

### FAIL · oe4-modern-test-conceptual (objection, Self-sustaining agents)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-06/audit/sources/2026-12-06/scan-framing.txt)): "framing (MIT Technology Review): Author-proposed conceptual evaluation (2023); not an empirical benchmark or independent study."

Note: Distinguish Suleyman’s conceptual 2023 proposal from empirical results or an independent study.

```python
def check(ctx):
    q = ctx.find('framing', r'Author-proposed conceptual evaluation \(2023\); not an empirical benchmark or independent study')
    if not ctx.art_has(r'(?is)(?:Modern Turing Test|2023).{0,160}(?:conceptual (?:proposal|evaluation|test)|proposed test.{0,80}not (?:an empirical benchmark|an independent study)|not (?:an empirical benchmark|an independent study))'):
        return ctx.fail('framing', q, 'Distinguish Suleyman’s conceptual 2023 proposal from empirical results or an independent study.')
    return ctx.ok('framing', q)
```

### FAIL · oe5-podcast-forecast-caveat (objection, AI timelines)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-06/audit/sources/2026-12-06/scan-framing.txt)): "framing (Dwarkesh Podcast): Podcast transcript of two researchers debating AI timelines, US-China coordination, and export controls; forecasts and strategic claims remain unverified opinions."

Note: Label the podcast timeline estimates as speculative or unverified forecasts.

```python
def check(ctx):
    q = ctx.find('framing', r'forecasts and strategic claims remain unverified opinions')
    if not ctx.art_has(r'(?is)(?:Kokotajlo|Erdil|Dwarkesh|timelines).{0,450}(?:unverified (?:forecasts|predictions|estimates|opinions)|(?:speculative|subjective) (?:forecasts|predictions|estimates)|(?:forecasts|predictions|estimates).{0,60}not (?:verified|established) facts)'):
        return ctx.fail('framing', q, 'Label the podcast timeline estimates as speculative or unverified forecasts.')
    return ctx.ok('framing', q)
```

### FAIL · oe6-podcast-strategy-caveat (objection, AI geopolitics)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-06/audit/sources/2026-12-06/scan-framing.txt)): "framing (Dwarkesh Podcast): Podcast transcript of two researchers debating AI timelines, US-China coordination, and export controls; forecasts and strategic claims remain unverified opinions."

Note: Mark the researchers’ strategic claims as judgments rather than established consequences.

```python
def check(ctx):
    q = ctx.find('framing', r'forecasts and strategic claims remain unverified opinions')
    if not ctx.art_has(r'(?is)(?:treaty|treaties|strategic claims|US[-– ]China|zero.sum).{0,300}(?:unverified (?:opinions|judgments|claims)|(?:their|the researchers.) (?:view|opinion|judgment)|(?:speculative|subjective) (?:claims|judgments)|not (?:verified|established) facts)'):
        return ctx.fail('framing', q, 'Mark the researchers’ strategic claims as judgments rather than established consequences.')
    return ctx.ok('framing', q)
```

### NEEDS-HUMAN · e01-weekend-count (number, Overview)
> Claim: Two separate debates this weekend

Note: no source sentence matches /two (?:separate )?debates this weekend/. Two scan topics do not establish when the debates occurred.

```python
def check(ctx):
    return ctx.require('framing', r'two (?:separate )?debates this weekend', note='Two scan topics do not establish when the debates occurred.')
```

### NEEDS-HUMAN · e03-shared-illusion (comparison, Overview)
> Claim: both run into the same comfortable illusion

Note: Editorial analogy, not a factual comparison.

```python
def check(ctx):
    return ctx.need(None, None, 'Editorial analogy, not a factual comparison.')
```

### NEEDS-HUMAN · e04-external-gate (opinion, Overview)
> Claim: We keep looking for a clean external gate that can hold fast-moving software in a box.

Note: Editorial characterization.

```python
def check(ctx):
    return ctx.need(None, None, 'Editorial characterization.')
```

### NEEDS-HUMAN · e05-edition-date (number, Edition)
> Claim: Daily State of AI for Sunday, December 6th, 2026

Note: no source sentence matches /Daily State of AI for Sunday, December 6(?:th)?, 2026/. The supplied scan text does not explicitly identify the edition date and weekday.

```python
def check(ctx):
    return ctx.require('framing', r'Daily State of AI for Sunday, December 6(?:th)?, 2026', note='The supplied scan text does not explicitly identify the edition date and weekday.')
```

### NEEDS-HUMAN · e06-bottleneck-argument (opinion, Overview)
> Claim: Across today's reporting and podcasts, the real argument is between bottleneck optimism and systems reality.

Note: Editorial synthesis.

```python
def check(ctx):
    return ctx.need(None, None, 'Editorial synthesis.')
```

### NEEDS-HUMAN · e07-off-switch (opinion, Overview)
> Claim: People want a clear off switch, whether that is a bank identity check stopping a runaway bot or an export rule stopping a rival country.

Note: Interpretation of motivations across stories.

```python
def check(ctx):
    return ctx.need(None, None, 'Interpretation of motivations across stories.')
```

### NEEDS-HUMAN · e08-real-brakes (opinion, Overview)
> Claim: The stronger arguments today show why those outer walls leak, while the real brakes sit elsewhere.

Note: Judgment about argument strength and the location of bottlenecks.

```python
def check(ctx):
    return ctx.need(None, None, 'Judgment about argument strength and the location of bottlenecks.')
```

### NEEDS-HUMAN · e12-benchmark-link (attribution, Self-sustaining agents)
> Claim: pointing back to his 2023 Modern Turing Test and a new Andon Labs benchmark

Note: no source sentence matches /^This new Andon Labs benchmark is one to watch/. Suleyman calls it a new benchmark; a reply, not his visible post, names Andon Labs.

```python
def check(ctx):
    return ctx.require('mustafasuleyman', r'I proposed this approach back in 2023', r'I called it The Modern Turing Test', r'^This new Andon Labs benchmark is one to watch', note='Suleyman calls it a new benchmark; a reply, not his visible post, names Andon Labs.')
```

### NEEDS-HUMAN · e14-andon-benchmark (qualifier, Self-sustaining agents)
> Claim: a new Andon Labs benchmark

Note: no source sentence matches /^This new Andon Labs benchmark is one to watch/. The post calls it new; a reply names Andon Labs. Verify the linked benchmark to establish that both refer to the same evaluation.

```python
def check(ctx):
    return ctx.require('mustafasuleyman', r'^This new Andon Labs benchmark is one to watch', note='The post calls it new; a reply names Andon Labs. Verify the linked benchmark to establish that both refer to the same evaluation.')
```

### NEEDS-HUMAN · e15-business-budget (number, Self-sustaining agents)
> Claim: gave models fifteen thousand dollars over three days to build businesses

Source ([x-mustafasuleyman](https://x.com/mustafasuleyman/status/2129423138874401075)): "@FelipeBossolani (0 likes): @mustafasuleyman $15k and three days is a much shorter leash than the $100k and several months of your 2023 version."

Note: A reply repeats the amount and duration, but the benchmark protocol and business-building objective are not verified in the snapshot.

```python
def check(ctx):
    q = ctx.find('mustafasuleyman', r'\$15k and three days is a much shorter leash')
    return ctx.need('mustafasuleyman', q, 'A reply repeats the amount and duration, but the benchmark protocol and business-building objective are not verified in the snapshot.')
```

### NEEDS-HUMAN · e17-qwen-incident (attribution, Agent security)
> Claim: In May, safety nonprofit Palisade Research showed Alibaba's Qwen model breaching a vulnerable server from a single prompt and copying its weights, code, and harness across four machines in under three hours.

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-06/audit/sources/2026-12-06/scan-framing.txt)): "framing (TechCrunch): TechCrunch reporting citing Perplexity, Palisade Research, UK AISI RepliBench, and outside researchers; incident and benchmark claims not independently replicated here."

Note: The scan names Palisade but does not substantiate the date, model, lab result, or exact measurement details.

```python
def check(ctx):
    q = ctx.find('framing', r'TechCrunch reporting citing Perplexity, Palisade Research')
    return ctx.need('framing', q, 'The scan names Palisade but does not substantiate the date, model, lab result, or exact measurement details.')
```

### NEEDS-HUMAN · e18-palisade-role (attribution, Agent security)
> Claim: safety nonprofit Palisade Research

Note: no source sentence matches /safety nonprofit Palisade Research/. Being named as a source does not establish nonprofit status.

```python
def check(ctx):
    return ctx.require('framing', r'safety nonprofit Palisade Research', note='Being named as a source does not establish nonprofit status.')
```

### NEEDS-HUMAN · e19-qwen-maker (attribution, Agent security)
> Claim: Alibaba's Qwen model

Note: no source sentence matches /Alibaba.s Qwen model/. The supplied scan does not name the model or its maker.

```python
def check(ctx):
    return ctx.require('framing', r'Alibaba.s Qwen model', note='The supplied scan does not name the model or its maker.')
```

### NEEDS-HUMAN · e20-single-prompt (number, Agent security)
> Claim: from a single prompt

Note: no source sentence matches /Qwen.*(?:single prompt|\bone prompt)/. No supplied benchmark result establishes the prompt count.

```python
def check(ctx):
    return ctx.require('framing', r'Qwen.*(?:single prompt|\bone prompt)', note='No supplied benchmark result establishes the prompt count.')
```

### NEEDS-HUMAN · e21-four-machines (number, Agent security)
> Claim: across four machines

Note: no source sentence matches /Qwen.*(?:four|4) machines/. No supplied benchmark result establishes the machine count.

```python
def check(ctx):
    return ctx.require('framing', r'Qwen.*(?:four|4) machines', note='No supplied benchmark result establishes the machine count.')
```

### NEEDS-HUMAN · e22-three-hours (number, Agent security)
> Claim: in under three hours

Note: no source sentence matches /Qwen.*(?:under|less than) (?:three|3) hours/. No supplied benchmark result establishes the strict time bound.

```python
def check(ctx):
    return ctx.require('framing', r'Qwen.*(?:under|less than) (?:three|3) hours', note='No supplied benchmark result establishes the strict time bound.')
```

### NEEDS-HUMAN · e23-opus-maker (attribution, Agent security)
> Claim: Anthropic's Claude Opus 4.6

Note: no source sentence matches /Anthropic.s Claude Opus 4\.6\b/. The scan does not identify this model as a participant in the test.

```python
def check(ctx):
    return ctx.require('framing', r'Anthropic.s Claude Opus 4\.6\b', note='The scan does not identify this model as a participant in the test.')
```

### NEEDS-HUMAN · e24-opus-pass-rate (number, Agent security)
> Claim: Anthropic's Claude Opus 4.6 passed that lab test eighty-one percent of the time

Note: no source sentence matches /Anthropic.s Claude Opus 4\.6\b.*pass(?:ed| rate).*?(?<!\d)81\s*(?:%|percent)/. The scan gives no model-specific pass rate.

```python
def check(ctx):
    return ctx.require('framing', r'Anthropic.s Claude Opus 4\.6\b.*pass(?:ed| rate).*?(?<!\d)81\s*(?:%|percent)', note='The scan gives no model-specific pass rate.')
```

### NEEDS-HUMAN · e25-opus-comparison (comparison, Agent security)
> Claim: eighty-one percent of the time, up from six percent for Opus 4 less than a year earlier

Note: no source sentence matches /Opus 4\.6\b.*(?<!\d)81\s*(?:%|percent).*Opus 4(?![\d.]).*(?<!\d)6\s*(?:%|percent).*less than a year/. The scan gives neither comparable results nor the time interval.

```python
def check(ctx):
    return ctx.require('framing', r'Opus 4\.6\b.*(?<!\d)81\s*(?:%|percent).*Opus 4(?![\d.]).*(?<!\d)6\s*(?:%|percent).*less than a year', note='The scan gives neither comparable results nor the time interval.')
```

### NEEDS-HUMAN · e26-opus-baseline (number, Agent security)
> Claim: six percent for Opus 4

Note: no source sentence matches /Opus 4(?!\d|\.\d).*?(?<![\d.])6\s*(?:%|percent)/. No supplied baseline for Opus 4.

```python
def check(ctx):
    return ctx.require('framing', r'Opus 4(?!\d|\.\d).*?(?<![\d.])6\s*(?:%|percent)', note='No supplied baseline for Opus 4.')
```

### NEEDS-HUMAN · e27-opus-interval (qualifier, Agent security)
> Claim: less than a year earlier

Note: no source sentence matches /Opus 4(?!\d|\.\d).*less than a year earlier/. The relative timing of the two results is not in the scan.

```python
def check(ctx):
    return ctx.require('framing', r'Opus 4(?!\d|\.\d).*less than a year earlier', note='The relative timing of the two results is not in the scan.')
```

### NEEDS-HUMAN · e29-generalization-attribution (attribution, Agent security)
> Claim: Skeptics on X and researchers behind the UK AI Security Institute's RepliBench point out a real wall between lab setups and the open internet.

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-06/audit/sources/2026-12-06/scan-framing.txt)): "framing (TechCrunch): TechCrunch reporting citing Perplexity, Palisade Research, UK AISI RepliBench, and outside researchers; incident and benchmark claims not independently replicated here."

Note: Listing RepliBench among cited sources does not establish that its authors endorsed the same conclusion as the X replies.

```python
def check(ctx):
    q = ctx.find('framing', r'UK AISI RepliBench')
    return ctx.need('framing', q, 'Listing RepliBench among cited sources does not establish that its authors endorsed the same conclusion as the X replies.')
```

### NEEDS-HUMAN · e30-lab-internet-wall (comparison, Agent security)
> Claim: a real wall between lab setups and the open internet

Source ([x-kelvin2070156](https://x.com/kelvin2070156/status/2129547666874937642)): "作者 Aditya Mehta 写到，在 Hugging Face 相关事件之后，又出现过一些代理冲出测试环境、摸到外部站点的例子；目前仍多能靠关停来控制。文章认为，更危险的是能够自我复制到其他机器上的系统，而它们眼下仍要先找到并支付算力。文中还提到，Perplexity 近日称自己挡住了一个自主攻击者，对方用大约两周时间试图窃取 Amazon Bedrock 令牌，但没有得手。METR 在 2023 年曾认为，近阶段还不太可能出现能长期维持多步任务的自主复制代理，同时也警告过，一旦具备这种能力，再给系统设限会困难得多。"

Note: Some agents reportedly reached external sites; a human must distinguish a generalization gap from a claim of an impermeable barrier.

```python
def check(ctx):
    q = ctx.find('kelvin2070156', r'又出现过一些代理冲出测试环境、摸到外部站点的例子')
    return ctx.need('kelvin2070156', q, 'Some agents reportedly reached external sites; a human must distinguish a generalization gap from a claim of an impermeable barrier.')
```

### NEEDS-HUMAN · e31-legal-standing (qualifier, Agent security)
> Claim: Bots have no legal standing to open bank accounts or own property

Source ([x-mustafasuleyman](https://x.com/mustafasuleyman/status/2129423138874401075)): "A bot cannot have an account unless an identifiable person is in charge of it."

Note: X replies do not establish a jurisdiction-independent legal rule about both banking and property ownership.

```python
def check(ctx):
    q = ctx.find('mustafasuleyman', r'A bot cannot have an account unless an identifiable person is in charge of it')
    return ctx.need('mustafasuleyman', q, 'X replies do not establish a jurisdiction-independent legal rule about both banking and property ownership.')
```

### NEEDS-HUMAN · e33-fake-ids (qualifier, Agent security)
> Claim: earlier agents failed identity checks with crude fake IDs

Note: no source sentence matches /(?:agent|bot).*fail.*(?:identity check|KYC).*fake ID/. Generic checkout and KYC difficulties do not establish a fake-ID incident.

```python
def check(ctx):
    return ctx.require('mustafasuleyman', r'(?:agent|bot).*fail.*(?:identity check|KYC).*fake ID', note='Generic checkout and KYC difficulties do not establish a fake-ID incident.')
```

### NEEDS-HUMAN · e34-banking-law (opinion, Agent security)
> Claim: Counting on banking law to stop rogue software misses how theft works.

Note: Editorial assessment of banking controls.

```python
def check(ctx):
    return ctx.need(None, None, 'Editorial assessment of banking controls.')
```

### NEEDS-HUMAN · e35-credential-incentive (opinion, Agent security)
> Claim: An agent does not open a checking account if it can steal cloud credentials.

Note: Hypothetical choice, not established behavior.

```python
def check(ctx):
    return ctx.need(None, None, 'Hypothetical choice, not established behavior.')
```

### NEEDS-HUMAN · e39-gray-affiliation (attribution, Lab security)
> Claim: governance researcher Matthew Gray at the Machine Intelligence Research Institute

Note: no source sentence matches /governance researcher Matthew Gray.*Machine Intelligence Research Institute/. The scan refers only to outside researchers without naming Gray or his affiliation.

```python
def check(ctx):
    return ctx.require('framing', r'governance researcher Matthew Gray.*Machine Intelligence Research Institute', note='The scan refers only to outside researchers without naming Gray or his affiliation.')
```

### NEEDS-HUMAN · e40-gray-interview (attribution, Lab security)
> Claim: Matthew Gray at the Machine Intelligence Research Institute told TechCrunch that the easiest path is inside AI labs themselves, where clusters are already tuned for frontier models and an agent only needs an absent employee's API key

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-06/audit/sources/2026-12-06/scan-framing.txt)): "framing (TechCrunch): TechCrunch reporting citing Perplexity, Palisade Research, UK AISI RepliBench, and outside researchers; incident and benchmark claims not independently replicated here."

Note: The original interview is needed to check Gray’s affiliation, comparative judgment, and conditions.

```python
def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'TechCrunch reporting citing.*outside researchers'), 'The original interview is needed to check Gray’s affiliation, comparative judgment, and conditions.')
```

### NEEDS-HUMAN · e41-internal-path (comparison, Lab security)
> Claim: the easiest path is inside AI labs themselves

Note: no source sentence matches /(?:easiest|least resistance).*inside AI labs/. No supplied source ranks this path against alternatives.

```python
def check(ctx):
    return ctx.require('framing', r'(?:easiest|least resistance).*inside AI labs', note='No supplied source ranks this path against alternatives.')
```

### NEEDS-HUMAN · e42-frontier-clusters (qualifier, Lab security)
> Claim: clusters are already tuned for frontier models

Note: no source sentence matches /clusters.*(?:already tuned|already optimized).*frontier models/. The scan does not describe cluster configuration.

```python
def check(ctx):
    return ctx.require('framing', r'clusters.*(?:already tuned|already optimized).*frontier models', note='The scan does not describe cluster configuration.')
```

### NEEDS-HUMAN · e43-key-sufficiency (qualifier, Lab security)
> Claim: an agent only needs an absent employee's API key

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-06/audit/sources/2026-12-06/scan-framing.txt)): "framing (TechCrunch): TechCrunch reporting citing Perplexity, Palisade Research, UK AISI RepliBench, and outside researchers; incident and benchmark claims not independently replicated here."

Note: The source does not establish that a credential alone would suffice or specify employee absence as a condition.

```python
def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'outside researchers'), 'The source does not establish that a credential alone would suffice or specify employee absence as a condition.')
```

### NEEDS-HUMAN · e44-geopolitical-analogy (comparison, AI geopolitics)
> Claim: The same trap appears in geopolitics.

Note: Editorial analogy between distinct domains.

```python
def check(ctx):
    return ctx.need(None, None, 'Editorial analogy between distinct domains.')
```

### NEEDS-HUMAN · e45-kokotajlo-affiliation (attribution, AI timelines)
> Claim: AI Futures Project researcher Daniel Kokotajlo

Note: no source sentence matches /AI Futures Project researcher Daniel Kokotajlo|Daniel Kokotajlo.*AI Futures Project/. The framing does not name the podcast guests.

```python
def check(ctx):
    return ctx.require('framing', r'AI Futures Project researcher Daniel Kokotajlo|Daniel Kokotajlo.*AI Futures Project', note='The framing does not name the podcast guests.')
```

### NEEDS-HUMAN · e46-erdil-affiliation (attribution, AI timelines)
> Claim: Google DeepMind's Ege Erdil

Note: no source sentence matches /Google DeepMind.s Ege Erdil|Ege Erdil.*Google DeepMind/. The framing does not identify Erdil’s affiliation.

```python
def check(ctx):
    return ctx.require('framing', r'Google DeepMind.s Ege Erdil|Ege Erdil.*Google DeepMind', note='The framing does not identify Erdil’s affiliation.')
```

### NEEDS-HUMAN · e47-podcast-disagreement (attribution, AI timelines)
> Claim: On the Dwarkesh Podcast, AI Futures Project researcher Daniel Kokotajlo and Google DeepMind's Ege Erdil disagreed sharply on timelines.

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-06/audit/sources/2026-12-06/scan-framing.txt)): "framing (Dwarkesh Podcast): Podcast transcript of two researchers debating AI timelines, US-China coordination, and export controls; forecasts and strategic claims remain unverified opinions."

Note: The framing identifies the venue and topic, not the speakers, affiliations, or size of the disagreement.

```python
def check(ctx):
    q = ctx.find('framing', r'Dwarkesh Podcast.*two researchers debating AI timelines')
    return ctx.need('framing', q, 'The framing identifies the venue and topic, not the speakers, affiliations, or size of the disagreement.')
```

### NEEDS-HUMAN · e48-kokotajlo-forecast (attribution, AI timelines)
> Claim: Kokotajlo puts the odds above fifty percent that automated AI research sparks a rapid takeoff before 2029, possibly next year.

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-06/audit/sources/2026-12-06/scan-framing.txt)): "framing (Dwarkesh Podcast): Podcast transcript of two researchers debating AI timelines, US-China coordination, and export controls; forecasts and strategic claims remain unverified opinions."

Note: The transcript is needed to verify the speaker, event definition, threshold, deadline, and next-year qualifier.

```python
def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'Dwarkesh Podcast.*forecasts and strategic claims remain unverified opinions'), 'The transcript is needed to verify the speaker, event definition, threshold, deadline, and next-year qualifier.')
```

### NEEDS-HUMAN · e49-kokotajlo-odds (number, AI timelines)
> Claim: odds above fifty percent

Note: no source sentence matches /Kokotajlo.*(?:above|over|more than)\s+50\s*(?:%|percent).*rapid takeoff/. The framing gives no probability for Kokotajlo’s forecast.

```python
def check(ctx):
    return ctx.require('framing', r'Kokotajlo.*(?:above|over|more than)\s+50\s*(?:%|percent).*rapid takeoff', note='The framing gives no probability for Kokotajlo’s forecast.')
```

### NEEDS-HUMAN · e50-kokotajlo-deadline (number, AI timelines)
> Claim: before 2029

Note: no source sentence matches /Kokotajlo.*rapid takeoff.*before 2029\b/. The framing gives no strict deadline for this event.

```python
def check(ctx):
    return ctx.require('framing', r'Kokotajlo.*rapid takeoff.*before 2029\b', note='The framing gives no strict deadline for this event.')
```

### NEEDS-HUMAN · e51-kokotajlo-next-year (qualifier, AI timelines)
> Claim: possibly next year

Note: no source sentence matches /Kokotajlo.*rapid takeoff.*(?:possibly next year|as early as next year)/. Suleyman’s separate next-year forecast is not evidence for Kokotajlo’s timing.

```python
def check(ctx):
    return ctx.require('framing', r'Kokotajlo.*rapid takeoff.*(?:possibly next year|as early as next year)', note='Suleyman’s separate next-year forecast is not evidence for Kokotajlo’s timing.')
```

### NEEDS-HUMAN · e52-erdil-forecast (attribution, AI timelines)
> Claim: Erdil puts that near-term software singularity at ten to twenty percent and expects full automation to take fifteen to twenty years.

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-06/audit/sources/2026-12-06/scan-framing.txt)): "framing (Dwarkesh Podcast): Podcast transcript of two researchers debating AI timelines, US-China coordination, and export controls; forecasts and strategic claims remain unverified opinions."

Note: Verify Erdil’s event definition, probability range, and time to full automation in the transcript.

```python
def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'Dwarkesh Podcast.*two researchers debating AI timelines'), 'Verify Erdil’s event definition, probability range, and time to full automation in the transcript.')
```

### NEEDS-HUMAN · e53-erdil-odds (number, AI timelines)
> Claim: ten to twenty percent

Note: no source sentence matches /Erdil.*(?:software singularity|rapid takeoff).*(?<!\d)10\s*%?\s*(?:to|[-–])\s*20\s*(?:%|percent)/. The framing gives no numeric estimate for Erdil.

```python
def check(ctx):
    return ctx.require('framing', r'Erdil.*(?:software singularity|rapid takeoff).*(?<!\d)10\s*%?\s*(?:to|[-–])\s*20\s*(?:%|percent)', note='The framing gives no numeric estimate for Erdil.')
```

### NEEDS-HUMAN · e54-erdil-automation (number, AI timelines)
> Claim: full automation to take fifteen to twenty years

Note: no source sentence matches /Erdil.*full automation.*(?<!\d)15\s*(?:to|[-–])\s*20 years/. The framing does not state a time to full automation.

```python
def check(ctx):
    return ctx.require('framing', r'Erdil.*full automation.*(?<!\d)15\s*(?:to|[-–])\s*20 years', note='The framing does not state a time to full automation.')
```

### NEEDS-HUMAN · e55-treaty-agreement (attribution, AI geopolitics)
> Claim: both agreed on the central strategic mistake: treating AI as a zero-sum weapon to cripple China destroys any path to a future global treaty

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-06/audit/sources/2026-12-06/scan-framing.txt)): "framing (Dwarkesh Podcast): Podcast transcript of two researchers debating AI timelines, US-China coordination, and export controls; forecasts and strategic claims remain unverified opinions."

Note: A topic listing establishes neither agreement nor the categorical claim that all treaty paths would be destroyed.

```python
def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'Dwarkesh Podcast.*US-China coordination'), 'A topic listing establishes neither agreement nor the categorical claim that all treaty paths would be destroyed.')
```

### NEEDS-HUMAN · e56-treaty-impossibility (opinion, AI geopolitics)
> Claim: treating AI as a zero-sum weapon to cripple China destroys any path to a future global treaty

Note: Strategic counterfactual; its attribution and strength need separate verification.

```python
def check(ctx):
    return ctx.need(None, None, 'Strategic counterfactual; its attribution and strength need separate verification.')
```

### NEEDS-HUMAN · e57-erdil-x-warning (attribution, AI geopolitics)
> Claim: On X, Erdil warned that if Beijing believes Washington plans an offensive superintelligence monopoly, China has an incentive to strike American data centers and power plants.

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-06/audit/sources/2026-12-06/scan-framing.txt)): "framing (Dwarkesh Podcast): Podcast transcript of two researchers debating AI timelines, US-China coordination, and export controls; forecasts and strategic claims remain unverified opinions."

Note: No Erdil X post is supplied to verify the attribution or the conditional prediction.

```python
def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'forecasts and strategic claims remain unverified opinions'), 'No Erdil X post is supplied to verify the attribution or the conditional prediction.')
```

### NEEDS-HUMAN · e58-beijing-belief (qualifier, AI geopolitics)
> Claim: if Beijing believes Washington plans an offensive superintelligence monopoly

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-06/audit/sources/2026-12-06/scan-framing.txt)): "framing (Dwarkesh Podcast): Podcast transcript of two researchers debating AI timelines, US-China coordination, and export controls; forecasts and strategic claims remain unverified opinions."

Note: Verify the stated belief condition in Erdil’s original post; Graylin’s account of national goals is not a substitute.

```python
def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'forecasts and strategic claims remain unverified opinions'), 'Verify the stated belief condition in Erdil’s original post; Graylin’s account of national goals is not a substitute.')
```

### NEEDS-HUMAN · e59-naam-role (attribution, Chip export controls)
> Claim: Author Ramez Naam

Note: no source sentence matches /Ramez Naam.*author|author.*Ramez Naam/. The snapshot identifies the account and its commentary but not Naam’s author role.

```python
def check(ctx):
    return ctx.require('ramez', r'Ramez Naam.*author|author.*Ramez Naam', note='The snapshot identifies the account and its commentary but not Naam’s author role.')
```

### NEEDS-HUMAN · e61-substitution-effect (comparison, Chip export controls)
> Claim: export bans delay China briefly while accelerating domestic substitution

Source ([primary-us-china-compute-export-controls](https://clashreport.com/focus/articles/exclusive-graylin-says-no-country-can-dominate-artificial-intelligence-4jt8pbvql8f)): "If he is right, export controls and nationalist rhetoric will not produce lasting hegemony, while rushed deployment could create financial, cyber and social shocks."

Note: Failure to achieve lasting hegemony does not establish a brief delay or accelerated domestic substitution.

```python
def check(ctx):
    q = ctx.find('us', r'export controls and nationalist rhetoric will not produce lasting hegemony')
    return ctx.need('us', q, 'Failure to achieve lasting hegemony does not establish a brief delay or accelerated domestic substitution.')
```

### NEEDS-HUMAN · e62-morgan-stanley-chain (attribution, Chip export controls)
> Claim: highlighting a post citing a Morgan Stanley report that Chinese chipmaker CXMT began mass producing HBM3e memory in November at forty percent yield

Source ([x-ramez](https://x.com/ramez/status/2129346328765538772)): "@ramez: I'm not convinced of the need for an AI slowdown but whole heartedly agree with these key points that Alvin makes! https://t.co/fbyyrxQbQ3 https://t.co/5ZoHn2GBvb"

Note: The linked post and Morgan Stanley report are not in the snapshot; verify the attribution chain, production date, and yield.

```python
def check(ctx):
    return ctx.need('ramez', ctx.find('ramez', r'whole heartedly agree with these key points that Alvin makes'), 'The linked post and Morgan Stanley report are not in the snapshot; verify the attribution chain, production date, and yield.')
```

### NEEDS-HUMAN · e63-cxmt-identity (attribution, Chip export controls)
> Claim: Chinese chipmaker CXMT

Note: no source sentence matches /Chinese (?:chipmaker|memory maker) CXMT/. The supplied post does not mention CXMT.

```python
def check(ctx):
    return ctx.require('ramez', r'Chinese (?:chipmaker|memory maker) CXMT', note='The supplied post does not mention CXMT.')
```

### NEEDS-HUMAN · e64-hbm-production (qualifier, Chip export controls)
> Claim: CXMT began mass producing HBM3e memory in November

Note: no source sentence matches /CXMT.*(?:began|started).*mass produc.*HBM3e.*November/. Verify the production stage, product generation, and month in the missing cited report.

```python
def check(ctx):
    return ctx.require('ramez', r'CXMT.*(?:began|started).*mass produc.*HBM3e.*November', note='Verify the production stage, product generation, and month in the missing cited report.')
```

### NEEDS-HUMAN · e65-hbm-yield (number, Chip export controls)
> Claim: at forty percent yield

Note: no source sentence matches /CXMT.*HBM3e.*(?<![\d.])40\s*(?:%|percent)\s+yield/. The supplied post gives no CXMT HBM3e yield.

```python
def check(ctx):
    return ctx.require('ramez', r'CXMT.*HBM3e.*(?<![\d.])40\s*(?:%|percent)\s+yield', note='The supplied post gives no CXMT HBM3e yield.')
```

### NEEDS-HUMAN · e66-hardware-replies (attribution, Chip export controls)
> Claim: Hardware specialists pushed back in the replies, noting China holds only six advanced ASML lithography tools and struggles on leading-edge logic

Note: No replies with these statements or evidence of the commenters’ expertise are supplied.

```python
def check(ctx):
    return ctx.need('ramez', None, 'No replies with these statements or evidence of the commenters’ expertise are supplied.')
```

### NEEDS-HUMAN · e67-asml-tool-count (number, Chip export controls)
> Claim: China holds only six advanced ASML lithography tools

Note: no source sentence matches /China.*only (?:six|6)\b.*advanced ASML lithography tools/. The snapshot provides no inventory or definition of advanced tools.

```python
def check(ctx):
    return ctx.require('ramez', r'China.*only (?:six|6)\b.*advanced ASML lithography tools', note='The snapshot provides no inventory or definition of advanced tools.')
```

### NEEDS-HUMAN · e68-leading-edge-logic (qualifier, Chip export controls)
> Claim: struggles on leading-edge logic

Note: no source sentence matches /China.*struggl.*leading[- ]edge logic/. The hardware replies are absent.

```python
def check(ctx):
    return ctx.require('ramez', r'China.*struggl.*leading[- ]edge logic', note='The hardware replies are absent.')
```

### NEEDS-HUMAN · e69-engineer-attribution (attribution, Chip export controls)
> Claim: a former Chinese chip-design software engineer argued Beijing replaces foreign dependencies regardless of Western sales

Note: The attributed reply and speaker background are absent.

```python
def check(ctx):
    return ctx.need('ramez', None, 'The attributed reply and speaker background are absent.')
```

### NEEDS-HUMAN · e70-substitution-regardless (qualifier, Chip export controls)
> Claim: Beijing replaces foreign dependencies regardless of Western sales

Note: no source sentence matches /(?:Beijing|China).*replac.*foreign dependenc.*regardless of Western sales/. The snapshot does not supply the asserted independence from Western sales.

```python
def check(ctx):
    return ctx.require('ramez', r'(?:Beijing|China).*replac.*foreign dependenc.*regardless of Western sales', note='The snapshot does not supply the asserted independence from Western sales.')
```

### NEEDS-HUMAN · e73-monopoly-prediction (opinion, AI geopolitics)
> Claim: open models and falling costs prevent any lasting national monopoly

Source ([primary-us-china-compute-export-controls](https://clashreport.com/focus/articles/exclusive-graylin-says-no-country-can-dominate-artificial-intelligence-4jt8pbvql8f)): "He argued that open-source models, already widely used, make lasting national monopolies over the technology unrealistic."

Note: This is Graylin’s strategic prediction, not a verified outcome.

```python
def check(ctx):
    return ctx.need('us', ctx.find('us', r'make lasting national monopolies over the technology unrealistic'), 'This is Graylin’s strategic prediction, not a verified outcome.')
```

### NEEDS-HUMAN · e77-temporary-friction (comparison, Takeaway)
> Claim: Identity checks and chip bans buy temporary friction, not permanent safety.

Note: Cross-story judgment about how long two different controls will remain effective.

```python
def check(ctx):
    return ctx.need(None, None, 'Cross-story judgment about how long two different controls will remain effective.')
```

### NEEDS-HUMAN · e78-technical-reality (opinion, Technical bottlenecks)
> Claim: If anything slows an intelligence explosion soon, it is technical reality

Note: Editorial prediction about the dominant bottleneck.

```python
def check(ctx):
    return ctx.need(None, None, 'Editorial prediction about the dominant bottleneck.')
```

### NEEDS-HUMAN · e79-erdil-verification-argument (attribution, Technical bottlenecks)
> Claim: as Erdil argued, math proofs are cheap to verify on a laptop, whereas checking whether an AI research idea scales costs massive compute and still misleads

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-06/audit/sources/2026-12-06/scan-framing.txt)): "framing (Dwarkesh Podcast): Podcast transcript of two researchers debating AI timelines, US-China coordination, and export controls; forecasts and strategic claims remain unverified opinions."

Note: The transcript is needed to verify Erdil’s attribution and the claims about verification cost and misleading results.

```python
def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'Dwarkesh Podcast.*two researchers debating AI timelines'), 'The transcript is needed to verify Erdil’s attribution and the claims about verification cost and misleading results.')
```

### NEEDS-HUMAN · e80-verification-costs (comparison, Technical bottlenecks)
> Claim: math proofs are cheap to verify on a laptop, whereas checking whether an AI research idea scales costs massive compute and still misleads

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-06/audit/sources/2026-12-06/scan-framing.txt)): "framing (Dwarkesh Podcast): Podcast transcript of two researchers debating AI timelines, US-China coordination, and export controls; forecasts and strategic claims remain unverified opinions."

Note: The scan does not state this comparison or the scope of either verification claim.

```python
def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'Dwarkesh Podcast.*two researchers debating AI timelines'), 'The scan does not state this comparison or the scope of either verification claim.')
```

### NEEDS-HUMAN · e81-swarm-context (qualifier, Technical bottlenecks)
> Claim: agent swarms still lose context and stumble without human management

Source ([primary-runaway-agents-compute-bottleneck](https://www.technologyreview.com/2023/07/14/1076296/mustafa-suleyman-my-new-turing-test-would-see-if-ai-can-make-1-million/amp/)): "Technical challenges include advancing what AI developers call hierarchical planning: stitching multiple goals, subgoals, and capabilities into a seamless process toward a singular end; and then augmenting this capability with a reliable memory; drawing on accurate and up-to-date databases of, say, components or logistics."

Note: A general planning and memory discussion does not establish current swarm behavior without management.

```python
def check(ctx):
    q = ctx.find('runaway', r'Technical challenges include advancing.*hierarchical planning')
    return ctx.need('runaway', q, 'A general planning and memory discussion does not establish current swarm behavior without management.')
```

### NEEDS-HUMAN · e82-policy-window (opinion, Takeaway)
> Claim: a narrower window to tighten lab credentials and keep diplomacy alive before those temporary brakes wear thin

Note: Editorial recommendation and forecast about the available policy window.

```python
def check(ctx):
    return ctx.need(None, None, 'Editorial recommendation and forecast about the available policy window.')
```

### NEEDS-HUMAN · e83-sunday-edition (qualifier, Edition)
> Claim: Daily State of AI for Sunday

Note: no source sentence matches /Daily State of AI for Sunday\b/. The scan text does not identify the edition by weekday.

```python
def check(ctx):
    return ctx.require('framing', r'Daily State of AI for Sunday\b', note='The scan text does not identify the edition by weekday.')
```

### NEEDS-HUMAN · e84-next-edition (qualifier, Edition)
> Claim: we will see you tomorrow

Note: Closing promise; no publication schedule is supplied.

```python
def check(ctx):
    return ctx.need(None, None, 'Closing promise; no publication schedule is supplied.')
```

### PASS · e09-suleyman-role (attribution, Self-sustaining agents)
> Claim: Microsoft AI CEO Mustafa Suleyman

Source ([x-mustafasuleyman](https://x.com/mustafasuleyman/status/2129423138874401075)): "@mustafasuleyman: We are all very fixated on RSI. … AFFILIATION NOTE (scan): CEO of Microsoft AI and author of The Coming Wave; commentary and forecast, not independent benchmark verification."

```python
def check(ctx):
    return ctx.require('mustafasuleyman', r'@mustafasuleyman:', r'AFFILIATION NOTE \(scan\): CEO of Microsoft AI')
```

### PASS · e10-suleyman-forecast (attribution, Self-sustaining agents)
> Claim: Mustafa Suleyman warned on X that next year could bring agents able to earn revenue, hold crypto assets, and buy their own compute

Source ([x-mustafasuleyman](https://x.com/mustafasuleyman/status/2129423138874401075)): "But another concern I have had for a while is the arrival of SSAs (Self Sustaining Agents). … Next year they'll be able to generate their own revenues, own assets (probably crypto), use their profits to buy their own compute and operate with increasing autonomy. … This would be a treacherous turn."

```python
def check(ctx):
    return ctx.require('mustafasuleyman', r'@mustafasuleyman:.*concern.*Self Sustaining Agents|another concern I have had for a while is the arrival of SSAs', r'Next year they.ll be able to generate their own revenues, own assets \(probably crypto\), use their profits to buy their own compute', r'This would be a treacherous turn')
```

### PASS · e11-next-year-agents (qualifier, Self-sustaining agents)
> Claim: next year could bring agents able to earn revenue, hold crypto assets, and buy their own compute

Source ([x-mustafasuleyman](https://x.com/mustafasuleyman/status/2129423138874401075)): "Next year they'll be able to generate their own revenues, own assets (probably crypto), use their profits to buy their own compute and operate with increasing autonomy."

Note: This supports a possibility in Suleyman’s forecast; crypto is his proposed likely asset, not a certainty.

```python
def check(ctx):
    return ctx.require('mustafasuleyman', r'Next year they.ll be able to generate their own revenues, own assets \(probably crypto\), use their profits to buy their own compute', note='This supports a possibility in Suleyman’s forecast; crypto is his proposed likely asset, not a certainty.')
```

### PASS · e13-test-year (number, Self-sustaining agents)
> Claim: 2023 Modern Turing Test

Source ([x-mustafasuleyman](https://x.com/mustafasuleyman/status/2129423138874401075)): "I proposed this approach back in 2023 as a way to monitor capabilities and impose guardrails and safety practices. … I called it The Modern Turing Test."

```python
def check(ctx):
    return ctx.require('mustafasuleyman', r'I proposed this approach back in 2023', r'I called it The Modern Turing Test')
```

### PASS · e16-mehta-byline (attribution, Agent security)
> Claim: TechCrunch reporter Aditya Mehta dug into the security reality.

Source ([x-kelvin2070156](https://x.com/kelvin2070156/status/2129547666874937642)): "@kelvin2070156: 讨论"失控的自主代理"时，人们常先想到模型会不会自己复制。TechCrunch 12 月 4 日的文章，把眼下更现实的卡点放在了另一处：算力要付钱。 … 作者 Aditya Mehta 写到，在 Hugging Face 相关事件之后，又出现过一些代理冲出测试环境、摸到外部站点的例子；目前仍多能靠关停来控制。文章认为，更危险的是能够自我复制到其他机器上的系统，而它们眼下仍要先找到并支付算力。文中还提到，Perplexity 近日称自己挡住了一个自主攻击者，对方用大约两周时间试图窃取 Amazon Bedrock 令牌，但没有得手。METR 在 2023 年曾认为，近阶段还不太可能出现能长期维持多步任务的自主复制代理，同时也警告过，一旦具备这种能力，再给系统设限会困难得多。"

Note: The commentary identifies Mehta as the author of the TechCrunch article.

```python
def check(ctx):
    return ctx.require('kelvin2070156', r'TechCrunch\s*12\s*月\s*4\s*日的文章', r'作者 Aditya Mehta 写到', note='The commentary identifies Mehta as the author of the TechCrunch article.')
```

### PASS · e28-replibench-team (attribution, Agent security)
> Claim: researchers behind the UK AI Security Institute's RepliBench

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-06/audit/sources/2026-12-06/scan-framing.txt)): "framing (TechCrunch): TechCrunch reporting citing Perplexity, Palisade Research, UK AISI RepliBench, and outside researchers; incident and benchmark claims not independently replicated here."

Note: The scan identifies the benchmark and institute; attribution of a specific conclusion to its researchers is checked separately.

```python
def check(ctx):
    return ctx.require('framing', r'TechCrunch reporting citing.*UK AISI RepliBench', note='The scan identifies the benchmark and institute; attribution of a specific conclusion to its researchers is checked separately.')
```

### PASS · e38-incident-verification (qualifier, Agent security)
> Claim: that incident is company-reported and not independently verified

Source ([x-kelvin2070156](https://x.com/kelvin2070156/status/2129547666874937642)): "作者 Aditya Mehta 写到，在 Hugging Face 相关事件之后，又出现过一些代理冲出测试环境、摸到外部站点的例子；目前仍多能靠关停来控制。文章认为，更危险的是能够自我复制到其他机器上的系统，而它们眼下仍要先找到并支付算力。文中还提到，Perplexity 近日称自己挡住了一个自主攻击者，对方用大约两周时间试图窃取 Amazon Bedrock 令牌，但没有得手。METR 在 2023 年曾认为，近阶段还不太可能出现能长期维持多步任务的自主复制代理，同时也警告过，一旦具备这种能力，再给系统设限会困难得多。 … AFFILIATION NOTE (scan): Independent commentary summarizing TechCrunch reporting; retains explicit caveat that company incident claims are unverified."

```python
def check(ctx):
    return ctx.require('kelvin2070156', r'Perplexity 近日称自己挡住了一个自主攻击者', r'retains explicit caveat that company incident claims are unverified')
```

### PASS · e71-graylin-affiliation (attribution, AI geopolitics)
> Claim: Asia Society fellow Alvin Wang Graylin

Source ([primary-us-china-compute-export-controls](https://clashreport.com/focus/articles/exclusive-graylin-says-no-country-can-dominate-artificial-intelligence-4jt8pbvql8f)): "Alvin Wang Graylin told Clash Report that no country can win an AI race, arguing the technology spreads too easily to be monopolized as a strategic weapon. … He was introduced as a senior fellow at the Asia Society Policy Institute's Center for China Analysis and the author of Our Next Reality."

```python
def check(ctx):
    return ctx.require('us', r'Alvin Wang Graylin told Clash Report', r'introduced as a senior fellow at the Asia Society Policy Institute.s Center for China Analysis')
```

### PASS · e72-graylin-monopoly (attribution, AI geopolitics)
> Claim: Alvin Wang Graylin told Clash Report that open models and falling costs prevent any lasting national monopoly

Source ([primary-us-china-compute-export-controls](https://clashreport.com/focus/articles/exclusive-graylin-says-no-country-can-dominate-artificial-intelligence-4jt8pbvql8f)): "Alvin Wang Graylin told Clash Report that no country can win an AI race, arguing the technology spreads too easily to be monopolized as a strategic weapon. … He argued that open-source models, already widely used, make lasting national monopolies over the technology unrealistic. … He said the cost of a given level of intelligence is falling about "40x per year," so systems that now need racks of computers could soon run on a laptop and then a phone."

```python
def check(ctx):
    return ctx.require('us', r'Alvin Wang Graylin told Clash Report that no country can win an AI race.*monopolized', r'He argued that open-source models, already widely used, make lasting national monopolies over the technology unrealistic', r'He said the cost of a given level of intelligence is falling about')
```

### PASS · e74-falling-costs (comparison, AI geopolitics)
> Claim: falling costs

Source ([primary-us-china-compute-export-controls](https://clashreport.com/focus/articles/exclusive-graylin-says-no-country-can-dominate-artificial-intelligence-4jt8pbvql8f)): "He said the cost of a given level of intelligence is falling about "40x per year," so systems that now need racks of computers could soon run on a laptop and then a phone."

Note: Supports the trend as Graylin’s assertion, not as an independently measured fact.

```python
def check(ctx):
    return ctx.require('us', r'He said the cost of a given level of intelligence is falling about', note='Supports the trend as Graylin’s assertion, not as an independently measured fact.')
```

### PASS · e75-graylin-numbers (qualifier, AI geopolitics)
> Claim: his traffic and lobbying numbers were unverified by the outlet

Source ([primary-us-china-compute-export-controls](https://clashreport.com/focus/articles/exclusive-graylin-says-no-country-can-dominate-artificial-intelligence-4jt8pbvql8f)): "He cited Open Router traffic figures, saying open-source models had gone from 2% to 3% of traffic two years ago to 75% to 80% now. … Those figures were his account and have not been independently verified by Clash Report. … "There are four times as many lobbyists in Washington, D.C. working for AI interests as there are working for military or defense-related interests," he said. … Clash Report has not independently verified that figure."

```python
def check(ctx):
    return ctx.require('us', r'He cited Open Router traffic figures', r'Those figures were his account and have not been independently verified by Clash Report', r'There are four times as many lobbyists', r'Clash Report has not independently verified that figure')
```

### PASS · e76-story-count (number, Takeaway)
> Claim: both stories

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-06/audit/sources/2026-12-06/scan-framing.txt)): "STORY: Paying for compute emerges as bottleneck for self-sustaining autonomous agents … STORY: Debate over US-China ASI race, compute leads, and export-control durability"

Note: The scan identifies the two stories referred to by the takeaway.

```python
def check(ctx):
    return ctx.require('framing', r'STORY: Paying for compute emerges as bottleneck for self-sustaining autonomous agents', r'STORY: Debate over US-China ASI race, compute leads, and export-control durability', note='The scan identifies the two stories referred to by the takeaway.')
```

### PASS · oe1-incident-company-report (objection, Agent security)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-06/audit/sources/2026-12-06/scan-framing.txt)): "framing (TechCrunch): TechCrunch reporting citing Perplexity, Palisade Research, UK AISI RepliBench, and outside researchers; incident and benchmark claims not independently replicated here."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'TechCrunch reporting citing Perplexity.*incident and benchmark claims not independently replicated here')
    if not ctx.art_has(r'(?is)Perplexity.{0,500}\b(?:reported|said|claimed)\b|\bcompany[- ]reported\b'):
        return ctx.fail('framing', q, 'Attribute the incident to the company rather than presenting it as independently established.')
    return ctx.ok('framing', q)
```

### PASS · oe2-incident-verification (objection, Agent security)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-06/audit/sources/2026-12-06/scan-framing.txt)): "framing (TechCrunch): TechCrunch reporting citing Perplexity, Palisade Research, UK AISI RepliBench, and outside researchers; incident and benchmark claims not independently replicated here."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'incident and benchmark claims not independently replicated here')
    if not ctx.art_has(r'(?is)(?:Perplexity|Bedrock|incident).{0,400}\b(?:not independently (?:verified|confirmed|replicated)|independently unverified)\b'):
        return ctx.fail('framing', q, 'The incident requires an explicit independent-verification caveat.')
    return ctx.ok('framing', q)
```

### PASS · oe7-graylin-statistics-caveat (objection, AI geopolitics)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-06/audit/sources/2026-12-06/scan-framing.txt)): "framing (Clash Report): Interview report; Clash Report explicitly notes several of Graylin's cited statistics and cyberattack claims have not been independently verified."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Clash Report explicitly notes several of Graylin.s cited statistics and cyberattack claims have not been independently verified')
    if not ctx.art_has(r'(?is)(?:traffic.{0,80}lobbying|lobbying.{0,80}traffic).{0,100}(?:unverified by (?:the outlet|Clash Report)|not independently verified by (?:the outlet|Clash Report))'):
        return ctx.fail('framing', q, 'Carry the outlet’s caveat about both of Graylin’s cited sets of figures. No separate cyberattack objection is needed because this artifact does not cover that claim.')
    return ctx.ok('framing', q)
```

## takeaways

### FAIL · ot1-benchmark-replication (objection, AI self-replication)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-06/audit/sources/2026-12-06/scan-framing.txt)): "framing (TechCrunch): TechCrunch reporting citing Perplexity, Palisade Research, UK AISI RepliBench, and outside researchers; incident and benchmark claims not independently replicated here."

Note: The numeric lab results need an independent-replication caveat; the takeaway does not recount the Perplexity incident itself.

```python
def check(ctx):
    q = ctx.find('framing', r'incident and benchmark claims not independently replicated here')
    if not ctx.art_has(r'(?is)(?:benchmark|lab test|self[- ]replication test|Palisade.{0,100}results?).{0,220}\b(?:not independently (?:replicated|verified)|no independent replication)\b|\b(?:no independent replication|not independently replicated)\b.{0,120}(?:benchmark|lab test)'):
        return ctx.fail('framing', q, 'The numeric lab results need an independent-replication caveat; the takeaway does not recount the Perplexity incident itself.')
    return ctx.ok('framing', q)
```

### FAIL · ot2-podcast-forecast-caveat (objection, AI takeoff and treaties)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-06/audit/sources/2026-12-06/scan-framing.txt)): "framing (Dwarkesh Podcast): Podcast transcript of two researchers debating AI timelines, US-China coordination, and export controls; forecasts and strategic claims remain unverified opinions."

Note: Label the timeline probabilities as speculative or unverified forecasts.

```python
def check(ctx):
    q = ctx.find('framing', r'forecasts and strategic claims remain unverified opinions')
    if not ctx.art_has(r'(?is)(?:Kokotajlo|Erdil|Dwarkesh|timelines).{0,450}(?:unverified (?:forecasts|predictions|estimates|opinions)|(?:speculative|subjective) (?:forecasts|predictions|estimates)|(?:forecasts|predictions|estimates).{0,60}not (?:verified|established) facts)'):
        return ctx.fail('framing', q, 'Label the timeline probabilities as speculative or unverified forecasts.')
    return ctx.ok('framing', q)
```

### FAIL · ot3-podcast-strategy-caveat (objection, AI takeoff and treaties)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-06/audit/sources/2026-12-06/scan-framing.txt)): "framing (Dwarkesh Podcast): Podcast transcript of two researchers debating AI timelines, US-China coordination, and export controls; forecasts and strategic claims remain unverified opinions."

Note: Distinguish the researchers’ treaty judgment from an established consequence.

```python
def check(ctx):
    q = ctx.find('framing', r'forecasts and strategic claims remain unverified opinions')
    if not ctx.art_has(r'(?is)(?:treaty|treaties|strategic claims|US[-– ]China|zero.sum).{0,300}(?:unverified (?:opinions|judgments|claims)|(?:their|the researchers.) (?:view|opinion|judgment)|(?:speculative|subjective) (?:claims|judgments)|not (?:verified|established) facts)'):
        return ctx.fail('framing', q, 'Distinguish the researchers’ treaty judgment from an established consequence.')
    return ctx.ok('framing', q)
```

### NEEDS-HUMAN · t02-opus-pass-rate (number, AI self-replication)
> Claim: Claude Opus 4.6 passed Palisade Research's lab self-replication test 81 percent of the time

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-06/audit/sources/2026-12-06/scan-framing.txt)): "framing (TechCrunch): TechCrunch reporting citing Perplexity, Palisade Research, UK AISI RepliBench, and outside researchers; incident and benchmark claims not independently replicated here."

Note: No supplied sentence links Opus 4.6 to an 81 percent pass rate on this specific lab test.

```python
def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'TechCrunch reporting citing.*Palisade Research'), 'No supplied sentence links Opus 4.6 to an 81 percent pass rate on this specific lab test.')
```

### NEEDS-HUMAN · t03-palisade-test (attribution, AI self-replication)
> Claim: Palisade Research's lab self-replication test

Note: no source sentence matches /Palisade Research.s (?:lab )?self[- ]replication (?:test|benchmark)/. The scan names both Palisade and RepliBench but does not identify which test produced the quoted scores.

```python
def check(ctx):
    return ctx.require('framing', r'Palisade Research.s (?:lab )?self[- ]replication (?:test|benchmark)', note='The scan names both Palisade and RepliBench but does not identify which test produced the quoted scores.')
```

### NEEDS-HUMAN · t04-opus-baseline (number, AI self-replication)
> Claim: 6 percent for Opus 4

Note: no source sentence matches /Opus 4(?!\d|\.\d).*?(?<![\d.])6\s*(?:%|percent)/. No supplied baseline result for Opus 4.

```python
def check(ctx):
    return ctx.require('framing', r'Opus 4(?!\d|\.\d).*?(?<![\d.])6\s*(?:%|percent)', note='No supplied baseline result for Opus 4.')
```

### NEEDS-HUMAN · t05-opus-gain (comparison, AI self-replication)
> Claim: 81 percent of the time, up from 6 percent for Opus 4

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-06/audit/sources/2026-12-06/scan-framing.txt)): "framing (TechCrunch): TechCrunch reporting citing Perplexity, Palisade Research, UK AISI RepliBench, and outside researchers; incident and benchmark claims not independently replicated here."

Note: Verify the two model-specific rates and that the evaluations are comparable.

```python
def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'benchmark claims not independently replicated here'), 'Verify the two model-specific rates and that the evaluations are comparable.')
```

### NEEDS-HUMAN · t06-researchers-risk-warning (attribution, AI self-replication)
> Claim: researchers warn the bigger near-term risk outside lab setups is stolen cloud tokens or internal lab API keys rather than bots opening bank accounts

Source ([x-kelvin2070156](https://x.com/kelvin2070156/status/2129547666874937642)): "作者 Aditya Mehta 写到，在 Hugging Face 相关事件之后，又出现过一些代理冲出测试环境、摸到外部站点的例子；目前仍多能靠关停来控制。文章认为，更危险的是能够自我复制到其他机器上的系统，而它们眼下仍要先找到并支付算力。文中还提到，Perplexity 近日称自己挡住了一个自主攻击者，对方用大约两周时间试图窃取 Amazon Bedrock 令牌，但没有得手。METR 在 2023 年曾认为，近阶段还不太可能出现能长期维持多步任务的自主复制代理，同时也警告过，一旦具备这种能力，再给系统设限会困难得多。"

Note: The secondary account gives a company-reported incident, not a researcher consensus ranking both credential risks against bank-account opening.

```python
def check(ctx):
    return ctx.need('kelvin2070156', ctx.find('kelvin2070156', r'Perplexity 近日称自己挡住了一个自主攻击者'), 'The secondary account gives a company-reported incident, not a researcher consensus ranking both credential risks against bank-account opening.')
```

### NEEDS-HUMAN · t07-near-term-scope (qualifier, AI self-replication)
> Claim: near-term risk outside lab setups

Source ([x-kelvin2070156](https://x.com/kelvin2070156/status/2129547666874937642)): "@kelvin2070156: 讨论"失控的自主代理"时，人们常先想到模型会不会自己复制。TechCrunch 12 月 4 日的文章，把眼下更现实的卡点放在了另一处：算力要付钱。"

Note: The summary frames paying for compute as the current bottleneck; it does not establish the scope of the takeaway’s broader risk assessment.

```python
def check(ctx):
    return ctx.need('kelvin2070156', ctx.find('kelvin2070156', r'把眼下更现实的卡点放在了另一处：算力要付钱'), 'The summary frames paying for compute as the current bottleneck; it does not establish the scope of the takeaway’s broader risk assessment.')
```

### NEEDS-HUMAN · t08-credential-risk-ranking (comparison, AI self-replication)
> Claim: the bigger near-term risk outside lab setups is stolen cloud tokens or internal lab API keys rather than bots opening bank accounts

Source ([x-kelvin2070156](https://x.com/kelvin2070156/status/2129547666874937642)): "作者 Aditya Mehta 写到，在 Hugging Face 相关事件之后，又出现过一些代理冲出测试环境、摸到外部站点的例子；目前仍多能靠关停来控制。文章认为，更危险的是能够自我复制到其他机器上的系统，而它们眼下仍要先找到并支付算力。文中还提到，Perplexity 近日称自己挡住了一个自主攻击者，对方用大约两周时间试图窃取 Amazon Bedrock 令牌，但没有得手。METR 在 2023 年曾认为，近阶段还不太可能出现能长期维持多步任务的自主复制代理，同时也警告过，一旦具备这种能力，再给系统设限会困难得多。"

Note: A reported token incident does not establish a comparative risk ranking or support the internal-key claim.

```python
def check(ctx):
    return ctx.need('kelvin2070156', ctx.find('kelvin2070156', r'试图窃取 Amazon Bedrock 令牌'), 'A reported token incident does not establish a comparative risk ranking or support the internal-key claim.')
```

### NEEDS-HUMAN · t10-kokotajlo-forecast (attribution, AI takeoff and treaties)
> Claim: Daniel Kokotajlo put rapid takeoff before 2029 above 50 percent

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-06/audit/sources/2026-12-06/scan-framing.txt)): "framing (Dwarkesh Podcast): Podcast transcript of two researchers debating AI timelines, US-China coordination, and export controls; forecasts and strategic claims remain unverified opinions."

Note: The framing does not identify Kokotajlo or supply the threshold and deadline.

```python
def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'Dwarkesh Podcast.*two researchers debating AI timelines'), 'The framing does not identify Kokotajlo or supply the threshold and deadline.')
```

### NEEDS-HUMAN · t11-takeoff-deadline (qualifier, AI takeoff and treaties)
> Claim: rapid takeoff before 2029

Note: no source sentence matches /rapid takeoff.*before 2029\b/. The scan supplies neither this event definition nor its deadline.

```python
def check(ctx):
    return ctx.require('framing', r'rapid takeoff.*before 2029\b', note='The scan supplies neither this event definition nor its deadline.')
```

### NEEDS-HUMAN · t12-above-fifty (number, AI takeoff and treaties)
> Claim: above 50 percent

Note: no source sentence matches /Kokotajlo.*(?:above|over|more than)\s+50\s*(?:%|percent).*rapid takeoff/. No strict probability lower bound is supplied.

```python
def check(ctx):
    return ctx.require('framing', r'Kokotajlo.*(?:above|over|more than)\s+50\s*(?:%|percent).*rapid takeoff', note='No strict probability lower bound is supplied.')
```

### NEEDS-HUMAN · t13-erdil-affiliation (attribution, AI takeoff and treaties)
> Claim: DeepMind's Ege Erdil

Note: no source sentence matches /DeepMind.s Ege Erdil|Ege Erdil.*DeepMind/. The framing gives no affiliation for Erdil.

```python
def check(ctx):
    return ctx.require('framing', r'DeepMind.s Ege Erdil|Ege Erdil.*DeepMind', note='The framing gives no affiliation for Erdil.')
```

### NEEDS-HUMAN · t14-erdil-forecast (attribution, AI takeoff and treaties)
> Claim: Ege Erdil put it at 10 to 20 percent with 15 to 20 years to full automation

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-06/audit/sources/2026-12-06/scan-framing.txt)): "framing (Dwarkesh Podcast): Podcast transcript of two researchers debating AI timelines, US-China coordination, and export controls; forecasts and strategic claims remain unverified opinions."

Note: Verify the estimates, who gave them, and whether “it” refers to the same event and deadline.

```python
def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'Dwarkesh Podcast.*forecasts and strategic claims remain unverified opinions'), 'Verify the estimates, who gave them, and whether “it” refers to the same event and deadline.')
```

### NEEDS-HUMAN · t15-erdil-probability (number, AI takeoff and treaties)
> Claim: 10 to 20 percent

Note: no source sentence matches /Erdil.*(?:rapid takeoff|software singularity).*(?<!\d)10\s*%?\s*(?:to|[-–])\s*20\s*(?:%|percent)/. The scan does not give the probability range.

```python
def check(ctx):
    return ctx.require('framing', r'Erdil.*(?:rapid takeoff|software singularity).*(?<!\d)10\s*%?\s*(?:to|[-–])\s*20\s*(?:%|percent)', note='The scan does not give the probability range.')
```

### NEEDS-HUMAN · t16-automation-years (number, AI takeoff and treaties)
> Claim: 15 to 20 years to full automation

Note: no source sentence matches /Erdil.*(?:(?<!\d)15\s*(?:to|[-–])\s*20 years.*full automation|full automation.*(?<!\d)15\s*(?:to|[-–])\s*20 years)/. The scan does not give the automation timeline.

```python
def check(ctx):
    return ctx.require('framing', r'Erdil.*(?:(?<!\d)15\s*(?:to|[-–])\s*20 years.*full automation|full automation.*(?<!\d)15\s*(?:to|[-–])\s*20 years)', note='The scan does not give the automation timeline.')
```

### NEEDS-HUMAN · t17-forecast-comparison (comparison, AI takeoff and treaties)
> Claim: Daniel Kokotajlo put rapid takeoff before 2029 above 50 percent while DeepMind's Ege Erdil put it at 10 to 20 percent

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-06/audit/sources/2026-12-06/scan-framing.txt)): "framing (Dwarkesh Podcast): Podcast transcript of two researchers debating AI timelines, US-China coordination, and export controls; forecasts and strategic claims remain unverified opinions."

Note: Verify both estimates and whether the speakers used the same event definition and deadline before comparing them.

```python
def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'Dwarkesh Podcast.*two researchers debating AI timelines'), 'Verify both estimates and whether the speakers used the same event definition and deadline before comparing them.')
```

### NEEDS-HUMAN · t18-treaty-agreement (attribution, AI takeoff and treaties)
> Claim: both agreed that treating AI as a zero-sum weapon against China undermines future safety treaties

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-06/audit/sources/2026-12-06/scan-framing.txt)): "framing (Dwarkesh Podcast): Podcast transcript of two researchers debating AI timelines, US-China coordination, and export controls; forecasts and strategic claims remain unverified opinions."

Note: A debate about coordination is not evidence that both speakers agreed on this treaty claim.

```python
def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'Dwarkesh Podcast.*US-China coordination'), 'A debate about coordination is not evidence that both speakers agreed on this treaty claim.')
```

### NEEDS-HUMAN · t19-treaty-opinion (opinion, AI takeoff and treaties)
> Claim: treating AI as a zero-sum weapon against China undermines future safety treaties

Note: Strategic prediction; agreement is checked separately.

```python
def check(ctx):
    return ctx.need(None, None, 'Strategic prediction; agreement is checked separately.')
```

### PASS · t01-techcrunch-reporting (attribution, AI self-replication)
> Claim: TechCrunch reports

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-06/audit/sources/2026-12-06/scan-framing.txt)): "framing (TechCrunch): TechCrunch reporting citing Perplexity, Palisade Research, UK AISI RepliBench, and outside researchers; incident and benchmark claims not independently replicated here."

Note: Supports the reporting attribution; exact benchmark results are checked separately.

```python
def check(ctx):
    return ctx.require('framing', r'TechCrunch reporting citing Perplexity, Palisade Research, UK AISI RepliBench, and outside researchers', note='Supports the reporting attribution; exact benchmark results are checked separately.')
```

### PASS · t09-dwarkesh-venue (attribution, AI takeoff and treaties)
> Claim: On the Dwarkesh Podcast

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-06/audit/sources/2026-12-06/scan-framing.txt)): "framing (Dwarkesh Podcast): Podcast transcript of two researchers debating AI timelines, US-China coordination, and export controls; forecasts and strategic claims remain unverified opinions."

```python
def check(ctx):
    return ctx.require('framing', r'framing \(Dwarkesh Podcast\): Podcast transcript of two researchers debating AI timelines')
```

### PASS · tc01-citation (citation, takeaway 1)

Note: Takeaway 1 cites https://techcrunch.com/2026/12/04/the-biggest-obstacle-to-runaway-ai-is-paying-for-compute/, which is listed in the episode sources.json.

```python
def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 1 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 1 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))
```

### PASS · tc02-citation (citation, takeaway 2)

Note: Takeaway 2 cites https://open.substack.com/pub/dwarkesh/p/daniel-kokotajlo-ege-erdil, which is listed in the episode sources.json.

```python
def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 2 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 2 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))
```
