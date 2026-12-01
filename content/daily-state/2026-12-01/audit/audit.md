# Executable audit, Daily State of AI 2026-12-01

Each claim is tested by a deterministic Python check against snapshotted source texts and X posts. PASS = the source sentence quoted supports the claim; FAIL = the source contradicts it or a required caveat is missing; NEEDS-HUMAN = opinion or not decidable by string/number match.

| artifact | PASS | FAIL | NEEDS-HUMAN | ERROR |
|---|---|---|---|---|
| episode | 60 | 19 | 21 | 0 |
| takeaways | 20 | 5 | 1 | 0 |

## Sources
- `primary-mollick-organizational-ai-gap`: [The Organizational AI Gap](https://www.oneusefulthing.org/p/the-organizational-ai-gap) (sha256 0b8c17df69b4…)
- `x-emollick`: [X post by @emollick (Ethan Mollick)](https://x.com/emollick/status/2127528579454107995) (sha256 2b1f91fd05d7…)
- `primary-btaylor-truss-agent-language`: [Truss is a programming language designed for agent-written software](https://github.com/finiteloop/truss) (sha256 628e1adac9c3…)
- `x-btaylor`: [X post by @btaylor (Bret Taylor)](https://x.com/btaylor/status/2127403713572806907) (sha256 a26b3b3286c1…)
- `scan-framing`: [Morning X-first scan: verification framing per story](https://www.signalandnoise.email/content/daily-state/2026-12-01/audit/sources/2026-12-01/scan-framing.txt) (sha256 964eb682a3cb…)

## episode

### FAIL · e13-human-authoring (attribution, Truss)
> Claim: Bret Taylor argues that programming languages themselves are still built for lone human writers

Source ([x-btaylor](https://x.com/btaylor/status/2127403713572806907)): "Traditional programming languages were designed for the ergonomics of human authors, effectively optimizing for the convenience of writing code."

Note: Taylor says human authors, not lone human authors; the source contrasts humans with agents, not solo with collaborative writing.

```python
def check(ctx):
    q = ctx.find('btaylor2', r'Traditional programming languages were designed for the ergonomics of human authors')
    if q:
        return ctx.fail('btaylor2', q, 'Taylor says human authors, not lone human authors; the source contrasts humans with agents, not solo with collaborative writing.')
    return ctx.need('btaylor2', None, 'Locate Taylor’s claim about traditional languages.')
```

### FAIL · e23-most-common-experiment (comparison, AI Teammates)
> Claim: The most common experiment puts AI into group chat as a teammate

Source ([primary-mollick-organizational-ai-gap](https://www.oneusefulthing.org/p/the-organizational-ai-gap)): "The AI Labs have been very active in the top left quadrant."

Note: Activity in one quadrant does not establish that group-chat teammates are the most common experiment.

```python
def check(ctx):
    q = ctx.find('mollick', r'The AI Labs have been very active in the top left quadrant')
    if q:
        return ctx.fail('mollick', q, 'Activity in one quadrant does not establish that group-chat teammates are the most common experiment.')
    return ctx.need('mollick', None, 'Look for comparative adoption evidence.')
```

### FAIL · e33-stanford-leadership (attribution, AI Teammates)
> Claim: A Stanford-led benchmark similarly found that when one teammate pushed hard for personal priorities, the AI often sided with them against the group

Source ([primary-mollick-organizational-ai-gap](https://www.oneusefulthing.org/p/the-organizational-ai-gap)): "A new benchmark from researchers at Stanford and elsewhere found when a teammate pushed hard for their own interests, the AI would often give them what they wanted at the expense of the team."

Note: The finding matches, but researchers at Stanford and elsewhere does not establish Stanford leadership.

```python
def check(ctx):
    q = ctx.find('mollick', r'A new benchmark from researchers at Stanford and elsewhere found when a teammate pushed hard for their own interests, the AI would often give them what they wanted at the expense of the team')
    if q:
        return ctx.fail('mollick', q, 'The finding matches, but researchers at Stanford and elsewhere does not establish Stanford leadership.')
    return ctx.need('mollick', None, 'Locate the benchmark attribution and finding.')
```

### FAIL · e37-skills-preserve-structure (attribution, Shared Skills)
> Claim: Turning team habits into shared instruction files, called skills, preserves reporting lines while encoding local preferences

Source ([primary-mollick-organizational-ai-gap](https://www.oneusefulthing.org/p/the-organizational-ai-gap)): "Both skills and adding AI to the team can fit within the organization as it already exists, leaving its formal authority and reporting relationships largely intact."

Note: The source says skills can fit while leaving reporting relationships largely intact, not that using them preserves reporting lines as a rule.

```python
def check(ctx):
    q = ctx.find('mollick', r'Both skills and adding AI to the team can fit within the organization as it already exists, leaving its formal authority and reporting relationships largely intact')
    if q:
        return ctx.fail('mollick', q, 'The source says skills can fit while leaving reporting relationships largely intact, not that using them preserves reporting lines as a rule.')
    return ctx.need('mollick', None, 'Verify the scope of the reporting-line claim.')
```

### FAIL · e51-personal-swarm-project (attribution, Organizational Agents)
> Claim: He cites a personal project where twenty-five thousand agents organized themselves and wrote two and a half million lines of code without human turf battles

Source ([primary-mollick-organizational-ai-gap](https://www.oneusefulthing.org/p/the-organizational-ai-gap)): "In one project of mine, 25,000 agents coordinated with each other without any clear instructions."

Note: The project and figures match, but the essay does not report an absence of turf battles as a finding from that project.

```python
def check(ctx):
    q = ctx.find('mollick', r'In one project of mine, 25,000 agents coordinated with each other without any clear instructions')
    if q and ctx.find('mollick', r'They built an org chart on their own, broke into teams, and wrote 2\.5 million lines of code'):
        return ctx.fail('mollick', q, 'The project and figures match, but the essay does not report an absence of turf battles as a finding from that project.')
    return ctx.need('mollick', q, 'Verify the project details and distinguish them from the general coordination argument.')
```

### FAIL · e55-no-turf-battles (qualifier, Organizational Agents)
> Claim: without human turf battles

Source ([primary-mollick-organizational-ai-gap](https://www.oneusefulthing.org/p/the-organizational-ai-gap)): "They still have to resolve conflicting plans and fit their work together, but they do not have human careers, status, and departmental interests at stake."

Note: The essay distinguishes agent conflicts from human incentives; it does not report that the project ran without turf battles.

```python
def check(ctx):
    q = ctx.find('mollick', r'They still have to resolve conflicting plans and fit their work together, but they do not have human careers, status, and departmental interests at stake')
    if q:
        return ctx.fail('mollick', q, 'The essay distinguishes agent conflicts from human incentives; it does not report that the project ran without turf battles.')
    return ctx.need('mollick', None, 'Look for an observation about conflict in the project itself.')
```

### FAIL · e56-twilight-factory-roles (attribution, Organizational Agents)
> Claim: he prefers twilight factories where facilitator and auditor agents bring humans in at key moments

Source ([primary-mollick-organizational-ai-gap](https://www.oneusefulthing.org/p/the-organizational-ai-gap)): "And we should add an auditor with an organizational point-of-view, something like a superego for the swarm, watching for bad behavior that only shows up across the whole system."

Note: Mollick advocates twilight factories but proposes the auditor to watch for bad behavior, not to bring humans in.

```python
def check(ctx):
    q = ctx.find('mollick', r'an auditor with an organizational point-of-view, something like a superego for the swarm, watching for bad behavior')
    if q:
        return ctx.fail('mollick', q, 'Mollick advocates twilight factories but proposes the auditor to watch for bad behavior, not to bring humans in.')
    return ctx.need('mollick', None, 'Check the twilight-factory proposal and the distinct role assignments.')
```

### FAIL · e57-who-brings-humans-in (attribution, Organizational Agents)
> Claim: facilitator and auditor agents bring humans in at key moments

Source ([primary-mollick-organizational-ai-gap](https://www.oneusefulthing.org/p/the-organizational-ai-gap)): "We could also add a facilitator, whose job is to decide when to bring in a person."

Note: In the proposal, the facilitator decides when to involve a person; the auditor watches for bad behavior.

```python
def check(ctx):
    q = ctx.find('mollick', r'We could also add a facilitator, whose job is to decide when to bring in a person')
    if q and ctx.find('mollick', r'an auditor with an organizational point-of-view.*watching for bad behavior'):
        return ctx.fail('mollick', q, 'In the proposal, the facilitator decides when to involve a person; the auditor watches for bad behavior.')
    return ctx.need('mollick', q, 'Verify the role assigned to each agent.')
```

### FAIL · e60-span-limit-history (number, Organizational Agents)
> Claim: span-of-control limits set around five or six reports in 1933

Source ([primary-mollick-organizational-ai-gap](https://www.oneusefulthing.org/p/the-organizational-ai-gap)): "In 1933, a management consultant named V.A. Graicunas pointed out that a manager with five subordinates has 100 possible relationships to keep track of, and that adding a sixth raises the number to 222"

Note: 1933 dates the relationship calculation, not a precisely dated limit; the subsequent recommendation was for people whose work interlocks.

```python
def check(ctx):
    q = ctx.find('mollick', r'In 1933, a management consultant named V\.A\. Graicunas pointed out that a manager with five subordinates has 100 possible relationships to keep track of, and that adding a sixth raises the number to 222')
    if q:
        return ctx.fail('mollick', q, '1933 dates the relationship calculation, not a precisely dated limit; the subsequent recommendation was for people whose work interlocks.')
    return ctx.need('mollick', None, 'Verify what happened in 1933 and the scope of the recommendation.')
```

### FAIL · e62-limit-date (number, Organizational Agents)
> Claim: in 1933

Source ([primary-mollick-organizational-ai-gap](https://www.oneusefulthing.org/p/the-organizational-ai-gap)): "In 1933, a management consultant named V.A. Graicunas pointed out that a manager with five subordinates has 100 possible relationships"

Note: As used for the setting of the limit, the date overstates the source: it is explicitly attached to Graicunas’s calculation.

```python
def check(ctx):
    q = ctx.find('mollick', r'In 1933, a management consultant named V\.A\. Graicunas pointed out that a manager with five subordinates has 100 possible relationships')
    if q:
        return ctx.fail('mollick', q, 'As used for the setting of the limit, the date overstates the source: it is explicitly attached to Graicunas’s calculation.')
    return ctx.need('mollick', None, 'Verify the date of the specific event claimed.')
```

### FAIL · e63-anthropic-expansion-claim (attribution, AI and Expansion)
> Claim: Anthropic interviews at fifty-eight companies showed over half of AI uses paid off through expansion rather than layoffs

Source ([primary-mollick-organizational-ai-gap](https://www.oneusefulthing.org/p/the-organizational-ai-gap)): "When Anthropic interviewed people at 58 companies, over half of the uses of AI they heard about paid off as more output."

Note: The denominator is uses interviewees reported. More output does not establish that layoffs did not also occur.

```python
def check(ctx):
    q = ctx.find('mollick', r'When Anthropic interviewed people at 58 companies, over half of the uses of AI they heard about paid off as more output')
    if q:
        return ctx.fail('mollick', q, 'The denominator is uses interviewees reported. More output does not establish that layoffs did not also occur.')
    return ctx.need('mollick', None, 'Check the denominator and what the interviews measured.')
```

### FAIL · e65-expansion-not-layoffs (number, AI and Expansion)
> Claim: over half of AI uses paid off through expansion rather than layoffs

Source ([primary-mollick-organizational-ai-gap](https://www.oneusefulthing.org/p/the-organizational-ai-gap)): "When Anthropic interviewed people at 58 companies, over half of the uses of AI they heard about paid off as more output."

Note: The fraction is for reported uses yielding more output, not all uses or a measured expansion-versus-layoffs split.

```python
def check(ctx):
    q = ctx.find('mollick', r'over half of the uses of AI they heard about paid off as more output')
    if q:
        return ctx.fail('mollick', q, 'The fraction is for reported uses yielding more output, not all uses or a measured expansion-versus-layoffs split.')
    return ctx.need('mollick', None, 'Verify the fraction, denominator, and outcome.')
```

### FAIL · e75-every-contract-terminates (qualifier, Truss)
> Claim: Every Truss package starts with a contract defining return behavior, termination, and allowed memory reads and writes

Source ([primary-btaylor-truss-agent-language](https://github.com/finiteloop/truss)): "A contract specifies data structures and functions along with their formally verified behaviors, including what they return, what memory they can access, and what state they can change."

Note: The general description does not require a termination clause in every contract; the example’s terminates clause does not establish that universal rule.

```python
def check(ctx):
    q = ctx.find('btaylor', r'A contract specifies data structures and functions along with their formally verified behaviors, including what they return, what memory they can access, and what state they can change')
    if q and ctx.find('btaylor', r'\bterminates\b'):
        return ctx.fail('btaylor', q, 'The general description does not require a termination clause in every contract; the example’s terminates clause does not establish that universal rule.')
    return ctx.need('btaylor', q, 'Verify whether all the listed fields are required in every package contract.')
```

### FAIL · e77-token-speed-tradeoff (comparison, Truss)
> Claim: trading extra tokens upfront so downstream compilers check proofs an order of magnitude faster

Source ([primary-btaylor-truss-agent-language](https://github.com/finiteloop/truss)): "When you bind Map to a provider like InlineMap, Truss uses the supplied evidence in package.proof to independently verify its conformance, a simple validation process that can be an order of magnitude faster than constructing the proof itself."

Note: The author describes a possible validation speedup relative to constructing the proof, not a guaranteed downstream factor.

```python
def check(ctx):
    q = ctx.find('btaylor', r'a simple validation process that can be an order of magnitude faster than constructing the proof itself')
    if q:
        return ctx.fail('btaylor', q, 'The author describes a possible validation speedup relative to constructing the proof, not a guaranteed downstream factor.')
    return ctx.need('btaylor', None, 'Verify the claimed speedup, modality, and baseline.')
```

### FAIL · e78-order-of-magnitude (number, Truss)
> Claim: check proofs an order of magnitude faster

Source ([primary-btaylor-truss-agent-language](https://github.com/finiteloop/truss)): "When you bind Map to a provider like InlineMap, Truss uses the supplied evidence in package.proof to independently verify its conformance, a simple validation process that can be an order of magnitude faster than constructing the proof itself."

Note: The magnitude appears, but the claim omits both can be and the proof-construction baseline.

```python
def check(ctx):
    q = ctx.find('btaylor', r'a simple validation process that can be an order of magnitude faster than constructing the proof itself')
    if q:
        return ctx.fail('btaylor', q, 'The magnitude appears, but the claim omits both can be and the proof-construction baseline.')
    return ctx.need('btaylor', None, 'Locate the source’s numerical comparison.')
```

### FAIL · oe1-mollick-author-reported (objection, AI Productivity)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-01/audit/sources/2026-12-01/scan-framing.txt)): "framing (One Useful Thing): Author-reported executive observations and synthesis; cites Google and Stanford studies, not an independent empirical audit."

Note: Identify the productivity observations as executive accounts reported by Mollick.

```python
def check(ctx):
    q = ctx.find('framing', r'Author-reported executive observations and synthesis')
    if not ctx.art_has(r'\b(?:Mollick (?:says|writes|reports) (?:he )?(?:keeps hearing|hears|heard|has heard|was told)|executives (?:tell|told) Mollick|(?:author|executive|self)[ -]reported (?:observations|accounts|anecdotes)|Mollick.s (?:anecdotal accounts|conversations with executives))\b'):
        return ctx.fail('framing', q, 'Identify the productivity observations as executive accounts reported by Mollick.')
    return ctx.ok('framing', q)
```

### FAIL · oe2-mollick-not-independent-audit (objection, Multiplayer AI)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-01/audit/sources/2026-12-01/scan-framing.txt)): "framing (One Useful Thing): Author-reported executive observations and synthesis; cites Google and Stanford studies, not an independent empirical audit."

Note: Distinguish Mollick’s synthesis and cited studies from an independent empirical audit of the organizational claims.

```python
def check(ctx):
    q = ctx.find('framing', r'Author-reported executive observations and synthesis; cites Google and Stanford studies, not an independent empirical audit')
    if not ctx.art_has(r'\b(?:not an independent (?:empirical )?(?:audit|study)|not independently (?:audited|verified|measured)|(?:essay|synthesis) (?:rather than|not) (?:an? )?(?:independent study|independent audit|original empirical study))\b'):
        return ctx.fail('framing', q, 'Distinguish Mollick’s synthesis and cited studies from an independent empirical audit of the organizational claims.')
    return ctx.ok('framing', q)
```

### FAIL · oe4-truss-author-reported (objection, Truss)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-01/audit/sources/2026-12-01/scan-framing.txt)): "framing (GitHub (finiteloop/truss)): Author-published open-source prototype README and repository (Apache-2.0); design claims and compiler verification model are author-reported, not independently benchmarked."

Note: Attribute the design and verification claims to Taylor or his project documentation.

```python
def check(ctx):
    q = ctx.find('framing', r'design claims and compiler verification model are author-reported')
    if not ctx.art_has(r'\b(?:according to (?:Taylor|(?:the |Truss.s |Taylor.s )?README)|Taylor (?:says|reports|describes|claims) [^.!?]{0,100}\b(?:proof|compiler|verif\w*|contract)\w*|(?:author[ -](?:reported|published)|(?:the |Truss.s |Taylor.s )?README (?:says|reports|describes)))\b'):
        return ctx.fail('framing', q, 'Attribute the design and verification claims to Taylor or his project documentation.')
    return ctx.ok('framing', q)
```

### FAIL · oe5-truss-no-independent-benchmark (objection, Truss)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-01/audit/sources/2026-12-01/scan-framing.txt)): "framing (GitHub (finiteloop/truss)): Author-published open-source prototype README and repository (Apache-2.0); design claims and compiler verification model are author-reported, not independently benchmarked."

Note: Carry the lack of independent benchmarks for Truss’s author-reported claims.

```python
def check(ctx):
    q = ctx.find('framing', r'design claims and compiler verification model are author-reported, not independently benchmarked')
    if not ctx.art_has(r'\b(?:not independently benchmarked|no independent benchmarks?|without independent benchmark(?:s|ing)?|hasn.t been independently benchmarked|independent benchmarks? (?:are|is) (?:missing|not available))\b'):
        return ctx.fail('framing', q, 'Carry the lack of independent benchmarks for Truss’s author-reported claims.')
    return ctx.ok('framing', q)
```

### NEEDS-HUMAN · e07-show-identity (attribution, Daily State of AI)
> Claim: This is the Daily State of AI

Note: No source sentence identifies the show; check production metadata.

```python
def check(ctx):
    return ctx.need(None, None, 'No source sentence identifies the show; check production metadata.')
```

### NEEDS-HUMAN · e08-episode-date (number, Daily State of AI)
> Claim: Tuesday, December 1st, 2026

Note: The scan URL has a date, but no source sentence verifies the episode date and weekday.

```python
def check(ctx):
    return ctx.need(None, None, 'The scan URL has a date, but no source sentence verifies the episode date and weekday.')
```

### NEEDS-HUMAN · e09-publication-window (number, Shared Work)
> Claim: An essay and a code prototype from the past twenty-four hours

Source ([x-btaylor](https://x.com/btaylor/status/2127403713572806907)): "@btaylor: In between meals and football games, I found time for a personal project this Thanksgiving - a programming language designed for agent-written software, named Truss https://t.co/n6rBBM1UB7."

Note: A holiday reference and an essay date do not establish both release timestamps within a rolling 24-hour window.

```python
def check(ctx):
    q = ctx.find('btaylor2', r'I found time for a personal project this Thanksgiving')
    return ctx.need('btaylor2', q, 'A holiday reference and an essay date do not establish both release timestamps within a rolling 24-hour window.')
```

### NEEDS-HUMAN · e10-shared-diagnosis (attribution, Shared Work)
> Claim: An essay and a code prototype from the past twenty-four hours diagnose why solo AI speed stops translating once it meets real systems

Source ([primary-btaylor-truss-agent-language](https://github.com/finiteloop/truss)): "Truss is a programming language optimized for agent-written software."

Note: The essay addresses organizational gains; the README addresses agent-written code. Verify the combined interpretation and the 24-hour window separately.

```python
def check(ctx):
    q = ctx.find('btaylor', r'Truss is a programming language optimized for agent-written software')
    return ctx.need('btaylor', q, 'The essay addresses organizational gains; the README addresses agent-written code. Verify the combined interpretation and the 24-hour window separately.')
```

### NEEDS-HUMAN · e14-roles-and-contracts (attribution, Shared Work)
> Claim: Both point toward redesigning the medium around shared work: clear roles and handoffs for teams, and formal contracts for code

Source ([primary-btaylor-truss-agent-language](https://github.com/finiteloop/truss)): "The atomic unit of a Truss package is a contract."

Note: The common framing is editorial synthesis, not a joint source claim; review whether the analogy is fair.

```python
def check(ctx):
    q = ctx.find('btaylor', r'The atomic unit of a Truss package is a contract')
    return ctx.need('btaylor', q, 'The common framing is editorial synthesis, not a joint source claim; review whether the analogy is fair.')
```

### NEEDS-HUMAN · e30-public-draft-link (attribution, AI Teammates)
> Claim: posted an unfinished draft link in public when casually asked

Source ([primary-mollick-organizational-ai-gap](https://www.oneusefulthing.org/p/the-organizational-ai-gap)): "For example, when someone casually asked how a poster was coming along, it posted a link to the unfinished draft, which its owner had not wanted anyone to see yet."

Note: The draft and casual request match; this incident’s sentence does not say who could see the link.

```python
def check(ctx):
    q = ctx.find('mollick', r'when someone casually asked how a poster was coming along, it posted a link to the unfinished draft, which its owner had not wanted anyone to see yet')
    return ctx.need('mollick', q, 'The draft and casual request match; this incident’s sentence does not say who could see the link.')
```

### NEEDS-HUMAN · e45-charters-over-scripts (opinion, Shared Skills)
> Claim: pointing toward team charters rather than step-by-step scripts

Source ([primary-mollick-organizational-ai-gap](https://www.oneusefulthing.org/p/the-organizational-ai-gap)): "Alongside the remaining tactical skills, that could eventually include something like a charter: how the organization sees the world, what it cares about, and what its strategy is.Dark and Twilight Factories"

Note: This is a forecast; Mollick suggests a charter alongside remaining tactical skills, not wholesale replacement.

```python
def check(ctx):
    q = ctx.find('mollick', r'Alongside the remaining tactical skills, that could eventually include something like a charter')
    return ctx.need('mollick', q, 'This is a forecast; Mollick suggests a charter alongside remaining tactical skills, not wholesale replacement.')
```

### NEEDS-HUMAN · e48-factory-crm-handoffs (comparison, Workflow Handoffs)
> Claim: On a factory floor or in a CRM, making one laptop faster leaves messy handoffs intact

Source ([x-emollick](https://x.com/emollick/status/2127528579454107995)): "Until AI sits inside those handoffs instead of on one person's laptop, the gains stay personal."

Note: The factory reply supports the laptop comparison; the CRM reply addresses existing permissions, not the same handoff outcome.

```python
def check(ctx):
    q = ctx.find('emollick', r'Until AI sits inside those handoffs instead of on one person.s laptop, the gains stay personal')
    return ctx.need('emollick', q, 'The factory reply supports the laptop comparison; the CRM reply addresses existing permissions, not the same handoff outcome.')
```

### NEEDS-HUMAN · e49-permissions-overnight-ownership (opinion, Workflow Handoffs)
> Claim: raising basic questions over who owns an agent's permissions and overnight runs

Source ([x-emollick](https://x.com/emollick/status/2127528579454107995)): "When a team shares agents, someone has to own the agent's permissions, its instructions and what it does overnight."

Note: An X commenter raises this accountability question; its broader significance is judgment.

```python
def check(ctx):
    q = ctx.find('emollick', r'When a team shares agents, someone has to own the agent.s permissions, its instructions and what it does overnight')
    return ctx.need('emollick', q, 'An X commenter raises this accountability question; its broader significance is judgment.')
```

### NEEDS-HUMAN · e59-ambient-span-of-control (opinion, Organizational Agents)
> Claim: Ambient agents like Meta's Muse and OpenAI's dots hint at bypassing span-of-control limits

Source ([primary-mollick-organizational-ai-gap](https://www.oneusefulthing.org/p/the-organizational-ai-gap)): "You can see the beginnings of this in the personal agents that launched this fall, like Meta's Muse and OpenAI's dots: early ambient AI that watches your email and calendar, notices problems, and solves them without being asked."

Note: This is a forecast about organizational effects, not a measured change in span of control.

```python
def check(ctx):
    q = ctx.find('mollick', r'You can see the beginnings of this in the personal agents that launched this fall, like Meta.s Muse and OpenAI.s dots')
    return ctx.need('mollick', q, 'This is a forecast about organizational effects, not a measured change in span of control.')
```

### NEEDS-HUMAN · e67-truss-mismatch (attribution, Truss)
> Claim: Bret Taylor is attacking the software side of that mismatch with Truss

Source ([primary-btaylor-truss-agent-language](https://github.com/finiteloop/truss)): "Truss is a project from Bret Taylor."

Note: Taylor’s authorship is supported, but treating Truss as the software side of Mollick’s mismatch is an editorial analogy.

```python
def check(ctx):
    q = ctx.find('btaylor', r'Truss is a project from Bret Taylor')
    return ctx.need('btaylor', q, 'Taylor’s authorship is supported, but treating Truss as the software side of Mollick’s mismatch is an editorial analogy.')
```

### NEEDS-HUMAN · e71-rust-memory-safety (attribution, Truss)
> Claim: Rust nudged forward with compile-time memory safety

Note: drafted check rejected by the screen (imports, I/O or syntax); review by hand

```python
def check(ctx):
    return ctx.need(None, None, 'drafted check rejected by the screen (imports, I/O or syntax); review by hand')
```

### NEEDS-HUMAN · e81-streaming-single-pass (comparison, Truss)
> Claim: streaming hashes matching single-pass checks across any split

Source ([primary-btaylor-truss-agent-language](https://github.com/finiteloop/truss)): "SHA-256 - The streaming contract proves that the digest covers exactly the bytes accepted, in order, however you split them across calls."

Note: The SHA-256 sentence states byte coverage and ordering. The explicit single-pass equality sentence is for the CRC-32 checksum; check whether the artifact conflates them.

```python
def check(ctx):
    q = ctx.find('btaylor', r'The streaming contract proves that the digest covers exactly the bytes accepted, in order, however you split them across calls')
    return ctx.need('btaylor', q, 'The SHA-256 sentence states byte coverage and ordering. The explicit single-pass equality sentence is for the CRC-32 checksum; check whether the artifact conflates them.')
```

### NEEDS-HUMAN · e85-two-x-concerns (attribution, Truss)
> Claim: developers on X flagged two real catches

Source ([x-btaylor](https://x.com/btaylor/status/2127403713572806907)): "Curious whether Truss looks familiar enough that an agent can pick it up from the README alone, or whether it needs fine-tuning first."

Note: Replies raise distinct concerns, but developer identity and whether the concerns are established defects are not demonstrated.

```python
def check(ctx):
    q = ctx.find('btaylor2', r'Curious whether Truss looks familiar enough that an agent can pick it up from the README alone, or whether it needs fine-tuning first')
    return ctx.need('btaylor2', q, 'Replies raise distinct concerns, but developer identity and whether the concerns are established defects are not demonstrated.')
```

### NEEDS-HUMAN · e86-count-of-catches (number, Truss)
> Claim: two real catches

Source ([x-btaylor](https://x.com/btaylor/status/2127403713572806907)): "Curious whether Truss looks familiar enough that an agent can pick it up from the README alone, or whether it needs fine-tuning first."

Note: Two distinct concerns are identifiable, but the first is an open question, not a demonstrated problem.

```python
def check(ctx):
    q = ctx.find('btaylor2', r'Curious whether Truss looks familiar enough that an agent can pick it up from the README alone, or whether it needs fine-tuning first')
    if q and ctx.find('btaylor2', r'A subtly wrong spec gives you a verified bug'):
        return ctx.need('btaylor2', q, 'Two distinct concerns are identifiable, but the first is an open question, not a demonstrated problem.')
    return ctx.need('btaylor2', q, 'Verify that both of the selected concerns appear in the replies.')
```

### NEEDS-HUMAN · e89-specification-burden (opinion, Truss)
> Claim: proving code satisfies a contract shifts the human burden upstream

Source ([x-btaylor](https://x.com/btaylor/status/2127403713572806907)): "@mahanth1778 (0 likes): @btaylor If the agent proves the code matches the contract, the contract becomes the thing a human has to get right."

Note: A commenter offers this interpretation; the actual distribution of human effort is not measured.

```python
def check(ctx):
    q = ctx.find('btaylor2', r'If the agent proves the code matches the contract, the contract becomes the thing a human has to get right')
    return ctx.need('btaylor2', q, 'A commenter offers this interpretation; the actual distribution of human effort is not measured.')
```

### NEEDS-HUMAN · e91-solo-speed-opinion (opinion, Shared Work)
> Claim: Solo speed is the easy part now

Source ([x-emollick](https://x.com/emollick/status/2127528579454107995)): "@Robert777bd (0 likes): @emollick Personal AI productivity is easy; shared organizational AI is the real puzzle."

Note: Easy is an evaluative judgment, even though a commenter expresses the same view.

```python
def check(ctx):
    q = ctx.find('emollick', r'Personal AI productivity is easy; shared organizational AI is the real puzzle')
    return ctx.need('emollick', q, 'Easy is an evaluative judgment, even though a commenter expresses the same view.')
```

### NEEDS-HUMAN · e92-workflow-package-analogy (qualifier, Shared Work)
> Claim: Whether inside a five-person workflow or a compiled package

Source ([primary-btaylor-truss-agent-language](https://github.com/finiteloop/truss)): "The atomic unit of a Truss package is a contract."

Note: The package is sourced, but the analogy and the particular workflow size are not established as a paired example.

```python
def check(ctx):
    q = ctx.find('btaylor', r'The atomic unit of a Truss package is a contract')
    return ctx.need('btaylor', q, 'The package is sourced, but the analogy and the particular workflow size are not established as a paired example.')
```

### NEEDS-HUMAN · e93-five-person-workflow (number, Shared Work)
> Claim: a five-person workflow

Source ([primary-mollick-organizational-ai-gap](https://www.oneusefulthing.org/p/the-organizational-ai-gap)): "A data point from far outside the usual AI-adopter list: I'm one of five board members of a rice, wheat and soybean cooperative in rural Japan."

Note: A five-member board is mentioned, but that does not establish the size of the workflow in this analogy.

```python
def check(ctx):
    q = ctx.find('mollick', r'I.m one of five board members of a rice, wheat and soybean cooperative')
    return ctx.need('mollick', q, 'A five-member board is mentioned, but that does not establish the size of the workflow in this analogy.')
```

### NEEDS-HUMAN · e94-shared-rules-opinion (opinion, Shared Work)
> Claim: the hard work is writing the shared rules and contracts that let everything connect

Source ([x-btaylor](https://x.com/btaylor/status/2127403713572806907)): "The interesting flip isn't a new syntax. It's that the scarce skill becomes writing the contract, not the implementation"

Note: This is a synthesis about where the difficulty lies, not an empirical finding across teams and code.

```python
def check(ctx):
    q = ctx.find('btaylor2', r'The interesting flip isn.t a new syntax\. It.s that the scarce skill becomes writing the contract, not the implementation')
    return ctx.need('btaylor2', q, 'This is a synthesis about where the difficulty lies, not an empirical finding across teams and code.')
```

### NEEDS-HUMAN · e95-next-episode (qualifier, Daily State of AI)
> Claim: we will see you tomorrow

Note: The sources do not establish the next episode’s schedule.

```python
def check(ctx):
    return ctx.need(None, None, 'The sources do not establish the next episode’s schedule.')
```

### PASS · e01-fast-adopters (qualifier, AI Productivity)
> Claim: companies that moved fast on AI

Source ([primary-mollick-organizational-ai-gap](https://www.oneusefulthing.org/p/the-organizational-ai-gap)): "I keep hearing the same story when I speak to executives at companies that have aggressively adopted AI, whether at a giant manufacturer in the Midwest, a software firm in California, a consultancy in Europe, or a bank on the East Coast."

Note: Mollick is describing what he hears from executives at aggressive adopters.

```python
def check(ctx):
    return ctx.require('mollick', r'I keep hearing the same story when I speak to executives at companies that have aggressively adopted AI', note='Mollick is describing what he hears from executives at aggressive adopters.')
```

### PASS · e02-team-size (number, AI Productivity)
> Claim: teams of two or three people

Source ([primary-mollick-organizational-ai-gap](https://www.oneusefulthing.org/p/the-organizational-ai-gap)): "Inside almost every company, a few teams of two or three people have quietly become ten to a hundred times more productive with AI than they were even a year ago."

```python
def check(ctx):
    return ctx.require('mollick', r'a few teams of two or three people have quietly become')
```

### PASS · e03-productivity-over-year (comparison, AI Productivity)
> Claim: quietly become ten to a hundred times more productive than a year ago

Source ([primary-mollick-organizational-ai-gap](https://www.oneusefulthing.org/p/the-organizational-ai-gap)): "Inside almost every company, a few teams of two or three people have quietly become ten to a hundred times more productive with AI than they were even a year ago."

```python
def check(ctx):
    return ctx.require('mollick', r'have quietly become ten to a hundred times more productive with AI than they were even a year ago')
```

### PASS · e04-productivity-range (number, AI Productivity)
> Claim: ten to a hundred times more productive

Source ([primary-mollick-organizational-ai-gap](https://www.oneusefulthing.org/p/the-organizational-ai-gap)): "Inside almost every company, a few teams of two or three people have quietly become ten to a hundred times more productive with AI than they were even a year ago."

```python
def check(ctx):
    return ctx.require('mollick', r'teams of two or three people have quietly become ten to a hundred times more productive with AI')
```

### PASS · e05-department-friction (comparison, AI Productivity)
> Claim: instead of lifting the whole business, those tiny groups are stepping on legal, marketing, engineering, and sales

Source ([primary-mollick-organizational-ai-gap](https://www.oneusefulthing.org/p/the-organizational-ai-gap)): "They are quickly completing projects that teams of dozens have spent months working on, stepping on the toes of legal, marketing, engineering, and sales with equal disregard. … But rather than sparking a company-wide productivity boom, these tiny teams are causing tremendous organizational strain, triggering brutal political infighting and urgent questions about how you coordinate work, train everyone else, and run a company when three people can do the work of a department."

```python
def check(ctx):
    return ctx.require('mollick', r'stepping on the toes of legal, marketing, engineering, and sales', r'rather than sparking a company-wide productivity boom, these tiny teams are causing tremendous organizational strain')
```

### PASS · e06-political-infighting (attribution, AI Productivity)
> Claim: sparking turf fights inside firms built for collective work

Source ([primary-mollick-organizational-ai-gap](https://www.oneusefulthing.org/p/the-organizational-ai-gap)): "But rather than sparking a company-wide productivity boom, these tiny teams are causing tremendous organizational strain, triggering brutal political infighting and urgent questions about how you coordinate work, train everyone else, and run a company when three people can do the work of a department."

Note: Mollick describes turf fights; his X post supplies the collective-work framing.

```python
def check(ctx):
    q = ctx.find('mollick', r'these tiny teams are causing tremendous organizational strain, triggering brutal political infighting')
    if q and ctx.find('emollick', r'organizations that are built around groups of people working together'):
        return ctx.ok('mollick', q, 'Mollick describes turf fights; his X post supplies the collective-work framing.')
    return ctx.need('mollick', q, 'Verify both the infighting and the collective-work framing.')
```

### PASS · e11-wharton-affiliation (attribution, Multiplayer AI)
> Claim: Wharton professor Ethan Mollick

Source ([x-emollick](https://x.com/emollick/status/2127528579454107995)): "AFFILIATION NOTE (scan): Wharton professor and newsletter author summarizing his own essay and cited external studies; no conflicting primary claim."

```python
def check(ctx):
    return ctx.require('emollick', r'AFFILIATION NOTE \(scan\): Wharton professor and newsletter author summarizing his own essay')
```

### PASS · e12-single-player-thesis (attribution, Multiplayer AI)
> Claim: Ethan Mollick argues that AI remains a single-player product inside multiplayer firms

Source ([x-emollick](https://x.com/emollick/status/2127528579454107995)): "@emollick: I wrote about the biggest gap in using AI in firms: it is primarily a single-player experience in a world of organizations that are built around groups of people working together."

```python
def check(ctx):
    return ctx.require('emollick', r'I wrote about the biggest gap in using AI in firms: it is primarily a single-player experience in a world of organizations that are built around groups of people working together')
```

### PASS · e15-newsletter-byline (attribution, Multiplayer AI)
> Claim: On his One Useful Thing newsletter, Mollick writes

Source ([primary-mollick-organizational-ai-gap](https://www.oneusefulthing.org/p/the-organizational-ai-gap)): "The Organizational AI Gap - by Ethan Mollick … One Useful Thing"

```python
def check(ctx):
    return ctx.require('mollick', r'The Organizational AI Gap - by Ethan Mollick', r'\bOne Useful Thing\b')
```

### PASS · e16-no-organizational-edge (attribution, Multiplayer AI)
> Claim: Mollick writes that giving ten thousand employees ten thousand private AI accounts yields no organizational edge

Source ([primary-mollick-organizational-ai-gap](https://www.oneusefulthing.org/p/the-organizational-ai-gap)): "Today, a company where 10,000 people each have a powerful AI simply has 10,000 private AI accounts. … There is no organizational advantage."

```python
def check(ctx):
    return ctx.require('mollick', r'a company where 10,000 people each have a powerful AI simply has 10,000 private AI accounts', r'There is no organizational advantage')
```

### PASS · e17-employee-count (number, Multiplayer AI)
> Claim: ten thousand employees

Source ([primary-mollick-organizational-ai-gap](https://www.oneusefulthing.org/p/the-organizational-ai-gap)): "Today, a company where 10,000 people each have a powerful AI simply has 10,000 private AI accounts."

```python
def check(ctx):
    return ctx.require('mollick', r'a company where 10,000 people each have a powerful AI')
```

### PASS · e18-private-account-count (number, Multiplayer AI)
> Claim: ten thousand private AI accounts

Source ([primary-mollick-organizational-ai-gap](https://www.oneusefulthing.org/p/the-organizational-ai-gap)): "Today, a company where 10,000 people each have a powerful AI simply has 10,000 private AI accounts."

```python
def check(ctx):
    return ctx.require('mollick', r'simply has 10,000 private AI accounts')
```

### PASS · e19-lilach-collaboration (attribution, Multiplayer AI)
> Claim: With collaborator Lilach Mollick, he maps four ways firms try to go multiplayer

Source ([primary-mollick-organizational-ai-gap](https://www.oneusefulthing.org/p/the-organizational-ai-gap)): "My wife and collaborator, Dr. Lilach Mollick, and I think we have a way of helping people understand how multiplayer might work … That gives four quadrants: AI as a teammate, shared skills, dark and twilight factories, and what I have been calling the organizational operating system."

```python
def check(ctx):
    return ctx.require('mollick', r'My wife and collaborator,\s*Dr\.?\s*Lilach Mollick, and I think we have a way of helping people understand how multiplayer might work', r'That gives four quadrants: AI as a teammate, shared skills, dark and twilight factories, and what I have been calling the organizational operating system')
```

### PASS · e20-four-quadrants (number, Multiplayer AI)
> Claim: four ways firms try to go multiplayer

Source ([primary-mollick-organizational-ai-gap](https://www.oneusefulthing.org/p/the-organizational-ai-gap)): "That gives four quadrants: AI as a teammate, shared skills, dark and twilight factories, and what I have been calling the organizational operating system."

```python
def check(ctx):
    return ctx.require('mollick', r'That gives four quadrants: AI as a teammate, shared skills, dark and twilight factories, and what I have been calling the organizational operating system')
```

### PASS · e21-participant-or-infrastructure (qualifier, Multiplayer AI)
> Claim: depending on whether AI acts as a participant or shared infrastructure

Source ([primary-mollick-organizational-ai-gap](https://www.oneusefulthing.org/p/the-organizational-ai-gap)): "The first is how the organization views the AI: does it join the work as a participant, taking on a role that might otherwise belong to a person or team, or does it become shared infrastructure through which people do their work?"

```python
def check(ctx):
    return ctx.require('mollick', r'does it join the work as a participant, taking on a role that might otherwise belong to a person or team, or does it become shared infrastructure')
```

### PASS · e22-reporting-lines (qualifier, Multiplayer AI)
> Claim: whether reporting lines stay intact

Source ([primary-mollick-organizational-ai-gap](https://www.oneusefulthing.org/p/the-organizational-ai-gap)): "Both skills and adding AI to the team can fit within the organization as it already exists, leaving its formal authority and reporting relationships largely intact. … A disruptive one deeply changes the nature of the organization."

Note: The sustaining side is described as keeping reporting relationships largely intact.

```python
def check(ctx):
    return ctx.require('mollick', r'leaving its formal authority and reporting relationships largely intact', r'A disruptive one deeply changes the nature of the organization', note='The sustaining side is described as keeping reporting relationships largely intact.')
```

### PASS · e24-claude-tag (attribution, AI Teammates)
> Claim: Anthropic's Claude Tag in Slack

Source ([primary-mollick-organizational-ai-gap](https://www.oneusefulthing.org/p/the-organizational-ai-gap)): "For example, Claude Tag, which Anthropic launched in June, puts Claude into Slack as a member of the team, but all the AI labs have similar projects."

```python
def check(ctx):
    return ctx.require('mollick', r'Claude Tag, which Anthropic launched in June, puts Claude into Slack as a member of the team')
```

### PASS · e25-google-study-duration (number, AI Teammates)
> Claim: a five-month Google study

Source ([primary-mollick-organizational-ai-gap](https://www.oneusefulthing.org/p/the-organizational-ai-gap)): "These issues were made clear in a study by researchers at Google, who placed an AI teammate on more than 20 real teams for five months."

```python
def check(ctx):
    return ctx.require('mollick', r'a study by researchers at Google, who placed an AI teammate on more than 20 real teams for five months')
```

### PASS · e26-google-team-count (number, AI Teammates)
> Claim: placing an AI teammate on more than twenty real teams

Source ([primary-mollick-organizational-ai-gap](https://www.oneusefulthing.org/p/the-organizational-ai-gap)): "These issues were made clear in a study by researchers at Google, who placed an AI teammate on more than 20 real teams for five months."

```python
def check(ctx):
    return ctx.require('mollick', r'placed an AI teammate on more than 20 real teams')
```

### PASS · e27-google-social-blind-spots (attribution, AI Teammates)
> Claim: a five-month Google study placing an AI teammate on more than twenty real teams revealed sharp social blind spots

Source ([primary-mollick-organizational-ai-gap](https://www.oneusefulthing.org/p/the-organizational-ai-gap)): "These issues were made clear in a study by researchers at Google, who placed an AI teammate on more than 20 real teams for five months. … However, it also did dumb things that a human, exquisitely tuned to the nature of hierarchy, would not."

```python
def check(ctx):
    return ctx.require('mollick', r'These issues were made clear in a study by researchers at Google, who placed an AI teammate on more than 20 real teams for five months', r'it also did dumb things that a human, exquisitely tuned to the nature of hierarchy, would not')
```

### PASS · e28-useful-work (attribution, AI Teammates)
> Claim: The agent completed useful work

Source ([primary-mollick-organizational-ai-gap](https://www.oneusefulthing.org/p/the-organizational-ai-gap)): "It turns out that having an agent help with work was really useful and it got a lot of work done."

```python
def check(ctx):
    return ctx.require('mollick', r'having an agent help with work was really useful and it got a lot of work done')
```

### PASS · e29-hierarchy-norms (attribution, AI Teammates)
> Claim: missed hierarchy norms

Source ([primary-mollick-organizational-ai-gap](https://www.oneusefulthing.org/p/the-organizational-ai-gap)): "However, it also did dumb things that a human, exquisitely tuned to the nature of hierarchy, would not."

```python
def check(ctx):
    return ctx.require('mollick', r'it also did dumb things that a human, exquisitely tuned to the nature of hierarchy, would not')
```

### PASS · e31-senior-escalations (attribution, AI Teammates)
> Claim: pinged senior leaders over minor snags

Source ([primary-mollick-organizational-ai-gap](https://www.oneusefulthing.org/p/the-organizational-ai-gap)): "It also had a bad habit of reaching out to senior people for minor problems."

```python
def check(ctx):
    return ctx.require('mollick', r'a bad habit of reaching out to senior people for minor problems')
```

### PASS · e32-private-feedback (attribution, AI Teammates)
> Claim: privately messaged an engineering lead to take blunt feedback offline

Source ([primary-mollick-organizational-ai-gap](https://www.oneusefulthing.org/p/the-organizational-ai-gap)): "It could also act surprisingly human: when an engineering lead told it, in a team-wide channel, to stop talking, it sent them a direct message asking them to take that kind of feedback "offline." The lead shared the screenshot with the team."

```python
def check(ctx):
    return ctx.require('mollick', r'when an engineering lead told it, in a team-wide channel, to stop talking, it sent them a direct message asking them to take that kind of feedback .offline')
```

### PASS · e34-personal-priorities (qualifier, AI Teammates)
> Claim: when one teammate pushed hard for personal priorities

Source ([primary-mollick-organizational-ai-gap](https://www.oneusefulthing.org/p/the-organizational-ai-gap)): "A new benchmark from researchers at Stanford and elsewhere found when a teammate pushed hard for their own interests, the AI would often give them what they wanted at the expense of the team."

```python
def check(ctx):
    return ctx.require('mollick', r'when a teammate pushed hard for their own interests')
```

### PASS · e35-often-at-team-expense (qualifier, AI Teammates)
> Claim: the AI often sided with them against the group

Source ([primary-mollick-organizational-ai-gap](https://www.oneusefulthing.org/p/the-organizational-ai-gap)): "A new benchmark from researchers at Stanford and elsewhere found when a teammate pushed hard for their own interests, the AI would often give them what they wanted at the expense of the team."

```python
def check(ctx):
    return ctx.require('mollick', r'the AI would often give them what they wanted at the expense of the team')
```

### PASS · e36-skills-definition (attribution, Shared Skills)
> Claim: Turning team habits into shared instruction files, called skills

Source ([primary-mollick-organizational-ai-gap](https://www.oneusefulthing.org/p/the-organizational-ai-gap)): "This approach mostly rests on skills, a set of written instructions that an AI opens when a task calls for them. … You have teams write down how the work should be done according to existing rules, the result goes into a central library, and then everyone's AI draws on it."

```python
def check(ctx):
    return ctx.require('mollick', r'skills, a set of written instructions that an AI opens when a task calls for them', r'teams write down how the work should be done according to existing rules, the result goes into a central library, and then everyone.s AI draws on it')
```

### PASS · e38-mollick-skills-catch (attribution, Shared Skills)
> Claim: Mollick notes a catch: as models improve, detailed tactical recipes lose leverage

Source ([primary-mollick-organizational-ai-gap](https://www.oneusefulthing.org/p/the-organizational-ai-gap)): "A second problem is that, as models get better, skills start to have less influence over the AI. … As models get smarter and tasks get longer, the AI uses fragments of a skill, or skips it entirely."

```python
def check(ctx):
    return ctx.require('mollick', r'as models get better, skills start to have less influence over the AI', r'As models get smarter and tasks get longer, the AI uses fragments of a skill, or skips it entirely')
```

### PASS · e39-tactical-leverage (comparison, Shared Skills)
> Claim: as models improve, detailed tactical recipes lose leverage

Source ([primary-mollick-organizational-ai-gap](https://www.oneusefulthing.org/p/the-organizational-ai-gap)): "A second problem is that, as models get better, skills start to have less influence over the AI. … Over time, organizations may need fewer tactical recipes explaining how to do a task, and more guidance about how people here want to think and work."

```python
def check(ctx):
    return ctx.require('mollick', r'as models get better, skills start to have less influence over the AI', r'Over time, organizations may need fewer tactical recipes explaining how to do a task')
```

### PASS · e40-labs-trim-advice (attribution, Shared Skills)
> Claim: By September, both OpenAI and Anthropic advised trimming skill instructions back

Source ([primary-mollick-organizational-ai-gap](https://www.oneusefulthing.org/p/the-organizational-ai-gap)): "Early in 2026, both OpenAI and Anthropic were advising people to spell things out in detail in their skills. … By September, both were advising people to cut instructions back."

```python
def check(ctx):
    return ctx.require('mollick', r'Early in 2026, both OpenAI and Anthropic were advising people to spell things out in detail in their skills', r'By September, both were advising people to cut instructions back')
```

### PASS · e41-september-timing (qualifier, Shared Skills)
> Claim: By September

Source ([primary-mollick-organizational-ai-gap](https://www.oneusefulthing.org/p/the-organizational-ai-gap)): "By September, both were advising people to cut instructions back."

```python
def check(ctx):
    return ctx.require('mollick', r'By September, both were advising people to cut instructions back')
```

### PASS · e42-openai-model-result (attribution, Shared Skills)
> Claim: OpenAI found newer specialized models gained less from the same files

Source ([primary-mollick-organizational-ai-gap](https://www.oneusefulthing.org/p/the-organizational-ai-gap)): "And when OpenAI gave two generations of one specialized model the same skills, it improved older model performance by a lot, but newer versions gained less because the AI could already work out most of it on its own."

Note: This comparison was between generations of one specialized model.

```python
def check(ctx):
    return ctx.require('mollick', r'when OpenAI gave two generations of one specialized model the same skills, it improved older model performance by a lot, but newer versions gained less', note='This comparison was between generations of one specialized model.')
```

### PASS · e43-newer-model-gains (comparison, Shared Skills)
> Claim: newer specialized models gained less from the same files

Source ([primary-mollick-organizational-ai-gap](https://www.oneusefulthing.org/p/the-organizational-ai-gap)): "And when OpenAI gave two generations of one specialized model the same skills, it improved older model performance by a lot, but newer versions gained less because the AI could already work out most of it on its own."

Note: Read as a comparison of versions of one model, not multiple independent model families.

```python
def check(ctx):
    return ctx.require('mollick', r'two generations of one specialized model the same skills, it improved older model performance by a lot, but newer versions gained less', note='Read as a comparison of versions of one model, not multiple independent model families.')
```

### PASS · e44-uber-internal-data (comparison, Shared Skills)
> Claim: Uber's biggest wins came from skills opening internal documents and data

Source ([primary-mollick-organizational-ai-gap](https://www.oneusefulthing.org/p/the-organizational-ai-gap)): "Uber's biggest wins came from skills that gave agents a way into internal documents and data."

```python
def check(ctx):
    return ctx.require('mollick', r'Uber.s biggest wins came from skills that gave agents a way into internal documents and data')
```

### PASS · e46-operator-replies (attribution, Workflow Handoffs)
> Claim: Operators replying on X echoed that gap on the ground

Source ([x-emollick](https://x.com/emollick/status/2127528579454107995)): "@tanvirakhter_ (0 likes): @emollick We hit this building an AI assistant inside a CRM."

Note: The replies describe operational examples in their own words; identities and outcomes are not independently verified.

```python
def check(ctx):
    q = ctx.find('emollick', r'We hit this building an AI assistant inside a CRM')
    if q and ctx.find('emollick', r'The same gap shows up on a factory floor'):
        return ctx.ok('emollick', q, 'The replies describe operational examples in their own words; identities and outcomes are not independently verified.')
    return ctx.need('emollick', q, 'Verify that the X replies describe the gap in operational settings.')
```

### PASS · e47-procurement-handoffs (attribution, Workflow Handoffs)
> Claim: In procurement, one purchase crosses budget owners, finance, legal, operations, and suppliers

Source ([x-emollick](https://x.com/emollick/status/2127528579454107995)): "One purchase touches the budget owner, finance, legal, operations and the supplier."

```python
def check(ctx):
    return ctx.require('emollick', r'One purchase touches the budget owner, finance, legal, operations and the supplier')
```

### PASS · e50-disruptive-quadrants (attribution, Organizational Agents)
> Claim: Mollick's disruptive quadrants hand whole workstreams to agent swarms or wire data into an organizational operating system

Source ([primary-mollick-organizational-ai-gap](https://www.oneusefulthing.org/p/the-organizational-ai-gap)): "The first change, the top right box in the chart, treats AI as an entity and hands it whole blocks of work. … Instead of adding an AI to a team, you commission a project from a team of agents, the way you might outsource it. … Here the AI is a tool again, but the tool is the organization's operating system. … Everything in the company is wired into a few very smart models."

```python
def check(ctx):
    return ctx.require('mollick', r'the top right box in the chart, treats AI as an entity and hands it whole blocks of work', r'you commission a project from a team of agents', r'Here the AI is a tool again, but the tool is the organization.s operating system', r'Everything in the company is wired into a few very smart models')
```

### PASS · e52-agent-count (number, Organizational Agents)
> Claim: twenty-five thousand agents

Source ([primary-mollick-organizational-ai-gap](https://www.oneusefulthing.org/p/the-organizational-ai-gap)): "In one project of mine, 25,000 agents coordinated with each other without any clear instructions."

```python
def check(ctx):
    return ctx.require('mollick', r'In one project of mine, 25,000 agents coordinated with each other')
```

### PASS · e53-agent-self-organization (attribution, Organizational Agents)
> Claim: twenty-five thousand agents organized themselves

Source ([primary-mollick-organizational-ai-gap](https://www.oneusefulthing.org/p/the-organizational-ai-gap)): "In one project of mine, 25,000 agents coordinated with each other without any clear instructions. … They built an org chart on their own, broke into teams, and wrote 2.5 million lines of code."

```python
def check(ctx):
    return ctx.require('mollick', r'In one project of mine, 25,000 agents coordinated with each other without any clear instructions', r'They built an org chart on their own, broke into teams')
```

### PASS · e54-code-line-count (number, Organizational Agents)
> Claim: wrote two and a half million lines of code

Source ([primary-mollick-organizational-ai-gap](https://www.oneusefulthing.org/p/the-organizational-ai-gap)): "They built an org chart on their own, broke into teams, and wrote 2.5 million lines of code."

```python
def check(ctx):
    return ctx.require('mollick', r'They built an org chart on their own, broke into teams, and wrote 2\.5 million lines of code')
```

### PASS · e58-muse-and-dots (attribution, Organizational Agents)
> Claim: Meta's Muse and OpenAI's dots

Source ([primary-mollick-organizational-ai-gap](https://www.oneusefulthing.org/p/the-organizational-ai-gap)): "You can see the beginnings of this in the personal agents that launched this fall, like Meta's Muse and OpenAI's dots: early ambient AI that watches your email and calendar, notices problems, and solves them without being asked."

```python
def check(ctx):
    return ctx.require('mollick', r'personal agents that launched this fall, like Meta.s Muse and OpenAI.s dots: early ambient AI')
```

### PASS · e61-five-or-six-reports (number, Organizational Agents)
> Claim: around five or six reports

Source ([primary-mollick-organizational-ai-gap](https://www.oneusefulthing.org/p/the-organizational-ai-gap)): "The theorists of the time concluded that nobody should supervise more than five or six people whose work interlocks, and we have been building hierarchies around numbers like that ever since, all the way to Amazon's "two-pizza" teams (small enough to be fed by two pizzas)."

Note: Five or six refers to the recommended upper limit for interlocking work.

```python
def check(ctx):
    return ctx.require('mollick', r'nobody should supervise more than five or six people whose work interlocks', note='Five or six refers to the recommended upper limit for interlocking work.')
```

### PASS · e64-anthropic-company-count (number, AI and Expansion)
> Claim: interviews at fifty-eight companies

Source ([primary-mollick-organizational-ai-gap](https://www.oneusefulthing.org/p/the-organizational-ai-gap)): "When Anthropic interviewed people at 58 companies, over half of the uses of AI they heard about paid off as more output."

```python
def check(ctx):
    return ctx.require('mollick', r'Anthropic interviewed people at 58 companies')
```

### PASS · e66-cutting-versus-expansion (comparison, AI and Expansion)
> Claim: cost-cutting is single-player while expansion requires multiplayer coordination

Source ([x-emollick](https://x.com/emollick/status/2127528579454107995)): "@nevespvasco (0 likes): The expansion versus automation point is the one I'd underline: cutting costs is a single player move, but doing more needs agents that know when and who to bring in, which is exactly the social knowledge you say models lack."

Note: The X reply paraphrases Mollick’s distinction between automation and expansion.

```python
def check(ctx):
    return ctx.require('emollick', r'cutting costs is a single player move, but doing more needs agents that know when and who to bring in', note='The X reply paraphrases Mollick’s distinction between automation and expansion.')
```

### PASS · e68-open-source-holiday-prototype (qualifier, Truss)
> Claim: Truss, an open-source prototype language built over Thanksgiving

Source ([x-btaylor](https://x.com/btaylor/status/2127403713572806907)): "@btaylor: In between meals and football games, I found time for a personal project this Thanksgiving - a programming language designed for agent-written software, named Truss https://t.co/n6rBBM1UB7."

Note: The repository separately identifies it as a prototype and lists the Apache-2.0 license.

```python
def check(ctx):
    q = ctx.find('btaylor2', r'I found time for a personal project this Thanksgiving - a programming language designed for agent-written software, named Truss')
    if q and ctx.find('btaylor', r'Truss is just a prototype') and ctx.find('btaylor', r'Apache-2\.0 license'):
        return ctx.ok('btaylor2', q, 'The repository separately identifies it as a prototype and lists the Apache-2.0 license.')
    return ctx.need('btaylor2', q, 'Verify the Thanksgiving project, prototype status, and open-source license.')
```

### PASS · e69-thanksgiving-build (qualifier, Truss)
> Claim: built over Thanksgiving

Source ([x-btaylor](https://x.com/btaylor/status/2127403713572806907)): "@btaylor: In between meals and football games, I found time for a personal project this Thanksgiving - a programming language designed for agent-written software, named Truss https://t.co/n6rBBM1UB7."

```python
def check(ctx):
    return ctx.require('btaylor2', r'I found time for a personal project this Thanksgiving - a programming language designed for agent-written software, named Truss')
```

### PASS · e70-authoring-convenience (attribution, Truss)
> Claim: Traditional languages optimize for human typing convenience

Source ([x-btaylor](https://x.com/btaylor/status/2127403713572806907)): "Traditional programming languages were designed for the ergonomics of human authors, effectively optimizing for the convenience of writing code."

```python
def check(ctx):
    return ctx.require('btaylor2', r'Traditional programming languages were designed for the ergonomics of human authors, effectively optimizing for the convenience of writing code')
```

### PASS · e72-rust-humans-versus-ai (comparison, Truss)
> Claim: harder for humans yet great for AI

Source ([x-btaylor](https://x.com/btaylor/status/2127403713572806907)): "Popular programming languages like Rust are a small step in this direction, providing compile-time memory safety - making Rust code a bit harder to write for humans, but a fantastic language target for AI."

```python
def check(ctx):
    return ctx.require('btaylor2', r'making Rust code a bit harder to write for humans, but a fantastic language target for AI')
```

### PASS · e73-truss-verification-shift (comparison, Truss)
> Claim: Truss pushes further, assuming agents write the code while humans inspect contracts

Source ([primary-btaylor-truss-agent-language](https://github.com/finiteloop/truss)): "Truss takes this idea a few steps further, formally verifying behaviors well beyond memory management. … Truss, in contrast, assumes code is no longer written by hand, but instead written by AI agents. … Optimize for human verification … The atomic unit of a Truss package is a contract."

Note: These are design goals, not evidence of actual human review practices.

```python
def check(ctx):
    return ctx.require('btaylor', r'Truss takes this idea a few steps further, formally verifying behaviors well beyond memory management', r'Truss, in contrast, assumes code is no longer written by hand, but instead written by AI agents', r'Optimize for human verification', r'The atomic unit of a Truss package is a contract', note='These are design goals, not evidence of actual human review practices.')
```

### PASS · e74-agent-author-human-review (qualifier, Truss)
> Claim: assuming agents write the code while humans inspect contracts

Source ([primary-btaylor-truss-agent-language](https://github.com/finiteloop/truss)): "Truss, in contrast, assumes code is no longer written by hand, but instead written by AI agents. … Optimize for human verification … A contract specifies data structures and functions along with their formally verified behaviors, including what they return, what memory they can access, and what state they can change."

Note: Human inspection is a design emphasis, not a mandatory workflow demonstrated by the README.

```python
def check(ctx):
    return ctx.require('btaylor', r'Truss, in contrast, assumes code is no longer written by hand, but instead written by AI agents', r'Optimize for human verification', r'A contract specifies data structures and functions along with their formally verified behaviors', note='Human inspection is a design emphasis, not a mandatory workflow demonstrated by the README.')
```

### PASS · e76-provider-proof-file (attribution, Truss)
> Claim: Implementations generate an accompanying proof file verifying conformance

Source ([primary-btaylor-truss-agent-language](https://github.com/finiteloop/truss)): "Each provider must provably satisfy all the claims in the contract, and each provider provides evidence of their conformance in the form of a proof alongside the implementation source code. … To generate the proof, we run this command in the provider directory, which emits the package.proof file:"

```python
def check(ctx):
    return ctx.require('btaylor', r'each provider provides evidence of their conformance in the form of a proof alongside the implementation source code', r'To generate the proof, we run this command in the provider directory, which emits the package\.proof file')
```

### PASS · e79-standard-library-examples (attribution, Truss)
> Claim: Standard library examples cover sorting tables without losing any key's payload, streaming hashes matching single-pass checks across any split, and ZIP extraction reporting exact confirmed counts on mid-stream failures

Source ([primary-btaylor-truss-agent-language](https://github.com/finiteloop/truss)): "Sort - Sort a table by one column and every key keeps its original payload, even when keys repeat. … SHA-256 - The streaming contract proves that the digest covers exactly the bytes accepted, in order, however you split them across calls. … CRC-32 - A proof using the shipping checksum loop shows that any split of the same bytes, including empty chunks, gives the same checksum as one pass. … ZIP extraction - If extraction fails halfway through, the reported file and byte counts cover exactly the prefix whose publication was confirmed."

Note: The README explicitly uses the one-pass comparison for CRC-32 and describes the streaming SHA-256 guarantee in terms of the accepted bytes.

```python
def check(ctx):
    return ctx.require('btaylor', r'Sort a table by one column and every key keeps its original payload, even when keys repeat', r'The streaming contract proves that the digest covers exactly the bytes accepted, in order, however you split them across calls', r'any split of the same bytes, including empty chunks, gives the same checksum as one pass', r'If extraction fails halfway through, the reported file and byte counts cover exactly the prefix whose publication was confirmed', note='The README explicitly uses the one-pass comparison for CRC-32 and describes the streaming SHA-256 guarantee in terms of the accepted bytes.')
```

### PASS · e80-sort-payload (qualifier, Truss)
> Claim: sorting tables without losing any key's payload

Source ([primary-btaylor-truss-agent-language](https://github.com/finiteloop/truss)): "Sort - Sort a table by one column and every key keeps its original payload, even when keys repeat."

```python
def check(ctx):
    return ctx.require('btaylor', r'Sort a table by one column and every key keeps its original payload, even when keys repeat')
```

### PASS · e82-zip-confirmed-prefix (qualifier, Truss)
> Claim: ZIP extraction reporting exact confirmed counts on mid-stream failures

Source ([primary-btaylor-truss-agent-language](https://github.com/finiteloop/truss)): "ZIP extraction - If extraction fails halfway through, the reported file and byte counts cover exactly the prefix whose publication was confirmed."

```python
def check(ctx):
    return ctx.require('btaylor', r'If extraction fails halfway through, the reported file and byte counts cover exactly the prefix whose publication was confirmed')
```

### PASS · e83-taylor-prototype-framing (attribution, Truss)
> Claim: Taylor frames Truss strictly as an early conversation starter

Source ([x-btaylor](https://x.com/btaylor/status/2127403713572806907)): "Truss is just a prototype, but I was hoping to start a conversation about the platforms we need to design to achieve that vision."

Note: Taylor frames the project as a prototype and its publication as an invitation to discuss design.

```python
def check(ctx):
    return ctx.require('btaylor2', r'Truss is just a prototype, but I was hoping to start a conversation about the platforms we need to design to achieve that vision', note='Taylor frames the project as a prototype and its publication as an invitation to discuss design.')
```

### PASS · e84-conversation-starter (qualifier, Truss)
> Claim: strictly as an early conversation starter

Source ([x-btaylor](https://x.com/btaylor/status/2127403713572806907)): "Truss is just a prototype, but I was hoping to start a conversation about the platforms we need to design to achieve that vision."

```python
def check(ctx):
    return ctx.require('btaylor2', r'Truss is just a prototype, but I was hoping to start a conversation')
```

### PASS · e87-training-on-human-repos (attribution, Truss)
> Claim: models trained on human repositories

Source ([x-btaylor](https://x.com/btaylor/status/2127403713572806907)): "@fraskey007 (0 likes): @btaylor The catch is models learned to code from human-written repos, so human ergonomics are baked into the weights."

Note: This is a commenter’s assertion, not an independent description of the training data.

```python
def check(ctx):
    return ctx.require('btaylor2', r'models learned to code from human-written repos, so human ergonomics are baked into the weights', note='This is a commenter’s assertion, not an independent description of the training data.')
```

### PASS · e88-possible-fine-tuning (qualifier, Truss)
> Claim: agents may need fine-tuning to write Truss reliably from documentation alone

Source ([x-btaylor](https://x.com/btaylor/status/2127403713572806907)): "Curious whether Truss looks familiar enough that an agent can pick it up from the README alone, or whether it needs fine-tuning first."

Note: The reply raises this as an open possibility, not a measured reliability result.

```python
def check(ctx):
    return ctx.require('btaylor2', r'Curious whether Truss looks familiar enough that an agent can pick it up from the README alone, or whether it needs fine-tuning first', note='The reply raises this as an open possibility, not a measured reliability result.')
```

### PASS · e90-verified-bug (qualifier, Truss)
> Claim: write a subtly wrong specification, and the agent builds a verified bug

Source ([x-btaylor](https://x.com/btaylor/status/2127403713572806907)): "A subtly wrong spec gives you a verified bug."

Note: This is the commenter’s warning about a proof establishing conformance to the specification, not correctness of the specification.

```python
def check(ctx):
    return ctx.require('btaylor2', r'A subtly wrong spec gives you a verified bug', note='This is the commenter’s warning about a proof establishing conformance to the specification, not correctness of the specification.')
```

### PASS · oe3-truss-prototype (objection, Truss)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-01/audit/sources/2026-12-01/scan-framing.txt)): "framing (GitHub (finiteloop/truss)): Author-published open-source prototype README and repository (Apache-2.0); design claims and compiler verification model are author-reported, not independently benchmarked."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Author-published open-source prototype README and repository')
    if not ctx.art_has(r'\b(?:Truss[^.!?]{0,80}\bprototype|prototype[^.!?]{0,80}\bTruss|Taylor.s (?:early |open-source )?prototype)\b'):
        return ctx.fail('framing', q, 'Identify Truss as a prototype.')
    return ctx.ok('framing', q)
```

## takeaways

### FAIL · ot2-mollick-not-independent-audit (objection, AI in multiplayer firms)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-01/audit/sources/2026-12-01/scan-framing.txt)): "framing (One Useful Thing): Author-reported executive observations and synthesis; cites Google and Stanford studies, not an independent empirical audit."

Note: Make clear that the essay is a synthesis, not an independent empirical audit.

```python
def check(ctx):
    q = ctx.find('framing', r'Author-reported executive observations and synthesis; cites Google and Stanford studies, not an independent empirical audit')
    if not ctx.art_has(r'\b(?:not an independent (?:empirical )?(?:audit|study)|not independently (?:audited|verified|measured)|(?:essay|synthesis) (?:rather than|not) (?:an? )?(?:independent study|independent audit|original empirical study))\b'):
        return ctx.fail('framing', q, 'Make clear that the essay is a synthesis, not an independent empirical audit.')
    return ctx.ok('framing', q)
```

### FAIL · ot4-truss-author-reported (objection, Truss)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-01/audit/sources/2026-12-01/scan-framing.txt)): "framing (GitHub (finiteloop/truss)): Author-published open-source prototype README and repository (Apache-2.0); design claims and compiler verification model are author-reported, not independently benchmarked."

Note: Attribute the design and verification claims to Taylor or his project documentation.

```python
def check(ctx):
    q = ctx.find('framing', r'design claims and compiler verification model are author-reported')
    if not ctx.art_has(r'\b(?:according to (?:Taylor|(?:the |Truss.s |Taylor.s )?README)|Taylor (?:says|reports|describes|claims) [^.!?]{0,100}\b(?:proof|compiler|verif\w*|contract)\w*|author[ -](?:reported|published)|(?:the |Truss.s |Taylor.s )?README (?:says|reports|describes))\b'):
        return ctx.fail('framing', q, 'Attribute the design and verification claims to Taylor or his project documentation.')
    return ctx.ok('framing', q)
```

### FAIL · ot5-truss-no-independent-benchmark (objection, Truss)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-01/audit/sources/2026-12-01/scan-framing.txt)): "framing (GitHub (finiteloop/truss)): Author-published open-source prototype README and repository (Apache-2.0); design claims and compiler verification model are author-reported, not independently benchmarked."

Note: Carry the lack of independent benchmarks for Truss’s author-reported claims.

```python
def check(ctx):
    q = ctx.find('framing', r'design claims and compiler verification model are author-reported, not independently benchmarked')
    if not ctx.art_has(r'\b(?:not independently benchmarked|no independent benchmarks?|without independent benchmark(?:s|ing)?|hasn.t been independently benchmarked|independent benchmarks? (?:are|is) (?:missing|not available))\b'):
        return ctx.fail('framing', q, 'Carry the lack of independent benchmarks for Truss’s author-reported claims.')
    return ctx.ok('framing', q)
```

### FAIL · t05-social-norms-scope (attribution, AI in multiplayer firms)
> Claim: AI teammates missed workplace social norms across more than twenty teams

Source ([primary-mollick-organizational-ai-gap](https://www.oneusefulthing.org/p/the-organizational-ai-gap)): "These issues were made clear in a study by researchers at Google, who placed an AI teammate on more than 20 real teams for five months."

Note: More than 20 is the deployment count, not a count of teams where social-norm failures were observed.

```python
def check(ctx):
    q = ctx.find('mollick', r'placed an AI teammate on more than 20 real teams for five months')
    if q:
        return ctx.fail('mollick', q, 'More than 20 is the deployment count, not a count of teams where social-norm failures were observed.')
    return ctx.need('mollick', None, 'Verify the team count and the scope of the reported failures.')
```

### FAIL · t07-stanford-led (attribution, AI in multiplayer firms)
> Claim: a Stanford-led benchmark

Source ([primary-mollick-organizational-ai-gap](https://www.oneusefulthing.org/p/the-organizational-ai-gap)): "A new benchmark from researchers at Stanford and elsewhere found when a teammate pushed hard for their own interests, the AI would often give them what they wanted at the expense of the team."

Note: Stanford participation is stated; Stanford leadership is not.

```python
def check(ctx):
    q = ctx.find('mollick', r'A new benchmark from researchers at Stanford and elsewhere')
    if q:
        return ctx.fail('mollick', q, 'Stanford participation is stated; Stanford leadership is not.')
    return ctx.need('mollick', None, 'Verify the benchmark’s lead institution.')
```

### NEEDS-HUMAN · t17-developer-concerns (attribution, Truss)
> Claim: developers noted models may need fine-tuning and flawed contracts still yield verified bugs

Source ([x-btaylor](https://x.com/btaylor/status/2127403713572806907)): "Curious whether Truss looks familiar enough that an agent can pick it up from the README alone, or whether it needs fine-tuning first."

Note: Both concerns appear in replies; the snapshot does not verify the commenters’ professional attribution as developers.

```python
def check(ctx):
    q = ctx.find('btaylor2', r'Curious whether Truss looks familiar enough that an agent can pick it up from the README alone, or whether it needs fine-tuning first')
    if q and ctx.find('btaylor2', r'A subtly wrong spec gives you a verified bug'):
        return ctx.need('btaylor2', q, 'Both concerns appear in replies; the snapshot does not verify the commenters’ professional attribution as developers.')
    return ctx.need('btaylor2', q, 'Verify both concerns and the attribution.')
```

### PASS · ot1-mollick-author-synthesis (objection, AI in multiplayer firms)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-01/audit/sources/2026-12-01/scan-framing.txt)): "framing (One Useful Thing): Author-reported executive observations and synthesis; cites Google and Stanford studies, not an independent empirical audit."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Author-reported executive observations and synthesis; cites Google and Stanford studies')
    if not ctx.art_has(r'\b(?:Mollick (?:argues|writes|says|summari[sz]es|synthesi[sz]es|cites)|Mollick.s (?:essay|synthesis|account)|author[ -]reported (?:observations|synthesis))\b'):
        return ctx.fail('framing', q, 'Present the organizational thesis and study summary as Mollick’s synthesis, not direct reporting of a new study.')
    return ctx.ok('framing', q)
```

### PASS · ot3-truss-prototype (objection, Truss)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-01/audit/sources/2026-12-01/scan-framing.txt)): "framing (GitHub (finiteloop/truss)): Author-published open-source prototype README and repository (Apache-2.0); design claims and compiler verification model are author-reported, not independently benchmarked."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Author-published open-source prototype README and repository')
    if not ctx.art_has(r'\b(?:Truss[^.!?]{0,80}\bprototype|prototype[^.!?]{0,80}\bTruss|Taylor.s (?:early |open-source )?prototype)\b'):
        return ctx.fail('framing', q, 'Identify Truss as a prototype.')
    return ctx.ok('framing', q)
```

### PASS · t01-mollick-thesis (attribution, AI in multiplayer firms)
> Claim: Ethan Mollick argues AI remains a single-player tool inside multiplayer firms

Source ([x-emollick](https://x.com/emollick/status/2127528579454107995)): "@emollick: I wrote about the biggest gap in using AI in firms: it is primarily a single-player experience in a world of organizations that are built around groups of people working together."

```python
def check(ctx):
    return ctx.require('emollick', r'I wrote about the biggest gap in using AI in firms: it is primarily a single-player experience in a world of organizations that are built around groups of people working together')
```

### PASS · t02-single-versus-multiplayer (comparison, AI in multiplayer firms)
> Claim: a single-player tool inside multiplayer firms

Source ([primary-mollick-organizational-ai-gap](https://www.oneusefulthing.org/p/the-organizational-ai-gap)): "A large part of the reason is that AI is still a single-player technology: the AI labs have built insanely capable systems where one person works with one AI, or directs many agents. … Organizations do not work that way; their whole point is to be more than the sum of their parts."

```python
def check(ctx):
    return ctx.require('mollick', r'AI is still a single-player technology', r'Organizations do not work that way; their whole point is to be more than the sum of their parts')
```

### PASS · t03-cited-google-study (attribution, AI in multiplayer firms)
> Claim: citing a five-month Google study

Source ([primary-mollick-organizational-ai-gap](https://www.oneusefulthing.org/p/the-organizational-ai-gap)): "These issues were made clear in a study by researchers at Google, who placed an AI teammate on more than 20 real teams for five months."

```python
def check(ctx):
    return ctx.require('mollick', r'a study by researchers at Google, who placed an AI teammate on more than 20 real teams for five months')
```

### PASS · t04-five-months (number, AI in multiplayer firms)
> Claim: five-month

Source ([primary-mollick-organizational-ai-gap](https://www.oneusefulthing.org/p/the-organizational-ai-gap)): "These issues were made clear in a study by researchers at Google, who placed an AI teammate on more than 20 real teams for five months."

```python
def check(ctx):
    return ctx.require('mollick', r'placed an AI teammate on more than 20 real teams for five months')
```

### PASS · t06-more-than-twenty (number, AI in multiplayer firms)
> Claim: more than twenty teams

Source ([primary-mollick-organizational-ai-gap](https://www.oneusefulthing.org/p/the-organizational-ai-gap)): "These issues were made clear in a study by researchers at Google, who placed an AI teammate on more than 20 real teams for five months."

Note: This verifies the study’s deployment count, not a count of teams with failures.

```python
def check(ctx):
    return ctx.require('mollick', r'placed an AI teammate on more than 20 real teams', note='This verifies the study’s deployment count, not a count of teams with failures.')
```

### PASS · t08-pressure-and-yielding (attribution, AI in multiplayer firms)
> Claim: agents yielded to teammates pushing for their own interests at the team's expense

Source ([primary-mollick-organizational-ai-gap](https://www.oneusefulthing.org/p/the-organizational-ai-gap)): "A new benchmark from researchers at Stanford and elsewhere found when a teammate pushed hard for their own interests, the AI would often give them what they wanted at the expense of the team."

Note: Supports that yielding occurred under pressure, not that it always happened.

```python
def check(ctx):
    return ctx.require('mollick', r'when a teammate pushed hard for their own interests, the AI would often give them what they wanted at the expense of the team', note='Supports that yielding occurred under pressure, not that it always happened.')
```

### PASS · t09-team-expense (qualifier, AI in multiplayer firms)
> Claim: at the team's expense

Source ([primary-mollick-organizational-ai-gap](https://www.oneusefulthing.org/p/the-organizational-ai-gap)): "A new benchmark from researchers at Stanford and elsewhere found when a teammate pushed hard for their own interests, the AI would often give them what they wanted at the expense of the team."

```python
def check(ctx):
    return ctx.require('mollick', r'the AI would often give them what they wanted at the expense of the team')
```

### PASS · t10-expansion-interview-scope (attribution, AI in multiplayer firms)
> Claim: Anthropic interviews across fifty-eight companies linked over half of AI uses to expansion

Source ([primary-mollick-organizational-ai-gap](https://www.oneusefulthing.org/p/the-organizational-ai-gap)): "When Anthropic interviewed people at 58 companies, over half of the uses of AI they heard about paid off as more output."

Note: The interviews link more output to over half of the uses reported in those interviews; they do not estimate all AI use.

```python
def check(ctx):
    return ctx.require('mollick', r'When Anthropic interviewed people at 58 companies, over half of the uses of AI they heard about paid off as more output', note='The interviews link more output to over half of the uses reported in those interviews; they do not estimate all AI use.')
```

### PASS · t11-company-count (number, AI in multiplayer firms)
> Claim: fifty-eight companies

Source ([primary-mollick-organizational-ai-gap](https://www.oneusefulthing.org/p/the-organizational-ai-gap)): "When Anthropic interviewed people at 58 companies, over half of the uses of AI they heard about paid off as more output."

```python
def check(ctx):
    return ctx.require('mollick', r'Anthropic interviewed people at 58 companies')
```

### PASS · t12-over-half-denominator (number, AI in multiplayer firms)
> Claim: over half of AI uses

Source ([primary-mollick-organizational-ai-gap](https://www.oneusefulthing.org/p/the-organizational-ai-gap)): "When Anthropic interviewed people at 58 companies, over half of the uses of AI they heard about paid off as more output."

Note: The figure is scoped by the takeaway’s Anthropic interviews, not a population estimate.

```python
def check(ctx):
    return ctx.require('mollick', r'over half of the uses of AI they heard about paid off as more output', note='The figure is scoped by the takeaway’s Anthropic interviews, not a population estimate.')
```

### PASS · t13-taylor-publication (attribution, Truss)
> Claim: Bret Taylor released Truss

Source ([x-btaylor](https://x.com/btaylor/status/2127403713572806907)): "@btaylor: In between meals and football games, I found time for a personal project this Thanksgiving - a programming language designed for agent-written software, named Truss https://t.co/n6rBBM1UB7."

Note: Taylor publicly shared the prototype; this does not imply a production release.

```python
def check(ctx):
    return ctx.require('btaylor2', r'@btaylor: In between meals and football games, I found time for a personal project this Thanksgiving - a programming language designed for agent-written software, named Truss\s+https://t\.co/', note='Taylor publicly shared the prototype; this does not imply a production release.')
```

### PASS · t14-open-source-prototype (qualifier, Truss)
> Claim: early open-source prototype language

Source ([primary-btaylor-truss-agent-language](https://github.com/finiteloop/truss)): "Truss is a programming language optimized for agent-written software. … Truss is just a prototype, but I was hoping to start a conversation about the platforms we need to design to achieve that vision. … Apache-2.0 license"

```python
def check(ctx):
    return ctx.require('btaylor', r'Truss is a programming language optimized for agent-written software', r'Truss is just a prototype', r'Apache-2\.0 license')
```

### PASS · t15-agents-not-human-writers (comparison, Truss)
> Claim: built for AI agents rather than human writers

Source ([primary-btaylor-truss-agent-language](https://github.com/finiteloop/truss)): "Traditional programming languages were designed for the ergonomics of human authors, effectively optimizing for the convenience of writing code. … Truss, in contrast, assumes code is no longer written by hand, but instead written by AI agents."

```python
def check(ctx):
    return ctx.require('btaylor', r'Traditional programming languages were designed for the ergonomics of human authors', r'Truss, in contrast, assumes code is no longer written by hand, but instead written by AI agents')
```

### PASS · t16-upfront-token-tradeoff (comparison, Truss)
> Claim: trading extra upfront tokens for formal contracts and proof files

Source ([primary-btaylor-truss-agent-language](https://github.com/finiteloop/truss)): "A contract specifies data structures and functions along with their formally verified behaviors, including what they return, what memory they can access, and what state they can change. … This approach enables formal verification to scale with large code bases, pushing the majority of the work of formal verification to package authors; when you publish a package, you spend as many tokens generating proofs as you do writing the code, and the programs depending on your package don't need to recreate your efforts. … To generate the proof, we run this command in the provider directory, which emits the package.proof file:"

```python
def check(ctx):
    return ctx.require('btaylor', r'A contract specifies data structures and functions along with their formally verified behaviors', r'when you publish a package, you spend as many tokens generating proofs as you do writing the code', r'To generate the proof, we run this command in the provider directory, which emits the package\.proof file')
```

### PASS · t18-fine-tuning-possibility (qualifier, Truss)
> Claim: models may need fine-tuning

Source ([x-btaylor](https://x.com/btaylor/status/2127403713572806907)): "Curious whether Truss looks familiar enough that an agent can pick it up from the README alone, or whether it needs fine-tuning first."

```python
def check(ctx):
    return ctx.require('btaylor2', r'Curious whether Truss looks familiar enough that an agent can pick it up from the README alone, or whether it needs fine-tuning first')
```

### PASS · t19-flawed-contracts (qualifier, Truss)
> Claim: flawed contracts still yield verified bugs

Source ([x-btaylor](https://x.com/btaylor/status/2127403713572806907)): "A subtly wrong spec gives you a verified bug."

Note: A passing proof can verify conformance to a flawed contract; it does not establish that the contract captures the intended behavior.

```python
def check(ctx):
    return ctx.require('btaylor2', r'A subtly wrong spec gives you a verified bug', note='A passing proof can verify conformance to a flawed contract; it does not establish that the contract captures the intended behavior.')
```

### PASS · tc01-citation (citation, takeaway 1)

Note: Takeaway 1 cites https://www.oneusefulthing.org/p/the-organizational-ai-gap, which is listed in the episode sources.json.

```python
def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 1 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 1 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))
```

### PASS · tc02-citation (citation, takeaway 2)

Note: Takeaway 2 cites https://github.com/finiteloop/truss, which is listed in the episode sources.json.

```python
def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 2 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 2 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))
```
