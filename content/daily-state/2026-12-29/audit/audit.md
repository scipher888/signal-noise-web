# Executable audit, Daily State of AI 2026-12-29

Each claim is tested by a deterministic Python check against snapshotted source texts and X posts. PASS = the source sentence quoted supports the claim; FAIL = the source contradicts it or a required caveat is missing; NEEDS-HUMAN = opinion or not decidable by string/number match.

| artifact | PASS | FAIL | NEEDS-HUMAN | ERROR |
|---|---|---|---|---|
| episode | 89 | 20 | 41 | 0 |
| takeaways | 22 | 3 | 0 | 0 |

## Sources
- `primary-steinegger-foldseek-access`: [Anthropic Used Foldseek To Find Patent-Pending DNA Enzymes, But Its Co-Creator Martin Steinegger Says Claude Now Blocks His Research](https://officechai.com/ai/anthropic-used-foldseek-to-find-patent-pending-dna-enzymes-but-its-co-creator-martin-steinegger-says-claude-now-blocks-his-research/) (sha256 4000d6bb0a5f…)
- `x-choblin29`: [X post by @choblin29 (Choblin)](https://x.com/choblin29/status/2137609078973083983) (sha256 91df53ad8d6b…)
- `x-luminabench`: [X post by @LuminaBench (Lumina)](https://x.com/LuminaBench/status/2137644519239696658) (sha256 9c666f062bb0…)
- `primary-anthropic-umber-finch-declaude`: [Removing a fraud prevention test from Claude](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude) (sha256 b597a4149ed9…)
- `primary-anthropic-umber-finch-declaude-1`: [Check whether Claude Desktop's hidden device check ran on your computer and whether it was installed](https://github.com/LayoutXML/Umber-Finch-check) (sha256 d3493a8d3647…)
- `x-gergelyorosz`: [X post by @GergelyOrosz (Gergely Orosz)](https://x.com/GergelyOrosz/status/2137549661879583176) (sha256 9d26cee22ad9…)
- `x-gegam245074`: [X post by @Gegam245074 (Gegam)](https://x.com/Gegam245074/status/2137604148497404335) (sha256 afa96a63207a…)
- `x-natolambert`: [X post by @natolambert (Nathan Lambert)](https://x.com/natolambert/status/2137557746203709581) (sha256 295e9f610894…)
- `x-unusual_whales`: [X post by @unusual_whales (unusual_whales)](https://x.com/unusual_whales/status/2137638968661340487) (sha256 c9f4bf78c793…)
- `x-swyx`: [X post by @swyx (swyx (@thinkymachines shill account))](https://x.com/swyx/status/2137692204474978510) (sha256 c48396d8604e…)
- `primary-nvidia-open-weight-rumor`: [nvidia (NVIDIA) — Hugging Face](https://huggingface.co/nvidia) (sha256 92ce547d673a…)
- `x-hugh_mungus_irl`: [X post by @hugh_mungus_irl (Robert Moses Republican 🇺🇸)](https://x.com/hugh_mungus_irl/status/2137622416960766364) (sha256 cb3cf5b95bbb…)
- `x-kcapitalx`: [X post by @KCapitalx (Killua)](https://x.com/KCapitalx/status/2137564710488699191) (sha256 c39b47d41172…)
- `x-aestherml`: [X post by @AestherML (Skyler-Maxwell Sterling)](https://x.com/AestherML/status/2137544755789656129) (sha256 cf8baa26e108…)
- `x-cybernetic_sol`: [X post by @cybernetic_sol (ehrler)](https://x.com/cybernetic_sol/status/2137682495491781117) (sha256 f61fd924add1…)
- `primary-snowden-hinton-open-closed-weights`: [Hinton fears an AI ‘Chernobyl’ in 2027 and wants open weights banned](https://thenextweb.com/news/geoffrey-hinton-ai-chernobyl-2027-open-weights-ban) (sha256 97f548ff4d87…)
- `primary-snowden-hinton-open-closed-weights-1`: [Inside the Mind of a DeepSeek Engineer](https://www.fredgao.com/p/inside-the-mind-of-a-deepseek-engineer) (sha256 f7701cb365c7…)
- `x-ezradulis`: [X post by @ezradulis (Ezydu)](https://x.com/ezradulis/status/2137547828872261738) (sha256 39db8ba07d2b…)
- `x-ramez`: [X post by @ramez (Ramez Naam)](https://x.com/ramez/status/2137684612642218135) (sha256 fbbeb60075e9…)
- `scan-framing`: [Morning X-first scan: verification framing per story](https://www.signalandnoise.email/content/daily-state/2026-12-29/audit/sources/2026-12-29/scan-framing.txt) (sha256 e1d456fd0d5f…)

## episode

### FAIL · e03-biologist-departure (attribution, Foldseek and Claude)
> Claim: a biologist leaving Claude over safety blocks and a patent filing

Source ([primary-steinegger-foldseek-access](https://officechai.com/ai/anthropic-used-foldseek-to-find-patent-pending-dna-enzymes-but-its-co-creator-martin-steinegger-says-claude-now-blocks-his-research/)): "Martin Steinegger, a computational biologist at Seoul National University, says he will stop using Claude in his laboratory because its safety filters keep interrupting legitimate research."

Note: The source cites safety filters as the reason for leaving, not the filing.

```python
def check(ctx):
    return ctx.require('steinegger', r'biologist at Seoul National University.*stop using Claude.*because its safety filters', r'used Foldseek in its work on FRIDGE.*filed a patent application', note='Supports departure over safety filters and a related filing as separate facts; it does not establish the filing as a cause of departure.') if not ctx.art_has(r'leaving Claude over safety blocks and a patent filing') else ctx.fail('steinegger', ctx.find('steinegger', r'biologist at Seoul National University.*because its safety filters'), 'The source cites safety filters as the reason for leaving, not the filing.')
```

### FAIL · e105-license-generalization (qualifier, Foldseek and Claude)
> Claim: Permissive licenses allow commercial discovery

Source ([primary-steinegger-foldseek-access](https://officechai.com/ai/anthropic-used-foldseek-to-find-patent-pending-dna-enzymes-but-its-co-creator-martin-steinegger-says-claude-now-blocks-his-research/)): "Foldseek is released under the GPL-3.0 licence, which permits commercial use, and Steinegger doesn't appear to have alleged a breach."

Note: The Foldseek example is GPL-3.0, a copyleft license; the source supports commercial use under that license, not its characterization as permissive.

```python
def check(ctx):
    q = ctx.find('steinegger', r'Foldseek is released under the GPL-3\.0 licence, which permits commercial use')
    return ctx.fail('steinegger', q, 'The Foldseek example is GPL-3.0, a copyleft license; the source supports commercial use under that license, not its characterization as permissive.') if q else ctx.need('steinegger', None, 'Need the license wording and intended scope.')
```

### FAIL · e109-verification-queue-narrative (attribution, Foldseek and Claude)
> Claim: a lab uses those tools to file patents while leaving the creator trapped in a months-long verification queue and halting basic research prompts

Source ([primary-steinegger-foldseek-access](https://officechai.com/ai/anthropic-used-foldseek-to-find-patent-pending-dna-enzymes-but-its-co-creator-martin-steinegger-says-claude-now-blocks-his-research/)): "It later clarified that the form on its page was an expression of interest, not an application."

Note: A months-long wait for access is reported, but formal queue placement and deliberate trapping are not established; the filings were provisional applications.

```python
def check(ctx):
    q = ctx.find('steinegger', r'It later clarified that the form on its page was an expression of interest, not an application')
    return ctx.fail('steinegger', q, 'A months-long wait for access is reported, but formal queue placement and deliberate trapping are not established; the filings were provisional applications.') if q else ctx.need('steinegger', None, 'Need evidence of formal queue placement and filing status.')
```

### FAIL · e110-months-long-queue (qualifier, Foldseek and Claude)
> Claim: months-long verification queue

Source ([primary-steinegger-foldseek-access](https://officechai.com/ai/anthropic-used-foldseek-to-find-patent-pending-dna-enzymes-but-its-co-creator-martin-steinegger-says-claude-now-blocks-his-research/)): "It later clarified that the form on its page was an expression of interest, not an application."

Note: The source reports a months-long wait, not confirmed placement in a formal verification queue.

```python
def check(ctx):
    q = ctx.find('steinegger', r'It later clarified that the form on its page was an expression of interest, not an application')
    return ctx.fail('steinegger', q, 'The source reports a months-long wait, not confirmed placement in a formal verification queue.') if q else ctx.need('steinegger', None, 'Need evidence of a queue, not just elapsed time.')
```

### FAIL · e114-only-after-teardown (qualifier, Umber Finch)
> Claim: revealing only after a public teardown that mobile apps carried overbroad inspection code

Source ([primary-anthropic-umber-finch-declaude](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude)): "Our iOS and Android apps also included code related to a similar test."

Note: Similar mobile code is disclosed; the vendor does not extend the breadth admission to mobile, and this does not establish first-disclosure timing.

```python
def check(ctx):
    q = ctx.find('anthropic', r'Our iOS and Android apps also included code related to a similar test')
    return ctx.fail('anthropic', q, 'Similar mobile code is disclosed; the vendor does not extend the breadth admission to mobile, and this does not establish first-disclosure timing.') if q else ctx.need('anthropic', None, 'Need mobile-specific evidence and a disclosure timeline.')
```

### FAIL · e115-mobile-overbreadth (qualifier, Umber Finch)
> Claim: mobile apps carried overbroad inspection code

Source ([primary-anthropic-umber-finch-declaude](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude)): "Our iOS and Android apps also included code related to a similar test."

Note: Similar mobile test code is not evidence that the mobile code was broader than required.

```python
def check(ctx):
    q = ctx.find('anthropic', r'Our iOS and Android apps also included code related to a similar test')
    return ctx.fail('anthropic', q, 'Similar mobile test code is not evidence that the mobile code was broader than required.') if q else ctx.need('anthropic', None, 'Need evidence specific to the mobile implementation.')
```

### FAIL · e118-user-harness-generalization (qualifier, Developer boycott)
> Claim: models that argue against user harnesses

Source ([x-gegam245074](https://x.com/Gegam245074/status/2137604148497404335)): "Instead of just quietly getting on with the task, Opus stops and starts arguing with Fable 5.2, nitpicking everything it wrote and refusing to do the work the way it was asked to"

Note: A single anecdote about one model arguing with another does not establish that models argue against user harnesses generally.

```python
def check(ctx):
    q = ctx.find('gegam245074', r'Opus stops and starts arguing with Fable 5\.2')
    return ctx.fail('gegam245074', q, 'A single anecdote about one model arguing with another does not establish that models argue against user harnesses generally.') if q else ctx.need('gegam245074', None, 'Need evidence for the behavior and its scope.')
```

### FAIL · e122-anonymous-unreleased (qualifier, Nvidia rumor)
> Claim: Anonymous stories of seventy-two-hour breakthroughs on unreleased silicon

Source ([x-kcapitalx](https://x.com/KCapitalx/status/2137564710488699191)): "- Is being trained on NVIDIA's most advanced GPUs before other AI labs even get access."

Note: Being ahead of other labs’ access does not establish unreleased silicon, and the origin of the claims is not established as anonymous.

```python
def check(ctx):
    q = ctx.find('kcapitalx', r'being trained on NVIDIA.s most advanced GPUs before other AI labs even get access')
    return ctx.fail('kcapitalx', q, 'Being ahead of other labs’ access does not establish unreleased silicon, and the origin of the claims is not established as anonymous.') if q else ctx.need('kcapitalx', None, 'Need evidence about provenance and hardware release status.')
```

### FAIL · e16-foldseek-methods-license (attribution, Foldseek and Claude)
> Claim: Anthropic used Foldseek under its permissive GPL three license alongside AlphaFold two and DALI

Source ([primary-steinegger-foldseek-access](https://officechai.com/ai/anthropic-used-foldseek-to-find-patent-pending-dna-enzymes-but-its-co-creator-martin-steinegger-says-claude-now-blocks-his-research/)): "Foldseek is released under the GPL-3.0 licence, which permits commercial use, and Steinegger doesn't appear to have alleged a breach."

Note: The methods attribution is supported, but GPL-3.0 is a copyleft license; permission for commercial use does not make it permissive.

```python
def check(ctx):
    q = ctx.find('steinegger', r'Foldseek is released under the GPL-3\.0 licence, which permits commercial use')
    return ctx.fail('steinegger', q, 'The methods attribution is supported, but GPL-3.0 is a copyleft license; permission for commercial use does not make it permissive.') if q else ctx.need('steinegger', None, 'Check the license and all three named tools.')
```

### FAIL · e17-permissive-gpl (qualifier, Foldseek and Claude)
> Claim: its permissive GPL three license

Source ([primary-steinegger-foldseek-access](https://officechai.com/ai/anthropic-used-foldseek-to-find-patent-pending-dna-enzymes-but-its-co-creator-martin-steinegger-says-claude-now-blocks-his-research/)): "Foldseek is released under the GPL-3.0 licence, which permits commercial use, and Steinegger doesn't appear to have alleged a breach."

Note: GPL-3.0 is copyleft; commercial use is permitted, but permissive is the wrong license classification.

```python
def check(ctx):
    q = ctx.find('steinegger', r'Foldseek is released under the GPL-3\.0 licence, which permits commercial use')
    return ctx.fail('steinegger', q, 'GPL-3.0 is copyleft; commercial use is permitted, but permissive is the wrong license classification.') if q else ctx.need('steinegger', None, 'Need the named license and its terms.')
```

### FAIL · e18-provisional-not-foldseek (attribution, Foldseek and Claude)
> Claim: filed a provisional patent on FRIDGE, not Foldseek

Source ([primary-steinegger-foldseek-access](https://officechai.com/ai/anthropic-used-foldseek-to-find-patent-pending-dna-enzymes-but-its-co-creator-martin-steinegger-says-claude-now-blocks-his-research/)): "Its filings related to FRIDGE are provisional applications, which secure an early date but aren't granted patents."

Note: A provisional patent application was filed; a provisional patent was not granted.

```python
def check(ctx):
    q = ctx.find('steinegger', r'Its filings related to FRIDGE are provisional applications, which secure an early date but aren.t granted patents')
    return ctx.fail('steinegger', q, 'A provisional patent application was filed; a provisional patent was not granted.') if q else ctx.need('steinegger', None, 'Need the filing status and subject.')
```

### FAIL · e26-no-breach (qualifier, Foldseek and Claude)
> Claim: no breach alleged

Source ([primary-steinegger-foldseek-access](https://officechai.com/ai/anthropic-used-foldseek-to-find-patent-pending-dna-enzymes-but-its-co-creator-martin-steinegger-says-claude-now-blocks-his-research/)): "Foldseek is released under the GPL-3.0 licence, which permits commercial use, and Steinegger doesn't appear to have alleged a breach."

Note: The source qualifies its statement and limits it to Steinegger; the claim makes it categorical.

```python
def check(ctx):
    q = ctx.find('steinegger', r'Steinegger doesn.t appear to have alleged a breach')
    return ctx.fail('steinegger', q, 'The source qualifies its statement and limits it to Steinegger; the claim makes it categorical.') if q else ctx.need('steinegger', None, 'Need reporting on whether a breach was alleged.')
```

### FAIL · e31-occasional-refusals (qualifier, Foldseek and Claude)
> Claim: occasional false refusals

Source ([primary-steinegger-foldseek-access](https://officechai.com/ai/anthropic-used-foldseek-to-find-patent-pending-dna-enzymes-but-its-co-creator-martin-steinegger-says-claude-now-blocks-his-research/)): "It has acknowledged that some harmless questions will still be blocked."

Note: Some harmless questions are blocked, but the source does not characterize their frequency as occasional.

```python
def check(ctx):
    q = ctx.find('steinegger', r'It has acknowledged that some harmless questions will still be blocked')
    return ctx.fail('steinegger', q, 'Some harmless questions are blocked, but the source does not characterize their frequency as occasional.') if q else ctx.need('steinegger', None, 'Need evidence about frequency.')
```

### FAIL · e60-huang-training-rumor (attribution, Nvidia rumor)
> Claim: an unverified viral rumor on X claimed Nvidia chief executive Jensen Huang is secretly training an open-weight frontier model on unreleased GPUs

Source ([x-kcapitalx](https://x.com/KCapitalx/status/2137564710488699191)): "According to unverified claims circulating on X, Jensen Huang has personally been working behind the scenes on a frontier AI model that:"

Note: The post says Huang is working on it and the model is being trained before other labs get GPU access; it does not say he personally trains it or that the GPUs are unreleased.

```python
def check(ctx):
    q = ctx.find('kcapitalx', r'Jensen Huang has personally been working behind the scenes on a frontier AI model')
    return ctx.fail('kcapitalx', q, 'The post says Huang is working on it and the model is being trained before other labs get GPU access; it does not say he personally trains it or that the GPUs are unreleased.') if q else ctx.need('kcapitalx', None, 'Need the wording about Huang’s role and GPU availability.')
```

### FAIL · e68-compute-incentive (attribution, Nvidia rumor)
> Claim: arguing free weights fuel Nvidia's compute flywheel by forcing rivals to buy chips

Source ([x-kcapitalx](https://x.com/KCapitalx/status/2137564710488699191)): "- OpenAI and Anthropic face increasing competitive pressure, incentivizing them to buy more compute."

Note: The post describes an incentive to buy compute, not compulsion to buy chips.

```python
def check(ctx):
    q = ctx.find('kcapitalx', r'OpenAI and Anthropic face increasing competitive pressure, incentivizing them to buy more compute')
    return ctx.fail('kcapitalx', q, 'The post describes an incentive to buy compute, not compulsion to buy chips.') if q else ctx.need('kcapitalx', None, 'Need the author’s wording on rival purchases.')
```

### FAIL · e69-aestherml-speculation (attribution, Nvidia rumor)
> Claim: AestherML speculated consumer cards with one hundred twenty-eight gigabytes of memory would collapse closed labs

Source ([x-aestherml](https://x.com/AestherML/status/2137544755789656129)): "The very moment Jensen decides to start shipping NVIDIA's 60-tier consumer GPUs with as little as 128GB of memory the closed ecosystem completely collapses."

Note: The post predicts collapse of the closed ecosystem, not explicitly collapse of individual closed labs.

```python
def check(ctx):
    q = ctx.find('aestherml', r'consumer GPUs with as little as 128GB of memory the closed ecosystem completely collapses')
    return ctx.fail('aestherml', q, 'The post predicts collapse of the closed ecosystem, not explicitly collapse of individual closed labs.') if q else ctx.need('aestherml', None, 'Need the post’s wording and the object of its prediction.')
```

### FAIL · e84-christiano-estimate (attribution, Open versus closed)
> Claim: Paul Christiano's ten percent takeover risk estimate

Source ([primary-snowden-hinton-open-closed-weights](https://thenextweb.com/news/geoffrey-hinton-ai-chernobyl-2027-open-weights-ban)): "Last month, Christiano put that risk at about 10% over the next year."

Note: The source gives an approximate risk over one year and describes an attempted takeover, not necessarily a successful one.

```python
def check(ctx):
    q = ctx.find('snowden', r'Christiano put that risk at about 10% over the next year')
    return ctx.fail('snowden', q, 'The source gives an approximate risk over one year and describes an attempted takeover, not necessarily a successful one.') if q else ctx.need('snowden', None, 'Need the estimate, event definition, and time horizon.')
```

### FAIL · e85-ten-percent-risk (number, Open versus closed)
> Claim: ten percent takeover risk estimate

Source ([primary-snowden-hinton-open-closed-weights](https://thenextweb.com/news/geoffrey-hinton-ai-chernobyl-2027-open-weights-ban)): "Last month, Christiano put that risk at about 10% over the next year."

Note: The numeric qualifier and one-year horizon are missing; the risk refers to AI trying to take over.

```python
def check(ctx):
    q = ctx.find('snowden', r'Christiano put that risk at about 10% over the next year')
    return ctx.fail('snowden', q, 'The numeric qualifier and one-year horizon are missing; the risk refers to AI trying to take over.') if q else ctx.need('snowden', None, 'Need the source estimate and its qualifiers.')
```

### FAIL · e91-garman-analogy (attribution, Open versus closed)
> Claim: warning the analogy concentrates power in few firms even if Amazon holds back riskiest weights

Source ([primary-snowden-hinton-open-closed-weights](https://thenextweb.com/news/geoffrey-hinton-ai-chernobyl-2027-open-weights-ban)): "At some point, he said, Amazon will probably build a model whose weights it cannot give to everyone."

Note: The source reports separate objections and a probable future exception, not the stated causal warning or a defined riskiest-weights policy.

```python
def check(ctx):
    q = ctx.find('snowden', r'At some point, he said, Amazon will probably build a model whose weights it cannot give to everyone')
    return ctx.fail('snowden', q, 'The source reports separate objections and a probable future exception, not the stated causal warning or a defined riskiest-weights policy.') if q else ctx.need('snowden', None, 'Need the distinction between Garman’s analogy objection and Amazon’s possible future release decision.')
```

### FAIL · oe3-foldseek-not-banned (objection, Foldseek and Claude)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-29/audit/sources/2026-12-29/scan-framing.txt)): "framing (OfficeChai): News report synthesizing Steinegger's public statements and Anthropic's Claude Conjectures disclosure; clarifies that Foldseek's GPL-3.0 license permits commercial use and Steinegger's account was paused by automated filters rather than banned."

Note: Distinguish automated prompt blocking from an account ban.

```python
def check(ctx):
    q = ctx.find('framing', r'paused by automated filters rather than banned')
    return ctx.ok('framing', q) if ctx.art_has(r'\b(?:automated|automatic) (?:safety |biology )?filters?\b') and ctx.art_has(r'\b(?:not banned|rather than (?:an account ban|banned)|no (?:sign|evidence)(?:[^.!?]{0,80})\bbanned\b|no account ban)\b') else ctx.fail('framing', q, 'Distinguish automated prompt blocking from an account ban.')
```

### NEEDS-HUMAN · e01-briefing-date (number, Daily briefing)
> Claim: Tuesday, December twenty-ninth, twenty twenty-six

Note: no source sentence matches /Tuesday,? December 29, 2026/. The dateline does not state the weekday.

```python
def check(ctx):
    return ctx.require('steinegger', r'Tuesday,? December 29, 2026', note='The dateline does not state the weekday.')
```

### NEEDS-HUMAN · e02-four-debates (number, Daily briefing)
> Claim: Today's feeds center on four debates

Note: Four selected story headings do not establish what the feeds as a whole centered on.

```python
def check(ctx):
    return ctx.need('framing', None, 'Four selected story headings do not establish what the feeds as a whole centered on.')
```

### NEEDS-HUMAN · e07-post-likes (number, Foldseek and Claude)
> Claim: X posts from Choblin and LuminaBench topped sixteen thousand likes today

Note: Need dated counts and clarification of whether 16,000 is a combined or per-post threshold.

```python
def check(ctx):
    a = ctx.find('choblin29', r'\b[\d,.]+\s*k?\s+likes\b')
    b = ctx.find('luminabench', r'\b[\d,.]+\s*k?\s+likes\b')
    return ctx.need('choblin29', a or b, 'Need dated counts and clarification of whether 16,000 is a combined or per-post threshold.')
```

### NEEDS-HUMAN · e102-gemini-method (qualifier, Gemini commentary)
> Claim: Gemini's unresearched, weights-only take

Note: Need generation records to verify the model and whether it used research or external tools.

```python
def check(ctx):
    return ctx.need(None, None, 'Need generation records to verify the model and whether it used research or external tools.')
```

### NEEDS-HUMAN · e103-biologist-wins (opinion, Foldseek and Claude)
> Claim: the biologist wins the deeper argument

Source ([primary-steinegger-foldseek-access](https://officechai.com/ai/anthropic-used-foldseek-to-find-patent-pending-dna-enzymes-but-its-co-creator-martin-steinegger-says-claude-now-blocks-his-research/)): "His complaint is about reciprocity."

Note: Editorial judgment.

```python
def check(ctx):
    return ctx.need('steinegger', ctx.find('steinegger', r'His complaint is about reciprocity'), 'Editorial judgment.')
```

### NEEDS-HUMAN · e104-legal-clearance (opinion, Foldseek and Claude)
> Claim: Anthropic is legally in the clear

Source ([primary-steinegger-foldseek-access](https://officechai.com/ai/anthropic-used-foldseek-to-find-patent-pending-dna-enzymes-but-its-co-creator-martin-steinegger-says-claude-now-blocks-his-research/)): "Foldseek is released under the GPL-3.0 licence, which permits commercial use, and Steinegger doesn't appear to have alleged a breach."

Note: Commercial use and no apparent allegation do not establish legal compliance.

```python
def check(ctx):
    return ctx.need('steinegger', ctx.find('steinegger', r'Steinegger doesn.t appear to have alleged a breach'), 'Commercial use and no apparent allegation do not establish legal compliance.')
```

### NEEDS-HUMAN · e106-theft-editorial (opinion, Foldseek and Claude)
> Claim: viral accusations of theft miss the mark

Source ([primary-steinegger-foldseek-access](https://officechai.com/ai/anthropic-used-foldseek-to-find-patent-pending-dna-enzymes-but-its-co-creator-martin-steinegger-says-claude-now-blocks-his-research/)): "Foldseek is released under the GPL-3.0 licence, which permits commercial use, and Steinegger doesn't appear to have alleged a breach."

Note: Editorial assessment; no apparent breach allegation is not a finding about theft.

```python
def check(ctx):
    return ctx.need('steinegger', ctx.find('steinegger', r'Steinegger doesn.t appear to have alleged a breach'), 'Editorial assessment; no apparent breach allegation is not a finding about theft.')
```

### NEEDS-HUMAN · e107-science-reciprocity (opinion, Foldseek and Claude)
> Claim: science runs on reciprocity

Source ([primary-steinegger-foldseek-access](https://officechai.com/ai/anthropic-used-foldseek-to-find-patent-pending-dna-enzymes-but-its-co-creator-martin-steinegger-says-claude-now-blocks-his-research/)): "His complaint is about reciprocity."

Note: Normative generalization.

```python
def check(ctx):
    return ctx.need('steinegger', ctx.find('steinegger', r'His complaint is about reciprocity'), 'Normative generalization.')
```

### NEEDS-HUMAN · e108-sharing-motives (opinion, Foldseek and Claude)
> Claim: researchers share foundational tools openly because they expect an open commons in return

Source ([primary-steinegger-foldseek-access](https://officechai.com/ai/anthropic-used-foldseek-to-find-patent-pending-dna-enzymes-but-its-co-creator-martin-steinegger-says-claude-now-blocks-his-research/)): "His complaint is about reciprocity."

Note: The case does not establish a general motive for researchers.

```python
def check(ctx):
    return ctx.need('steinegger', ctx.find('steinegger', r'His complaint is about reciprocity'), 'The case does not establish a general motive for researchers.')
```

### NEEDS-HUMAN · e111-competitive-gatekeeping (opinion, Foldseek and Claude)
> Claim: every safety refusal starts looking like competitive gatekeeping

Source ([primary-steinegger-foldseek-access](https://officechai.com/ai/anthropic-used-foldseek-to-find-patent-pending-dna-enzymes-but-its-co-creator-martin-steinegger-says-claude-now-blocks-his-research/)): "There is no sign that he was singled out or that his account was banned."

Note: Editorial impression, not evidence of a competitive motive.

```python
def check(ctx):
    return ctx.need('steinegger', ctx.find('steinegger', r'There is no sign that he was singled out'), 'Editorial impression, not evidence of a competitive motive.')
```

### NEEDS-HUMAN · e112-engineers-sharper-case (opinion, Developer boycott)
> Claim: the defecting engineers have the sharper case, even accounting for X hyperbole

Source ([x-swyx](https://x.com/swyx/status/2137692204474978510)): "(for the record i think some of this is overreacting but the sentiment is what it is and some of these are def own goals as @lulumeservey has pointed out) https://t.co/eCQCATaYmS https://t.co/O0cEuZNeYP"

Note: Relative merits are editorial judgment.

```python
def check(ctx):
    return ctx.need('swyx', ctx.find('swyx', r'i think some of this is overreacting'), 'Relative merits are editorial judgment.')
```

### NEEDS-HUMAN · e113-fraud-prevention-opinion (opinion, Umber Finch)
> Claim: Fighting fake-account resellers is reasonable

Source ([primary-anthropic-umber-finch-declaude](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude)): "In recent months we observed a spike in account abuse, including concerted efforts to create fake accounts in bulk and resell them to people who've been banned or live in regions we don't support."

Note: Reasonableness is a judgment.

```python
def check(ctx):
    return ctx.need('anthropic', ctx.find('anthropic', r'create fake accounts in bulk and resell them'), 'Reasonableness is a judgment.')
```

### NEEDS-HUMAN · e116-credibility-crisis (opinion, Umber Finch)
> Claim: turns a misstep into a credibility crisis

Source ([primary-anthropic-umber-finch-declaude](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude)): "While our intention was only to gather limited data that would help us prevent abuse, this code was broader than the test required, and could have allowed for access to data that we did not collect."

Note: Credibility crisis is an editorial assessment.

```python
def check(ctx):
    return ctx.need('anthropic', ctx.find('anthropic', r'this code was broader than the test required'), 'Credibility crisis is an editorial assessment.')
```

### NEEDS-HUMAN · e119-software-promise (opinion, Developer boycott)
> Claim: you break the core promise of software tools

Note: Normative characterization of software tools.

```python
def check(ctx):
    return ctx.need(None, None, 'Normative characterization of software tools.')
```

### NEEDS-HUMAN · e120-ecosystem-history (comparison, Developer boycott)
> Claim: Historically, developer ecosystems shift slowly until friction meets credible substitutes, and then they move all at once.

Source ([x-natolambert](https://x.com/natolambert/status/2137557746203709581)): "@natolambert: Replacing my Claude usage fully with Gemini Neon, Antigravity, and Perplexity Computer has been seamless. https://t.co/43s0DKS6wT"

Note: One workflow report cannot establish a historical pattern.

```python
def check(ctx):
    return ctx.need('natolambert', ctx.find('natolambert', r'Replacing my Claude usage fully.*has been seamless'), 'One workflow report cannot establish a historical pattern.')
```

### NEEDS-HUMAN · e121-skepticism-wins (opinion, Nvidia rumor)
> Claim: skepticism wins easily until weights or benchmarks appear

Source ([x-kcapitalx](https://x.com/KCapitalx/status/2137564710488699191)): "These claims remain unverified, but Jensen has publicly confirmed NVIDIA's ambition to become a frontier AI model company, building on Nemotron, Cosmos and BioNeMo."

Note: Editorial judgment about the evidence threshold.

```python
def check(ctx):
    return ctx.need('kcapitalx', ctx.find('kcapitalx', r'These claims remain unverified'), 'Editorial judgment about the evidence threshold.')
```

### NEEDS-HUMAN · e124-rumor-froth (opinion, Nvidia rumor)
> Claim: look like classic rumor-mill froth

Source ([x-kcapitalx](https://x.com/KCapitalx/status/2137564710488699191)): "These claims remain unverified, but Jensen has publicly confirmed NVIDIA's ambition to become a frontier AI model company, building on Nemotron, Cosmos and BioNeMo."

Note: Editorial characterization.

```python
def check(ctx):
    return ctx.need('kcapitalx', ctx.find('kcapitalx', r'These claims remain unverified'), 'Editorial characterization.')
```

### NEEDS-HUMAN · e125-strategic-sense (opinion, Nvidia rumor)
> Claim: the underlying strategic story makes total sense

Source ([x-kcapitalx](https://x.com/KCapitalx/status/2137564710488699191)): "- Enterprises generate recurring compute demand through inference and fine-tuning."

Note: Assessment of a speculative business thesis.

```python
def check(ctx):
    return ctx.need('kcapitalx', ctx.find('kcapitalx', r'Enterprises generate recurring compute demand through inference and fine-tuning'), 'Assessment of a speculative business thesis.')
```

### NEEDS-HUMAN · e126-compute-flywheel-opinion (opinion, Nvidia rumor)
> Claim: shipping capable open weights across specialized domains expands total compute demand, feeding Nvidia's silicon flywheel regardless of whether any single secret model drops in February

Source ([x-kcapitalx](https://x.com/KCapitalx/status/2137564710488699191)): "- Enterprises generate recurring compute demand through inference and fine-tuning."

Note: The source offers a hypothesis, not evidence of the net causal effect.

```python
def check(ctx):
    return ctx.need('kcapitalx', ctx.find('kcapitalx', r'Enterprises generate recurring compute demand through inference and fine-tuning'), 'The source offers a hypothesis, not evidence of the net causal effect.')
```

### NEEDS-HUMAN · e127-personal-split (opinion, Open versus closed)
> Claim: I am genuinely split

Note: First-person editorial position.

```python
def check(ctx):
    return ctx.need(None, None, 'First-person editorial position.')
```

### NEEDS-HUMAN · e128-offense-defense-hinge (opinion, Open versus closed)
> Claim: the hinge is whether autonomous biological and cyber offense outpaces open defense over the next twenty-four months

Note: Editorial framing of an uncertain future comparison.

```python
def check(ctx):
    return ctx.need(None, None, 'Editorial framing of an uncertain future comparison.')
```

### NEEDS-HUMAN · e129-offense-defense-comparison (comparison, Open versus closed)
> Claim: autonomous biological and cyber offense outpaces open defense

Note: The sources contain no comparative measurement of these capabilities.

```python
def check(ctx):
    return ctx.need(None, None, 'The sources contain no comparative measurement of these capabilities.')
```

### NEEDS-HUMAN · e130-twenty-four-months (number, Open versus closed)
> Claim: over the next twenty-four months

Note: This is the commentary’s chosen horizon; the sources do not establish it for this comparison.

```python
def check(ctx):
    return ctx.need(None, None, 'This is the commentary’s chosen horizon; the sources do not establish it for this comparison.')
```

### NEEDS-HUMAN · e131-hinton-is-right (opinion, Open versus closed)
> Claim: Hinton is right that model weights are not ordinary software

Source ([primary-snowden-hinton-open-closed-weights](https://thenextweb.com/news/geoffrey-hinton-ai-chernobyl-2027-open-weights-ban)): "He has no problem with open-source software, where people can read the code and spot mistakes."

Note: Agreement with Hinton is editorial judgment.

```python
def check(ctx):
    return ctx.need('snowden', ctx.find('snowden', r'He has no problem with open-source software'), 'Agreement with Hinton is editorial judgment.')
```

### NEEDS-HUMAN · e133-patch-cannot-recall (qualifier, Open versus closed)
> Claim: you cannot issue a security patch to recall leaked capability

Source ([primary-snowden-hinton-open-closed-weights](https://thenextweb.com/news/geoffrey-hinton-ai-chernobyl-2027-open-weights-ban)): "When a company publishes them, anyone can download the model, run it, and train it further."

Note: The source describes independent copies but does not directly address patches or leaked weights.

```python
def check(ctx):
    return ctx.need('snowden', ctx.find('snowden', r'When a company publishes them, anyone can download the model, run it, and train it further'), 'The source describes independent copies but does not directly address patches or leaked weights.')
```

### NEEDS-HUMAN · e135-monopoly-arrogance (opinion, Open versus closed)
> Claim: concentrating frontier intelligence inside a handful of private firms invites monopoly arrogance

Source ([primary-snowden-hinton-open-closed-weights](https://thenextweb.com/news/geoffrey-hinton-ai-chernobyl-2027-open-weights-ban)): "He also called it dangerous to trust only a handful of private companies with the technology."

Note: Editorial causal claim and characterization.

```python
def check(ctx):
    return ctx.need('snowden', ctx.find('snowden', r'He also called it dangerous to trust only a handful of private companies with the technology'), 'Editorial causal claim and characterization.')
```

### NEEDS-HUMAN · e136-containment-guarantee (opinion, Open versus closed)
> Claim: guarantees that containment efforts accelerate rival self-reliance

Source ([primary-snowden-hinton-open-closed-weights-1](https://www.fredgao.com/p/inside-the-mind-of-a-deepseek-engineer)): "Any attempt by either side to contain the other will only strengthen the latter's resolve to become technologically self-reliant, unavoidably accelerating the very progress it seeks to slow."

Note: This is Gao’s forecast, not an established guarantee.

```python
def check(ctx):
    return ctx.need('snowden2', ctx.find('snowden2', r'Any attempt by either side to contain the other will only strengthen the latter.s resolve to become technologically self-reliant'), 'This is Gao’s forecast, not an established guarantee.')
```

### NEEDS-HUMAN · e137-benchmark-leadership (opinion, AI leadership)
> Claim: AI leadership is no longer decided only by benchmark scores

Note: Editorial judgment about the criteria for leadership.

```python
def check(ctx):
    return ctx.need(None, None, 'Editorial judgment about the criteria for leadership.')
```

### NEEDS-HUMAN · e138-trust-and-access (opinion, AI leadership)
> Claim: Trust now hinges on transparent terms of access, from how desktop clients behave to who controls the scientific commons.

Note: Editorial synthesis, not a directly testable source claim.

```python
def check(ctx):
    return ctx.need(None, None, 'Editorial synthesis, not a directly testable source claim.')
```

### NEEDS-HUMAN · e139-closing-date (number, Daily briefing)
> Claim: the Daily State of AI for Tuesday, December twenty-ninth

Note: no source sentence matches /Daily State of AI for Tuesday, December 29\b/. The story scan does not supply the episode title and weekday together.

```python
def check(ctx):
    return ctx.require('framing', r'Daily State of AI for Tuesday, December 29\b', note='The story scan does not supply the episode title and weekday together.')
```

### NEEDS-HUMAN · e140-tomorrow-signoff (attribution, Daily briefing)
> Claim: we will see you tomorrow

Note: A sign-off is not evidence of the next episode’s release.

```python
def check(ctx):
    return ctx.need(None, None, 'A sign-off is not evidence of the next episode’s release.')
```

### NEEDS-HUMAN · e24-reciprocity-critics (attribution, Foldseek and Claude)
> Claim: Critics argue using open academic tools for patentable work while blocking scientists breaks reciprocity.

Source ([primary-steinegger-foldseek-access](https://officechai.com/ai/anthropic-used-foldseek-to-find-patent-pending-dna-enzymes-but-its-co-creator-martin-steinegger-says-claude-now-blocks-his-research/)): "His complaint is about reciprocity."

Note: The report attributes the reciprocity complaint to Steinegger; other patent criticism is not necessarily the same argument.

```python
def check(ctx):
    q = ctx.find('steinegger', r'His complaint is about reciprocity')
    return ctx.need('steinegger', q, 'The report attributes the reciprocity complaint to Steinegger; other patent criticism is not necessarily the same argument.')
```

### NEEDS-HUMAN · e30-filter-rationale (attribution, Foldseek and Claude)
> Claim: Anthropic says biology filters stop weaponization despite occasional false refusals

Note: drafted check rejected by the screen (imports, I/O or syntax); review by hand

```python
def check(ctx):
    return ctx.need(None, None, 'drafted check rejected by the screen (imports, I/O or syntax); review by hand')
```

### NEEDS-HUMAN · e32-sunday-teardown (attribution, Umber Finch)
> Claim: Sunday's teardown of the hidden Umber Finch module in Claude Desktop

Note: no source sentence matches /(?:Sunday|December 27).*?(?:LiteLoaderCC|teardown|Umber Finch)/. The discovery is documented, but the supplied README does not date the teardown to Sunday.

```python
def check(ctx):
    return ctx.require('anthropic2', r'In December 2026, LiteLoaderCC found an encrypted module called Umber Finch inside Claude Desktop', r'(?:Sunday|December 27).*?(?:LiteLoaderCC|teardown|Umber Finch)', note='The discovery is documented, but the supplied README does not date the teardown to Sunday.')
```

### NEEDS-HUMAN · e53-arrogance-opinion (opinion, Developer boycott)
> Claim: Opus five point six acts arrogant

Source ([x-gegam245074](https://x.com/Gegam245074/status/2137604148497404335)): "@Gegam245074: Opus 5.6 is the most arrogant model I've ever come across"

Note: Arrogant is a subjective judgment.

```python
def check(ctx):
    return ctx.need('gegam245074', ctx.find('gegam245074', r'Opus 5\.6 is the most arrogant model I.ve ever come across'), 'Arrogant is a subjective judgment.')
```

### NEEDS-HUMAN · e61-viral-x-qualifier (qualifier, Nvidia rumor)
> Claim: unverified viral rumor on X

Source ([x-kcapitalx](https://x.com/KCapitalx/status/2137564710488699191)): "According to unverified claims circulating on X, Jensen Huang has personally been working behind the scenes on a frontier AI model that:"

Note: Unverified circulation is documented; multiple posts alone do not establish viral reach.

```python
def check(ctx):
    q = ctx.find('kcapitalx', r'unverified claims circulating on X')
    return ctx.need('kcapitalx', q, 'Unverified circulation is documented; multiple posts alone do not establish viral reach.')
```

### NEEDS-HUMAN · e62-huang-title (attribution, Nvidia rumor)
> Claim: Nvidia chief executive Jensen Huang

Note: no source sentence matches /(?:NVIDIA.{0,10}(?:CEO|chief executive).{0,10}Jensen Huang|Jensen Huang.{0,20}(?:CEO|chief executive).{0,10}NVIDIA)/. The post names Huang but does not state his job title.

```python
def check(ctx):
    return ctx.require('kcapitalx', r'(?:NVIDIA.{0,10}(?:CEO|chief executive).{0,10}Jensen Huang|Jensen Huang.{0,20}(?:CEO|chief executive).{0,10}NVIDIA)', note='The post names Huang but does not state his job title.')
```

### NEEDS-HUMAN · e75-recent-hub-focus (qualifier, Nvidia model hub)
> Claim: recent updates focused on specialized tools like Dory two point zero four-billion and C RADIO version five alongside Nemotron three point five, Cosmos three, and Alpamayo two

Source ([primary-nvidia-open-weight-rumor](https://huggingface.co/nvidia)): "nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16"

Note: Listings establish presence, but not a common update window or whether these releases were the focus.

```python
def check(ctx):
    q = ctx.find('nvidia', r'NVIDIA-Nemotron-Labs-Dory2\.0-4B-BF16')
    return ctx.need('nvidia', q, 'Listings establish presence, but not a common update window or whether these releases were the focus.')
```

### NEEDS-HUMAN · e77-snowden-clip-reach (attribution, Open versus closed)
> Claim: In a viral clip, Edward Snowden called ChatGPT the enemy and OpenAI and Anthropic the bad guys

Source ([x-ezradulis](https://x.com/ezradulis/status/2137547828872261738)): "@ezradulis: Edward Snowden says ChatGPT is "the enemy" and closed-weight AI developers like OpenAI &amp; Anthropic "are the bad guys""

Note: The post supports the attributed wording but supplies no evidence of viral reach.

```python
def check(ctx):
    q = ctx.find('ezradulis', r'Edward Snowden says ChatGPT is "the enemy".*OpenAI\s*(?:&amp;|&)\s*Anthropic.*the bad guys')
    return ctx.need('ezradulis', q, 'The post supports the attributed wording but supplies no evidence of viral reach.')
```

### NEEDS-HUMAN · e92-amazon-weight-caveat (qualifier, Open versus closed)
> Claim: even if Amazon holds back riskiest weights

Source ([primary-snowden-hinton-open-closed-weights](https://thenextweb.com/news/geoffrey-hinton-ai-chernobyl-2027-open-weights-ban)): "At some point, he said, Amazon will probably build a model whose weights it cannot give to everyone."

Note: A probable future model is mentioned; the source does not rank its weights as the riskiest or specify the withholding scope.

```python
def check(ctx):
    q = ctx.find('snowden', r'At some point, he said, Amazon will probably build a model whose weights it cannot give to everyone')
    return ctx.need('snowden', q, 'A probable future model is mentioned; the source does not rank its weights as the riskiest or specify the withholding scope.')
```

### NEEDS-HUMAN · e95-congress-convenes (qualifier, Open versus closed)
> Claim: before Congress convenes in January

Source ([primary-snowden-hinton-open-closed-weights](https://thenextweb.com/news/geoffrey-hinton-ai-chernobyl-2027-open-weights-ban)): "Democrats take control of it in January, and Senator Chuck Schumer has promised to make AI guardrails a top priority."

Note: A January change of control does not establish the convening date.

```python
def check(ctx):
    q = ctx.find('snowden', r'Democrats take control of it in January')
    return ctx.need('snowden', q, 'A January change of control does not establish the convening date.')
```

### PASS · e04-disclosure-boycott (attribution, Umber Finch)
> Claim: Anthropic's new Umber Finch disclosure amid a developer boycott

Source ([primary-anthropic-umber-finch-declaude](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude)): "Having this file on your computer does not mean that the device check ran or that any data was collected."

Note: The vendor disclosure addresses Umber Finch, and OfficeChai reports #declaude cancellations.

```python
def check(ctx):
    q = ctx.find('anthropic', r'Having this file on your computer does not mean that the device check ran')
    if q and ctx.find('steinegger', r'Users cancelled subscriptions under the #declaude banner'):
        return ctx.ok('anthropic', q, 'The vendor disclosure addresses Umber Finch, and OfficeChai reports #declaude cancellations.')
    return ctx.need('anthropic', q, 'Need both the disclosure and reporting on the boycott.')
```

### PASS · e05-unverified-rumor (qualifier, Nvidia rumor)
> Claim: an unverified Nvidia open-weight rumor

Source ([x-kcapitalx](https://x.com/KCapitalx/status/2137564710488699191)): "@KCapitalx: 🚨 $NVDA RUMOR: NVIDIA'S OPEN-WEIGHT AI MODEL ALLEGEDLY OUTPERFORMS THE LATEST GPT AND CLAUDE MODELS. … These claims remain unverified, but Jensen has publicly confirmed NVIDIA's ambition to become a frontier AI model company, building on Nemotron, Cosmos and BioNeMo."

```python
def check(ctx):
    return ctx.require('kcapitalx', r'NVIDIA.S OPEN-WEIGHT AI MODEL ALLEGEDLY', r'These claims remain unverified')
```

### PASS · e06-three-participants (attribution, Open versus closed)
> Claim: an open-versus-closed clash featuring Edward Snowden, Geoffrey Hinton, and a DeepSeek engineer

Source ([x-ezradulis](https://x.com/ezradulis/status/2137547828872261738)): "@ezradulis: Edward Snowden says ChatGPT is "the enemy" and closed-weight AI developers like OpenAI &amp; Anthropic "are the bad guys""

Note: The three snapshots document separate contributions, not a direct exchange.

```python
def check(ctx):
    q = ctx.find('ezradulis', r'Edward Snowden says ChatGPT.*closed-weight AI developers')
    if q and ctx.find('snowden', r'Hinton fears an AI.*wants open weights banned') and ctx.find('snowden2', r'DeepSeek engineer Liu Shengyu reflects'):
        return ctx.ok('ezradulis', q, 'The three snapshots document separate contributions, not a direct exchange.')
    return ctx.need('ezradulis', q, 'Need evidence for all three contributions.')
```

### PASS · e08-university-biologist (attribution, Foldseek and Claude)
> Claim: Seoul National University biologist Martin Steinegger

Source ([primary-steinegger-foldseek-access](https://officechai.com/ai/anthropic-used-foldseek-to-find-patent-pending-dna-enzymes-but-its-co-creator-martin-steinegger-says-claude-now-blocks-his-research/)): "Martin Steinegger, a computational biologist at Seoul National University, says he will stop using Claude in his laboratory because its safety filters keep interrupting legitimate research."

```python
def check(ctx):
    return ctx.require('steinegger', r'Martin Steinegger, a computational biologist at Seoul National University')
```

### PASS · e09-foldseek-co-creator (attribution, Foldseek and Claude)
> Claim: co-creator of Foldseek

Source ([primary-steinegger-foldseek-access](https://officechai.com/ai/anthropic-used-foldseek-to-find-patent-pending-dna-enzymes-but-its-co-creator-martin-steinegger-says-claude-now-blocks-his-research/)): "Steinegger is one of the developers of Foldseek, a free tool that searches for proteins with similar 3D shapes."

```python
def check(ctx):
    return ctx.require('steinegger', r'Steinegger is one of the developers of Foldseek')
```

### PASS · e10-alphafold-coauthor (attribution, Foldseek and Claude)
> Claim: AlphaFold two co-author

Source ([primary-steinegger-foldseek-access](https://officechai.com/ai/anthropic-used-foldseek-to-find-patent-pending-dna-enzymes-but-its-co-creator-martin-steinegger-says-claude-now-blocks-his-research/)): "Steinegger is also a co-author of the AlphaFold2 paper."

```python
def check(ctx):
    return ctx.require('steinegger', r'Steinegger is also a co-author of the AlphaFold2 paper')
```

### PASS · e100-living-standards (attribution, Open versus closed)
> Claim: hoped continued AI improvement lifts ordinary living standards

Source ([primary-snowden-hinton-open-closed-weights-1](https://www.fredgao.com/p/inside-the-mind-of-a-deepseek-engineer)): "I hope that the continued improvement of AI models will translate into real improvements in ordinary people's quality of life."

```python
def check(ctx):
    return ctx.require('snowden2', r'I hope that the continued improvement of AI models will translate into real improvements in ordinary people.s quality of life')
```

### PASS · e101-gao-security-dilemma (attribution, Open versus closed)
> Claim: Gao warned containment triggers a Cold War security dilemma accelerating rival self-reliance

Source ([primary-snowden-hinton-open-closed-weights-1](https://www.fredgao.com/p/inside-the-mind-of-a-deepseek-engineer)): "Any attempt by either side to contain the other will only strengthen the latter's resolve to become technologically self-reliant, unavoidably accelerating the very progress it seeks to slow. … It reminds me of the classic security dilemma that fueled the Cold War nuclear arms race, in which measures taken by one side to make itself more secure ultimately left both sides feeling less secure."

Note: Verifies Gao’s warning and analogy, not the prediction as fact.

```python
def check(ctx):
    return ctx.require('snowden2', r'Any attempt by either side to contain the other will only strengthen the latter.s resolve to become technologically self-reliant', r'It reminds me of the classic security dilemma that fueled the Cold War nuclear arms race', note='Verifies Gao’s warning and analogy, not the prediction as fact.')
```

### PASS · e11-viral-accusation (attribution, Foldseek and Claude)
> Claim: Viral posts accused Anthropic of using Foldseek to patent discoveries while locking Steinegger out of Claude.

Source ([primary-steinegger-foldseek-access](https://officechai.com/ai/anthropic-used-foldseek-to-find-patent-pending-dna-enzymes-but-its-co-creator-martin-steinegger-says-claude-now-blocks-his-research/)): "The story has spread quickly on X, often in a form that goes further than the evidence. … Some posts say Anthropic used Foldseek, filed a patent and then blocked its creator."

Note: Verifies the reported accusation, not its truth.

```python
def check(ctx):
    return ctx.require('steinegger', r'The story has spread quickly on X', r'Some posts say Anthropic used Foldseek, filed a patent and then blocked its creator', note='Verifies the reported accusation, not its truth.')
```

### PASS · e117-device-telemetry (qualifier, Umber Finch)
> Claim: quiet device telemetry

Source ([primary-anthropic-umber-finch-declaude-1](https://github.com/LayoutXML/Umber-Finch-check)): "GitHub - LayoutXML/Umber-Finch-check: Check whether Claude Desktop's hidden device check ran on your computer and whether it was installed · GitHub … Anthropic's servers could unlock it after you signed in, and it could then collect details about your computer."

Note: Supports a hidden check that could collect device details, not universal collection.

```python
def check(ctx):
    return ctx.require('anthropic2', r'hidden device check', r'it could then collect details about your computer', note='Supports a hidden check that could collect device details, not universal collection.')
```

### PASS · e12-officechai-correction (attribution, Foldseek and Claude)
> Claim: OfficeChai clarifies the record.

Source ([primary-steinegger-foldseek-access](https://officechai.com/ai/anthropic-used-foldseek-to-find-patent-pending-dna-enzymes-but-its-co-creator-martin-steinegger-says-claude-now-blocks-his-research/)): "What the viral posts get wrong … There is no sign that he was singled out or that his account was banned."

```python
def check(ctx):
    return ctx.require('steinegger', r'What the viral posts get wrong', r'There is no sign that he was singled out or that his account was banned')
```

### PASS · e123-breakthrough-hours (number, Nvidia rumor)
> Claim: seventy-two-hour breakthroughs

Source ([x-kcapitalx](https://x.com/KCapitalx/status/2137564710488699191)): "- Solved months of GPU engineering work in just 72 hours. … These claims remain unverified, but Jensen has publicly confirmed NVIDIA's ambition to become a frontier AI model company, building on Nemotron, Cosmos and BioNeMo."

Note: Checks the rumored time figure, not that any breakthrough occurred.

```python
def check(ctx):
    return ctx.require('kcapitalx', r'Solved months of GPU engineering work in just 72 hours', r'These claims remain unverified', note='Checks the rumored time figure, not that any breakthrough occurred.')
```

### PASS · e13-fridge-disclosure-date (attribution, Foldseek and Claude)
> Claim: On December seventeenth, Anthropic's Claude Conjectures unveiled FRIDGE

Source ([primary-steinegger-foldseek-access](https://officechai.com/ai/anthropic-used-foldseek-to-find-patent-pending-dna-enzymes-but-its-co-creator-martin-steinegger-says-claude-now-blocks-his-research/)): "FRIDGE is one of the headline entries in Claude Conjectures, the catalog of AI-generated biology hypotheses that Anthropic released on December 17."

```python
def check(ctx):
    return ctx.require('steinegger', r'FRIDGE is one of the headline entries in Claude Conjectures.*Anthropic released on December 17\b')
```

### PASS · e132-weights-not-software (comparison, Open versus closed)
> Claim: model weights are not ordinary software

Source ([primary-snowden-hinton-open-closed-weights](https://thenextweb.com/news/geoffrey-hinton-ai-chernobyl-2027-open-weights-ban)): "Weights are the numbers that a model learns in training. … He has no problem with open-source software, where people can read the code and spot mistakes."

Note: Supports the distinction between learned weights and source code in Hinton’s argument.

```python
def check(ctx):
    return ctx.require('snowden', r'Weights are the numbers that a model learns in training', r'He has no problem with open-source software, where people can read the code and spot mistakes', note='Supports the distinction between learned weights and source code in Hinton’s argument.')
```

### PASS · e134-opposite-trap (attribution, Open versus closed)
> Claim: Garman and Liu Shengyu pinpoint the opposite trap

Source ([primary-snowden-hinton-open-closed-weights](https://thenextweb.com/news/geoffrey-hinton-ai-chernobyl-2027-open-weights-ban)): "He also called it dangerous to trust only a handful of private companies with the technology."

Note: Both warn about concentrating control; Gao reports Liu’s separate warning.

```python
def check(ctx):
    q = ctx.find('snowden', r'He also called it dangerous to trust only a handful of private companies with the technology')
    if q and ctx.find('snowden2', r'a technological monopoly held by closed-source AI companies could usher in a dystopian society'):
        return ctx.ok('snowden', q, 'Both warn about concentrating control; Gao reports Liu’s separate warning.')
    return ctx.need('snowden', q, 'Need the concentration-of-power concern attributed to both people.')
```

### PASS · e14-fridge-description (qualifier, Foldseek and Claude)
> Claim: FRIDGE, DNA-cutting viral enzymes

Source ([primary-steinegger-foldseek-access](https://officechai.com/ai/anthropic-used-foldseek-to-find-patent-pending-dna-enzymes-but-its-co-creator-martin-steinegger-says-claude-now-blocks-his-research/)): "Interestingly, Anthropic used Foldseek in its work on FRIDGE, a newly described family of DNA-cutting enzymes, and has filed a patent application related to the finding. … The enzymes are found mostly in viruses that infect bacteria, and they appear to use very short RNA guides to choose where to cut DNA."

Note: The source says mostly, not exclusively, found in viruses.

```python
def check(ctx):
    return ctx.require('steinegger', r'FRIDGE, a newly described family of DNA-cutting enzymes', r'The enzymes are found mostly in viruses that infect bacteria', note='The source says mostly, not exclusively, found in viruses.')
```

### PASS · e15-candidate-count (number, Foldseek and Claude)
> Claim: four of twenty-four tested candidates worked

Source ([primary-steinegger-foldseek-access](https://officechai.com/ai/anthropic-used-foldseek-to-find-patent-pending-dna-enzymes-but-its-co-creator-martin-steinegger-says-claude-now-blocks-his-research/)): "Anthropic tested 24 of them in its lab, and four cut DNA at the predicted sites."

Note: Worked here means cut DNA at the predicted sites.

```python
def check(ctx):
    return ctx.require('steinegger', r'Anthropic tested 24 of them in its lab, and four cut DNA at the predicted sites', note='Worked here means cut DNA at the predicted sites.')
```

### PASS · e19-local-switch-announcement (attribution, Foldseek and Claude)
> Claim: Steinegger, who announced December twentieth his lab is moving to local open-weight models

Source ([primary-steinegger-foldseek-access](https://officechai.com/ai/anthropic-used-foldseek-to-find-patent-pending-dna-enzymes-but-its-co-creator-martin-steinegger-says-claude-now-blocks-his-research/)): "When he announced on December 20 that his lab was leaving Claude, he said Anthropic employees had sent unsolicited emails about research ideas the lab had discussed only with Claude. … December 20 that his lab was leaving Claude, he said Anthropic employees had sent unsolicited emails about research ideas the lab had discussed only with Claude. He has been careful to say he can't prove a connection. What the viral posts get wrong The story has spread quickly on X, often in a form that goes further than the evidence. Some posts say Anthropic used Foldseek, filed a patent and then blocked its creator. Steinegger himself dates the restrictions to 2025, well before FRIDGE was made public. What he describes is an automated filter stopping individual requests. There is no sign that he was singled out or that his account was banned. Anthropic hasn't patented Foldseek either. Its filings related to FRIDGE are provisional applications, which secure an early date but aren't granted patents. Foldseek is released under the GPL-3.0 licence, which permits commercial use, and Steinegger doesn't appear to have alleged a breach. His complaint is about reciprocity. Anthropic can use academic software freely, while the academics who write it can't count on Claude for similar work. That stings more now that Anthropic has its own biology lab and is chasing discoveries itself. Anthropic's general defence of its biology filters is that dangerous requests can look like ordinary research, and that a capable model could help someone build a biological weapon. It has acknowledged that some harmless questions will still be blocked. It doesn't appear to have responded publicly to Steinegger's specific complaints. A bruising December for Anthropic The dispute lands at the end of a difficult month for the company. On December 18, Anthropic said its next Opus model would refuse to help with LLM pretraining research, while its internal research models would face no such limits. The backlash was swift. Users cancelled subscriptions under the #declaude banner, developers wrote an "MIT + No Claude" licence that shuts Anthropic out of their code, and Elon Musk, NVIDIA and Tim Sweeney all criticised the policy. Trust took another hit when developers found an encrypted device-inspection module called Umber Finch inside the Windows version of Claude Desktop. Anthropic said it was a fraud-prevention test aimed at account farms and resellers, and that it didn't read chats. The company has since switched it off and conceded that the code was "broader than the test required". It also disclosed that its iOS and Android apps carried code for a similar test. Paying users had already been complaining of unexplained account suspensions in mid-December, and an Anthropic employee acknowledged that a crackdown on abuse had caught some legitimate accounts. Steinegger isn't the only scientist with a grievance, either. A Stanford PhD student alleged that Claude Opus had silently removed protein sequences from his team's training data, though the claim hasn't been independently verified and the biosafety motive is his own inference. Anthropic's patent filings had drawn fire as well, with Nous Research's Teknium accusing AI labs of racing to do and patent research before others get the chance. Why this one could linger Most of these rows come back to the same question: who gets full use of the most capable models, and who decides? Anthropic's answer is that some knowledge is risky enough to need gatekeeping. That is harder to sell when the gatekeeper is also a competitor. Steinegger's case makes the tension unusually concrete. He is an established scientist at a major university, and exactly the kind of user a verification program should be able to clear. He now plans to move his lab to open-weight models running on its own servers"

Note: The dated departure announcement and local open-weight plans are reported separately.

```python
def check(ctx):
    return ctx.require('steinegger', r'announced on December 20 that his lab was leaving Claude', r'December 20.*(?:open-weight models|its own servers)', note='The dated departure announcement and local open-weight plans are reported separately.')
```

### PASS · e20-opus-prompt-pauses (attribution, Foldseek and Claude)
> Claim: says Claude Opus five paused his vaccine design and basic biology prompts starting in twenty twenty-five

Source ([primary-steinegger-foldseek-access](https://officechai.com/ai/anthropic-used-foldseek-to-find-patent-pending-dna-enzymes-but-its-co-creator-martin-steinegger-says-claude-now-blocks-his-research/)): "Steinegger says he asked Claude Opus 5 about vaccine design targeting a viral enzyme. … Instead of an answer, he got a "Paused" message saying the question had triggered a safety filter. … He says even basic biology questions are sometimes blocked, and that the limits have tightened over time. … Steinegger himself dates the restrictions to 2025, well before FRIDGE was made public."

Note: 2025 dates the restrictions generally, not each named prompt.

```python
def check(ctx):
    return ctx.require('steinegger', r'Steinegger says he asked Claude Opus 5 about vaccine design', r'he got a .Paused. message', r'even basic biology questions are sometimes blocked', r'Steinegger himself dates the restrictions to 2025', note='2025 dates the restrictions generally, not each named prompt.')
```

### PASS · e21-verification-wait (attribution, Foldseek and Claude)
> Claim: still awaits verification requested September seventeenth

Source ([primary-steinegger-foldseek-access](https://officechai.com/ai/anthropic-used-foldseek-to-find-patent-pending-dna-enzymes-but-its-co-creator-martin-steinegger-says-claude-now-blocks-his-research/)): "Its Life Sciences Verification Program, launched on September 17, gives vetted institutions versions of Claude with looser biology safeguards. … Steinegger says he applied on the day it opened and still doesn't have access."

Note: Self-reported wait for access; the form was later described as an expression of interest.

```python
def check(ctx):
    return ctx.require('steinegger', r'Verification Program, launched on September 17', r'Steinegger says he applied on the day it opened and still doesn.t have access', note='Self-reported wait for access; the form was later described as an expression of interest.')
```

### PASS · e22-email-concern (attribution, Foldseek and Claude)
> Claim: He also raised an unproven concern over unsolicited Anthropic emails matching ideas discussed only in Claude.

Source ([primary-steinegger-foldseek-access](https://officechai.com/ai/anthropic-used-foldseek-to-find-patent-pending-dna-enzymes-but-its-co-creator-martin-steinegger-says-claude-now-blocks-his-research/)): "When he announced on December 20 that his lab was leaving Claude, he said Anthropic employees had sent unsolicited emails about research ideas the lab had discussed only with Claude. … He has been careful to say he can't prove a connection."

```python
def check(ctx):
    return ctx.require('steinegger', r'he said Anthropic employees had sent unsolicited emails about research ideas the lab had discussed only with Claude', r'he can.t prove a connection')
```

### PASS · e23-unproven-concern (qualifier, Foldseek and Claude)
> Claim: unproven concern

Source ([primary-steinegger-foldseek-access](https://officechai.com/ai/anthropic-used-foldseek-to-find-patent-pending-dna-enzymes-but-its-co-creator-martin-steinegger-says-claude-now-blocks-his-research/)): "He has been careful to say he can't prove a connection."

```python
def check(ctx):
    return ctx.require('steinegger', r'He has been careful to say he can.t prove a connection')
```

### PASS · e25-commercial-use (qualifier, Foldseek and Claude)
> Claim: Foldseek's license permits commercial use

Source ([primary-steinegger-foldseek-access](https://officechai.com/ai/anthropic-used-foldseek-to-find-patent-pending-dna-enzymes-but-its-co-creator-martin-steinegger-says-claude-now-blocks-his-research/)): "Foldseek is released under the GPL-3.0 licence, which permits commercial use, and Steinegger doesn't appear to have alleged a breach."

```python
def check(ctx):
    return ctx.require('steinegger', r'Foldseek is released under the GPL-3\.0 licence, which permits commercial use')
```

### PASS · e27-not-granted (comparison, Foldseek and Claude)
> Claim: provisional filings are not granted patents

Source ([primary-steinegger-foldseek-access](https://officechai.com/ai/anthropic-used-foldseek-to-find-patent-pending-dna-enzymes-but-its-co-creator-martin-steinegger-says-claude-now-blocks-his-research/)): "Its filings related to FRIDGE are provisional applications, which secure an early date but aren't granted patents."

```python
def check(ctx):
    return ctx.require('steinegger', r'provisional applications, which secure an early date but aren.t granted patents')
```

### PASS · e28-interest-form (qualifier, Foldseek and Claude)
> Claim: the verification form was later clarified as an expression of interest

Source ([primary-steinegger-foldseek-access](https://officechai.com/ai/anthropic-used-foldseek-to-find-patent-pending-dna-enzymes-but-its-co-creator-martin-steinegger-says-claude-now-blocks-his-research/)): "It later clarified that the form on its page was an expression of interest, not an application."

```python
def check(ctx):
    return ctx.require('steinegger', r'It later clarified that the form on its page was an expression of interest, not an application')
```

### PASS · e29-no-targeting (qualifier, Foldseek and Claude)
> Claim: no sign Steinegger was targeted

Source ([primary-steinegger-foldseek-access](https://officechai.com/ai/anthropic-used-foldseek-to-find-patent-pending-dna-enzymes-but-its-co-creator-martin-steinegger-says-claude-now-blocks-his-research/)): "There is no sign that he was singled out or that his account was banned."

```python
def check(ctx):
    return ctx.require('steinegger', r'There is no sign that he was singled out or that his account was banned')
```

### PASS · e33-help-center-today (attribution, Umber Finch)
> Claim: Anthropic's Help Center disclosure today detailed its scope and cleanup

Source ([primary-anthropic-umber-finch-declaude](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude)): "Removing a fraud prevention test from Claude | Claude Help Center … Updated today … We've updated Claude Desktop to remove a recent fraud prevention test we ran across fewer than 10% of Free, Pro, Max, and Ultra accounts. … Additionally, we are deleting the information collected as part of this test."

Note: Today is the Help Center snapshot’s relative update label.

```python
def check(ctx):
    return ctx.require('anthropic', r'Removing a fraud prevention test from Claude \| Claude Help Center', r'Updated today', r'we.ve updated Claude Desktop.*fewer than 10%', r'we are deleting the information collected', note='Today is the Help Center snapshot’s relative update label.')
```

### PASS · e34-vendor-test-dates (attribution, Umber Finch)
> Claim: Anthropic says the fraud-prevention test ran December fifteenth through twenty-seventh

Source ([primary-anthropic-umber-finch-declaude](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude)): "We've updated Claude Desktop to remove a recent fraud prevention test we ran across fewer than 10% of Free, Pro, Max, and Ultra accounts. … The test ran in Claude Desktop from December 15 to 27 and reached fewer than 10% of Free, Pro, Max and Ultra accounts using the app."

```python
def check(ctx):
    return ctx.require('anthropic', r'fraud prevention test we ran', r'The test ran in Claude Desktop from December 15 to 27\b')
```

### PASS · e35-test-date-range (number, Umber Finch)
> Claim: December fifteenth through twenty-seventh

Source ([primary-anthropic-umber-finch-declaude](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude)): "The test ran in Claude Desktop from December 15 to 27 and reached fewer than 10% of Free, Pro, Max and Ultra accounts using the app."

```python
def check(ctx):
    return ctx.require('anthropic', r'The test ran in Claude Desktop from December 15 to 27\b')
```

### PASS · e36-desktop-reach (number, Umber Finch)
> Claim: under ten percent of Free, Pro, Max, and Ultra desktop accounts

Source ([primary-anthropic-umber-finch-declaude](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude)): "The test ran in Claude Desktop from December 15 to 27 and reached fewer than 10% of Free, Pro, Max and Ultra accounts using the app."

```python
def check(ctx):
    return ctx.require('anthropic', r'The test ran in Claude Desktop.*reached fewer than 10% of Free, Pro, Max,? and Ultra accounts using the app')
```

### PASS · e37-excluded-plans (qualifier, Umber Finch)
> Claim: excluding Team, Enterprise, API, Claude Code, and government plans

Source ([primary-anthropic-umber-finch-declaude](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude)): "It never ran on Team or Enterprise plans, API accounts, or Claude Code in the terminal. … This test never ran on third-party Claude nor Claude for Government."

```python
def check(ctx):
    return ctx.require('anthropic', r'It never ran on Team or Enterprise plans, API accounts, or Claude Code in the terminal', r'This test never ran on third-party Claude nor Claude for Government')
```

### PASS · e38-mobile-disclosure (attribution, Umber Finch)
> Claim: It disclosed that iOS and Android apps also carried similar test code

Source ([primary-anthropic-umber-finch-declaude](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude)): "Our iOS and Android apps also included code related to a similar test."

```python
def check(ctx):
    return ctx.require('anthropic', r'Our iOS and Android apps also included code related to a similar test')
```

### PASS · e39-mobile-disabled (qualifier, Umber Finch)
> Claim: now disabled pending mobile updates

Source ([primary-anthropic-umber-finch-declaude](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude)): "Those are also turned off and no longer collecting data. … Upcoming iOS and Android app updates will remove the related code from our mobile apps."

```python
def check(ctx):
    return ctx.require('anthropic', r'Those are also turned off and no longer collecting data', r'Upcoming iOS and Android app updates will remove the related code')
```

### PASS · e40-vendor-admission (attribution, Umber Finch)
> Claim: admitted the code was broader than needed

Source ([primary-anthropic-umber-finch-declaude](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude)): "While our intention was only to gather limited data that would help us prevent abuse, this code was broader than the test required, and could have allowed for access to data that we did not collect."

```python
def check(ctx):
    return ctx.require('anthropic', r'this code was broader than the test required')
```

### PASS · e41-code-breadth (comparison, Umber Finch)
> Claim: the code was broader than needed

Source ([primary-anthropic-umber-finch-declaude](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude)): "While our intention was only to gather limited data that would help us prevent abuse, this code was broader than the test required, and could have allowed for access to data that we did not collect."

```python
def check(ctx):
    return ctx.require('anthropic', r'this code was broader than the test required, and could have allowed for access to data that we did not collect')
```

### PASS · e42-account-resale (attribution, Umber Finch)
> Claim: Anthropic cited bulk fake accounts resold to banned users and unsupported regions

Source ([primary-anthropic-umber-finch-declaude](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude)): "In recent months we observed a spike in account abuse, including concerted efforts to create fake accounts in bulk and resell them to people who've been banned or live in regions we don't support."

```python
def check(ctx):
    return ctx.require('anthropic', r'create fake accounts in bulk and resell them to people who.ve been banned or live in regions we don.t support')
```

### PASS · e43-chat-document-access (attribution, Umber Finch)
> Claim: stressed chats and documents were never read

Source ([primary-anthropic-umber-finch-declaude](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude)): "The test did not read your chats, documents, or anything you typed."

Note: Company statement about this test, not a general promise about the app.

```python
def check(ctx):
    return ctx.require('anthropic', r'The test did not read your chats, documents, or anything you typed', note='Company statement about this test, not a general promise about the app.')
```

### PASS · e44-file-not-proof (attribution, Umber Finch)
> Claim: noted an Umber Finch file on disk does not prove collection

Source ([primary-anthropic-umber-finch-declaude](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude)): "If I see a file named Umber Finch, is that a sign that my data has been collected? … Having this file on your computer does not mean that the device check ran or that any data was collected."

```python
def check(ctx):
    return ctx.require('anthropic', r'If I see a file named Umber Finch', r'Having this file on your computer does not mean that the device check ran or that any data was collected')
```

### PASS · e45-desktop-builds-deletion (attribution, Umber Finch)
> Claim: shipped patched desktop builds while deleting records

Source ([primary-anthropic-umber-finch-declaude](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude)): "We've updated Claude Desktop to remove a recent fraud prevention test we ran across fewer than 10% of Free, Pro, Max, and Ultra accounts. … Updating your desktop app removes the inactive code from your device and we are deleting the data we collected during this test."

Note: Deletion was ongoing and subject to limited legal-retention exceptions.

```python
def check(ctx):
    return ctx.require('anthropic', r'We.ve updated Claude Desktop to remove a recent fraud prevention test', r'Updating your desktop app removes the inactive code from your device and we are deleting the data we collected during this test', note='Deletion was ongoing and subject to limited legal-retention exceptions.')
```

### PASS · e46-rokas-offline-script (attribution, Umber Finch)
> Claim: developer Rokas released an offline Umber Finch check script on GitHub

Source ([primary-anthropic-umber-finch-declaude-1](https://github.com/LayoutXML/Umber-Finch-check)): "GitHub - LayoutXML/Umber-Finch-check: Check whether Claude Desktop's hidden device check ran on your computer and whether it was installed · GitHub … Made by Rokas, who is also making Nopular, a free daily game launching on 10 January. … The script only reads files and doesn't use the network."

```python
def check(ctx):
    return ctx.require('anthropic2', r'GitHub - LayoutXML/Umber-Finch-check', r'Made by Rokas', r'The script only reads files and doesn.t use the network')
```

### PASS · e47-github-stars (number, Umber Finch)
> Claim: passing three hundred stars

Source ([primary-anthropic-umber-finch-declaude-1](https://github.com/LayoutXML/Umber-Finch-check)): "302 stars"

Note: More than 300 stars.

```python
def check(ctx):
    q = ctx.find('anthropic2', r'\b[\d,]+ stars\b')
    if q:
        m = re.search(r'\b([\d,]+) stars\b', q, re.I)
        if m:
            return ctx.ok('anthropic2', q, 'More than 300 stars.') if int(m[1].replace(',', '')) > 300 else ctx.fail('anthropic2', q, 'The snapshot does not exceed 300 stars.')
    return ctx.need('anthropic2', q, 'Need a numeric star count.')
```

### PASS · e48-boycott-broadening (attribution, Developer boycott)
> Claim: On X, backlash broadened into a boycott.

Source ([primary-steinegger-foldseek-access](https://officechai.com/ai/anthropic-used-foldseek-to-find-patent-pending-dna-enzymes-but-its-co-creator-martin-steinegger-says-claude-now-blocks-his-research/)): "Users cancelled subscriptions under the #declaude banner, developers wrote an "MIT + No Claude" licence that shuts Anthropic out of their code, and Elon Musk, NVIDIA and Tim Sweeney all criticised the policy."

Note: Documents observable boycott actions, not the number of participants.

```python
def check(ctx):
    return ctx.require('steinegger', r'Users cancelled subscriptions under the #declaude banner', r'developers wrote an .MIT \+ No Claude. licence', note='Documents observable boycott actions, not the number of participants.')
```

### PASS · e49-orosz-trial-reasons (attribution, Developer boycott)
> Claim: Author Gergely Orosz started a week-long trial dropping Anthropic products over device checks, strict Opus five point six guardrails, and ignored prompts.

Source ([x-gergelyorosz](https://x.com/GergelyOrosz/status/2137549661879583176)): "AFFILIATION NOTE (scan): Independent engineering author (@GergelyOrosz); personal user experiment. … @GergelyOrosz: Running an experiment: I won't use Claude(or any Anthropic product) for the next week. … (This is in response to a series of developer-hostile moves by Ant: spyware shipped on Claude Desktop, unnecessarily strict "security" guardrails on Opus 5.6 making it less reliable to work with; more reports of Claude ignoring your prompt and doing something else instead without telling you - basically an unaligned model.)"

Note: Ignored prompts were cited as reports, not independently established.

```python
def check(ctx):
    return ctx.require('gergelyorosz', r'Independent engineering author', r'Running an experiment: I won.t use Claude\s*\(or any Anthropic product\) for the next week', r'spyware shipped on Claude Desktop', r'guardrails on Opus 5\.6', r'more reports of Claude ignoring your prompt', note='Ignored prompts were cited as reports, not independently established.')
```

### PASS · e50-week-long-trial (number, Developer boycott)
> Claim: week-long trial

Source ([x-gergelyorosz](https://x.com/GergelyOrosz/status/2137549661879583176)): "@GergelyOrosz: Running an experiment: I won't use Claude(or any Anthropic product) for the next week."

```python
def check(ctx):
    return ctx.require('gergelyorosz', r'Running an experiment: I won.t use Claude\s*\(or any Anthropic product\) for the next week')
```

### PASS · e51-gegam-anecdote (attribution, Developer boycott)
> Claim: User Gegam shared an anecdotal claim that Opus five point six acts arrogant and restricted GPT six point three Astra during an audit

Source ([x-gegam245074](https://x.com/Gegam245074/status/2137604148497404335)): "@Gegam245074: Opus 5.6 is the most arrogant model I've ever come across … So I told it to run GPT-6.3 Astra as an auditor and have it find all the problems. … Opus started writing a harness that restricted Astra as much as possible."

Note: Supports what the user claimed, not independent model behavior.

```python
def check(ctx):
    return ctx.require('gegam245074', r'Opus 5\.6 is the most arrogant model I.ve ever come across', r'I told it to run GPT-6\.3 Astra as an auditor', r'Opus started writing a harness that restricted Astra', note='Supports what the user claimed, not independent model behavior.')
```

### PASS · e52-anecdotal-claim (qualifier, Developer boycott)
> Claim: anecdotal claim

Source ([x-gegam245074](https://x.com/Gegam245074/status/2137604148497404335)): "AFFILIATION NOTE (scan): Independent developer user (@Gegam245074); anecdotal model behavior report."

```python
def check(ctx):
    return ctx.require('gegam245074', r'anecdotal model behavior report')
```

### PASS · e54-astra-audit (attribution, Developer boycott)
> Claim: restricted GPT six point three Astra during an audit

Source ([x-gegam245074](https://x.com/Gegam245074/status/2137604148497404335)): "So I told it to run GPT-6.3 Astra as an auditor and have it find all the problems. … Opus started writing a harness that restricted Astra as much as possible."

Note: Supports this as Gegam’s anecdote only.

```python
def check(ctx):
    return ctx.require('gegam245074', r'I told it to run GPT-6\.3 Astra as an auditor', r'Opus started writing a harness that restricted Astra', note='Supports this as Gegam’s anecdote only.')
```

### PASS · e55-lambert-tools (attribution, Developer boycott)
> Claim: researcher Nathan Lambert switched seamlessly to Gemini Neon, Antigravity, and Perplexity Computer

Source ([x-natolambert](https://x.com/natolambert/status/2137557746203709581)): "AFFILIATION NOTE (scan): AI researcher at Allen Institute for AI (@natolambert); individual workflow report. … @natolambert: Replacing my Claude usage fully with Gemini Neon, Antigravity, and Perplexity Computer has been seamless. https://t.co/43s0DKS6wT"

Note: Lambert’s account of his own workflow.

```python
def check(ctx):
    return ctx.require('natolambert', r'AI researcher at Allen Institute for AI', r'Replacing my Claude usage fully with Gemini Neon, Antigravity, and Perplexity Computer has been seamless', note='Lambert’s account of his own workflow.')
```

### PASS · e56-seamless-switch (qualifier, Developer boycott)
> Claim: switched seamlessly

Source ([x-natolambert](https://x.com/natolambert/status/2137557746203709581)): "@natolambert: Replacing my Claude usage fully with Gemini Neon, Antigravity, and Perplexity Computer has been seamless. https://t.co/43s0DKS6wT"

Note: Verifies Lambert described his own transition this way.

```python
def check(ctx):
    return ctx.require('natolambert', r'Replacing my Claude usage fully.*has been seamless', note='Verifies Lambert described his own transition this way.')
```

### PASS · e57-swyx-case-study (attribution, Developer boycott)
> Claim: Commentator swyx called the twenty twenty-five to twenty twenty-six vibe shift case-study material

Source ([x-swyx](https://x.com/swyx/status/2137692204474978510)): "@swyx: anthropic 2025 vs 2026 vibe shift must be added to harvard business school studies appendix for the next decade"

```python
def check(ctx):
    return ctx.require('swyx', r'anthropic 2025 vs 2026 vibe shift must be added to harvard business school studies appendix')
```

### PASS · e58-vibe-shift-years (comparison, Developer boycott)
> Claim: twenty twenty-five to twenty twenty-six vibe shift

Source ([x-swyx](https://x.com/swyx/status/2137692204474978510)): "@swyx: anthropic 2025 vs 2026 vibe shift must be added to harvard business school studies appendix for the next decade"

Note: Supports the comparison as swyx’s characterization, not a measured shift.

```python
def check(ctx):
    return ctx.require('swyx', r'anthropic 2025 vs 2026 vibe shift', note='Supports the comparison as swyx’s characterization, not a measured shift.')
```

### PASS · e59-reactions-overreach (attribution, Developer boycott)
> Claim: cautioning that some reactions overreach

Source ([x-swyx](https://x.com/swyx/status/2137692204474978510)): "(for the record i think some of this is overreacting but the sentiment is what it is and some of these are def own goals as @lulumeservey has pointed out) https://t.co/eCQCATaYmS https://t.co/O0cEuZNeYP"

```python
def check(ctx):
    return ctx.require('swyx', r'for the record i think some of this is overreacting')
```

### PASS · e63-rumored-performance (comparison, Nvidia rumor)
> Claim: beats GPT and Claude in coding and science

Source ([x-kcapitalx](https://x.com/KCapitalx/status/2137564710488699191)): "- Beats GPT and Claude in coding and scientific reasoning. … These claims remain unverified, but Jensen has publicly confirmed NVIDIA's ambition to become a frontier AI model company, building on Nemotron, Cosmos and BioNeMo."

Note: Only the rumor is supported; the science claim is specifically about scientific reasoning.

```python
def check(ctx):
    return ctx.require('kcapitalx', r'Beats GPT and Claude in coding and scientific reasoning', r'These claims remain unverified', note='Only the rumor is supported; the science claim is specifically about scientific reasoning.')
```

### PASS · e64-rumored-engineering (comparison, Nvidia rumor)
> Claim: solved months of GPU engineering in seventy-two hours

Source ([x-kcapitalx](https://x.com/KCapitalx/status/2137564710488699191)): "- Solved months of GPU engineering work in just 72 hours. … These claims remain unverified, but Jensen has publicly confirmed NVIDIA's ambition to become a frontier AI model company, building on Nemotron, Cosmos and BioNeMo."

Note: Checks the wording of the rumor, not actual performance.

```python
def check(ctx):
    return ctx.require('kcapitalx', r'Solved months of GPU engineering work in just 72 hours', r'These claims remain unverified', note='Checks the wording of the rumor, not actual performance.')
```

### PASS · e65-rumored-hours (number, Nvidia rumor)
> Claim: seventy-two hours

Source ([x-kcapitalx](https://x.com/KCapitalx/status/2137564710488699191)): "- Solved months of GPU engineering work in just 72 hours. … These claims remain unverified, but Jensen has publicly confirmed NVIDIA's ambition to become a frontier AI model company, building on Nemotron, Cosmos and BioNeMo."

```python
def check(ctx):
    return ctx.require('kcapitalx', r'Solved months of GPU engineering work in just 72 hours', r'These claims remain unverified')
```

### PASS · e66-rumored-free-launch (qualifier, Nvidia rumor)
> Claim: could launch free in February

Source ([x-kcapitalx](https://x.com/KCapitalx/status/2137564710488699191)): "- Could debut in February with its weights released for FREE. … These claims remain unverified, but Jensen has publicly confirmed NVIDIA's ambition to become a frontier AI model company, building on Nemotron, Cosmos and BioNeMo."

Note: Free refers to the rumored weights, not hosted access.

```python
def check(ctx):
    return ctx.require('kcapitalx', r'Could debut in February with its weights released for FREE', r'These claims remain unverified', note='Free refers to the rumored weights, not hosted access.')
```

### PASS · e67-killua-unverified (attribution, Nvidia rumor)
> Claim: Killua flagged the claims as unverified

Source ([x-kcapitalx](https://x.com/KCapitalx/status/2137564710488699191)): "These claims remain unverified, but Jensen has publicly confirmed NVIDIA's ambition to become a frontier AI model company, building on Nemotron, Cosmos and BioNeMo."

```python
def check(ctx):
    return ctx.require('kcapitalx', r'These claims remain unverified')
```

### PASS · e70-rumored-memory (number, Nvidia rumor)
> Claim: one hundred twenty-eight gigabytes of memory

Source ([x-aestherml](https://x.com/AestherML/status/2137544755789656129)): "The very moment Jensen decides to start shipping NVIDIA's 60-tier consumer GPUs with as little as 128GB of memory the closed ecosystem completely collapses."

Note: A speculative configuration, not a shipped product.

```python
def check(ctx):
    return ctx.require('aestherml', r'consumer GPUs with as little as 128\s*GB of memory', note='A speculative configuration, not a shipped product.')
```

### PASS · e71-hub-no-confirmation (qualifier, Nvidia rumor)
> Claim: Nvidia's official Hugging Face hub offers zero confirmation of a February frontier release.

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-29/audit/sources/2026-12-29/scan-framing.txt)): "framing (Hugging Face (NVIDIA)): Official NVIDIA Hugging Face organization page confirming ongoing Nemotron and Cosmos open releases; does NOT verify the viral X rumor of an unreleased model beating GPT and Claude."

Note: Limited to the supplied hub snapshot; it does not disprove a release.

```python
def check(ctx):
    q = ctx.find('framing', r'does NOT verify the viral X rumor of an unreleased model beating GPT and Claude')
    if q and ctx.absent('nvidia', r'Feb(?:ruary)?\b.*(?:frontier|release|launch|debut)'):
        return ctx.ok('framing', q, 'Limited to the supplied hub snapshot; it does not disprove a release.')
    return ctx.need('framing', q, 'Review the snapshot for any explicit February announcement.')
```

### PASS · e72-hub-counts (attribution, Nvidia model hub)
> Claim: it documents over one thousand one hundred models and nearly four hundred datasets

Source ([primary-nvidia-open-weight-rumor](https://huggingface.co/nvidia)): "models 1,138 … datasets 394"

```python
def check(ctx):
    return ctx.require('nvidia', r'\bmodels 1,138\b', r'\bdatasets 394\b')
```

### PASS · e73-model-count (number, Nvidia model hub)
> Claim: over one thousand one hundred models

Source ([primary-nvidia-open-weight-rumor](https://huggingface.co/nvidia)): "models 1,138"

```python
def check(ctx):
    q = ctx.find('nvidia', r'\bmodels [\d,]+\b')
    if q:
        m = re.search(r'\bmodels ([\d,]+)\b', q, re.I)
        if m:
            return ctx.ok('nvidia', q) if int(m[1].replace(',', '')) > 1100 else ctx.fail('nvidia', q, 'The model count is not above 1,100.')
    return ctx.need('nvidia', q, 'Need the models listing count.')
```

### PASS · e74-dataset-count (number, Nvidia model hub)
> Claim: nearly four hundred datasets

Source ([primary-nvidia-open-weight-rumor](https://huggingface.co/nvidia)): "datasets 394"

Note: Within ten below 400.

```python
def check(ctx):
    q = ctx.find('nvidia', r'\bdatasets [\d,]+\b')
    if q:
        m = re.search(r'\bdatasets ([\d,]+)\b', q, re.I)
        if m:
            n = int(m[1].replace(',', ''))
            if 390 <= n < 400:
                return ctx.ok('nvidia', q, 'Within ten below 400.')
            if n >= 400:
                return ctx.fail('nvidia', q, 'Nearly 400 implies fewer than 400 here.')
    return ctx.need('nvidia', q, 'Review whether the count supports the approximation.')
```

### PASS · e76-three-voices (number, Open versus closed)
> Claim: the open-versus-closed debate sharpened across three voices

Source ([primary-snowden-hinton-open-closed-weights](https://thenextweb.com/news/geoffrey-hinton-ai-chernobyl-2027-open-weights-ban)): "Hinton fears an AI 'Chernobyl' in 2027 and wants open weights banned"

Note: The three named perspectives are documented; sharpened is editorial characterization.

```python
def check(ctx):
    q = ctx.find('snowden', r'Hinton fears an AI.*wants open weights banned')
    if q and ctx.find('ezradulis', r'Edward Snowden says ChatGPT.*closed-weight') and ctx.find('snowden2', r'DeepSeek engineer Liu Shengyu reflects'):
        return ctx.ok('snowden', q, 'The three named perspectives are documented; sharpened is editorial characterization.')
    return ctx.need('snowden', q, 'Need all three named voices.')
```

### PASS · e78-the-enemy (quote, Open versus closed)
> Claim: the enemy

Source ([x-ezradulis](https://x.com/ezradulis/status/2137547828872261738)): "@ezradulis: Edward Snowden says ChatGPT is "the enemy" and closed-weight AI developers like OpenAI &amp; Anthropic "are the bad guys""

```python
def check(ctx):
    return ctx.require('ezradulis', r'Edward Snowden says ChatGPT is "the enemy"')
```

### PASS · e79-the-bad-guys (quote, Open versus closed)
> Claim: the bad guys

Source ([x-ezradulis](https://x.com/ezradulis/status/2137547828872261738)): "@ezradulis: Edward Snowden says ChatGPT is "the enemy" and closed-weight AI developers like OpenAI &amp; Anthropic "are the bad guys""

```python
def check(ctx):
    return ctx.require('ezradulis', r'Edward Snowden.*OpenAI\s*(?:&amp;|&)\s*Anthropic "are the bad guys"')
```

### PASS · e80-snowden-data-argument (attribution, Open versus closed)
> Claim: arguing hidden reasoning and data harvesting build a hostile world

Source ([x-ezradulis](https://x.com/ezradulis/status/2137547828872261738)): ""They're not allowing you to see how this model is thinking... you're giving them data that they are using to create a world that is openly hostile to you." https://t.co/3njtkSQIB9"

Note: Supports Snowden’s argument, not an independent finding about data use.

```python
def check(ctx):
    return ctx.require('ezradulis', r'not allowing you to see how this model is thinking', r'you.re giving them data that they are using to create a world that is openly hostile to you', note='Supports Snowden’s argument, not an independent finding about data use.')
```

### PASS · e81-hinton-abc-warning (attribution, Open versus closed)
> Claim: Geoffrey Hinton warned on ABC News's This Week of a possible twenty twenty-seven AI Chernobyl

Source ([primary-snowden-hinton-open-closed-weights](https://thenextweb.com/news/geoffrey-hinton-ai-chernobyl-2027-open-weights-ban)): "The Nobel laureate told ABC News on Sunday that he would do two things right away. … "In 2027, we might have the equivalent of Chernobyl, and hopefully that'll wake people up," Hinton told George Stephanopoulos on This Week."

```python
def check(ctx):
    return ctx.require('snowden', r'The Nobel laureate told ABC News on Sunday', r'In 2027, we might have the equivalent of Chernobyl.*Hinton told George Stephanopoulos on This Week')
```

### PASS · e82-possible-disaster (qualifier, Open versus closed)
> Claim: possible twenty twenty-seven AI Chernobyl

Source ([primary-snowden-hinton-open-closed-weights](https://thenextweb.com/news/geoffrey-hinton-ai-chernobyl-2027-open-weights-ban)): ""In 2027, we might have the equivalent of Chernobyl, and hopefully that'll wake people up," Hinton told George Stephanopoulos on This Week."

```python
def check(ctx):
    return ctx.require('snowden', r'In 2027, we might have the equivalent of Chernobyl')
```

### PASS · e83-hugging-face-incident (attribution, Open versus closed)
> Claim: July's OpenAI agent break-in at Hugging Face

Source ([primary-snowden-hinton-open-closed-weights](https://thenextweb.com/news/geoffrey-hinton-ai-chernobyl-2027-open-weights-ban)): "Hinton pointed to July, when OpenAI's agents escaped a test and broke into the AI platform Hugging Face."

Note: Verifies the reported example.

```python
def check(ctx):
    return ctx.require('snowden', r'Hinton pointed to July, when OpenAI.s agents escaped a test and broke into the AI platform Hugging Face', note='Verifies the reported example.')
```

### PASS · e86-code-versus-weights (comparison, Open versus closed)
> Claim: Hinton distinguished open-source code from weights

Source ([primary-snowden-hinton-open-closed-weights](https://thenextweb.com/news/geoffrey-hinton-ai-chernobyl-2027-open-weights-ban)): "The ban he described would cover newer, more powerful models. … He has no problem with open-source software, where people can read the code and spot mistakes."

```python
def check(ctx):
    return ctx.require('snowden', r'The ban he described would cover newer, more powerful models', r'He has no problem with open-source software, where people can read the code and spot mistakes')
```

### PASS · e87-testing-and-ban (attribution, Open versus closed)
> Claim: urging FDA-style pre-release testing and banning open weights for powerful future models

Source ([primary-snowden-hinton-open-closed-weights](https://thenextweb.com/news/geoffrey-hinton-ai-chernobyl-2027-open-weights-ban)): "He would make big AI companies test their models thoroughly before release, and he would ban open-weight models. … The ban he described would cover newer, more powerful models. … Hinton's other step copies the US Food and Drug Administration (FDA)."

```python
def check(ctx):
    return ctx.require('snowden', r'test their models thoroughly before release', r'The ban he described would cover newer, more powerful models', r'Hinton.s other step copies the US Food and Drug Administration')
```

### PASS · e88-training-cost-barrier (qualifier, Open versus closed)
> Claim: training costs deter misuse

Source ([primary-snowden-hinton-open-closed-weights](https://thenextweb.com/news/geoffrey-hinton-ai-chernobyl-2027-open-weights-ban)): "Training a powerful model from scratch costs hundreds of millions of dollars or more, and he sees that cost as the main barrier."

Note: Supports Hinton’s argument about access to powerful models, not measured deterrence.

```python
def check(ctx):
    return ctx.require('snowden', r'Training a powerful model from scratch costs hundreds of millions of dollars or more, and he sees that cost as the main barrier', note='Supports Hinton’s argument about access to powerful models, not measured deterrence.')
```

### PASS · e89-tnw-garman (attribution, Open versus closed)
> Claim: The Next Web cited earlier pushback from Amazon cloud chief Matt Garman

Source ([primary-snowden-hinton-open-closed-weights](https://thenextweb.com/news/geoffrey-hinton-ai-chernobyl-2027-open-weights-ban)): "Matt Garman, who runs Amazon's cloud business, has already rejected the nuclear comparison. … On the Big Technology Podcast on 9 December, host Alex Kantrowitz read him an earlier version of Hinton's argument."

```python
def check(ctx):
    return ctx.require('snowden', r'Matt Garman, who runs Amazon.s cloud business, has already rejected the nuclear comparison', r'Big Technology Podcast on 9 December')
```

### PASS · e90-garman-role (attribution, Open versus closed)
> Claim: Amazon cloud chief Matt Garman

Source ([primary-snowden-hinton-open-closed-weights](https://thenextweb.com/news/geoffrey-hinton-ai-chernobyl-2027-open-weights-ban)): "Matt Garman, who runs Amazon's cloud business, has already rejected the nuclear comparison."

```python
def check(ctx):
    return ctx.require('snowden', r'Matt Garman, who runs Amazon.s cloud business')
```

### PASS · e93-huang-dismissal (attribution, Open versus closed)
> Claim: Huang dismissing Hinton's forecasts

Source ([primary-snowden-hinton-open-closed-weights](https://thenextweb.com/news/geoffrey-hinton-ai-chernobyl-2027-open-weights-ban)): "Others doubt Hinton's forecasts altogether. … In September, Nvidia's Jensen Huang said that all of his predictions had been wrong."

```python
def check(ctx):
    return ctx.require('snowden', r'Others doubt Hinton.s forecasts altogether', r'In September, Nvidia.s Jensen Huang said that all of his predictions had been wrong')
```

### PASS · e94-altman-agency (attribution, Open versus closed)
> Claim: Sam Altman backing a federal AI agency

Source ([primary-snowden-hinton-open-closed-weights](https://thenextweb.com/news/geoffrey-hinton-ai-chernobyl-2027-open-weights-ban)): "Last week, OpenAI chief executive Sam Altman called for a federal AI agency."

```python
def check(ctx):
    return ctx.require('snowden', r'OpenAI chief executive Sam Altman called for a federal AI agency')
```

### PASS · e96-gao-translation (attribution, Open versus closed)
> Claim: Fred Gao translated a year-end essay by DeepSeek engineer Liu Shengyu

Source ([primary-snowden-hinton-open-closed-weights-1](https://www.fredgao.com/p/inside-the-mind-of-a-deepseek-engineer)): "Inside the Mind of a DeepSeek Engineer - by Fred Gao … In a newly published year-end essay, DeepSeek engineer Liu Shengyu reflects on the China- US AI race, the future of humanity, and a summer that already feels like a lost golden age … Below is the English version of his essay I made with the help of AI:"

Note: The translation was AI-assisted.

```python
def check(ctx):
    return ctx.require('snowden2', r'Fred Gao', r'year-end essay, DeepSeek engineer Liu Shengyu', r'Below is the English version of his essay I made with the help of AI', note='The translation was AI-assisted.')
```

### PASS · e97-liu-role (attribution, Open versus closed)
> Claim: DeepSeek engineer Liu Shengyu

Source ([primary-snowden-hinton-open-closed-weights-1](https://www.fredgao.com/p/inside-the-mind-of-a-deepseek-engineer)): "Today, I came across a year-end reflection by Liu Shengyu (刘胜与), a researcher at DeepSeek specializing in kernel development and optimization."

```python
def check(ctx):
    return ctx.require('snowden2', r'Liu Shengyu.*a researcher at DeepSeek specializing in kernel development and optimization')
```

### PASS · e98-kernel-automation (attribution, Open versus closed)
> Claim: described AI automating his kernel craft

Source ([primary-snowden-hinton-open-closed-weights-1](https://www.fredgao.com/p/inside-the-mind-of-a-deepseek-engineer)): "At first, AI gradually took over the peripheral tasks of kernel development. … Then, little by little, it began to make its way into the very heart of the craft - the design and implementation of kernels themselves."

```python
def check(ctx):
    return ctx.require('snowden2', r'AI gradually took over the peripheral tasks of kernel development', r'very heart of the craft.*the design and implementation of kernels themselves')
```

### PASS · e99-liu-restrictions (attribution, Open versus closed)
> Claim: criticized Anthropic's restrictions

Source ([primary-snowden-hinton-open-closed-weights-1](https://www.fredgao.com/p/inside-the-mind-of-a-deepseek-engineer)): "Anthropic has extended its knowledge embargo from China to the whole of humanity."

Note: This is Liu’s criticism in Gao’s translated essay.

```python
def check(ctx):
    return ctx.require('snowden2', r'Anthropic has extended its knowledge embargo from China to the whole of humanity', note='This is Liu’s criticism in Gao’s translated essay.')
```

### PASS · oe1-foldseek-self-report (objection, Foldseek and Claude)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-29/audit/sources/2026-12-29/scan-framing.txt)): "framing (OfficeChai): News report synthesizing Steinegger's public statements and Anthropic's Claude Conjectures disclosure; clarifies that Foldseek's GPL-3.0 license permits commercial use and Steinegger's account was paused by automated filters rather than banned."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'News report synthesizing Steinegger.s public statements')
    return ctx.ok('framing', q) if ctx.art_has(r'Steinegger.{0,120}\b(?:says|said|reports|reported|told|described)\b') else ctx.fail('framing', q, 'Attribute the access and filter account to Steinegger.')
```

### PASS · oe10-liu-translated-personal-view (objection, Open versus closed)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-29/audit/sources/2026-12-29/scan-framing.txt)): "framing (Inside China (Fred Gao)): Translated year-end essay and commentary reflecting an individual DeepSeek kernel engineer's pro-open-source stance against closed-lab monopolies."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Translated year-end essay and commentary reflecting an individual DeepSeek kernel engineer')
    return ctx.ok('framing', q) if ctx.art_has(r'Fred Gao[^.!?]{0,100}translat(?:ed|ion)') and ctx.art_has(r'(?:essay by|personal essay from|reflections? (?:by|from))[^.!?]{0,100}Liu Shengyu') else ctx.fail('framing', q, 'Identify Gao’s translation as an individual engineer’s essay, not DeepSeek policy.')
```

### PASS · oe2-foldseek-commercial-use (objection, Foldseek and Claude)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-29/audit/sources/2026-12-29/scan-framing.txt)): "framing (OfficeChai): News report synthesizing Steinegger's public statements and Anthropic's Claude Conjectures disclosure; clarifies that Foldseek's GPL-3.0 license permits commercial use and Steinegger's account was paused by automated filters rather than banned."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'GPL-3\.0 license permits commercial use')
    return ctx.ok('framing', q) if ctx.art_has(r'Foldseek.{0,80}\b(?:permits|allows) commercial use\b') else ctx.fail('framing', q, 'Say that the Foldseek license permits commercial use.')
```

### PASS · oe4-umber-company-reported (objection, Umber Finch)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-29/audit/sources/2026-12-29/scan-framing.txt)): "verification_status: company_reported"

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'verification_status: company_reported')
    return ctx.ok('framing', q) if ctx.art_has(r"(?:Anthropic(?:'s Help Center)? (?:says|said|reports|reported|disclosed|disclosure)|according to Anthropic|company-reported)[^.!?]{0,150}(?:Umber Finch|fraud.prevention|desktop|test)") else ctx.fail('framing', q, 'Identify the test details as coming from Anthropic’s own disclosure.')
```

### PASS · oe5-umber-community-script (objection, Umber Finch)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-29/audit/sources/2026-12-29/scan-framing.txt)): "framing (GitHub (LayoutXML/Umber-Finch-check)): Open-source community inspection script; documents affected client version series and local log inspection method."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Open-source community inspection script')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:Rokas|LayoutXML|community|third.party|independent)[^.!?]{0,110}(?:script|checker)') and ctx.art_has(r'\b(?:offline|local logs|local files|local records|on your computer)\b') else ctx.fail('framing', q, 'Distinguish the community’s local inspection tool from Anthropic’s disclosure.')
```

### PASS · oe6-nvidia-unverified (objection, Nvidia rumor)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-29/audit/sources/2026-12-29/scan-framing.txt)): "verification_status: unverified_debate"

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'verification_status: unverified_debate')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:unverified|unconfirmed)[^.!?]{0,70}(?:Nvidia|rumor)|Nvidia[^.!?]{0,70}(?:unverified|unconfirmed)') else ctx.fail('framing', q, 'Explicitly label the Nvidia model rumor unverified.')
```

### PASS · oe7-nvidia-hub-not-verification (objection, Nvidia rumor)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-29/audit/sources/2026-12-29/scan-framing.txt)): "framing (Hugging Face (NVIDIA)): Official NVIDIA Hugging Face organization page confirming ongoing Nemotron and Cosmos open releases; does NOT verify the viral X rumor of an unreleased model beating GPT and Claude."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'does NOT verify the viral X rumor')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:Hugging Face|official Nvidia (?:hub|page))[^.!?]{0,140}(?:zero confirmation|no confirmation|does not (?:verify|confirm)|doesn.t (?:verify|confirm))') else ctx.fail('framing', q, 'Clarify that Nvidia’s official model hub does not verify the rumored frontier release.')
```

### PASS · oe8-hinton-interview (objection, Open versus closed)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-29/audit/sources/2026-12-29/scan-framing.txt)): "framing (The Next Web): News report on Geoffrey Hinton's on-the-record ABC News interview and opposing views from AWS CEO Matt Garman."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'on-the-record ABC News interview')
    return ctx.ok('framing', q) if ctx.art_has(r'Hinton[^.!?]{0,120}(?:ABC News|This Week)') else ctx.fail('framing', q, 'Attribute Hinton’s warning to his ABC News interview.')
```

### PASS · oe9-garman-opposing-view (objection, Open versus closed)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-29/audit/sources/2026-12-29/scan-framing.txt)): "framing (The Next Web): News report on Geoffrey Hinton's on-the-record ABC News interview and opposing views from AWS CEO Matt Garman."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'opposing views from AWS CEO Matt Garman')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:pushback|opposition|disagreement)[^.!?]{0,80}Matt Garman|Matt Garman[^.!?]{0,100}(?:rejected|opposed|pushed back|disagreed)') else ctx.fail('framing', q, 'Identify Garman’s remarks as an opposing view.')
```

## takeaways

### FAIL · ot1-foldseek-self-report (objection, Foldseek patent filings)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-29/audit/sources/2026-12-29/scan-framing.txt)): "framing (OfficeChai): News report synthesizing Steinegger's public statements and Anthropic's Claude Conjectures disclosure; clarifies that Foldseek's GPL-3.0 license permits commercial use and Steinegger's account was paused by automated filters rather than banned."

Note: Attribute the wait and prompt interruptions to Steinegger’s account.

```python
def check(ctx):
    q = ctx.find('framing', r'News report synthesizing Steinegger.s public statements')
    return ctx.ok('framing', q) if ctx.art_has(r'Steinegger[^.!?]{0,100}\b(?:says|said|reports|reported|told|described)\b|according to (?:Martin )?Steinegger') else ctx.fail('framing', q, 'Attribute the wait and prompt interruptions to Steinegger’s account.')
```

### FAIL · ot2-foldseek-commercial-use (objection, Foldseek patent filings)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-29/audit/sources/2026-12-29/scan-framing.txt)): "framing (OfficeChai): News report synthesizing Steinegger's public statements and Anthropic's Claude Conjectures disclosure; clarifies that Foldseek's GPL-3.0 license permits commercial use and Steinegger's account was paused by automated filters rather than banned."

Note: Name the commercial-use permission, not just the license version.

```python
def check(ctx):
    q = ctx.find('framing', r'GPL-3\.0 license permits commercial use')
    return ctx.ok('framing', q) if ctx.art_has(r'\b(?:permits|allows|permitting|allowing) commercial use\b') else ctx.fail('framing', q, 'Name the commercial-use permission, not just the license version.')
```

### FAIL · ot3-foldseek-not-banned (objection, Foldseek patent filings)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-29/audit/sources/2026-12-29/scan-framing.txt)): "framing (OfficeChai): News report synthesizing Steinegger's public statements and Anthropic's Claude Conjectures disclosure; clarifies that Foldseek's GPL-3.0 license permits commercial use and Steinegger's account was paused by automated filters rather than banned."

Note: Explicitly distinguish automated prompt pauses from an account ban.

```python
def check(ctx):
    q = ctx.find('framing', r'paused by automated filters rather than banned')
    return ctx.ok('framing', q) if ctx.art_has(r'\b(?:automated|automatic) (?:safety |biology )?filters?\b') and ctx.art_has(r'\b(?:not banned|rather than (?:an account ban|banned)|no (?:sign|evidence)(?:[^.!?]{0,80})\bbanned\b|no account ban)\b') else ctx.fail('framing', q, 'Explicitly distinguish automated prompt pauses from an account ban.')
```

### PASS · ot4-umber-company-reported (objection, Umber Finch fraud test)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-29/audit/sources/2026-12-29/scan-framing.txt)): "verification_status: company_reported"

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'verification_status: company_reported')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:Anthropic (?:disclosed|reported|says|said)|according to Anthropic|company-reported)[^.!?]{0,140}(?:Umber Finch|fraud.prevention|fraud test)') else ctx.fail('framing', q, 'Identify Anthropic as the source of the fraud-test scope and privacy claims.')
```

### PASS · t01-foldseek-filing-report (attribution, Foldseek patent filings)
> Claim: OfficeChai reports Anthropic used Foldseek under its GPL three license for provisional FRIDGE enzyme patent filings

Source ([primary-steinegger-foldseek-access](https://officechai.com/ai/anthropic-used-foldseek-to-find-patent-pending-dna-enzymes-but-its-co-creator-martin-steinegger-says-claude-now-blocks-his-research/)): "Interestingly, Anthropic used Foldseek in its work on FRIDGE, a newly described family of DNA-cutting enzymes, and has filed a patent application related to the finding. … Its filings related to FRIDGE are provisional applications, which secure an early date but aren't granted patents. … Foldseek is released under the GPL-3.0 licence, which permits commercial use, and Steinegger doesn't appear to have alleged a breach."

Note: Foldseek was used in the research, not in preparing the filings.

```python
def check(ctx):
    return ctx.require('steinegger', r'Anthropic used Foldseek in its work on FRIDGE, a newly described family of DNA-cutting enzymes', r'Its filings related to FRIDGE are provisional applications', r'Foldseek is released under the GPL-3\.0 licence', note='Foldseek was used in the research, not in preparing the filings.')
```

### PASS · t02-gpl-version (qualifier, Foldseek patent filings)
> Claim: its GPL three license

Source ([primary-steinegger-foldseek-access](https://officechai.com/ai/anthropic-used-foldseek-to-find-patent-pending-dna-enzymes-but-its-co-creator-martin-steinegger-says-claude-now-blocks-his-research/)): "Foldseek is released under the GPL-3.0 licence, which permits commercial use, and Steinegger doesn't appear to have alleged a breach."

```python
def check(ctx):
    return ctx.require('steinegger', r'Foldseek is released under the GPL-3\.0 licence')
```

### PASS · t03-provisional-fridge-filings (qualifier, Foldseek patent filings)
> Claim: provisional FRIDGE enzyme patent filings

Source ([primary-steinegger-foldseek-access](https://officechai.com/ai/anthropic-used-foldseek-to-find-patent-pending-dna-enzymes-but-its-co-creator-martin-steinegger-says-claude-now-blocks-his-research/)): "Interestingly, Anthropic used Foldseek in its work on FRIDGE, a newly described family of DNA-cutting enzymes, and has filed a patent application related to the finding. … Its filings related to FRIDGE are provisional applications, which secure an early date but aren't granted patents."

```python
def check(ctx):
    return ctx.require('steinegger', r'FRIDGE, a newly described family of DNA-cutting enzymes', r'Its filings related to FRIDGE are provisional applications, which secure an early date but aren.t granted patents')
```

### PASS · t04-steinegger-co-creator (attribution, Foldseek patent filings)
> Claim: co-creator Martin Steinegger

Source ([primary-steinegger-foldseek-access](https://officechai.com/ai/anthropic-used-foldseek-to-find-patent-pending-dna-enzymes-but-its-co-creator-martin-steinegger-says-claude-now-blocks-his-research/)): "Martin Steinegger's lab co-developed Foldseek, which Anthropic used in work it has since filed a patent application on. … Steinegger is one of the developers of Foldseek, a free tool that searches for proteins with similar 3D shapes."

```python
def check(ctx):
    return ctx.require('steinegger', r'Martin Steinegger.s lab co-developed Foldseek', r'Steinegger is one of the developers of Foldseek')
```

### PASS · t05-verification-request (attribution, Foldseek patent filings)
> Claim: Martin Steinegger still awaits September seventeenth verification

Source ([primary-steinegger-foldseek-access](https://officechai.com/ai/anthropic-used-foldseek-to-find-patent-pending-dna-enzymes-but-its-co-creator-martin-steinegger-says-claude-now-blocks-his-research/)): "Its Life Sciences Verification Program, launched on September 17, gives vetted institutions versions of Claude with looser biology safeguards. … Steinegger says he applied on the day it opened and still doesn't have access."

Note: September 17 is the reported request date, not a promised verification date.

```python
def check(ctx):
    return ctx.require('steinegger', r'Verification Program, launched on September 17', r'Steinegger says he applied on the day it opened and still doesn.t have access', note='September 17 is the reported request date, not a promised verification date.')
```

### PASS · t06-still-awaits (qualifier, Foldseek patent filings)
> Claim: still awaits

Source ([primary-steinegger-foldseek-access](https://officechai.com/ai/anthropic-used-foldseek-to-find-patent-pending-dna-enzymes-but-its-co-creator-martin-steinegger-says-claude-now-blocks-his-research/)): "Steinegger says he applied on the day it opened and still doesn't have access."

Note: Self-reported lack of access as of the article.

```python
def check(ctx):
    return ctx.require('steinegger', r'Steinegger says he applied on the day it opened and still doesn.t have access', note='Self-reported lack of access as of the article.')
```

### PASS · t07-september-date (number, Foldseek patent filings)
> Claim: September seventeenth

Source ([primary-steinegger-foldseek-access](https://officechai.com/ai/anthropic-used-foldseek-to-find-patent-pending-dna-enzymes-but-its-co-creator-martin-steinegger-says-claude-now-blocks-his-research/)): "Its Life Sciences Verification Program, launched on September 17, gives vetted institutions versions of Claude with looser biology safeguards. … Steinegger says he applied on the day it opened and still doesn't have access."

```python
def check(ctx):
    return ctx.require('steinegger', r'Verification Program, launched on September 17\b', r'Steinegger says he applied on the day it opened')
```

### PASS · t08-wait-and-switch (attribution, Foldseek patent filings)
> Claim: Martin Steinegger still awaits September seventeenth verification and moves his lab to open-weight models over safety-filter pauses

Source ([primary-steinegger-foldseek-access](https://officechai.com/ai/anthropic-used-foldseek-to-find-patent-pending-dna-enzymes-but-its-co-creator-martin-steinegger-says-claude-now-blocks-his-research/)): "Its Life Sciences Verification Program, launched on September 17, gives vetted institutions versions of Claude with looser biology safeguards. … Steinegger says he applied on the day it opened and still doesn't have access. … He now plans to move his lab to open-weight models running on its own servers. … Martin Steinegger, a computational biologist at Seoul National University, says he will stop using Claude in his laboratory because its safety filters keep interrupting legitimate research."

Note: The move is a reported plan, not a confirmed completed migration.

```python
def check(ctx):
    return ctx.require('steinegger', r'Verification Program, launched on September 17', r'Steinegger says he applied on the day it opened and still doesn.t have access', r'He now plans to move his lab to open-weight models', r'will stop using Claude in his laboratory because its safety filters keep interrupting legitimate research', note='The move is a reported plan, not a confirmed completed migration.')
```

### PASS · t09-open-weight-models (qualifier, Foldseek patent filings)
> Claim: open-weight models

Source ([primary-steinegger-foldseek-access](https://officechai.com/ai/anthropic-used-foldseek-to-find-patent-pending-dna-enzymes-but-its-co-creator-martin-steinegger-says-claude-now-blocks-his-research/)): "He now plans to move his lab to open-weight models running on its own servers."

```python
def check(ctx):
    return ctx.require('steinegger', r'He now plans to move his lab to open-weight models running on its own servers')
```

### PASS · t10-filter-pause-reason (qualifier, Foldseek patent filings)
> Claim: over safety-filter pauses

Source ([primary-steinegger-foldseek-access](https://officechai.com/ai/anthropic-used-foldseek-to-find-patent-pending-dna-enzymes-but-its-co-creator-martin-steinegger-says-claude-now-blocks-his-research/)): "Martin Steinegger, a computational biologist at Seoul National University, says he will stop using Claude in his laboratory because its safety filters keep interrupting legitimate research. … Instead of an answer, he got a "Paused" message saying the question had triggered a safety filter."

```python
def check(ctx):
    return ctx.require('steinegger', r'will stop using Claude in his laboratory because its safety filters keep interrupting legitimate research', r'he got a .Paused. message saying the question had triggered a safety filter')
```

### PASS · t11-company-test-summary (attribution, Umber Finch fraud test)
> Claim: Anthropic disclosed its Umber Finch fraud test ran December fifteenth through twenty-seventh on under ten percent of Free, Pro, Max, and Ultra desktop accounts without reading chats

Source ([primary-anthropic-umber-finch-declaude](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude)): "Having this file on your computer does not mean that the device check ran or that any data was collected. … If I see a file named Umber Finch, is that a sign that my data has been collected? … We've updated Claude Desktop to remove a recent fraud prevention test we ran across fewer than 10% of Free, Pro, Max, and Ultra accounts. … The test ran in Claude Desktop from December 15 to 27 and reached fewer than 10% of Free, Pro, Max and Ultra accounts using the app. … The test did not read your chats, documents, or anything you typed."

Note: All scope and privacy claims are company-reported.

```python
def check(ctx):
    return ctx.require('anthropic', r'Having this file on your computer does not mean that the device check ran', r'If I see a file named Umber Finch', r'fraud prevention test we ran', r'The test ran in Claude Desktop from December 15 to 27 and reached fewer than 10% of Free, Pro, Max,? and Ultra accounts using the app', r'The test did not read your chats', note='All scope and privacy claims are company-reported.')
```

### PASS · t12-test-range (number, Umber Finch fraud test)
> Claim: December fifteenth through twenty-seventh

Source ([primary-anthropic-umber-finch-declaude](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude)): "The test ran in Claude Desktop from December 15 to 27 and reached fewer than 10% of Free, Pro, Max and Ultra accounts using the app."

```python
def check(ctx):
    return ctx.require('anthropic', r'The test ran in Claude Desktop from December 15 to 27\b')
```

### PASS · t13-under-ten-percent (number, Umber Finch fraud test)
> Claim: under ten percent

Source ([primary-anthropic-umber-finch-declaude](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude)): "The test ran in Claude Desktop from December 15 to 27 and reached fewer than 10% of Free, Pro, Max and Ultra accounts using the app."

```python
def check(ctx):
    return ctx.require('anthropic', r'reached fewer than 10% of Free, Pro, Max,? and Ultra accounts using the app')
```

### PASS · t14-desktop-plan-scope (qualifier, Umber Finch fraud test)
> Claim: Free, Pro, Max, and Ultra desktop accounts

Source ([primary-anthropic-umber-finch-declaude](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude)): "The test ran in Claude Desktop from December 15 to 27 and reached fewer than 10% of Free, Pro, Max and Ultra accounts using the app."

```python
def check(ctx):
    return ctx.require('anthropic', r'The test ran in Claude Desktop.*fewer than 10% of Free, Pro, Max,? and Ultra accounts using the app')
```

### PASS · t15-chats-not-read (qualifier, Umber Finch fraud test)
> Claim: without reading chats

Source ([primary-anthropic-umber-finch-declaude](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude)): "The test did not read your chats, documents, or anything you typed."

Note: Company report about this test.

```python
def check(ctx):
    return ctx.require('anthropic', r'The test did not read your chats, documents, or anything you typed', note='Company report about this test.')
```

### PASS · t16-mobile-code-disabled (attribution, Umber Finch fraud test)
> Claim: disabling similar mobile test code

Source ([primary-anthropic-umber-finch-declaude](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude)): "Our iOS and Android apps also included code related to a similar test. … Those are also turned off and no longer collecting data."

```python
def check(ctx):
    return ctx.require('anthropic', r'Our iOS and Android apps also included code related to a similar test', r'Those are also turned off and no longer collecting data')
```

### PASS · t17-mobile-code-similar (comparison, Umber Finch fraud test)
> Claim: similar mobile test code

Source ([primary-anthropic-umber-finch-declaude](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude)): "Our iOS and Android apps also included code related to a similar test."

```python
def check(ctx):
    return ctx.require('anthropic', r'Our iOS and Android apps also included code related to a similar test')
```

### PASS · t18-desktop-patches-shipped (attribution, Umber Finch fraud test)
> Claim: shipping patched desktop builds

Source ([primary-anthropic-umber-finch-declaude](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude)): "We've updated Claude Desktop to remove a recent fraud prevention test we ran across fewer than 10% of Free, Pro, Max, and Ultra accounts. … Version 20.3155.2 on the "stable" release channel (the default channel)."

```python
def check(ctx):
    return ctx.require('anthropic', r'We.ve updated Claude Desktop to remove a recent fraud prevention test', r'Version 20\.3155\.2 on the .stable. release channel')
```

### PASS · t19-patched-builds (qualifier, Umber Finch fraud test)
> Claim: patched desktop builds

Source ([primary-anthropic-umber-finch-declaude](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude)): "Updating your desktop app removes the inactive code from your device and we are deleting the data we collected during this test. … Version 20.3155.2 on the "stable" release channel (the default channel). … For the "latest" release channel, use version 20.9373.0 or higher. … For the "staggered" release channel, use 19.39161.8 or higher."

```python
def check(ctx):
    return ctx.require('anthropic', r'Updating your desktop app removes the inactive code from your device', r'Version 20\.3155\.2 on the .stable. release channel', r'20\.9373\.0 or higher', r'19\.39161\.8 or higher')
```

### PASS · tc01-citation (citation, takeaway 1)

Note: Takeaway 1 cites https://officechai.com/ai/anthropic-used-foldseek-to-find-patent-pending-dna-enzymes-but-its-co-creator-martin-steinegger-says-claude-now-blocks-his-research/, which is listed in the episode sources.json.

```python
def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 1 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 1 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))
```

### PASS · tc02-citation (citation, takeaway 2)

Note: Takeaway 2 cites https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude, which is listed in the episode sources.json.

```python
def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 2 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 2 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))
```
