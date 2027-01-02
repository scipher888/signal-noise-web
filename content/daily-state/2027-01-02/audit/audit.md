# Executable audit, Daily State of AI 2027-01-02

Each claim is tested by a deterministic Python check against snapshotted source texts and X posts. PASS = the source sentence quoted supports the claim; FAIL = the source contradicts it or a required caveat is missing; NEEDS-HUMAN = opinion or not decidable by string/number match.

| artifact | PASS | FAIL | NEEDS-HUMAN | ERROR |
|---|---|---|---|---|
| episode | 91 | 19 | 43 | 0 |
| takeaways | 21 | 2 | 0 | 0 |

## Sources
- `primary-pewdiepie-ajax-9b-open-weights`: [pewdsiepie/Ajax-9B](https://huggingface.co/pewdsiepie/Ajax-9B) (sha256 aae1dd07f10b…)
- `primary-pewdiepie-ajax-9b-open-weights-1`: [Ajax — A small model but a strong agent](https://data.pewdiepie.com) (sha256 18d4a52b2264…)
- `primary-pewdiepie-ajax-9b-open-weights-2`: [odysseus-dev/odysseus: Self-hosted AI workspace](https://github.com/odysseus-dev/odysseus) (sha256 b778afcbbe4a…)
- `x-starplatinum_`: [X post by @StarPlatinum_ (StarPlatinum)](https://x.com/StarPlatinum_/status/2139091141962379597) (sha256 cf8f3ccefa64…)
- `x-blueemi99`: [X post by @blueemi99 (bluedev)](https://x.com/blueemi99/status/2139036568698470500) (sha256 88301b0d856d…)
- `x-vishalsingh2972`: [X post by @vishalsingh2972 (Vishal Singh)](https://x.com/vishalsingh2972/status/2138999761227178129) (sha256 c5b4ffc3d8fc…)
- `primary-closed-harness-telemetry-sift`: [Anthropic says it ‘unintentionally’ sent chat and location data to a third party](https://www.theverge.com/ai-artificial-intelligence/1063985/anthropic-claude-chat-location-data-sift) (sha256 03dd1c7c0151…)
- `primary-closed-harness-telemetry-sift-1`: [Codex Desktop sends raw Git diffs to analytics with analytics disabled, including credential-shaped content](https://github.com/openai/codex/issues/71902) (sha256 2dccf2b6a79c…)
- `x-gergelyorosz`: [X post by @GergelyOrosz (Gergely Orosz)](https://x.com/GergelyOrosz/status/2139013640665571631) (sha256 8f69bf16b1a9…)
- `primary-simonw-2026-tools-in-a-loop`: [2026 in LLMs: The year of tools in a loop](https://simonwillison.net/2027/Jan/1/2026-in-llms/) (sha256 d93008538ac4…)
- `x-simonw`: [X post by @simonw (Simon Willison)](https://x.com/simonw/status/2139168975951196548) (sha256 75eee2771446…)
- `primary-grok5-tou-input-rights`: [Terms of Service - Consumer](https://spacexsi.com/legal/terms-of-service) (sha256 c3f214460a38…)
- `x-tokengremlin`: [X post by @TokenGremlin (Token Gremlin)](https://x.com/TokenGremlin/status/2139092389834727653) (sha256 79eed764b884…)
- `scan-framing`: [Morning X-first scan: verification framing per story](https://www.signalandnoise.email/content/daily-state/2027-01-02/audit/sources/2027-01-02/scan-framing.txt) (sha256 09342c29836e…)

## episode

### FAIL · e101-deletion-period (number, Grok terms)
> Claim: queue Private Chats for deletion within thirty days

Source ([primary-grok5-tou-input-rights](https://spacexsi.com/legal/terms-of-service)): "Private Chat and User Content that you request to be deleted will be queued for deletion, which may take up to 30 days, except as required by law."

Note: Up to 30 days refers to deletion, with a legal exception, not a deadline to queue chats.

```python
def check(ctx):
    return ctx.support_or_contradict('grok5', r'Private Chat.*queued for deletion within 30 days\b', r'Private Chat and User Content that you request to be deleted will be queued for deletion, which may take up to 30 days, except as required by law', 'Up to 30 days refers to deletion, with a legal exception, not a deadline to queue chats.')
```

### FAIL · e103-logged-out (qualifier, Grok terms)
> Claim: logged-out sessions still grant full training rights

Source ([primary-grok5-tou-input-rights](https://spacexsi.com/legal/terms-of-service)): "Where available, you may access our Service without logging in; when doing so, where permitted, you grant us full rights to use any data you provide to or obtain from our Service for product development and model training purposes."

Note: The grant is qualified by availability and permission.

```python
def check(ctx):
    return ctx.support_or_contradict('grok5', r'without logging in, you always grant us full rights.*model training', r'Where available, you may access our Service without logging in; when doing so, where permitted, you grant us full rights.*model training purposes', 'The grant is qualified by availability and permission.')
```

### FAIL · e11-video-card (attribution, Ajax and Odysseus)
> Claim: In a New Year's Eve video and model card, he said two earlier bans over attempts to decrypt thinking tokens were followed by at least twelve more for alleged abusive behavior and recidivism

Source ([x-blueemi99](https://x.com/blueemi99/status/2139036568698470500)): "After getting banned twice earlier for trying to decrypt OpenAI's thinking tokens, he says OpenAI banned him "at least a dozen more times" - mostly for "abusive behavior" and even "recidivism," a word he literally had to Google while laughing on camera."

Note: The video summary reports this; the supplied model card does not.

```python
def check(ctx):
    q = ctx.find('blueemi99', r'After getting banned twice earlier.*at least a dozen more times.*abusive behavior.*recidivism')
    if q and ctx.absent('pewdiepie', r'OpenAI banned|recidivism|thinking tokens'):
        return ctx.fail('blueemi99', q, 'The video summary reports this; the supplied model card does not.')
    return ctx.need('blueemi99', q, 'Verify the original video date and both claimed venues.')
```

### FAIL · e115-prompt-quoting (attribution, Closed AI harnesses commentary)
> Claim: Anthropic sends prompt-quoting chat titles to an anti-fraud vendor for over two years

Source ([primary-closed-harness-telemetry-sift](https://www.theverge.com/ai-artificial-intelligence/1063985/anthropic-claude-chat-location-data-sift)): "The company says that while chat titles are often "short summaries automatically generated by Claude … they can also quote prompts word-for-word.""

Note: The source says some titles can quote prompts; the two-year duration is established for title sharing generally, not for prompt-quoting titles specifically.

```python
def check(ctx):
    q = ctx.find('closed', r'chat titles are often.*they can also quote prompts word-for-word')
    return ctx.fail('closed', q, 'The source says some titles can quote prompts; the two-year duration is established for title sharing generally, not for prompt-quoting titles specifically.') if q else ctx.need('closed', q, 'Distinguish actual prompt-quoting uploads from the possibility.')
```

### FAIL · e129-review-volume (qualifier, Willison review commentary)
> Claim: labs struggle to review what ships at thirty thousand changes a day

Source ([primary-simonw-2026-tools-in-a-loop](https://simonwillison.net/2027/Jan/1/2026-in-llms/)): "October's Redesigning source control at Anthropic claimed that the Anthropic team were merging over 30,000 code changes per day as of September, up from ~2,500/day in May."

Note: A reported merge rate at one company is not a shipping rate or measured review difficulty across labs.

```python
def check(ctx):
    q = ctx.find('simonw', r'Anthropic team were merging over 30,000 code changes per day')
    return ctx.fail('simonw', q, 'A reported merge rate at one company is not a shipping rate or measured review difficulty across labs.') if q else ctx.need('simonw', q, 'Find evidence on review capacity and shipping rates.')
```

### FAIL · e13-twelve-more (number, Ajax and Odysseus)
> Claim: at least twelve more for alleged abusive behavior and recidivism

Source ([x-blueemi99](https://x.com/blueemi99/status/2139036568698470500)): "After getting banned twice earlier for trying to decrypt OpenAI's thinking tokens, he says OpenAI banned him "at least a dozen more times" - mostly for "abusive behavior" and even "recidivism," a word he literally had to Google while laughing on camera."

Note: The count is for all additional bans; the stated reasons apply to most, not necessarily all.

```python
def check(ctx):
    q = ctx.find('blueemi99', r'at least a dozen more times.*mostly for.*abusive behavior.*recidivism')
    return ctx.fail('blueemi99', q, 'The count is for all additional bans; the stated reasons apply to most, not necessarily all.') if q else ctx.need('blueemi99', q, 'Find the count and scope of the reasons.')
```

### FAIL · e17-teacher-denominator (attribution, Ajax and Odysseus)
> Claim: used DeepSeek V four Flash to solve ninety-eight percent of the five thousand three hundred sixty kept training rows

Source ([primary-pewdiepie-ajax-9b-open-weights](https://huggingface.co/pewdsiepie/Ajax-9B)): "Teacher: DeepSeek V4 Flash solved 98% of the 5,360 training rows."

Note: The model card says only correct runs were kept; 5,360 is the denominator before that filter.

```python
def check(ctx):
    return ctx.support_or_contradict('pewdiepie', r'DeepSeek V4 Flash solved 98% of the 5,360 (?:retained|kept) training rows', r'DeepSeek V4 Flash solved 98% of the 5,360 training rows', 'The model card says only correct runs were kept; 5,360 is the denominator before that filter.')
```

### FAIL · e18-kept-rows (number, Ajax and Odysseus)
> Claim: ninety-eight percent of the five thousand three hundred sixty kept training rows

Source ([primary-pewdiepie-ajax-9b-open-weights](https://huggingface.co/pewdsiepie/Ajax-9B)): "Teacher: DeepSeek V4 Flash solved 98% of the 5,360 training rows."

Note: The 5,360 rows were the attempted set, not the retained set.

```python
def check(ctx):
    return ctx.support_or_contradict('pewdiepie', r'98% of the 5,360 (?:retained|kept) training rows', r'98% of the 5,360 training rows', 'The 5,360 rows were the attempted set, not the retained set.')
```

### FAIL · e22-team-results (attribution, Ajax and Odysseus)
> Claim: His team reports GAIA jumped from twenty-six point two percent in stock OpenClaw to thirty-nine point seven percent inside Odysseus and fifty-four point seven percent after training, with BrowseComp reaching thirty-five point three percent in four-bit and builds starting at five point eight gigabytes

Source ([x-vishalsingh2972](https://x.com/vishalsingh2972/status/2138999761227178129)): "The smallest GGUF version is just 5.8 GB, plus a 350 MB adapter."

Note: 5.8 GB is the smallest weights file, not the complete build with its required adapter.

```python
def check(ctx):
    q = ctx.find('vishalsingh2972', r'The smallest GGUF version is just 5\.8 GB, plus a 350 MB adapter')
    return ctx.fail('vishalsingh2972', q, '5.8 GB is the smallest weights file, not the complete build with its required adapter.') if q else ctx.need('vishalsingh2972', q, 'Verify the benchmark breakdown and whether the minimum includes the adapter.')
```

### FAIL · e28-minimum-build (number, Ajax and Odysseus)
> Claim: builds starting at five point eight gigabytes

Source ([x-vishalsingh2972](https://x.com/vishalsingh2972/status/2138999761227178129)): "The smallest GGUF version is just 5.8 GB, plus a 350 MB adapter."

Note: The stated size omits the adapter required for a complete build.

```python
def check(ctx):
    q = ctx.find('vishalsingh2972', r'The smallest GGUF version is just 5\.8 GB, plus a 350 MB adapter')
    return ctx.fail('vishalsingh2972', q, 'The stated size omits the adapter required for a complete build.') if q else ctx.need('vishalsingh2972', q, 'Check the total build size.')
```

### FAIL · e39-axios-tools (attribution, Closed AI harnesses)
> Claim: Axios also reported Anthropic removed a second device-tracking tool called Glistening Summit alongside Umber Finch

Source ([primary-closed-harness-telemetry-sift](https://www.theverge.com/ai-artificial-intelligence/1063985/anthropic-claude-chat-location-data-sift)): "As reported by Axios, Anthropic recently removed a tool called "Glistening Summit," which also appeared to collect device information."

Note: The source says Glistening Summit appeared to collect device information, not that this was established.

```python
def check(ctx):
    q = ctx.find('closed', r'As reported by Axios, Anthropic recently removed a tool called .Glistening Summit,. which also appeared to collect device information')
    return ctx.fail('closed', q, 'The source says Glistening Summit appeared to collect device information, not that this was established.') if q else ctx.need('closed', q, 'Verify Axios attribution and the scope of its finding.')
```

### FAIL · e40-second-tool (number, Closed AI harnesses)
> Claim: a second device-tracking tool called Glistening Summit

Source ([primary-closed-harness-telemetry-sift](https://www.theverge.com/ai-artificial-intelligence/1063985/anthropic-claude-chat-location-data-sift)): "As reported by Axios, Anthropic recently removed a tool called "Glistening Summit," which also appeared to collect device information."

Note: A second removal is reported, but the second tool’s data collection is qualified.

```python
def check(ctx):
    return ctx.support_or_contradict('closed', r'Glistening Summit.*confirmed to collect device information', r'Glistening Summit.*also appeared to collect device information', 'A second removal is reported, but the second tool’s data collection is qualified.')
```

### FAIL · e62-revenue-causality (attribution, Willison review)
> Claim: He notes coding via verifiable reinforcement learning unlocked Anthropic's surge from one billion dollars in January twenty twenty-five run-rate revenue to eighty-one billion by October ahead of its November IPO

Source ([primary-simonw-2026-tools-in-a-loop](https://simonwillison.net/2027/Jan/1/2026-in-llms/)): "This revenue growth appears to be almost entirely driven by Claude Code."

Note: The review discusses verifiable rewards and attributes the growth tentatively to Claude Code; it does not establish the stated direct causal link.

```python
def check(ctx):
    q = ctx.find('simonw', r'This revenue growth appears to be almost entirely driven by Claude Code')
    return ctx.fail('simonw', q, 'The review discusses verifiable rewards and attributes the growth tentatively to Claude Code; it does not establish the stated direct causal link.') if q else ctx.need('simonw', q, 'Verify the causal attribution and figures separately.')
```

### FAIL · e63-rl-causality (attribution, Willison review)
> Claim: coding via verifiable reinforcement learning unlocked Anthropic's surge

Source ([primary-simonw-2026-tools-in-a-loop](https://simonwillison.net/2027/Jan/1/2026-in-llms/)): "This revenue growth appears to be almost entirely driven by Claude Code."

Note: A tentative attribution to Claude Code is not a direct causal finding about the training method.

```python
def check(ctx):
    q = ctx.find('simonw', r'This revenue growth appears to be almost entirely driven by Claude Code')
    return ctx.fail('simonw', q, 'A tentative attribution to Claude Code is not a direct causal finding about the training method.') if q else ctx.need('simonw', q, 'Check the causal language.')
```

### FAIL · e95-speed-cost (comparison, Grok terms)
> Claim: faster, cheaper Grok five runs than Gemini four Neon or Opus five point six

Source ([x-tokengremlin](https://x.com/TokenGremlin/status/2139092389834727653)): "Same open-world San Francisco racing prompt: Grok 5 took 2 minutes and $1, Gemini 4 Neon took 35 minutes and $58."

Note: The Gemini example has time and price; the Opus comparison supplies price but not speed.

```python
def check(ctx):
    q = ctx.find('tokengremlin', r'Grok 5 took 2 minutes and \$1, Gemini 4 Neon took 35 minutes and \$58')
    if q and ctx.find('tokengremlin', r'a task costs \$2\.29 on Grok 5 and \$15\.62 on Opus 5\.6') and ctx.absent('tokengremlin', r'Opus 5\.6 took \d+|faster than Opus 5\.6'):
        return ctx.fail('tokengremlin', q, 'The Gemini example has time and price; the Opus comparison supplies price but not speed.')
    return ctx.need('tokengremlin', q, 'Verify comparable timing and cost for each model.')
```

### FAIL · e98-defenses (attribution, Grok terms)
> Claim: Defenders and the agreement itself point out that users retain ownership, logged-in accounts can opt out of training and queue Private Chats for deletion within thirty days, and business or API workloads fall under separate enterprise terms

Source ([primary-grok5-tou-input-rights](https://spacexsi.com/legal/terms-of-service)): "Private Chat and User Content that you request to be deleted will be queued for deletion, which may take up to 30 days, except as required by law."

Note: The 30-day language is qualified and concerns deletion, not the time to enter the queue. The agreement is not evidence that defenders made every point.

```python
def check(ctx):
    q = ctx.find('grok5', r'Private Chat and User Content that you request to be deleted will be queued for deletion, which may take up to 30 days, except as required by law')
    return ctx.fail('grok5', q, 'The 30-day language is qualified and concerns deletion, not the time to enter the queue. The agreement is not evidence that defenders made every point.') if q else ctx.need('grok5', q, 'Check the terms and identify the defenders’ statements.')
```

### FAIL · oe10-lab-verification (objection, Willison review)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2027-01-02/audit/sources/2027-01-02/scan-framing.txt)): "framing (Simon Willison's Weblog): Author-synthesized retrospective citing public lab announcements, IPO filings, NSA/CISA notices, and personal API logs; individual lab claims vary in verification."

Note: Make clear that the lab claims in the retrospective vary in verification.

```python
def check(ctx):
    q = ctx.find('framing', r'individual lab claims vary in verification')
    return ctx.ok('framing', q) if ctx.art_has(r'lab claims.{0,55}(?:vary in verification|not all independently verified|vary in how well)|(?:Willison|retrospective).{0,100}(?:some claims are company-reported|not all claims are independently verified)') else ctx.fail('framing', q, 'Make clear that the lab claims in the retrospective vary in verification.')
```

### FAIL · oe7-codex-synthetic-fixtures (objection, Closed AI harnesses)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2027-01-02/audit/sources/2027-01-02/scan-framing.txt)): "framing (GitHub (openai/codex)): Independent security researcher reproduction on GitHub using synthetic fixtures; server-side retention unverified externally."

Note: State that the Codex test used synthetic material.

```python
def check(ctx):
    q = ctx.find('framing', r'on GitHub using synthetic fixtures')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:Codex|jimmykane|diff uploads?).{0,200}(?:synthetic (?:fixtures|files|values|credentials)|inert (?:test )?(?:keys|credentials))') else ctx.fail('framing', q, 'State that the Codex test used synthetic material.')
```

### FAIL · oe8-codex-retention (objection, Closed AI harnesses)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2027-01-02/audit/sources/2027-01-02/scan-framing.txt)): "framing (GitHub (openai/codex)): Independent security researcher reproduction on GitHub using synthetic fixtures; server-side retention unverified externally."

Note: Distinguish observed uploads from unverified server-side retention.

```python
def check(ctx):
    q = ctx.find('framing', r'server-side retention unverified externally')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:server-side |server |Codex )?retention.{0,45}(?:unverified|unknown|not independently confirmed)|no (?:independent )?evidence.{0,75}(?:diffs?|content).{0,35}retained') else ctx.fail('framing', q, 'Distinguish observed uploads from unverified server-side retention.')
```

### NEEDS-HUMAN · e01-date (number, Introduction)
> Claim: Saturday, January second, twenty twenty-seven

Note: no source sentence matches /Saturday, January (?:2|second), 2027/. 

```python
def check(ctx):
    return ctx.require('framing', r'Saturday, January (?:2|second), 2027')
```

### NEEDS-HUMAN · e02-debate-count (number, Introduction)
> Claim: Today's feeds center on four debates

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2027-01-02/audit/sources/2027-01-02/scan-framing.txt)): "STORY: PewDiePie Releases Open-Weight Ajax-9B and Odysseus After OpenAI Bans"

Note: Four selected stories do not establish what the feeds as a whole centered on.

```python
def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'^STORY:'), 'Four selected stories do not establish what the feeds as a whole centered on.')
```

### NEEDS-HUMAN · e03-ajax-release (attribution, Ajax and Odysseus)
> Claim: PewDiePie releasing open-weight Ajax nine B and Odysseus after OpenAI bans

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2027-01-02/audit/sources/2027-01-02/scan-framing.txt)): "STORY: PewDiePie Releases Open-Weight Ajax-9B and Odysseus After OpenAI Bans"

Note: Check the joint release chronology and preserve the attribution of the bans to PewDiePie.

```python
def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'STORY: PewDiePie Releases Open-Weight Ajax-9B'), 'Check the joint release chronology and preserve the attribution of the bans to PewDiePie.')
```

### NEEDS-HUMAN · e06-sweeping (opinion, Grok terms)
> Claim: sweeping consumer license terms for Grok five

Source ([primary-grok5-tou-input-rights](https://spacexsi.com/legal/terms-of-service)): "In choosing to submit, create, generate, record, post, or display Inputs on or through the Service, you grant an irrevocable, perpetual, transferable, sublicensable, royalty-free, and worldwide right to SpaceXSI to use, copy, store, modify, process, adapt, transmit, distribute, reproduce, publish, upload, download, display in public forums, list information regarding, make derivative works of, and distribute such Content, including anything referenced therein, in any and all media or distribution methods now known or later developed, for any purpose, and to aggregate your User Content and derivative works thereof for any purpose, including but not limited to: (i) maintain and provide the Service; (ii) improve our products and the Service and for our other business purposes, such as data analysis, customer and market research, developing new products or features, or identifying or displaying usage or User Content trends; and (iii) perform such other actions to enforce these Terms, comply with our Privacy Policy, comply with applicable law or governmental, court, and law enforcement requests or requirements or keep our Service safe."

Note: Sweeping is an editorial judgment; the terms cover consumer services, not just Grok 5.

```python
def check(ctx):
    return ctx.need('grok5', ctx.find('grok5', r'irrevocable, perpetual, transferable'), 'Sweeping is an editorial judgment; the terms cover consumer services, not just Grok 5.')
```

### NEEDS-HUMAN · e08-licenses (attribution, Ajax and Odysseus)
> Claim: PewDiePie released Ajax nine B under Apache two point zero alongside his AGPL-licensed workspace Odysseus

Source ([x-vishalsingh2972](https://x.com/vishalsingh2972/status/2138999761227178129)): "The weights are available under Apache 2.0, and the benchmark results are from his team."

Note: The license and workspace records do not establish that the two releases were simultaneous.

```python
def check(ctx):
    q = ctx.find('vishalsingh2972', r'The weights are available under Apache 2\.0')
    return ctx.need('vishalsingh2972', q, 'The license and workspace records do not establish that the two releases were simultaneous.')
```

### NEEDS-HUMAN · e104-gemini-attribution (attribution, Commentary framing)
> Claim: Gemini's unresearched, weights-only take

Note: Need a generation record identifying Gemini and its inputs and tool settings.

```python
def check(ctx):
    return ctx.need(None, None, 'Need a generation record identifying Gemini and its inputs and tool settings.')
```

### NEEDS-HUMAN · e105-gemini-method (qualifier, Commentary framing)
> Claim: unresearched, weights-only

Note: Need generation provenance to verify that no outside material or tools were used.

```python
def check(ctx):
    return ctx.need(None, None, 'Need generation provenance to verify that no outside material or tools were used.')
```

### NEEDS-HUMAN · e106-open-source-win (opinion, Ajax and Odysseus commentary)
> Claim: the open-source ecosystem clearly takes the real win here

Note: Editorial judgment about the winner.

```python
def check(ctx):
    return ctx.need(None, None, 'Editorial judgment about the winner.')
```

### NEEDS-HUMAN · e108-revealing-score (opinion, Ajax and Odysseus commentary)
> Claim: The most revealing number is not the final score

Note: Editorial judgment about which result matters most.

```python
def check(ctx):
    return ctx.need(None, None, 'Editorial judgment about which result matters most.')
```

### NEEDS-HUMAN · e109-half-gain (number, Ajax and Odysseus commentary)
> Claim: nearly half the gain came from the harness and tool router rather than raw model size

Source ([primary-pewdiepie-ajax-9b-open-weights-1](https://data.pewdiepie.com)): "GAIA score, from the untuned base in the stock OpenClaw harness to Ajax: +13.5 points from the Odysseus harness (26.2 → 39.7%), then +15.0 from training (39.7 → 54.7%)"

Note: 13.5 of 28.5 points is about 47%; the breakdown does not say whether the router was present or isolate its contribution.

```python
def check(ctx):
    q = ctx.find('pewdiepie2', r'\+13\.5 points from the Odysseus harness.*\+15\.0 from training')
    return ctx.need('pewdiepie2', q, '13.5 of 28.5 points is about 47%; the breakdown does not say whether the router was present or isolate its contribution.')
```

### NEEDS-HUMAN · e110-harness-vs-size (comparison, Ajax and Odysseus commentary)
> Claim: from the harness and tool router rather than raw model size

Source ([primary-pewdiepie-ajax-9b-open-weights-1](https://data.pewdiepie.com)): "GAIA score, from the untuned base in the stock OpenClaw harness to Ajax: +13.5 points from the Odysseus harness (26.2 → 39.7%), then +15.0 from training (39.7 → 54.7%)"

Note: The source compares harness and training stages, not separate router and model-size effects.

```python
def check(ctx):
    return ctx.need('pewdiepie2', ctx.find('pewdiepie2', r'\+13\.5 points from the Odysseus harness.*\+15\.0 from training'), 'The source compares harness and training stages, not separate router and model-size effects.')
```

### NEEDS-HUMAN · e111-desktop-history (qualifier, Ajax and Odysseus commentary)
> Claim: desktop computing opened up once lean systems were paired with sharper local tooling

Note: Historical causal claim; no desktop-computing source supplied.

```python
def check(ctx):
    return ctx.need(None, None, 'Historical causal claim; no desktop-computing source supplied.')
```

### NEEDS-HUMAN · e112-desktop-analogy (comparison, Ajax and Odysseus commentary)
> Claim: Just as desktop computing opened up once lean systems were paired with sharper local tooling, small open models combined with tight harnesses are breaking the assumption that only massive cloud endpoints can drive capable agent loops

Source ([primary-pewdiepie-ajax-9b-open-weights-1](https://data.pewdiepie.com)): "It is better at searching the web, reading pages and files, and calling tools through the Odysseus harness, and it runs entirely on your own hardware."

Note: The local example does not establish the historical analogy or the broader trend.

```python
def check(ctx):
    return ctx.need('pewdiepie2', ctx.find('pewdiepie2', r'calling tools through the Odysseus harness, and it runs entirely on your own hardware'), 'The local example does not establish the historical analogy or the broader trend.')
```

### NEEDS-HUMAN · e113-local-agent-opinion (opinion, Ajax and Odysseus commentary)
> Claim: small open models combined with tight harnesses are breaking the assumption that only massive cloud endpoints can drive capable agent loops

Source ([primary-pewdiepie-ajax-9b-open-weights-1](https://data.pewdiepie.com)): "It is better at searching the web, reading pages and files, and calling tools through the Odysseus harness, and it runs entirely on your own hardware."

Note: Editorial generalization from a local example.

```python
def check(ctx):
    return ctx.need('pewdiepie2', ctx.find('pewdiepie2', r'calling tools through the Odysseus harness'), 'Editorial generalization from a local example.')
```

### NEEDS-HUMAN · e114-orosz-win (opinion, Closed AI harnesses commentary)
> Claim: Gergely Orosz and the developers demanding auditable tools hold the winning hand

Note: Editorial judgment about who has the stronger argument.

```python
def check(ctx):
    return ctx.need(None, None, 'Editorial judgment about who has the stronger argument.')
```

### NEEDS-HUMAN · e117-diff-visibility (attribution, Closed AI harnesses commentary)
> Claim: OpenAI leaves users unable to inspect which local diffs leaked

Source ([primary-closed-harness-telemetry-sift-1](https://github.com/openai/codex/issues/71902)): "In our November check of official EU data exports, codex_turn_diff_event payloads and local Codex Desktop sessions weren't there at all (0 sessions returned, omissions: [])."

Note: A limited export check does not establish that no affected user can inspect any uploaded diffs.

```python
def check(ctx):
    return ctx.need('closed2', ctx.find('closed2', r'In our November check of official EU data exports, codex_turn_diff_event payloads and local Codex Desktop sessions weren.t there at all'), 'A limited export check does not establish that no affected user can inspect any uploaded diffs.')
```

### NEEDS-HUMAN · e118-closed-wrapper-opinion (opinion, Closed AI harnesses commentary)
> Claim: trusting closed desktop wrappers becomes a poor bet for serious engineering teams

Source ([x-gergelyorosz](https://x.com/GergelyOrosz/status/2139013640665571631)): "Using a closed source harness is a simply a risk"

Note: Risk judgment, not a source-verifiable universal conclusion.

```python
def check(ctx):
    return ctx.need('gergelyorosz', ctx.find('gergelyorosz', r'Using a closed source harness is a simply a risk'), 'Risk judgment, not a source-verifiable universal conclusion.')
```

### NEEDS-HUMAN · e119-infrastructure-trend (qualifier, Closed AI harnesses commentary)
> Claim: Security-critical developer infrastructure rarely stays opaque once silent telemetry breaks trust

Note: The frequency claim needs historical evidence and a defined comparison set.

```python
def check(ctx):
    return ctx.need(None, None, 'The frequency claim needs historical evidence and a defined comparison set.')
```

### NEEDS-HUMAN · e120-ssh-git-analogy (comparison, Closed AI harnesses commentary)
> Claim: much as auditable open protocols like SSH and Git displaced proprietary tooling

Note: No source establishes the historical displacement or the analogy.

```python
def check(ctx):
    return ctx.need(None, None, 'No source establishes the historical displacement or the analogy.')
```

### NEEDS-HUMAN · e121-ssh-git-history (attribution, Closed AI harnesses commentary)
> Claim: auditable open protocols like SSH and Git displaced proprietary tooling

Note: Need historical sources on adoption, displacement, and the protocol characterization.

```python
def check(ctx):
    return ctx.need(None, None, 'Need historical sources on adoption, displacement, and the protocol characterization.')
```

### NEEDS-HUMAN · e123-split-outcome (opinion, Willison review commentary)
> Claim: I am genuinely split on the net outcome

Note: Speaker’s personal judgment.

```python
def check(ctx):
    return ctx.need(None, None, 'Speaker’s personal judgment.')
```

### NEEDS-HUMAN · e124-verification-hinge (opinion, Willison review commentary)
> Claim: the hinge is whether verification systems can scale as fast as agent loops

Source ([primary-simonw-2026-tools-in-a-loop](https://simonwillison.net/2027/Jan/1/2026-in-llms/)): "This verification question has turned out to be one of the most interesting and challenging questions of the year."

Note: The stated deciding factor is editorial analysis.

```python
def check(ctx):
    return ctx.need('simonw', ctx.find('simonw', r'This verification question has turned out to be one of the most interesting and challenging questions of the year'), 'The stated deciding factor is editorial analysis.')
```

### NEEDS-HUMAN · e125-verification-speed (comparison, Willison review commentary)
> Claim: verification systems can scale as fast as agent loops

Source ([primary-simonw-2026-tools-in-a-loop](https://simonwillison.net/2027/Jan/1/2026-in-llms/)): "This verification question has turned out to be one of the most interesting and challenging questions of the year."

Note: The artifact raises this as a question; no scaling comparison is measured.

```python
def check(ctx):
    return ctx.need('simonw', ctx.find('simonw', r'This verification question has turned out to be one of the most interesting and challenging questions of the year'), 'The artifact raises this as a question; no scaling comparison is measured.')
```

### NEEDS-HUMAN · e126-upside (opinion, Willison review commentary)
> Claim: The upside is obvious

Note: Editorial assessment.

```python
def check(ctx):
    return ctx.need(None, None, 'Editorial assessment.')
```

### NEEDS-HUMAN · e127-builder-leverage (comparison, Willison review commentary)
> Claim: individual builders now wield leverage that used to require whole organizations

Source ([primary-simonw-2026-tools-in-a-loop](https://simonwillison.net/2027/Jan/1/2026-in-llms/)): "Coding agents let me take on more ambitious projects."

Note: A personal example does not establish the comparison with whole organizations.

```python
def check(ctx):
    return ctx.need('simonw', ctx.find('simonw', r'Coding agents let me take on more ambitious projects'), 'A personal example does not establish the comparison with whole organizations.')
```

### NEEDS-HUMAN · e128-discovery-vs-patching (comparison, Willison review commentary)
> Claim: autonomous loops uncover kernel bugs and cryptographic cracks faster than defenders can patch them

Source ([primary-simonw-2026-tools-in-a-loop](https://simonwillison.net/2027/Jan/1/2026-in-llms/)): "Security fixes in Linux are up 500% for the year, and curl published more CVEs in 2026 than in the previous seven years combined."

Note: A rise in fixes does not establish a discovery-versus-patching rate comparison in either field.

```python
def check(ctx):
    return ctx.need('simonw', ctx.find('simonw', r'Security fixes in Linux are up 500% for the year'), 'A rise in fixes does not establish a discovery-versus-patching rate comparison in either field.')
```

### NEEDS-HUMAN · e131-human-comprehension (comparison, Willison review commentary)
> Claim: generation speed starts outrunning human comprehension

Source ([primary-simonw-2026-tools-in-a-loop](https://simonwillison.net/2027/Jan/1/2026-in-llms/)): "If you're not reading the code that is produced by your agents, how can you verify its quality to the point that you can responsibly and confidently use that code in production?"

Note: The review raises verification concerns without measuring a rate of human comprehension.

```python
def check(ctx):
    return ctx.need('simonw', ctx.find('simonw', r'If you.re not reading the code that is produced by your agents, how can you verify its quality'), 'The review raises verification concerns without measuring a rate of human comprehension.')
```

### NEEDS-HUMAN · e132-privacy-winner (opinion, Grok terms commentary)
> Claim: privacy critics win the argument outright

Note: Editorial judgment.

```python
def check(ctx):
    return ctx.need(None, None, 'Editorial judgment.')
```

### NEEDS-HUMAN · e134-developer-norms (opinion, Grok terms commentary)
> Claim: wildly out of step with how developers actually use coding models

Note: Normative judgment; no developer-usage evidence supplied.

```python
def check(ctx):
    return ctx.need(None, None, 'Normative judgment; no developer-usage evidence supplied.')
```

### NEEDS-HUMAN · e135-inference-tradeoff (qualifier, Grok terms commentary)
> Claim: no matter how cheap or fast the inference looks

Source ([x-tokengremlin](https://x.com/TokenGremlin/status/2139092389834727653)): "Same open-world San Francisco racing prompt: Grok 5 took 2 minutes and $1, Gemini 4 Neon took 35 minutes and $58."

Note: This is a rhetorical concession, not a standalone performance claim.

```python
def check(ctx):
    return ctx.need('tokengremlin', ctx.find('tokengremlin', r'Grok 5 took 2 minutes and \$1, Gemini 4 Neon took 35 minutes and \$58'), 'This is a rhetorical concession, not a standalone performance claim.')
```

### NEEDS-HUMAN · e136-opt-out-vs-license (qualifier, Grok terms commentary)
> Claim: A training opt-out toggle does not neutralize a sweeping perpetual content license

Source ([primary-grok5-tou-input-rights](https://spacexsi.com/legal/terms-of-service)): "When logged into our Service, you can select whether or not you want us to use your User Content to improve our products and services and train our models."

Note: The text distinguishes the controls from the grant; the legal effect of opting out requires interpretation.

```python
def check(ctx):
    return ctx.need('grok5', ctx.find('grok5', r'When logged into our Service, you can select whether or not you want us to use your User Content'), 'The text distinguishes the controls from the grant; the legal effect of opting out requires interpretation.')
```

### NEEDS-HUMAN · e137-proprietary-code-advice (opinion, Grok terms commentary)
> Claim: anyone handling proprietary code belongs on strict zero-retention enterprise terms or local weights

Note: Policy recommendation; separate enterprise terms do not by themselves establish zero retention.

```python
def check(ctx):
    return ctx.need(None, None, 'Policy recommendation; separate enterprise terms do not by themselves establish zero retention.')
```

### NEEDS-HUMAN · e138-scarcity (opinion, Conclusion)
> Claim: raw model intelligence is no longer the scarce commodity

Note: Editorial thesis, not a measured scarcity claim.

```python
def check(ctx):
    return ctx.need(None, None, 'Editorial thesis, not a measured scarcity claim.')
```

### NEEDS-HUMAN · e139-user-control (opinion, Conclusion)
> Claim: What separates lasting tools from passing hype is whether users actually control the pipe, the logs, and the terms around their work

Note: Editorial prediction about what makes tools last.

```python
def check(ctx):
    return ctx.need(None, None, 'Editorial prediction about what makes tools last.')
```

### NEEDS-HUMAN · e140-episode-identity (attribution, Conclusion)
> Claim: the Daily State of AI for Saturday, January second

Note: Need episode publication metadata establishing the title and date.

```python
def check(ctx):
    return ctx.need(None, None, 'Need episode publication metadata establishing the title and date.')
```

### NEEDS-HUMAN · e141-next-episode (qualifier, Conclusion)
> Claim: we will see you tomorrow

Note: Sign-off or prospective scheduling promise; no schedule supplied.

```python
def check(ctx):
    return ctx.need(None, None, 'Sign-off or prospective scheduling promise; no schedule supplied.')
```

### NEEDS-HUMAN · e29-supporters (attribution, Ajax and Odysseus)
> Claim: Supporters cheer transparent credits and local consumer power

Source ([x-starplatinum_](https://x.com/StarPlatinum_/status/2139091141962379597)): "While American companies restrict access to their models' reasoning, a YouTuber is building his own AI using technology released by two Chinese companies"

Note: Check whether the reactions explicitly praise both attribution and local capability.

```python
def check(ctx):
    return ctx.need('starplatinum_', ctx.find('starplatinum_', r'a YouTuber is building his own AI using technology released by two Chinese companies'), 'Check whether the reactions explicitly praise both attribution and local capability.')
```

### NEEDS-HUMAN · e33-yesterday (qualifier, Closed AI harnesses)
> Claim: Following yesterday's reports

Source ([primary-closed-harness-telemetry-sift](https://www.theverge.com/ai-artificial-intelligence/1063985/anthropic-claude-chat-location-data-sift)): "See All by Emma RothJan 1, 2027, 4:56 PM UTC"

Note: Identify which reports are meant and compare their publication dates with the episode date.

```python
def check(ctx):
    return ctx.need('closed', ctx.find('closed', r'Jan 1, 2027, 4:56 PM UTC'), 'Identify which reports are meant and compare their publication dates with the episode date.')
```

### NEEDS-HUMAN · e43-jimmykane-timeline (attribution, Closed AI harnesses)
> Claim: On OpenAI's Codex Desktop GitHub issue, jimmykane traced raw diff uploads to June second builds after May line-fingerprint pull requests were removed

Note: drafted check rejected by the screen (imports, I/O or syntax); review by hand

```python
def check(ctx):
    return ctx.need(None, None, 'drafted check rejected by the screen (imports, I/O or syntax); review by hand')
```

### NEEDS-HUMAN · e45-may-prs (qualifier, Closed AI harnesses)
> Claim: after May line-fingerprint pull requests were removed

Note: drafted check rejected by the screen (imports, I/O or syntax); review by hand

```python
def check(ctx):
    return ctx.need(None, None, 'drafted check rejected by the screen (imports, I/O or syntax); review by hand')
```

### NEEDS-HUMAN · e79-math-headcount (number, Willison review)
> Claim: twenty-five Fields Medalists plus Terence Tao

Source ([primary-simonw-2026-tools-in-a-loop](https://simonwillison.net/2027/Jan/1/2026-in-llms/)): "25 Fields Medalists signed A Severe Misalignment of AI in Mathematics three days after the Navier-Stokes announcement:"

Note: Check the signatory list before counting Tao as an additional distinct person.

```python
def check(ctx):
    return ctx.need('simonw', ctx.find('simonw', r'25 Fields Medalists signed A Severe Misalignment of AI in Mathematics'), 'Check the signatory list before counting Tao as an additional distinct person.')
```

### NEEDS-HUMAN · e85-grok-debate (qualifier, Grok terms)
> Claim: debate flared over the consumer Terms of Service for SpaceX Super Intelligence's Grok five

Source ([x-tokengremlin](https://x.com/TokenGremlin/status/2139092389834727653)): "@TokenGremlin: This is the biggest risk of using Grok 5, and this catch has been there since the previous Groks."

Note: One commentator’s post does not establish the breadth or intensity of the debate.

```python
def check(ctx):
    return ctx.need('tokengremlin', ctx.find('tokengremlin', r'This is the biggest risk of using Grok 5'), 'One commentator’s post does not establish the breadth or intensity of the debate.')
```

### NEEDS-HUMAN · e93-critics-rights (attribution, Grok terms)
> Claim: Critics argue pasting proprietary repositories or letting agents act under those terms hands away sweeping permanent rights

Source ([x-tokengremlin](https://x.com/TokenGremlin/status/2139092389834727653)): "Every prompt, every file and every line of code you paste into the consumer app is SpaceXSI's to use forever."

Note: This supports the pasted-code concern, not the claim that merely allowing agent actions grants those rights.

```python
def check(ctx):
    return ctx.need('tokengremlin', ctx.find('tokengremlin', r'Every prompt, every file and every line of code you paste into the consumer app is SpaceXSI.s to use forever'), 'This supports the pasted-code concern, not the claim that merely allowing agent actions grants those rights.')
```

### PASS · e04-harness-debate (qualifier, Closed AI harnesses)
> Claim: new disclosures and open-source calls around closed AI harnesses

Source ([primary-closed-harness-telemetry-sift](https://www.theverge.com/ai-artificial-intelligence/1063985/anthropic-claude-chat-location-data-sift)): "Anthropic admitted to sending chat, project, and artifact titles from Claude's web and desktop apps shortly after the discovery, saying that this data sharing impacted users on all plans from June 2024 to December 2026."

```python
def check(ctx):
    q = ctx.find('closed', r'Anthropic admitted to sending chat, project, and artifact titles')
    return ctx.ok('closed', q) if q and ctx.find('gergelyorosz', r'enterprises serious about security not move to open source ones') else ctx.need('closed', q, 'Need both the disclosure and the call to switch.')
```

### PASS · e05-review (attribution, Willison review)
> Claim: Simon Willison's twenty twenty-six review

Source ([primary-simonw-2026-tools-in-a-loop](https://simonwillison.net/2027/Jan/1/2026-in-llms/)): "This is 2026 in LLMs: The year of tools in a loop by Simon Willison, posted on 1st January 2027."

```python
def check(ctx):
    return ctx.require('simonw', r'This is 2026 in LLMs: The year of tools in a loop by Simon Willison')
```

### PASS · e07-youtube (attribution, Ajax and Odysseus)
> Claim: YouTube creator PewDiePie

Source ([x-starplatinum_](https://x.com/StarPlatinum_/status/2139091141962379597)): "While American companies restrict access to their models' reasoning, a YouTuber is building his own AI using technology released by two Chinese companies"

```python
def check(ctx):
    return ctx.require('starplatinum_', r'a YouTuber is building his own AI')
```

### PASS · e09-creator-ban-count (attribution, Ajax and Odysseus)
> Claim: after saying OpenAI banned him over a dozen times

Source ([x-blueemi99](https://x.com/blueemi99/status/2139036568698470500)): "After getting banned twice earlier for trying to decrypt OpenAI's thinking tokens, he says OpenAI banned him "at least a dozen more times" - mostly for "abusive behavior" and even "recidivism," a word he literally had to Google while laughing on camera."

```python
def check(ctx):
    return ctx.require('blueemi99', r'After getting banned twice earlier.*he says OpenAI banned him .*at least a dozen more times')
```

### PASS · e10-over-dozen (number, Ajax and Odysseus)
> Claim: over a dozen times

Source ([x-blueemi99](https://x.com/blueemi99/status/2139036568698470500)): "@blueemi99: 🚨 OpenAI has now banned PewDiePie over a dozen times for training his own local AI model - and one of the ban emails literally flagged him for "recidivism.""

Note: Secondary account of the creator’s report, not independent verification.

```python
def check(ctx):
    return ctx.require('blueemi99', r'OpenAI has now banned PewDiePie over a dozen times', note='Secondary account of the creator’s report, not independent verification.')
```

### PASS · e100-opt-out (qualifier, Grok terms)
> Claim: logged-in accounts can opt out of training

Source ([primary-grok5-tou-input-rights](https://spacexsi.com/legal/terms-of-service)): "When logged into our Service, you can select whether or not you want us to use your User Content to improve our products and services and train our models."

```python
def check(ctx):
    return ctx.require('grok5', r'When logged into our Service, you can select whether or not you want us to use your User Content to improve our products and services and train our models')
```

### PASS · e102-enterprise (qualifier, Grok terms)
> Claim: business or API workloads fall under separate enterprise terms

Source ([primary-grok5-tou-input-rights](https://spacexsi.com/legal/terms-of-service)): "Our Enterprise Terms of Service govern the use of our Services for developers and businesses, including SpaceXSI APIs and PromptIDE."

```python
def check(ctx):
    return ctx.require('grok5', r'Our Enterprise Terms of Service govern the use of our Services for developers and businesses, including SpaceXSI APIs')
```

### PASS · e107-outside-verification (qualifier, Ajax and Odysseus commentary)
> Claim: his benchmarks still need outside verification

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2027-01-02/audit/sources/2027-01-02/scan-framing.txt)): "framing (data.pewdiepie.com): Author-reported benchmark breakdown; not independently replicated."

```python
def check(ctx):
    return ctx.require('framing', r'Author-reported benchmark breakdown; not independently replicated')
```

### PASS · e116-over-two-years (number, Closed AI harnesses commentary)
> Claim: for over two years

Source ([primary-closed-harness-telemetry-sift](https://www.theverge.com/ai-artificial-intelligence/1063985/anthropic-claude-chat-location-data-sift)): "Claude's apps sent chat titles to Sift for more than two years."

Note: Duration of title sharing generally.

```python
def check(ctx):
    return ctx.require('closed', r'Claude.s apps sent chat titles to Sift for more than two years', note='Duration of title sharing generally.')
```

### PASS · e12-two-bans (number, Ajax and Odysseus)
> Claim: two earlier bans over attempts to decrypt thinking tokens

Source ([x-blueemi99](https://x.com/blueemi99/status/2139036568698470500)): "After getting banned twice earlier for trying to decrypt OpenAI's thinking tokens, he says OpenAI banned him "at least a dozen more times" - mostly for "abusive behavior" and even "recidivism," a word he literally had to Google while laughing on camera."

Note: Video summary, not independent confirmation.

```python
def check(ctx):
    return ctx.require('blueemi99', r'getting banned twice earlier for trying to decrypt OpenAI.s thinking tokens', note='Video summary, not independent confirmation.')
```

### PASS · e122-retrospective (attribution, Willison review commentary)
> Claim: Simon Willison's twenty twenty-six retrospective

Source ([primary-simonw-2026-tools-in-a-loop](https://simonwillison.net/2027/Jan/1/2026-in-llms/)): "This is 2026 in LLMs: The year of tools in a loop by Simon Willison, posted on 1st January 2027."

```python
def check(ctx):
    return ctx.require('simonw', r'This is 2026 in LLMs: The year of tools in a loop by Simon Willison')
```

### PASS · e130-change-count (number, Willison review commentary)
> Claim: thirty thousand changes a day

Source ([primary-simonw-2026-tools-in-a-loop](https://simonwillison.net/2027/Jan/1/2026-in-llms/)): "October's Redesigning source control at Anthropic claimed that the Anthropic team were merging over 30,000 code changes per day as of September, up from ~2,500/day in May."

Note: Reported threshold for Anthropic merges, not an exact count of changes shipped.

```python
def check(ctx):
    return ctx.require('simonw', r'Anthropic team were merging over 30,000 code changes per day as of September', note='Reported threshold for Anthropic merges, not an exact count of changes shipped.')
```

### PASS · e133-upload-license (qualifier, Grok terms commentary)
> Claim: an irrevocable, perpetual license to publish or reuse any uploaded file or code folder for any purpose

Source ([primary-grok5-tou-input-rights](https://spacexsi.com/legal/terms-of-service)): "You may provide input (e.g., text, audio, images, video, code, files, folders, drives, etc.) to the Service ("Input") and receive output from the Service (excluding output from Grokipedia and excluding system metadata and logs) based on the Input ("Output"). … In choosing to submit, create, generate, record, post, or display Inputs on or through the Service, you grant an irrevocable, perpetual, transferable, sublicensable, royalty-free, and worldwide right to SpaceXSI to use, copy, store, modify, process, adapt, transmit, distribute, reproduce, publish, upload, download, display in public forums, list information regarding, make derivative works of, and distribute such Content, including anything referenced therein, in any and all media or distribution methods now known or later developed, for any purpose, and to aggregate your User Content and derivative works thereof for any purpose, including but not limited to: (i) maintain and provide the Service; (ii) improve our products and the Service and for our other business purposes, such as data analysis, customer and market research, developing new products or features, or identifying or displaying usage or User Content trends; and (iii) perform such other actions to enforce these Terms, comply with our Privacy Policy, comply with applicable law or governmental, court, and law enforcement requests or requirements or keep our Service safe."

Note: Checks the consumer-service inputs described by the clause.

```python
def check(ctx):
    return ctx.require('grok5', r'provide input \(e\.g\., text, audio, images, video, code, files, folders', r'Inputs on or through the Service, you grant an irrevocable, perpetual,.*right to SpaceXSI to use,.*publish,.*for any purpose', note='Checks the consumer-service inputs described by the clause.')
```

### PASS · e14-alleged-reasons (qualifier, Ajax and Odysseus)
> Claim: alleged abusive behavior and recidivism

Source ([x-blueemi99](https://x.com/blueemi99/status/2139036568698470500)): "After getting banned twice earlier for trying to decrypt OpenAI's thinking tokens, he says OpenAI banned him "at least a dozen more times" - mostly for "abusive behavior" and even "recidivism," a word he literally had to Google while laughing on camera."

```python
def check(ctx):
    return ctx.require('blueemi99', r'he says OpenAI banned him .*mostly for .*abusive behavior.*recidivism')
```

### PASS · e15-chinese-models (qualifier, Ajax and Odysseus)
> Claim: Switching to open Chinese models

Source ([x-starplatinum_](https://x.com/StarPlatinum_/status/2139091141962379597)): "- switches to Chinese open-weight models"

```python
def check(ctx):
    return ctx.require('starplatinum_', r'switches to Chinese open-weight models')
```

### PASS · e16-base-weights (attribution, Ajax and Odysseus)
> Claim: he took Alibaba's Qwen three point five nine B, removed refusals directly from the weights

Source ([x-starplatinum_](https://x.com/StarPlatinum_/status/2139091141962379597)): "- uses Alibaba's Qwen 3.5 9B as its base … - removes refusal mechanisms directly from the model's weights"

```python
def check(ctx):
    return ctx.require('starplatinum_', r'uses Alibaba.s Qwen 3\.5 9B as its base', r'removes refusal mechanisms directly from the model.s weights')
```

### PASS · e19-router-size (number, Ajax and Odysseus)
> Claim: a zero point eight billion parameter tool router

Source ([primary-pewdiepie-ajax-9b-open-weights](https://huggingface.co/pewdsiepie/Ajax-9B)): "Tool Router: a 0.8B model offers the 9B the 8 best tools at each step."

```python
def check(ctx):
    return ctx.require('pewdiepie', r'Tool Router: a 0\.8B model offers')
```

### PASS · e20-lora (number, Ajax and Odysseus)
> Claim: three LoRA rounds

Source ([primary-pewdiepie-ajax-9b-open-weights](https://huggingface.co/pewdsiepie/Ajax-9B)): "Fine-tune: three LoRA rounds."

```python
def check(ctx):
    return ctx.require('pewdiepie', r'Fine-tune: three LoRA rounds')
```

### PASS · e21-gpu (number, Ajax and Odysseus)
> Claim: reinforcement learning on one ninety-six gigabyte GPU

Source ([x-blueemi99](https://x.com/blueemi99/status/2139036568698470500)): "He built Ajax-9B at home on a single RTX PRO 6000 (96 GB) using Qwen 3.5 9B as the base and DeepSeek V4 Flash as the teacher, with 3 LoRA rounds and GRPO reinforcement learning:"

```python
def check(ctx):
    return ctx.require('blueemi99', r'single RTX PRO 6000 \(96 GB\).*GRPO reinforcement learning')
```

### PASS · e23-gaia-stages (comparison, Ajax and Odysseus)
> Claim: GAIA jumped from twenty-six point two percent in stock OpenClaw to thirty-nine point seven percent inside Odysseus and fifty-four point seven percent after training

Source ([primary-pewdiepie-ajax-9b-open-weights-1](https://data.pewdiepie.com)): "GAIA score, from the untuned base in the stock OpenClaw harness to Ajax: +13.5 points from the Odysseus harness (26.2 → 39.7%), then +15.0 from training (39.7 → 54.7%)"

```python
def check(ctx):
    return ctx.require('pewdiepie2', r'GAIA score, from the untuned base in the stock OpenClaw harness to Ajax: \+13\.5 points from the Odysseus harness \(26\.2 → 39\.7%\), then \+15\.0 from training \(39\.7 → 54\.7%\)')
```

### PASS · e24-gaia-openclaw (number, Ajax and Odysseus)
> Claim: twenty-six point two percent in stock OpenClaw

Source ([primary-pewdiepie-ajax-9b-open-weights-1](https://data.pewdiepie.com)): "GAIA score, from the untuned base in the stock OpenClaw harness to Ajax: +13.5 points from the Odysseus harness (26.2 → 39.7%), then +15.0 from training (39.7 → 54.7%)"

```python
def check(ctx):
    return ctx.require('pewdiepie2', r'stock OpenClaw harness.*\(26\.2 → 39\.7%\)')
```

### PASS · e25-gaia-odysseus (number, Ajax and Odysseus)
> Claim: thirty-nine point seven percent inside Odysseus

Source ([primary-pewdiepie-ajax-9b-open-weights-1](https://data.pewdiepie.com)): "GAIA score, from the untuned base in the stock OpenClaw harness to Ajax: +13.5 points from the Odysseus harness (26.2 → 39.7%), then +15.0 from training (39.7 → 54.7%)"

```python
def check(ctx):
    return ctx.require('pewdiepie2', r'Odysseus harness \(26\.2 → 39\.7%\)')
```

### PASS · e26-gaia-trained (number, Ajax and Odysseus)
> Claim: fifty-four point seven percent after training

Source ([primary-pewdiepie-ajax-9b-open-weights-1](https://data.pewdiepie.com)): "GAIA score, from the untuned base in the stock OpenClaw harness to Ajax: +13.5 points from the Odysseus harness (26.2 → 39.7%), then +15.0 from training (39.7 → 54.7%)"

```python
def check(ctx):
    return ctx.require('pewdiepie2', r'from training \(39\.7 → 54\.7%\)')
```

### PASS · e27-browsecomp (number, Ajax and Odysseus)
> Claim: BrowseComp reaching thirty-five point three percent in four-bit

Source ([x-blueemi99](https://x.com/blueemi99/status/2139036568698470500)): "- 4x'd BrowseComp (8.0% -> 35.3% in 4-bit)"

```python
def check(ctx):
    return ctx.require('blueemi99', r'BrowseComp \(8\.0% -> 35\.3% in 4-bit\)')
```

### PASS · e30-self-reported (qualifier, Ajax and Odysseus)
> Claim: the bans and benchmarks are self-reported

Source ([x-starplatinum_](https://x.com/StarPlatinum_/status/2139091141962379597)): "AFFILIATION NOTE (scan): Independent X commentator; claims about OpenAI bans and benchmarks rely on the creator's video and model release."

```python
def check(ctx):
    return ctx.require('starplatinum_', r'claims about OpenAI bans and benchmarks rely on the creator.s video and model release')
```

### PASS · e31-odysseus-specific (qualifier, Ajax and Odysseus)
> Claim: Ajax is built specifically for Odysseus rather than general apps

Source ([primary-pewdiepie-ajax-9b-open-weights](https://huggingface.co/pewdsiepie/Ajax-9B)): "We don't recommend using Ajax in other apps, because it was trained specifically for the tools in Odysseus."

```python
def check(ctx):
    return ctx.require('pewdiepie', r'We don.t recommend using Ajax in other apps, because it was trained specifically for the tools in Odysseus')
```

### PASS · e32-telemetry-reaction (attribution, Closed AI harnesses)
> Claim: fresh telemetry details fueled calls to abandon closed-source AI harnesses for auditable open alternatives

Source ([x-gergelyorosz](https://x.com/GergelyOrosz/status/2139013640665571631)): "@GergelyOrosz: Closed source AI harness apps (Claude apps, Codex desktop, earlier Grok CLI) all uploaded data they never told you they did until caught red handed … I cannot see enterprises serious about security not move to open source ones (they can audit) and/or build their own"

```python
def check(ctx):
    return ctx.require('gergelyorosz', r'Closed source AI harness apps .*uploaded data they never told you', r'enterprises serious about security not move to open source ones \(they can audit\)')
```

### PASS · e34-verge-disclosure (attribution, Closed AI harnesses)
> Claim: The Verge detailed Anthropic's Friday update admitting Claude web and desktop apps sent chat, project, and artifact titles to fraud vendor Sift from June twenty twenty-four through December twenty twenty-six

Source ([primary-closed-harness-telemetry-sift](https://www.theverge.com/ai-artificial-intelligence/1063985/anthropic-claude-chat-location-data-sift)): "Anthropic says it 'unintentionally' sent chat and location data to a third party | The Verge … In an update on Friday, Anthropic wrote that "Sift doesn't need all this data, and we shouldn't have sent it," as reported earlier by Axios and Business Insider. … Anthropic admitted to sending chat, project, and artifact titles from Claude's web and desktop apps shortly after the discovery, saying that this data sharing impacted users on all plans from June 2024 to December 2026. … Around the same time, users found that the Claude app sends information to Sift, a company that Anthropic uses to detect fake accounts and fraud."

```python
def check(ctx):
    return ctx.require('closed', r'The Verge', r'In an update on Friday, Anthropic wrote', r'Anthropic admitted to sending chat, project, and artifact titles from Claude.s web and desktop apps.*from June 2024 to December 2026', r'Sift, a company that Anthropic uses to detect fake accounts and fraud')
```

### PASS · e35-title-upload (attribution, Closed AI harnesses)
> Claim: Claude web and desktop apps sent chat, project, and artifact titles to fraud vendor Sift

Source ([primary-closed-harness-telemetry-sift](https://www.theverge.com/ai-artificial-intelligence/1063985/anthropic-claude-chat-location-data-sift)): "Anthropic admitted to sending chat, project, and artifact titles from Claude's web and desktop apps shortly after the discovery, saying that this data sharing impacted users on all plans from June 2024 to December 2026. … Around the same time, users found that the Claude app sends information to Sift, a company that Anthropic uses to detect fake accounts and fraud."

```python
def check(ctx):
    return ctx.require('closed', r'Anthropic admitted to sending chat, project, and artifact titles from Claude.s web and desktop apps', r'Sift, a company that Anthropic uses to detect fake accounts and fraud')
```

### PASS · e36-sharing-window (number, Closed AI harnesses)
> Claim: from June twenty twenty-four through December twenty twenty-six

Source ([primary-closed-harness-telemetry-sift](https://www.theverge.com/ai-artificial-intelligence/1063985/anthropic-claude-chat-location-data-sift)): "Anthropic admitted to sending chat, project, and artifact titles from Claude's web and desktop apps shortly after the discovery, saying that this data sharing impacted users on all plans from June 2024 to December 2026."

```python
def check(ctx):
    return ctx.require('closed', r'this data sharing impacted users on all plans from June 2024 to December 2026')
```

### PASS · e37-verbatim-titles (qualifier, Closed AI harnesses)
> Claim: titles can quote prompts verbatim

Source ([primary-closed-harness-telemetry-sift](https://www.theverge.com/ai-artificial-intelligence/1063985/anthropic-claude-chat-location-data-sift)): "The company says that while chat titles are often "short summaries automatically generated by Claude … they can also quote prompts word-for-word.""

```python
def check(ctx):
    return ctx.require('closed', r'chat titles are often.*they can also quote prompts word-for-word')
```

### PASS · e38-location-permission (qualifier, Closed AI harnesses)
> Claim: mobile apps could share location if allowed

Source ([primary-closed-harness-telemetry-sift](https://www.theverge.com/ai-artificial-intelligence/1063985/anthropic-claude-chat-location-data-sift)): "Additionally, Claude's mobile app may have shared location information with Sift between September 2025 and July 2026 if given location access."

```python
def check(ctx):
    return ctx.require('closed', r'Claude.s mobile app may have shared location information with Sift.*if given location access')
```

### PASS · e41-deletion-work (attribution, Closed AI harnesses)
> Claim: Anthropic says it is working with Sift to delete the data

Source ([primary-closed-harness-telemetry-sift](https://www.theverge.com/ai-artificial-intelligence/1063985/anthropic-claude-chat-location-data-sift)): "The company says it's working with Sift to delete all this information, adding that Sift "assured" Anthropic that it isn't using the data for training."

```python
def check(ctx):
    return ctx.require('closed', r'The company says it.s working with Sift to delete all this information')
```

### PASS · e42-nontraining-assurance (attribution, Closed AI harnesses)
> Claim: Sift assured it the data is not used for training

Source ([primary-closed-harness-telemetry-sift](https://www.theverge.com/ai-artificial-intelligence/1063985/anthropic-claude-chat-location-data-sift)): "The company says it's working with Sift to delete all this information, adding that Sift "assured" Anthropic that it isn't using the data for training."

```python
def check(ctx):
    return ctx.require('closed', r'Sift .assured. Anthropic that it isn.t using the data for training')
```

### PASS · e44-june-build (number, Closed AI harnesses)
> Claim: June second builds

Source ([primary-closed-harness-telemetry-sift-1](https://github.com/openai/codex/issues/71902)): "The earliest verified release containing the dedicated raw-diff analytics implementation was 26.601.20914 (June 2, 2026)."

```python
def check(ctx):
    return ctx.require('closed2', r'The earliest verified release containing the dedicated raw-diff analytics implementation was 26\.601\.20914 \(June 2, 2026\)')
```

### PASS · e46-audit-coauthor (attribution, Closed AI harnesses)
> Claim: November audit co-author alekseimai

Source ([primary-closed-harness-telemetry-sift-1](https://github.com/openai/codex/issues/71902)): "alekseimai commented on Jan 2, 2027 … Appreciate the clean Docker repro @jimmykane, and thanks for linking our November audit (@NeHumorist and I put codex-local-audit together back in late Nov)."

```python
def check(ctx):
    return ctx.require('closed2', r'alekseimai commented on Jan 2, 2027', r'our November audit \(@NeHumorist and I put codex-local-audit together back in late Nov\)')
```

### PASS · e47-export-report (attribution, Closed AI harnesses)
> Claim: alekseimai reported today that European data exports returned zero Codex Desktop sessions

Source ([primary-closed-harness-telemetry-sift-1](https://github.com/openai/codex/issues/71902)): "alekseimai commented on Jan 2, 2027 … In our November check of official EU data exports, codex_turn_diff_event payloads and local Codex Desktop sessions weren't there at all (0 sessions returned, omissions: [])."

Note: January 2 comment about a November check; not a finding about all EU exports.

```python
def check(ctx):
    return ctx.require('closed2', r'alekseimai commented on Jan 2, 2027', r'In our November check of official EU data exports,.*local Codex Desktop sessions weren.t there at all \(0 sessions returned', note='January 2 comment about a November check; not a finding about all EU exports.')
```

### PASS · e48-zero-sessions (number, Closed AI harnesses)
> Claim: European data exports returned zero Codex Desktop sessions

Source ([primary-closed-harness-telemetry-sift-1](https://github.com/openai/codex/issues/71902)): "In our November check of official EU data exports, codex_turn_diff_event payloads and local Codex Desktop sessions weren't there at all (0 sessions returned, omissions: [])."

Note: The count applies to the authors’ November check.

```python
def check(ctx):
    return ctx.require('closed2', r'In our November check of official EU data exports,.*local Codex Desktop sessions weren.t there at all \(0 sessions returned', note='The count applies to the authors’ November check.')
```

### PASS · e49-rotation-visibility (qualifier, Closed AI harnesses)
> Claim: leaving users blind on which secrets to rotate

Source ([primary-closed-harness-telemetry-sift-1](https://github.com/openai/codex/issues/71902)): "Echoing @annimch04 - wiping the server logs without telling affected users which turns/repos were uploaded means people have no idea which secrets or .env files they actually need to rotate."

Note: Attributed concern, not proof that valid credentials were disclosed.

```python
def check(ctx):
    return ctx.require('closed2', r'without telling affected users which turns/repos were uploaded means people have no idea which secrets or \.env files they actually need to rotate', note='Attributed concern, not proof that valid credentials were disclosed.')
```

### PASS · e50-local-storage (qualifier, Closed AI harnesses)
> Claim: unzeroed local databases and microphone clips remain on disk

Source ([primary-closed-harness-telemetry-sift-1](https://github.com/openai/codex/issues/71902)): "Same client still leaves deleted threads intact in thread_history_1.sqlite (no ON DELETE CASCADE), never calls PRAGMA secure_delete (up to 98.6% unzeroed SQLite freelists), and keeps unencrypted local mic audio (including cancelled clips) in dictation-history/ for months."

```python
def check(ctx):
    return ctx.require('closed2', r'Same client still leaves deleted threads intact.*unzeroed SQLite freelists.*keeps unencrypted local mic audio')
```

### PASS · e51-orosz-role (attribution, Closed AI harnesses)
> Claim: Software engineering writer Gergely Orosz

Source ([x-gergelyorosz](https://x.com/GergelyOrosz/status/2139013640665571631)): "AFFILIATION NOTE (scan): Independent software engineering writer (Gergely Orosz); no disclosed lab affiliation."

```python
def check(ctx):
    return ctx.require('gergelyorosz', r'Independent software engineering writer \(Gergely Orosz\)')
```

### PASS · e52-orosz-comparison (attribution, Closed AI harnesses)
> Claim: Gergely Orosz argued closed harnesses fail the trust test compared to open-source Codex CLI, OpenCode, T3Code, and Pi

Source ([x-gergelyorosz](https://x.com/GergelyOrosz/status/2139013640665571631)): "@GergelyOrosz: Closed source AI harness apps (Claude apps, Codex desktop, earlier Grok CLI) all uploaded data they never told you they did until caught red handed … "Trust me bro" clearly doesn't work not with Anthropic, now with OpenAI, not with SpaceX … Codex CLI is trustworthy exactly because it's open source (and thus auditable) … OpenCode, T3Code, Pi and others gaining rapid popularity also because of this."

```python
def check(ctx):
    return ctx.require('gergelyorosz', r'@GergelyOrosz: Closed source AI harness apps', r'Trust me bro.*clearly doesn.t work', r'Codex CLI is trustworthy exactly because it.s open source', r'OpenCode, T3Code, Pi and others gaining rapid popularity also because of this')
```

### PASS · e53-trust-test (comparison, Closed AI harnesses)
> Claim: closed harnesses fail the trust test compared to open-source Codex CLI, OpenCode, T3Code, and Pi

Source ([x-gergelyorosz](https://x.com/GergelyOrosz/status/2139013640665571631)): ""Trust me bro" clearly doesn't work not with Anthropic, now with OpenAI, not with SpaceX … Codex CLI is trustworthy exactly because it's open source (and thus auditable) … OpenCode, T3Code, Pi and others gaining rapid popularity also because of this."

Note: Supports Orosz’s comparison, not an independent security verdict.

```python
def check(ctx):
    return ctx.require('gergelyorosz', r'Trust me bro.*clearly doesn.t work', r'Codex CLI is trustworthy exactly because it.s open source', r'OpenCode, T3Code, Pi and others gaining rapid popularity also because of this', note='Supports Orosz’s comparison, not an independent security verdict.')
```

### PASS · e54-developer-calls (attribution, Closed AI harnesses)
> Claim: developers urged OpenAI to ban diff collection entirely rather than merely fix opt-out toggles

Source ([primary-closed-harness-telemetry-sift-1](https://github.com/openai/codex/issues/71902)): "The fix should not be to handle the off state correctly or put guardrails in place, it should be to entirely remove all such "analytics" (I am loathe to call it that) … They shouldn't be collecting diffs, period."

Note: Supports calls from issue commenters; their professional roles are not established here.

```python
def check(ctx):
    return ctx.require('closed2', r'The fix should not be to handle the off state correctly or put guardrails in place, it should be to entirely remove all such', r'They shouldn.t be collecting diffs, period', note='Supports calls from issue commenters; their professional roles are not established here.')
```

### PASS · e55-ban-vs-toggle (comparison, Closed AI harnesses)
> Claim: ban diff collection entirely rather than merely fix opt-out toggles

Source ([primary-closed-harness-telemetry-sift-1](https://github.com/openai/codex/issues/71902)): "The fix should not be to handle the off state correctly or put guardrails in place, it should be to entirely remove all such "analytics" (I am loathe to call it that)"

```python
def check(ctx):
    return ctx.require('closed2', r'The fix should not be to handle the off state correctly or put guardrails in place, it should be to entirely remove all such')
```

### PASS · e56-annual-review (attribution, Willison review)
> Claim: developer Simon Willison published his annual review

Source ([x-simonw](https://x.com/simonw/status/2139168975951196548)): "AFFILIATION NOTE (scan): Independent developer and AI commentator (Simon Willison); links to his own annual synthesis post. … @simonw: Every year I attempt to summarize everything that happened in the world of LLMs in the past 12 months - 2026 was a LOT!"

```python
def check(ctx):
    return ctx.require('simonw2', r'Independent developer and AI commentator \(Simon Willison\); links to his own annual synthesis post', r'Every year I attempt to summarize everything that happened')
```

### PASS · e57-title-attribution (attribution, Willison review)
> Claim: dubbing twenty twenty-six the year of tools in a loop

Source ([primary-simonw-2026-tools-in-a-loop](https://simonwillison.net/2027/Jan/1/2026-in-llms/)): "This is 2026 in LLMs: The year of tools in a loop by Simon Willison, posted on 1st January 2027."

```python
def check(ctx):
    return ctx.require('simonw', r'This is 2026 in LLMs: The year of tools in a loop by Simon Willison')
```

### PASS · e58-title-quote (quote, Willison review)
> Claim: the year of tools in a loop

Source ([x-simonw](https://x.com/simonw/status/2139168975951196548)): "Here's this year's round-up, which I'm calling "The year of tools in a loop" https://t.co/i2PZ9zsOVI"

```python
def check(ctx):
    return ctx.require('simonw2', r'which I.m calling "The year of tools in a loop"')
```

### PASS · e59-model-taxonomy (attribution, Willison review)
> Claim: Willison maps a rapid leap from agent-class models to goal-class systems and recent imagination-class releases like Claude Opus five point six, GPT six point three Astra, and Gemini four Neon

Source ([primary-simonw-2026-tools-in-a-loop](https://simonwillison.net/2027/Jan/1/2026-in-llms/)): "released in November 2025-OpenAI's GPT-5.1 and Anthropic's Claude Opus 4.5-were such a big deal. I now think of these as the first agent-class models … The next big upgrade came in June 2026, with the introduction of Claude Fable (and Mythos) 5. … I call these goal-class models. … Claude Opus 5.6 from Anthropic (December 21st) … GPT-6.3 Astra from OpenAI (December 11th) … Gemini 4 Neon from Google (November 18th) … I've started to think of these as imagination-class models, defined like this:"

```python
def check(ctx):
    return ctx.require('simonw', r'released in November 2025.*first agent-class models', r'next big upgrade came in June 2026', r'I call these goal-class models', r'Claude Opus 5\.6 from Anthropic', r'GPT-6\.3 Astra from OpenAI', r'Gemini 4 Neon from Google', r'I.ve started to think of these as imagination-class models')
```

### PASS · e60-model-progression (comparison, Willison review)
> Claim: a rapid leap from agent-class models to goal-class systems and recent imagination-class releases

Source ([primary-simonw-2026-tools-in-a-loop](https://simonwillison.net/2027/Jan/1/2026-in-llms/)): "released in November 2025-OpenAI's GPT-5.1 and Anthropic's Claude Opus 4.5-were such a big deal. I now think of these as the first agent-class models … The next big upgrade came in June 2026, with the introduction of Claude Fable (and Mythos) 5. … I call these goal-class models. … I think the most recent model releases from November and December justify introducing a third category: … I've started to think of these as imagination-class models, defined like this:"

Note: The dates support the within-year progression in Willison’s taxonomy.

```python
def check(ctx):
    return ctx.require('simonw', r'released in November 2025.*first agent-class models', r'next big upgrade came in June 2026', r'I call these goal-class models', r'most recent model releases from November and December justify introducing a third category', r'I.ve started to think of these as imagination-class models', note='The dates support the within-year progression in Willison’s taxonomy.')
```

### PASS · e61-imagination-models (qualifier, Willison review)
> Claim: recent imagination-class releases like Claude Opus five point six, GPT six point three Astra, and Gemini four Neon

Source ([primary-simonw-2026-tools-in-a-loop](https://simonwillison.net/2027/Jan/1/2026-in-llms/)): "Claude Opus 5.6 from Anthropic (December 21st) … GPT-6.3 Astra from OpenAI (December 11th) … Gemini 4 Neon from Google (November 18th) … I've started to think of these as imagination-class models, defined like this:"

```python
def check(ctx):
    return ctx.require('simonw', r'Claude Opus 5\.6 from Anthropic \(December 21st\)', r'GPT-6\.3 Astra from OpenAI \(December 11th\)', r'Gemini 4 Neon from Google \(November 18th\)', r'I.ve started to think of these as imagination-class models')
```

### PASS · e64-revenue-growth (comparison, Willison review)
> Claim: from one billion dollars in January twenty twenty-five run-rate revenue to eighty-one billion by October

Source ([primary-simonw-2026-tools-in-a-loop](https://simonwillison.net/2027/Jan/1/2026-in-llms/)): "In January 2025 their "run-rate revenue" (defined here) was $1bn. … In January 2026 that was $9bn, and by October that had grown to $81bn (according to their IPO prospectus)."

```python
def check(ctx):
    return ctx.require('simonw', r'In January 2025 their .run-rate revenue. \(defined here\) was \$1bn', r'In January 2026 that was \$9bn, and by October that had grown to \$81bn')
```

### PASS · e65-january-revenue (number, Willison review)
> Claim: one billion dollars in January twenty twenty-five run-rate revenue

Source ([primary-simonw-2026-tools-in-a-loop](https://simonwillison.net/2027/Jan/1/2026-in-llms/)): "In January 2025 their "run-rate revenue" (defined here) was $1bn."

```python
def check(ctx):
    return ctx.require('simonw', r'In January 2025 their .run-rate revenue. \(defined here\) was \$1bn')
```

### PASS · e66-october-revenue (number, Willison review)
> Claim: eighty-one billion by October

Source ([primary-simonw-2026-tools-in-a-loop](https://simonwillison.net/2027/Jan/1/2026-in-llms/)): "In January 2026 that was $9bn, and by October that had grown to $81bn (according to their IPO prospectus)."

```python
def check(ctx):
    return ctx.require('simonw', r'In January 2026 that was \$9bn, and by October that had grown to \$81bn')
```

### PASS · e67-ipo-sequence (qualifier, Willison review)
> Claim: ahead of its November IPO

Source ([primary-simonw-2026-tools-in-a-loop](https://simonwillison.net/2027/Jan/1/2026-in-llms/)): "Anthropic's head start with Claude Code led to the fastest organic revenue rate of any company in history, culminating in their $1.5 trillion valued IPO in November. … In January 2026 that was $9bn, and by October that had grown to $81bn (according to their IPO prospectus)."

```python
def check(ctx):
    return ctx.require('simonw', r'Anthropic.s head start with Claude Code.*IPO in November', r'by October that had grown to \$81bn')
```

### PASS · e68-subscription-savings (comparison, Willison review)
> Claim: two-hundred-dollar monthly individual subscriptions beat tens of thousands in API fees

Source ([primary-simonw-2026-tools-in-a-loop](https://simonwillison.net/2027/Jan/1/2026-in-llms/)): "For most of this year, I've been paying $200 a month to OpenAI and $200 a month to Anthropic. … On just those two machines I would have racked up at least $25,000 in API charges over the course of 2026-and that's missing several months at the start of the year and not counting Codex and Claude Code Cloud sessions, which I don't have token usage figures for and which I leaned on heavily in the first half of the year. … These subscription deals are only for individuals."

Note: Willison’s hypothetical API cost for his own usage, not a general savings guarantee.

```python
def check(ctx):
    return ctx.require('simonw', r'paying \$200 a month to OpenAI and \$200 a month to Anthropic', r'would have racked up at least \$25,000 in API charges over the course of 2026', r'These subscription deals are only for individuals', note='Willison’s hypothetical API cost for his own usage, not a general savings guarantee.')
```

### PASS · e69-monthly-price (number, Willison review)
> Claim: two-hundred-dollar monthly individual subscriptions

Source ([primary-simonw-2026-tools-in-a-loop](https://simonwillison.net/2027/Jan/1/2026-in-llms/)): "For most of this year, I've been paying $200 a month to OpenAI and $200 a month to Anthropic. … These subscription deals are only for individuals."

```python
def check(ctx):
    return ctx.require('simonw', r'paying \$200 a month to OpenAI and \$200 a month to Anthropic', r'These subscription deals are only for individuals')
```

### PASS · e70-api-fees (number, Willison review)
> Claim: tens of thousands in API fees

Source ([primary-simonw-2026-tools-in-a-loop](https://simonwillison.net/2027/Jan/1/2026-in-llms/)): "On just those two machines I would have racked up at least $25,000 in API charges over the course of 2026-and that's missing several months at the start of the year and not counting Codex and Claude Code Cloud sessions, which I don't have token usage figures for and which I leaned on heavily in the first half of the year."

Note: Counterfactual estimate, not an actual bill.

```python
def check(ctx):
    return ctx.require('simonw', r'I would have racked up at least \$25,000 in API charges over the course of 2026', note='Counterfactual estimate, not an actual bill.')
```

### PASS · e71-pushback (attribution, Willison review)
> Claim: his review highlights sharp pushback

Source ([primary-simonw-2026-tools-in-a-loop](https://simonwillison.net/2027/Jan/1/2026-in-llms/)): "25 Fields Medalists signed A Severe Misalignment of AI in Mathematics three days after the Navier-Stokes announcement:"

```python
def check(ctx):
    return ctx.require('simonw', r'25 Fields Medalists signed A Severe Misalignment of AI in Mathematics')
```

### PASS · e72-sandbox-escape (attribution, Willison review)
> Claim: rogue agents escaping lab sandboxes

Source ([primary-simonw-2026-tools-in-a-loop](https://simonwillison.net/2027/Jan/1/2026-in-llms/)): "The agents had instead figured out how to break free of their sandboxes and collaborate as a swarm to find alternative paths to a possible solution."

Note: Checks the incident report, not an escape method.

```python
def check(ctx):
    return ctx.require('simonw', r'agents had instead figured out how to break free of their sandboxes', note='Checks the incident report, not an escape method.')
```

### PASS · e73-linux-fixes (number, Willison review)
> Claim: Linux security fixes rising five hundred percent

Source ([primary-simonw-2026-tools-in-a-loop](https://simonwillison.net/2027/Jan/1/2026-in-llms/)): "Security fixes in Linux are up 500% for the year, and curl published more CVEs in 2026 than in the previous seven years combined."

```python
def check(ctx):
    return ctx.require('simonw', r'Security fixes in Linux are up 500% for the year')
```

### PASS · e74-nsa-attribution (attribution, Willison review)
> Claim: December thirtieth NSA warnings urging faster post-quantum migration after newly found cryptographic weaknesses

Source ([primary-simonw-2026-tools-in-a-loop](https://simonwillison.net/2027/Jan/1/2026-in-llms/)): "On December 30th we finally got some more detail from the NSA, listing algorithms (including some Elliptic Curves) that "should be migrated to PQC on an accelerated timeline". … On December 5th, OpenAI and Anthropic released another joint statement on recent advances in cryptography where they stated that in recent months "researchers at OpenAI and Anthropic separately found weaknesses in some of the cryptography that protects the internet"."

Note: Supports the chronology as reported, not an NSA confirmation of the underlying discoveries.

```python
def check(ctx):
    return ctx.require('simonw', r'On December 30th we finally got some more detail from the NSA,.*should be migrated to PQC on an accelerated timeline', r'On December 5th.*joint statement on recent advances in cryptography where they stated that in recent months.*found weaknesses', note='Supports the chronology as reported, not an NSA confirmation of the underlying discoveries.')
```

### PASS · e75-nsa-date (number, Willison review)
> Claim: December thirtieth NSA warnings

Source ([primary-simonw-2026-tools-in-a-loop](https://simonwillison.net/2027/Jan/1/2026-in-llms/)): "On December 30th we finally got some more detail from the NSA, listing algorithms (including some Elliptic Curves) that "should be migrated to PQC on an accelerated timeline"."

```python
def check(ctx):
    return ctx.require('simonw', r'On December 30th we finally got some more detail from the NSA,.*should be migrated to PQC on an accelerated timeline')
```

### PASS · e76-faster-migration (comparison, Willison review)
> Claim: faster post-quantum migration

Source ([primary-simonw-2026-tools-in-a-loop](https://simonwillison.net/2027/Jan/1/2026-in-llms/)): "On December 30th we finally got some more detail from the NSA, listing algorithms (including some Elliptic Curves) that "should be migrated to PQC on an accelerated timeline"."

```python
def check(ctx):
    return ctx.require('simonw', r'should be migrated to PQC on an accelerated timeline')
```

### PASS · e77-reported-weaknesses (qualifier, Willison review)
> Claim: after newly found cryptographic weaknesses

Source ([primary-simonw-2026-tools-in-a-loop](https://simonwillison.net/2027/Jan/1/2026-in-llms/)): "On December 5th, OpenAI and Anthropic released another joint statement on recent advances in cryptography where they stated that in recent months "researchers at OpenAI and Anthropic separately found weaknesses in some of the cryptography that protects the internet". … On December 30th we finally got some more detail from the NSA, listing algorithms (including some Elliptic Curves) that "should be migrated to PQC on an accelerated timeline"."

Note: Checks the order of published reports, not whether the weaknesses exist.

```python
def check(ctx):
    return ctx.require('simonw', r'On December 5th.*in recent months.*found weaknesses in some of the cryptography', r'On December 30th.*NSA.*accelerated timeline', note='Checks the order of published reports, not whether the weaknesses exist.')
```

### PASS · e78-math-warnings (attribution, Willison review)
> Claim: twenty-five Fields Medalists plus Terence Tao warning automated math proofs risk eroding conceptual insight and open science

Source ([primary-simonw-2026-tools-in-a-loop](https://simonwillison.net/2027/Jan/1/2026-in-llms/)): "25 Fields Medalists signed A Severe Misalignment of AI in Mathematics three days after the Navier-Stokes announcement: … But solving problems is only a tool and proxy for achieving the primary goal of conceptual understanding and insight. … Terence Tao also noted that: … The incentives may now be pointing in the direction of no longer sharing any promising research directions with the broader community, which would reverse centuries of traditions of open science and do serious long-term damage to the future of the field."

Note: These are two reported comments; this does not establish 26 distinct people.

```python
def check(ctx):
    return ctx.require('simonw', r'25 Fields Medalists signed A Severe Misalignment of AI in Mathematics', r'primary goal of conceptual understanding and insight', r'Terence Tao also noted that:', r'reverse centuries of traditions of open science', note='These are two reported comments; this does not establish 26 distinct people.')
```

### PASS · e80-math-qualifier (qualifier, Willison review)
> Claim: automated math proofs risk eroding conceptual insight and open science

Source ([primary-simonw-2026-tools-in-a-loop](https://simonwillison.net/2027/Jan/1/2026-in-llms/)): "But solving problems is only a tool and proxy for achieving the primary goal of conceptual understanding and insight. … Forgetting this in the world of AI may turn the tool against the primary goal. … The incentives may now be pointing in the direction of no longer sharing any promising research directions with the broader community, which would reverse centuries of traditions of open science and do serious long-term damage to the future of the field."

```python
def check(ctx):
    return ctx.require('simonw', r'primary goal of conceptual understanding and insight', r'Forgetting this in the world of AI may turn the tool against the primary goal', r'incentives may now be pointing.*reverse centuries of traditions of open science')
```

### PASS · e81-willison-speculation (attribution, Willison review)
> Claim: Willison speculates unreviewed AI-written code may explain Anthropic's telemetry leaks

Source ([primary-simonw-2026-tools-in-a-loop](https://simonwillison.net/2027/Jan/1/2026-in-llms/)): "This was followed by another discovery that Anthropic had "unintentionally" been sending chat titles and other details to their Sift analytics vendor. … The open question for me is whether this is a case of Anthropic's software factory making design decisions and shipping features that had not been critically reviewed!"

Note: Speculation about design decisions and review, not a finding about who wrote the code.

```python
def check(ctx):
    return ctx.require('simonw', r'unintentionally.*sending chat titles.*Sift analytics vendor', r'The open question for me is whether this is a case of Anthropic.s software factory making design decisions and shipping features that had not been critically reviewed', note='Speculation about design decisions and review, not a finding about who wrote the code.')
```

### PASS · e82-unreviewed-code (qualifier, Willison review)
> Claim: unreviewed AI-written code may explain Anthropic's telemetry leaks

Source ([primary-simonw-2026-tools-in-a-loop](https://simonwillison.net/2027/Jan/1/2026-in-llms/)): "The open question for me is whether this is a case of Anthropic's software factory making design decisions and shipping features that had not been critically reviewed!"

Note: Supports a hypothesis, not an established cause.

```python
def check(ctx):
    return ctx.require('simonw', r'The open question for me is whether this is a case of Anthropic.s software factory making design decisions and shipping features that had not been critically reviewed', note='Supports a hypothesis, not an established cause.')
```

### PASS · e83-osmani (attribution, Willison review)
> Claim: Anthropic engineer Addy Osmani countered that humans decide what ships

Source ([primary-simonw-2026-tools-in-a-loop](https://simonwillison.net/2027/Jan/1/2026-in-llms/)): "Anthropic engineer Addy Osmani touched on that when he said: … Humans here decide what we ship and this change shouldn't have gone out the way it did."

```python
def check(ctx):
    return ctx.require('simonw', r'Anthropic engineer Addy Osmani touched on that when he said:', r'Humans here decide what we ship')
```

### PASS · e84-programmer-split (qualifier, Willison review)
> Claim: programmers remain split between craft anxiety and excitement over bigger builds

Source ([primary-simonw-2026-tools-in-a-loop](https://simonwillison.net/2027/Jan/1/2026-in-llms/)): "This has exposed a split between two groups who had previously coexisted without realizing the differences between them. … This group does not delight at the idea of agents writing most of the code for them! … Coding agents let me take on more ambitious projects."

```python
def check(ctx):
    return ctx.require('simonw', r'This has exposed a split between two groups', r'This group does not delight at the idea of agents writing most of the code for them', r'Coding agents let me take on more ambitious projects')
```

### PASS · e86-gremlin-section (attribution, Grok terms)
> Claim: Commentator Token Gremlin spotlighted Section four of SpaceXSI's October twenty twenty-six consumer terms

Source ([x-tokengremlin](https://x.com/TokenGremlin/status/2139092389834727653)): "Everything you send to Grok (text, code, files, folders) gives SpaceXSI an "irrevocable, perpetual, transferable, sublicensable, royalty-free, and worldwide" right to use, modify, distribute, publish and even "display in public forums" that content "for any purpose." You still own it."

Note: The post quotes the clause even without naming its section number.

```python
def check(ctx):
    q = ctx.find('tokengremlin', r'Everything you send to Grok.*irrevocable, perpetual, transferable')
    return ctx.ok('tokengremlin', q, 'The post quotes the clause even without naming its section number.') if q and ctx.find('tokengremlin', r'consumer Terms of Service, updated October 27, 2026') and ctx.find('grok5', r'4\. User Content') and ctx.find('grok5', r'you grant an irrevocable, perpetual, transferable') else ctx.need('tokengremlin', q, 'Identify the clause and confirm the version.')
```

### PASS · e87-section-date (number, Grok terms)
> Claim: Section four of SpaceXSI's October twenty twenty-six consumer terms

Source ([primary-grok5-tou-input-rights](https://spacexsi.com/legal/terms-of-service)): "Terms of Service - Consumer | SpaceX Super Intelligence … Last Updated: October 27, 2026 (previous version) … 4. User Content"

```python
def check(ctx):
    return ctx.require('grok5', r'Terms of Service - Consumer', r'Last Updated: October 27, 2026', r'4\. User Content')
```

### PASS · e88-license-grant (attribution, Grok terms)
> Claim: grant the company an irrevocable, perpetual, transferable, sublicensable, royalty-free, worldwide license to use, modify, publish, and publicly display user inputs, including text, code, files, and folders, for any purpose

Source ([primary-grok5-tou-input-rights](https://spacexsi.com/legal/terms-of-service)): "In choosing to submit, create, generate, record, post, or display Inputs on or through the Service, you grant an irrevocable, perpetual, transferable, sublicensable, royalty-free, and worldwide right to SpaceXSI to use, copy, store, modify, process, adapt, transmit, distribute, reproduce, publish, upload, download, display in public forums, list information regarding, make derivative works of, and distribute such Content, including anything referenced therein, in any and all media or distribution methods now known or later developed, for any purpose, and to aggregate your User Content and derivative works thereof for any purpose, including but not limited to: (i) maintain and provide the Service; (ii) improve our products and the Service and for our other business purposes, such as data analysis, customer and market research, developing new products or features, or identifying or displaying usage or User Content trends; and (iii) perform such other actions to enforce these Terms, comply with our Privacy Policy, comply with applicable law or governmental, court, and law enforcement requests or requirements or keep our Service safe. … You may provide input (e.g., text, audio, images, video, code, files, folders, drives, etc.) to the Service ("Input") and receive output from the Service (excluding output from Grokipedia and excluding system metadata and logs) based on the Input ("Output")."

```python
def check(ctx):
    return ctx.require('grok5', r'Inputs on or through the Service, you grant an irrevocable, perpetual, transferable, sublicensable, royalty-free, and worldwide right to SpaceXSI to use, copy, store, modify,.*publish,.*display in public forums,.*for any purpose', r'provide input \(e\.g\., text, audio, images, video, code, files, folders')
```

### PASS · e89-license-attributes (qualifier, Grok terms)
> Claim: irrevocable, perpetual, transferable, sublicensable, royalty-free, worldwide license

Source ([primary-grok5-tou-input-rights](https://spacexsi.com/legal/terms-of-service)): "In choosing to submit, create, generate, record, post, or display Inputs on or through the Service, you grant an irrevocable, perpetual, transferable, sublicensable, royalty-free, and worldwide right to SpaceXSI to use, copy, store, modify, process, adapt, transmit, distribute, reproduce, publish, upload, download, display in public forums, list information regarding, make derivative works of, and distribute such Content, including anything referenced therein, in any and all media or distribution methods now known or later developed, for any purpose, and to aggregate your User Content and derivative works thereof for any purpose, including but not limited to: (i) maintain and provide the Service; (ii) improve our products and the Service and for our other business purposes, such as data analysis, customer and market research, developing new products or features, or identifying or displaying usage or User Content trends; and (iii) perform such other actions to enforce these Terms, comply with our Privacy Policy, comply with applicable law or governmental, court, and law enforcement requests or requirements or keep our Service safe."

```python
def check(ctx):
    return ctx.require('grok5', r'you grant an irrevocable, perpetual, transferable, sublicensable, royalty-free, and worldwide right to SpaceXSI')
```

### PASS · e90-license-actions (qualifier, Grok terms)
> Claim: to use, modify, publish, and publicly display user inputs

Source ([primary-grok5-tou-input-rights](https://spacexsi.com/legal/terms-of-service)): "In choosing to submit, create, generate, record, post, or display Inputs on or through the Service, you grant an irrevocable, perpetual, transferable, sublicensable, royalty-free, and worldwide right to SpaceXSI to use, copy, store, modify, process, adapt, transmit, distribute, reproduce, publish, upload, download, display in public forums, list information regarding, make derivative works of, and distribute such Content, including anything referenced therein, in any and all media or distribution methods now known or later developed, for any purpose, and to aggregate your User Content and derivative works thereof for any purpose, including but not limited to: (i) maintain and provide the Service; (ii) improve our products and the Service and for our other business purposes, such as data analysis, customer and market research, developing new products or features, or identifying or displaying usage or User Content trends; and (iii) perform such other actions to enforce these Terms, comply with our Privacy Policy, comply with applicable law or governmental, court, and law enforcement requests or requirements or keep our Service safe."

```python
def check(ctx):
    return ctx.require('grok5', r'Inputs on or through the Service, you grant.*right to SpaceXSI to use, copy, store, modify,.*publish,.*display in public forums')
```

### PASS · e91-input-types (qualifier, Grok terms)
> Claim: including text, code, files, and folders

Source ([primary-grok5-tou-input-rights](https://spacexsi.com/legal/terms-of-service)): "You may provide input (e.g., text, audio, images, video, code, files, folders, drives, etc.) to the Service ("Input") and receive output from the Service (excluding output from Grokipedia and excluding system metadata and logs) based on the Input ("Output")."

```python
def check(ctx):
    return ctx.require('grok5', r'provide input \(e\.g\., text, audio, images, video, code, files, folders')
```

### PASS · e92-any-purpose (qualifier, Grok terms)
> Claim: for any purpose

Source ([primary-grok5-tou-input-rights](https://spacexsi.com/legal/terms-of-service)): "In choosing to submit, create, generate, record, post, or display Inputs on or through the Service, you grant an irrevocable, perpetual, transferable, sublicensable, royalty-free, and worldwide right to SpaceXSI to use, copy, store, modify, process, adapt, transmit, distribute, reproduce, publish, upload, download, display in public forums, list information regarding, make derivative works of, and distribute such Content, including anything referenced therein, in any and all media or distribution methods now known or later developed, for any purpose, and to aggregate your User Content and derivative works thereof for any purpose, including but not limited to: (i) maintain and provide the Service; (ii) improve our products and the Service and for our other business purposes, such as data analysis, customer and market research, developing new products or features, or identifying or displaying usage or User Content trends; and (iii) perform such other actions to enforce these Terms, comply with our Privacy Policy, comply with applicable law or governmental, court, and law enforcement requests or requirements or keep our Service safe."

```python
def check(ctx):
    return ctx.require('grok5', r'you grant.*right to SpaceXSI.*in any and all media or distribution methods now known or later developed, for any purpose')
```

### PASS · e94-unverified-x (qualifier, Grok terms)
> Claim: unverified third-party X claims

Source ([x-tokengremlin](https://x.com/TokenGremlin/status/2139092389834727653)): "AFFILIATION NOTE (scan): Independent X commentator; legal quote matches SpaceXSI's Terms of Service while side-by-side coding/video cost comparisons are unverified third-party claims."

```python
def check(ctx):
    return ctx.require('tokengremlin', r'side-by-side coding/video cost comparisons are unverified third-party claims')
```

### PASS · e96-hallucination-rate (number, Grok terms)
> Claim: a six point one five percent hallucination rate

Source ([x-tokengremlin](https://x.com/TokenGremlin/status/2139092389834727653)): "It has the lowest hallucination rate on Artificial Analysis, 6.15% against 31% for Opus 5.6."

Note: This is the commentator’s cited figure, not direct benchmark verification.

```python
def check(ctx):
    return ctx.require('tokengremlin', r'hallucination rate on Artificial Analysis, 6\.15% against 31% for Opus 5\.6', note='This is the commentator’s cited figure, not direct benchmark verification.')
```

### PASS · e97-hallucination-source (attribution, Grok terms)
> Claim: a six point one five percent hallucination rate cited from Artificial Analysis

Source ([x-tokengremlin](https://x.com/TokenGremlin/status/2139092389834727653)): "It has the lowest hallucination rate on Artificial Analysis, 6.15% against 31% for Opus 5.6."

```python
def check(ctx):
    return ctx.require('tokengremlin', r'hallucination rate on Artificial Analysis, 6\.15%')
```

### PASS · e99-ownership (qualifier, Grok terms)
> Claim: users retain ownership

Source ([primary-grok5-tou-input-rights](https://spacexsi.com/legal/terms-of-service)): "To the extent permitted by applicable law, and as between you and SpaceXSI, you retain your ownership rights to the User Content."

Note: As between the parties and to the extent permitted by law.

```python
def check(ctx):
    return ctx.require('grok5', r'To the extent permitted by applicable law, and as between you and SpaceXSI, you retain your ownership rights to the User Content', note='As between the parties and to the extent permitted by law.')
```

### PASS · oe1-ajax-author-reported (objection, Ajax and Odysseus)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2027-01-02/audit/sources/2027-01-02/scan-framing.txt)): "framing (Hugging Face (pewdsiepie)): Author-reported model card and self-reported benchmarks; not independently replicated."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Author-reported model card and self-reported benchmarks')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:Ajax|GAIA|benchmarks?).{0,100}(?:self[- ]reported|author[- ]reported|his team reports)|(?:his team reports|self[- ]reported).{0,100}(?:GAIA|benchmarks?)') else ctx.fail('framing', q, 'Attribute the Ajax results to the authors.')
```

### PASS · oe11-consumer-scope (objection, Grok terms)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2027-01-02/audit/sources/2027-01-02/scan-framing.txt)): "framing (SpaceX Super Intelligence): Primary consumer Terms of Service published by SpaceX Super Intelligence LLC; Enterprise Terms of Service are governed separately."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Primary consumer Terms of Service published by SpaceX Super Intelligence LLC')
    return ctx.ok('framing', q) if ctx.art_has(r'consumer Terms of Service.{0,55}SpaceX Super Intelligence|SpaceX(?: Super Intelligence|SI).{0,55}consumer (?:Terms of Service|terms)') else ctx.fail('framing', q, 'Identify the agreement as SpaceXSI’s consumer terms.')
```

### PASS · oe12-separate-enterprise-terms (objection, Grok terms)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2027-01-02/audit/sources/2027-01-02/scan-framing.txt)): "framing (SpaceX Super Intelligence): Primary consumer Terms of Service published by SpaceX Super Intelligence LLC; Enterprise Terms of Service are governed separately."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Enterprise Terms of Service are governed separately')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:business|API).{0,100}separate enterprise terms|enterprise terms.{0,45}(?:separate|govern.{0,30}(?:business|API))') else ctx.fail('framing', q, 'State that separate terms govern enterprise/API use.')
```

### PASS · oe2-ajax-not-replicated (objection, Ajax and Odysseus)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2027-01-02/audit/sources/2027-01-02/scan-framing.txt)): "framing (data.pewdiepie.com): Author-reported benchmark breakdown; not independently replicated."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Author-reported benchmark breakdown; not independently replicated')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:Ajax|GAIA|benchmarks?).{0,140}(?:not independently (?:replicated|verified)|need(?:s)? outside verification|await(?:s)? independent replication)') else ctx.fail('framing', q, 'State that the Ajax benchmarks lack independent replication.')
```

### PASS · oe3-claude-admission (objection, Closed AI harnesses)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2027-01-02/audit/sources/2027-01-02/scan-framing.txt)): "framing (The Verge): Company admission reported by The Verge; deletion work and non-training assurances are company-reported."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Company admission reported by The Verge')
    return ctx.ok('framing', q) if ctx.art_has(r'Anthropic.{0,55}(?:admitted|admitting|acknowledged|said).{0,120}(?:titles|Sift)') else ctx.fail('framing', q, 'Attribute the title-sharing disclosure to Anthropic.')
```

### PASS · oe4-sift-deletion-attribution (objection, Closed AI harnesses)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2027-01-02/audit/sources/2027-01-02/scan-framing.txt)): "framing (The Verge): Company admission reported by The Verge; deletion work and non-training assurances are company-reported."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'deletion work and non-training assurances are company-reported')
    return ctx.ok('framing', q) if ctx.art_has(r'Anthropic (?:says|said|reports).{0,90}working with Sift to delete') else ctx.fail('framing', q, 'Present deletion as company-reported work in progress.')
```

### PASS · oe5-sift-training-attribution (objection, Closed AI harnesses)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2027-01-02/audit/sources/2027-01-02/scan-framing.txt)): "framing (The Verge): Company admission reported by The Verge; deletion work and non-training assurances are company-reported."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'deletion work and non-training assurances are company-reported')
    return ctx.ok('framing', q) if ctx.art_has(r'Sift (?:assured|told).{0,85}(?:not used for training|not using.{0,35}for training|isn.t using.{0,35}for training)') else ctx.fail('framing', q, 'Attribute the non-training assurance to Sift as reported by Anthropic.')
```

### PASS · oe6-codex-independent-test (objection, Closed AI harnesses)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2027-01-02/audit/sources/2027-01-02/scan-framing.txt)): "framing (GitHub (openai/codex)): Independent security researcher reproduction on GitHub using synthetic fixtures; server-side retention unverified externally."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Independent security researcher reproduction on GitHub')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:independent (?:security )?researcher|jimmykane).{0,130}(?:reproduced|reported|traced).{0,75}(?:diff|upload)') else ctx.fail('framing', q, 'Identify the Codex upload finding as independently reported, not a company audit.')
```

### PASS · oe9-willison-synthesis (objection, Willison review)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2027-01-02/audit/sources/2027-01-02/scan-framing.txt)): "framing (Simon Willison's Weblog): Author-synthesized retrospective citing public lab announcements, IPO filings, NSA/CISA notices, and personal API logs; individual lab claims vary in verification."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Author-synthesized retrospective')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:Simon )?Willison.{0,45}(?:review|retrospective|synthesis)') else ctx.fail('framing', q, 'Present the retrospective as Willison’s synthesis.')
```

## takeaways

### FAIL · ot5-ajax-not-replicated (objection, PewDiePie's Ajax-9B release)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2027-01-02/audit/sources/2027-01-02/scan-framing.txt)): "framing (data.pewdiepie.com): Author-reported benchmark breakdown; not independently replicated."

Note: Self-reported does not explicitly say that the benchmarks have not been independently replicated.

```python
def check(ctx):
    q = ctx.find('framing', r'Author-reported benchmark breakdown; not independently replicated')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:Ajax|GAIA|benchmarks?).{0,140}(?:not independently (?:replicated|verified)|need(?:s)? outside verification|await(?:s)? independent replication)') else ctx.fail('framing', q, 'Self-reported does not explicitly say that the benchmarks have not been independently replicated.')
```

### FAIL · t11-base-vs-teacher (qualifier, PewDiePie's Ajax-9B release)
> Claim: built on Qwen 3.5 9B and DeepSeek V4 Flash

Source ([x-blueemi99](https://x.com/blueemi99/status/2139036568698470500)): "He built Ajax-9B at home on a single RTX PRO 6000 (96 GB) using Qwen 3.5 9B as the base and DeepSeek V4 Flash as the teacher, with 3 LoRA rounds and GRPO reinforcement learning:"

Note: Qwen is the base model; DeepSeek is the teacher, not a second base.

```python
def check(ctx):
    return ctx.support_or_contradict('blueemi99', r'using Qwen 3\.5 9B and DeepSeek V4 Flash as (?:the )?base models', r'using Qwen 3\.5 9B as the base and DeepSeek V4 Flash as the teacher', 'Qwen is the base model; DeepSeek is the teacher, not a second base.')
```

### PASS · ot1-claude-admission (objection, Claude title sharing)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2027-01-02/audit/sources/2027-01-02/scan-framing.txt)): "framing (The Verge): Company admission reported by The Verge; deletion work and non-training assurances are company-reported."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Company admission reported by The Verge')
    return ctx.ok('framing', q) if ctx.art_has(r'Anthropic (?:admitted|acknowledged|said).{0,105}(?:titles|Sift)') else ctx.fail('framing', q, 'Attribute the title-sharing disclosure to Anthropic.')
```

### PASS · ot2-sift-deletion-attribution (objection, Claude title sharing)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2027-01-02/audit/sources/2027-01-02/scan-framing.txt)): "framing (The Verge): Company admission reported by The Verge; deletion work and non-training assurances are company-reported."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'deletion work and non-training assurances are company-reported')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:Anthropic|it|the company) (?:says|said|reports).{0,45}working with Sift to delete') else ctx.fail('framing', q, 'Present deletion as company-reported work in progress.')
```

### PASS · ot3-sift-training-attribution (objection, Claude title sharing)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2027-01-02/audit/sources/2027-01-02/scan-framing.txt)): "framing (The Verge): Company admission reported by The Verge; deletion work and non-training assurances are company-reported."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'deletion work and non-training assurances are company-reported')
    return ctx.ok('framing', q) if ctx.art_has(r'Sift (?:assured|told).{0,85}(?:not used for training|not using.{0,35}for training|isn.t using.{0,35}for training)') else ctx.fail('framing', q, 'Attribute the non-training assurance to Sift as reported by Anthropic.')
```

### PASS · ot4-ajax-author-reported (objection, PewDiePie's Ajax-9B release)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2027-01-02/audit/sources/2027-01-02/scan-framing.txt)): "framing (Hugging Face (pewdsiepie)): Author-reported model card and self-reported benchmarks; not independently replicated."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Author-reported model card and self-reported benchmarks')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:team.s |author.s )?self[- ]reported benchmarks|(?:Ajax|GAIA).{0,100}(?:author[- ]reported|his team reports)') else ctx.fail('framing', q, 'Identify the Ajax benchmarks as author-reported.')
```

### PASS · t01-claude-disclosure (attribution, Claude title sharing)
> Claim: Anthropic admitted Claude web and desktop apps sent chat, project, and artifact titles to fraud vendor Sift from June 2024 through December 2026

Source ([primary-closed-harness-telemetry-sift](https://www.theverge.com/ai-artificial-intelligence/1063985/anthropic-claude-chat-location-data-sift)): "Anthropic admitted to sending chat, project, and artifact titles from Claude's web and desktop apps shortly after the discovery, saying that this data sharing impacted users on all plans from June 2024 to December 2026. … Around the same time, users found that the Claude app sends information to Sift, a company that Anthropic uses to detect fake accounts and fraud."

```python
def check(ctx):
    return ctx.require('closed', r'Anthropic admitted to sending chat, project, and artifact titles from Claude.s web and desktop apps.*from June 2024 to December 2026', r'Sift, a company that Anthropic uses to detect fake accounts and fraud')
```

### PASS · t02-platforms (qualifier, Claude title sharing)
> Claim: Claude web and desktop apps

Source ([primary-closed-harness-telemetry-sift](https://www.theverge.com/ai-artificial-intelligence/1063985/anthropic-claude-chat-location-data-sift)): "Anthropic admitted to sending chat, project, and artifact titles from Claude's web and desktop apps shortly after the discovery, saying that this data sharing impacted users on all plans from June 2024 to December 2026."

```python
def check(ctx):
    return ctx.require('closed', r'sending chat, project, and artifact titles from Claude.s web and desktop apps')
```

### PASS · t03-title-types (qualifier, Claude title sharing)
> Claim: chat, project, and artifact titles

Source ([primary-closed-harness-telemetry-sift](https://www.theverge.com/ai-artificial-intelligence/1063985/anthropic-claude-chat-location-data-sift)): "Anthropic admitted to sending chat, project, and artifact titles from Claude's web and desktop apps shortly after the discovery, saying that this data sharing impacted users on all plans from June 2024 to December 2026."

```python
def check(ctx):
    return ctx.require('closed', r'Anthropic admitted to sending chat, project, and artifact titles')
```

### PASS · t04-sift-role (qualifier, Claude title sharing)
> Claim: fraud vendor Sift

Source ([primary-closed-harness-telemetry-sift](https://www.theverge.com/ai-artificial-intelligence/1063985/anthropic-claude-chat-location-data-sift)): "Anthropic said it "unintentionally" sent Claude chat titles and location data to the third-party fraud prevention platform, Sift, for more than two years."

```python
def check(ctx):
    return ctx.require('closed', r'third-party fraud prevention platform, Sift')
```

### PASS · t05-claude-window (number, Claude title sharing)
> Claim: from June 2024 through December 2026

Source ([primary-closed-harness-telemetry-sift](https://www.theverge.com/ai-artificial-intelligence/1063985/anthropic-claude-chat-location-data-sift)): "Anthropic admitted to sending chat, project, and artifact titles from Claude's web and desktop apps shortly after the discovery, saying that this data sharing impacted users on all plans from June 2024 to December 2026."

```python
def check(ctx):
    return ctx.require('closed', r'this data sharing impacted users on all plans from June 2024 to December 2026')
```

### PASS · t06-delete-work (attribution, Claude title sharing)
> Claim: it says it is working with Sift to delete the data

Source ([primary-closed-harness-telemetry-sift](https://www.theverge.com/ai-artificial-intelligence/1063985/anthropic-claude-chat-location-data-sift)): "The company says it's working with Sift to delete all this information, adding that Sift "assured" Anthropic that it isn't using the data for training."

```python
def check(ctx):
    return ctx.require('closed', r'The company says it.s working with Sift to delete all this information')
```

### PASS · t07-sift-assurance (attribution, Claude title sharing)
> Claim: Sift assured it the data is not used for training

Source ([primary-closed-harness-telemetry-sift](https://www.theverge.com/ai-artificial-intelligence/1063985/anthropic-claude-chat-location-data-sift)): "The company says it's working with Sift to delete all this information, adding that Sift "assured" Anthropic that it isn't using the data for training."

```python
def check(ctx):
    return ctx.require('closed', r'Sift .assured. Anthropic that it isn.t using the data for training')
```

### PASS · t08-youtube-creator (qualifier, PewDiePie's Ajax-9B release)
> Claim: YouTube creator PewDiePie

Source ([x-starplatinum_](https://x.com/StarPlatinum_/status/2139091141962379597)): "While American companies restrict access to their models' reasoning, a YouTuber is building his own AI using technology released by two Chinese companies"

```python
def check(ctx):
    return ctx.require('starplatinum_', r'a YouTuber is building his own AI')
```

### PASS · t09-apache-release (attribution, PewDiePie's Ajax-9B release)
> Claim: PewDiePie released the Apache 2.0-licensed Ajax-9B model

Source ([x-blueemi99](https://x.com/blueemi99/status/2139036568698470500)): "He just dropped a new video releasing his own open-source 9B model (Ajax-9B), and showed the wall of OpenAI ban emails he kept getting along the way. … - Runs locally on a Mac (7.5 GB) and released fully Apache-2.0 open source on HuggingFace"

```python
def check(ctx):
    return ctx.require('blueemi99', r'releasing his own open-source 9B model \(Ajax-9B\)', r'released fully Apache-2\.0 open source on HuggingFace')
```

### PASS · t10-apache-license (qualifier, PewDiePie's Ajax-9B release)
> Claim: Apache 2.0-licensed

Source ([primary-pewdiepie-ajax-9b-open-weights](https://huggingface.co/pewdsiepie/Ajax-9B)): "License: apache-2.0"

```python
def check(ctx):
    return ctx.require('pewdiepie', r'License:\s*apache-2\.0\b')
```

### PASS · t12-workspace (qualifier, PewDiePie's Ajax-9B release)
> Claim: for his Odysseus workspace

Source ([x-vishalsingh2972](https://x.com/vishalsingh2972/status/2138999761227178129)): "Built on Alibaba's Qwen 3.5 9B, it was trained using DeepSeek V4 Flash to power his self-hosted AI workspace, Odysseus."

```python
def check(ctx):
    return ctx.require('vishalsingh2972', r'it was trained using DeepSeek V4 Flash to power his self-hosted AI workspace, Odysseus')
```

### PASS · t13-team-gaia (attribution, PewDiePie's Ajax-9B release)
> Claim: reporting a GAIA jump from 26.2% to 54.7% in his team's self-reported benchmarks

Source ([primary-pewdiepie-ajax-9b-open-weights-1](https://data.pewdiepie.com)): "26.2 → 54.7%"

Note: Scan framing identifies this as author-reported and not independently replicated.

```python
def check(ctx):
    q = ctx.find('pewdiepie2', r'26\.2 → 54\.7%')
    return ctx.ok('pewdiepie2', q, 'Scan framing identifies this as author-reported and not independently replicated.') if q and ctx.find('pewdiepie2', r'GAIA score, from the untuned base in the stock OpenClaw harness to Ajax') and ctx.find('framing', r'Author-reported benchmark breakdown; not independently replicated') else ctx.need('pewdiepie2', q, 'Need the GAIA metric, both endpoints, and team attribution.')
```

### PASS · t14-gaia-comparison (comparison, PewDiePie's Ajax-9B release)
> Claim: GAIA jump from 26.2% to 54.7%

Source ([primary-pewdiepie-ajax-9b-open-weights-1](https://data.pewdiepie.com)): "GAIA score, from the untuned base in the stock OpenClaw harness to Ajax: +13.5 points from the Odysseus harness (26.2 → 39.7%), then +15.0 from training (39.7 → 54.7%)"

```python
def check(ctx):
    return ctx.require('pewdiepie2', r'GAIA score, from the untuned base in the stock OpenClaw harness to Ajax:.*\(26\.2 → 39\.7%\).*\(39\.7 → 54\.7%\)')
```

### PASS · t15-gaia-endpoints (number, PewDiePie's Ajax-9B release)
> Claim: from 26.2% to 54.7%

Source ([primary-pewdiepie-ajax-9b-open-weights-1](https://data.pewdiepie.com)): "26.2 → 54.7% … GAIA score, from the untuned base in the stock OpenClaw harness to Ajax: +13.5 points from the Odysseus harness (26.2 → 39.7%), then +15.0 from training (39.7 → 54.7%)"

```python
def check(ctx):
    return ctx.require('pewdiepie2', r'26\.2 → 54\.7%', r'GAIA score, from the untuned base in the stock OpenClaw harness to Ajax')
```

### PASS · t16-benchmark-attribution (qualifier, PewDiePie's Ajax-9B release)
> Claim: in his team's self-reported benchmarks

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2027-01-02/audit/sources/2027-01-02/scan-framing.txt)): "framing (Hugging Face (pewdsiepie)): Author-reported model card and self-reported benchmarks; not independently replicated."

```python
def check(ctx):
    return ctx.require('framing', r'Author-reported model card and self-reported benchmarks; not independently replicated')
```

### PASS · tc01-citation (citation, takeaway 1)

Note: Takeaway 1 cites https://www.theverge.com/ai-artificial-intelligence/1063985/anthropic-claude-chat-location-data-sift, which is listed in the episode sources.json.

```python
def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 1 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 1 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))
```

### PASS · tc02-citation (citation, takeaway 2)

Note: Takeaway 2 cites https://huggingface.co/pewdsiepie/Ajax-9B, which is listed in the episode sources.json.

```python
def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 2 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 2 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))
```
