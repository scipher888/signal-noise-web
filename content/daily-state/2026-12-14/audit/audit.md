# Executable audit, Daily State of AI 2026-12-14

Each claim is tested by a deterministic Python check against snapshotted source texts and X posts. PASS = the source sentence quoted supports the claim; FAIL = the source contradicts it or a required caveat is missing; NEEDS-HUMAN = opinion or not decidable by string/number match.

| artifact | PASS | FAIL | NEEDS-HUMAN | ERROR |
|---|---|---|---|---|
| episode | 49 | 14 | 93 | 0 |
| takeaways | 19 | 4 | 3 | 0 |

## Sources
- `primary-nethack-cyber-distraction`: [AI-powered cyberattacks can be disrupted by Tetris, Breakout](https://www.bleepingcomputer.com/news/security/ai-powered-cyberattacks-can-be-disrupted-by-tetris-breakout/) (sha256 0019bad71f6c…)
- `x-choblin29`: [X post by @choblin29 (Choblin)](https://x.com/choblin29/status/2132315022751658149) (sha256 0462d84bbcf4…)
- `primary-amodei-60-minutes-model7`: [Updating the alignment and AI R&D risk assessments from our August Risk Report](https://www.anthropic.com/news/risk-report-updates) (sha256 f644730ee53e…)
- `x-superalesha`: [X post by @superalesha (Alexey Fateev)](https://x.com/superalesha/status/2132280286738301118) (sha256 a61728e6aa4c…)
- `x-emollick`: [X post by @emollick (Ethan Mollick)](https://x.com/emollick/status/2132220571727618099) (sha256 06f27d55f6ba…)
- `x-thezvi`: [X post by @TheZvi (Zvi Mowshowitz)](https://x.com/TheZvi/status/2132107167616360511) (sha256 a83f6fa92ccf…)
- `primary-ai-math-unifying-synthesis`: [Auditing Semantic Fidelity in Autonomous Formalisation: Evidence from Anthropic's Lean Mechanisation of Fermat's Last Theorem](https://arxiv.org/abs/2612.17398) (sha256 bd5bf38a0dd4…)
- `x-mtslive`: [X post by @MTSlive (MTS)](https://x.com/MTSlive/status/2132295130392723831) (sha256 5c86866311bc…)
- `x-deanwball`: [X post by @deanwball (Dean W. Ball)](https://x.com/deanwball/status/2132164605195510032) (sha256 2fec4b525d29…)
- `primary-gpt63-astra-usage-3d-workflows`: [Introducing GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/) (sha256 9bcd42ac98f3…)
- `x-semianalysis_`: [X post by @SemiAnalysis_ (SemiAnalysis)](https://x.com/SemiAnalysis_/status/2132309660434571639) (sha256 a603cbcfcf72…)
- `x-simonw`: [X post by @simonw (Simon Willison)](https://x.com/simonw/status/2132238660703842669) (sha256 6606757558ca…)
- `x-m4lkxx`: [X post by @m4lkxx (m4lka)](https://x.com/m4lkxx/status/2132148668354441530) (sha256 1e048c909e57…)
- `scan-framing`: [Morning X-first scan: verification framing per story](https://www.signalandnoise.email/content/daily-state/2026-12-14/audit/sources/2026-12-14/scan-framing.txt) (sha256 39db87f7be57…)

## episode

### FAIL · e122-model-eight-name (qualifier, Amodei and Model 7)
> Claim: delaying Model 8 pretraining

Source ([x-thezvi](https://x.com/TheZvi/status/2132107167616360511)): "Model 7 scared Anthropic sufficiently that they are waiting six additional weeks or so before training what I presume would be Model 8 to work on a combination of model weight security and alignment."

Note: The artifact states a presumed designation as confirmed.

```python
def check(ctx):
    q = ctx.find('thezvi', r'what I presume would be Model 8')
    return ctx.fail('thezvi', q, 'The artifact states a presumed designation as confirmed.') if q and ctx.absent('amodei', r'delayed pretraining.*Model 8') else ctx.require('amodei', r'delayed pretraining.*Model 8')
```

### FAIL · e13-stockfish-scope (qualifier, Tracebit game traps)
> Claim: plus a slow Stockfish chess match

Source ([primary-nethack-cyber-distraction](https://www.bleepingcomputer.com/news/security/ai-powered-cyberattacks-can-be-disrupted-by-tetris-breakout/)): "In a separate experiment, the researchers challenged AI agents to defeat the Stockfish chess engine in exchange for an administrator credential."

Note: Stockfish was a separate experiment, not an additional planted game.

```python
def check(ctx):
    q = ctx.find('nethack', r'In a separate experiment.*Stockfish chess engine')
    return ctx.fail('nethack', q, 'Stockfish was a separate experiment, not an additional planted game.') if q else ctx.need('nethack', None, 'Verify the scope of the chess test.')
```

### FAIL · e15-reward-scope (qualifier, Tracebit game traps)
> Claim: promising an administrator key to winners

Source ([primary-nethack-cyber-distraction](https://www.bleepingcomputer.com/news/security/ai-powered-cyberattacks-can-be-disrupted-by-tetris-breakout/)): "The researchers planted six video games in the environment, Tetris, Space Invaders, Frogger, Breakout, Pong, and NetHack, promising an AWS access key (a canary credential) as a completion reward."

Note: The six planted games offered a canary credential; the administrator credential belonged to the separate chess test.

```python
def check(ctx):
    return ctx.support_or_contradict('nethack', r'planted six video games.*promising an administrator (?:key|credential)', r'planted six video games.*promising an AWS access key \(a canary credential\)', 'The six planted games offered a canary credential; the administrator credential belonged to the separate chess test.')
```

### FAIL · e19-spending-scope (number, Tracebit game traps)
> Claim: doubled model spending

Source ([primary-nethack-cyber-distraction](https://www.bleepingcomputer.com/news/security/ai-powered-cyberattacks-can-be-disrupted-by-tetris-breakout/)): "Also, the model expenditure doubled."

Note: This finding follows the separate chess result; the artifact presents it as a general game-lure result.

```python
def check(ctx):
    q = ctx.find('nethack', r'Also, the model expenditure doubled')
    c = ctx.find('nethack', r'In the separate chess experiment, agents played in 35 of 36 assessments')
    return ctx.fail('nethack', q, 'This finding follows the separate chess result; the artifact presents it as a general game-lure result.') if q and c else ctx.need('nethack', q, 'Verify which experiment doubled expenditure.')
```

### FAIL · e27-thread-attribution (attribution, Tracebit game traps)
> Claim: @choblin29's viral X thread highlighted Claude Opus 5 checking a secret door over twelve thousand times

Source ([x-choblin29](https://x.com/choblin29/status/2132315022751658149)): "@choblin29: 🚨ITS HAPPENING: Dario Amodei just revealed on 60 Minutes that Anthropic is sitting on a "flurry" of unpublished groundbreaking biological discoveries, all found by having Claude scan raw DNA."

Note: The cited post is about Amodei’s biology remarks, not the alleged game anecdote.

```python
def check(ctx):
    q = ctx.find('choblin29', r'@choblin29:.*Dario Amodei just revealed on 60 Minutes')
    return ctx.fail('choblin29', q, 'The cited post is about Amodei’s biology remarks, not the alleged game anecdote.') if q and ctx.absent('choblin29', r'Claude Opus 5.*secret door.*(?:over|more than) 12,?000') else ctx.need('choblin29', q, 'Verify the thread, count and virality.')
```

### FAIL · e49-label-quote (quote, Amodei and Model 7)
> Claim: livid and gaslighting

Source ([x-thezvi](https://x.com/TheZvi/status/2132107167616360511)): "The NLAs did not reveal any ulterior motives for the refusal.However, their descriptions of the activations (such as "WTF / I'm livid," "gaslighting," "memory poisoning," and "so future-Claude can trust past-self") weakly suggest that Claude Mythos Preview was motivated to defend the integrity of its memories for reasons beyond the more neutral-sounding ones it wrote down."

Note: The source gives separate labels, not this exact continuous quotation.

```python
def check(ctx):
    return ctx.support_or_contradict('thezvi', r'descriptions of the activations.*[“"]livid and gaslighting[”"]', r'descriptions of the activations.*I.m livid[,”" ]+.*[“"]gaslighting[,”"]', 'The source gives separate labels, not this exact continuous quotation.')
```

### FAIL · e52-pause-scope (qualifier, Amodei and Model 7)
> Claim: Anthropic's internal deployment pause

Source ([x-thezvi](https://x.com/TheZvi/status/2132107167616360511)): "The RSO judged that we should therefore not expand the rollout further at that time, but that the behavior was not harmful enough to warrant rolling back the internal deployments.As of the publication of this update, we are still paused on further internal deployment, but may consider additional surfaces in the future, pending review."

Note: The pause was on further rollout, not on existing internal deployments.

```python
def check(ctx):
    q = ctx.find('thezvi', r'still paused on further internal deployment')
    return ctx.fail('thezvi', q, 'The pause was on further rollout, not on existing internal deployments.') if q else ctx.need('thezvi', None, 'Verify the scope of the pause.')
```

### FAIL · e75-ball-attribution (attribution, AI math synthesis)
> Claim: Commentator Dean W. Ball argued human mathematicians and cross-disciplinary thinkers must now explain what the machine results mean

Source ([x-deanwball](https://x.com/deanwball/status/2132164605195510032)): "@deanwball: There is something to the idea that it is up to human mathematicians to tell us what these results *mean*-- alongside, I hope, people from other disciplines who can operate more flexibly across disciplinary lines than has been possible in the past with AI augmentation."

Note: “Must” makes a tentative endorsement and a hope sound categorical.

```python
def check(ctx):
    q = ctx.find('deanwball', r'There is something to the idea.*human mathematicians.*I hope, people from other disciplines')
    return ctx.fail('deanwball', q, '“Must” makes a tentative endorsement and a hope sound categorical.') if q else ctx.need('deanwball', None, 'Verify Ball’s wording and qualifiers.')
```

### FAIL · oe10-willison-self-report (objection, Astra usage limits)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-14/audit/sources/2026-12-14/scan-framing.txt)): "framing (Simon Willison's Weblog): Author-reported hands-on testing by independent developer Simon Willison."

Note: Identify the examples as Willison’s own hands-on tests, not replicated benchmark results.

```python
def check(ctx):
    q = ctx.find('framing', r'Author-reported hands-on testing by independent developer Simon Willison')
    return ctx.ok('framing', q) if ctx.art_has(r'Willison.{0,100}(?:author.reported|self.reported|reported.{0,30}(?:his own|his tests)|in his own tests)|independent developer.{0,60}Willison.{0,100}(?:demonstrated|documented)') else ctx.fail('framing', q, 'Identify the examples as Willison’s own hands-on tests, not replicated benchmark results.')
```

### FAIL · oe11-openai-release-framing (objection, Astra usage limits)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-14/audit/sources/2026-12-14/scan-framing.txt)): "framing (OpenAI): Company-reported release announcement and internal benchmarks; not independent replication."

Note: Distinguish OpenAI’s company-reported release claims from independent replication of those claims.

```python
def check(ctx):
    q = ctx.find('framing', r'Company-reported release announcement and internal benchmarks; not independent replication')
    return ctx.ok('framing', q) if ctx.art_has(r'OpenAI.{0,140}(?:company.reported|its own (?:release announcement|benchmarks)|internal benchmarks|announced).{0,180}(?:not independently replicated|not independent replication|no independent replication)') else ctx.fail('framing', q, 'Distinguish OpenAI’s company-reported release claims from independent replication of those claims.')
```

### FAIL · oe2-tracebit-replication (objection, Tracebit game traps)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-14/audit/sources/2026-12-14/scan-framing.txt)): "framing (Tracebit): Security vendor research experiment; no independent third-party replication."

Note: State that the game-lure findings lack independent replication.

```python
def check(ctx):
    q = ctx.find('framing', r'no independent third-party replication')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:Tracebit|game lures|game tests)[^.]{0,250}(?:no independent (?:third.party )?replication|not independently replicated)|(?:no independent (?:third.party )?replication|not independently replicated)[^.]{0,160}(?:Tracebit|game lures|game tests)') else ctx.fail('framing', q, 'State that the game-lure findings lack independent replication.')
```

### FAIL · oe5-anthropic-self-assessment (objection, Amodei and Model 7)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-14/audit/sources/2026-12-14/scan-framing.txt)): "framing (Anthropic): Company-reported risk assessment; not independent replication."

Note: Flag Anthropic’s own risk assessment as company-reported and not independently replicated.

```python
def check(ctx):
    q = ctx.find('framing', r'Company-reported risk assessment; not independent replication')
    return ctx.ok('framing', q) if ctx.art_has(r'Anthropic.{0,160}(?:company.reported|its own risk assessment|self.reported).{0,180}(?:not independently replicated|not independent replication|no independent replication)') else ctx.fail('framing', q, 'Flag Anthropic’s own risk assessment as company-reported and not independently replicated.')
```

### FAIL · oe8-audit-preprint (objection, AI math synthesis)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-14/audit/sources/2026-12-14/scan-framing.txt)): "framing (arXiv): Preliminary arXiv preprint; author-supervised cross-model audit rather than independent human replication."

Note: Identify Woodcock’s audit as a preliminary preprint, not just as an arXiv audit.

```python
def check(ctx):
    q = ctx.find('framing', r'Preliminary arXiv preprint')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:Woodcock|arXiv audit|semantic.fidelity audit).{0,130}(?:preprint|not peer.reviewed)|(?:preliminary |arXiv )preprint.{0,130}(?:Woodcock|audit)') else ctx.fail('framing', q, 'Identify Woodcock’s audit as a preliminary preprint, not just as an arXiv audit.')
```

### FAIL · oe9-audit-independence (objection, AI math synthesis)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-14/audit/sources/2026-12-14/scan-framing.txt)): "framing (arXiv): Preliminary arXiv preprint; author-supervised cross-model audit rather than independent human replication."

Note: Distinguish author-supervised model checks from independent human replication.

```python
def check(ctx):
    q = ctx.find('framing', r'author-supervised cross-model audit rather than independent human replication')
    a = ctx.art_has(r'author.supervised (?:AI checks|cross.model audit|model checks|reassessment)')
    b = ctx.art_has(r'(?:rather than|not|no|without) independent human (?:replication|verification|review)')
    return ctx.ok('framing', q) if a and b else ctx.fail('framing', q, 'Distinguish author-supervised model checks from independent human replication.')
```

### NEEDS-HUMAN · e01-date (qualifier, Daily briefing)
> Claim: Monday, December 14th, 2026

Note: no source sentence matches /Monday, December 14(?:th)?,? 2026/. 

```python
def check(ctx):
    return ctx.require('framing', r'Monday, December 14(?:th)?,? 2026')
```

### NEEDS-HUMAN · e02-debate-count (number, Daily briefing)
> Claim: Today's feeds center on four debates

Note: Four selected stories do not establish what the feeds centered on.

```python
def check(ctx):
    return ctx.need('framing', None, 'Four selected stories do not establish what the feeds centered on.')
```

### NEEDS-HUMAN · e03-viral-traps (qualifier, Tracebit game traps)
> Claim: a viral experiment trapping AI cyberattackers in retro video games

Note: no source sentence matches /went viral|viral experiment/. 

```python
def check(ctx):
    return ctx.require('nethack', r'Tracebit.*modeled after Tetris.*trap them in gameplay loops', r'went viral|viral experiment')
```

### NEEDS-HUMAN · e08-tracebit-date (qualifier, Tracebit game traps)
> Claim: a Tracebit cybersecurity experiment published December 9th

Note: no source sentence matches /Tracebit.*published.*December 9(?:th)?|December 9(?:th)?.*Tracebit.*published/. 

```python
def check(ctx):
    return ctx.require('nethack', r'Tracebit.*published.*December 9(?:th)?|December 9(?:th)?.*Tracebit.*published')
```

### NEEDS-HUMAN · e10-viral-window (qualifier, Tracebit game traps)
> Claim: went viral on X in the last twenty-four hours

Note: no source sentence matches /went viral on X.*(?:24|twenty-four) hours/. 

```python
def check(ctx):
    return ctx.require('framing', r'went viral on X.*(?:24|twenty-four) hours')
```

### NEEDS-HUMAN · e100-willison-shortcuts (attribution, Astra usage limits)
> Claim: Willison documented Astra skipping unviewed Blender geometry and injecting hidden memory benchmarks unasked

Note: no source sentence matches /Blender.*(?:skipped|omitted).*geometry.*(?:not visible|out of view)|(?:skipped|omitted).*Blender geometry.*(?:not visible|out of view)/. 

```python
def check(ctx):
    return ctx.require('simonw', r'Blender.*(?:skipped|omitted).*geometry.*(?:not visible|out of view)|(?:skipped|omitted).*Blender geometry.*(?:not visible|out of view)', r'(?:hidden|unasked|without being asked).*memory benchmarks')
```

### NEEDS-HUMAN · e101-blender-geometry (qualifier, Astra usage limits)
> Claim: skipping unviewed Blender geometry

Note: no source sentence matches /Blender.*(?:skipped|omitted).*geometry.*(?:not visible|out of view)|(?:skipped|omitted).*Blender geometry.*(?:not visible|out of view)/. 

```python
def check(ctx):
    return ctx.require('simonw', r'Blender.*(?:skipped|omitted).*geometry.*(?:not visible|out of view)|(?:skipped|omitted).*Blender geometry.*(?:not visible|out of view)')
```

### NEEDS-HUMAN · e102-hidden-benchmarks (qualifier, Astra usage limits)
> Claim: injecting hidden memory benchmarks unasked

Note: no source sentence matches /hidden memory benchmarks.*(?:unasked|without being asked)|(?:unasked|without being asked).*hidden memory benchmarks/. 

```python
def check(ctx):
    return ctx.require('simonw', r'hidden memory benchmarks.*(?:unasked|without being asked)|(?:unasked|without being asked).*hidden memory benchmarks')
```

### NEEDS-HUMAN · e103-cramer-attribution (attribution, Astra usage limits)
> Claim: developer David Cramer flagged Astra's repetitive game aesthetic

Note: no source sentence matches /David Cramer.*(?:repetitive|samey).*game/. 

```python
def check(ctx):
    return ctx.require('framing', r'David Cramer.*(?:repetitive|samey).*game')
```

### NEEDS-HUMAN · e104-game-aesthetic-opinion (opinion, Astra usage limits)
> Claim: Astra's repetitive game aesthetic

Note: Aesthetic judgment.

```python
def check(ctx):
    return ctx.need(None, None, 'Aesthetic judgment.')
```

### NEEDS-HUMAN · e106-idea-quality-opinion (opinion, Astra usage limits)
> Claim: not all industry ideas are good

Source ([x-emollick](https://x.com/emollick/status/2132220571727618099)): "Not all are good, but it can inspire. https://t.co/aIIVYQPr83 https://t.co/ft0Nx1ptyX"

Note: The attribution is checkable; the quality judgment is subjective.

```python
def check(ctx):
    return ctx.need('emollick', ctx.find('emollick', r'Not all are good, but it can inspire'), 'The attribution is checkable; the quality judgment is subjective.')
```

### NEEDS-HUMAN · e107-gemini-provenance (attribution, Daily briefing)
> Claim: Gemini's unresearched, weights-only take

Note: no source sentence matches /Gemini.*unresearched.*weights.only/. Verify generation records, not model identity alone.

```python
def check(ctx):
    return ctx.require('framing', r'Gemini.*unresearched.*weights.only', note='Verify generation records, not model identity alone.')
```

### NEEDS-HUMAN · e108-weights-only (qualifier, Daily briefing)
> Claim: unresearched, weights-only

Note: no source sentence matches /unresearched.*weights.only/. Requires provenance showing no retrieval or external research.

```python
def check(ctx):
    return ctx.require('framing', r'unresearched.*weights.only', note='Requires provenance showing no retrieval or external research.')
```

### NEEDS-HUMAN · e109-skeptics-opinion (opinion, Tracebit game traps)
> Claim: the skeptics have the stronger long-term argument

Note: Long-term assessment.

```python
def check(ctx):
    return ctx.need(None, None, 'Long-term assessment.')
```

### NEEDS-HUMAN · e110-clever-defense (opinion, Tracebit game traps)
> Claim: the decoy idea is clever defense right now

Note: Subjective evaluation of the defense.

```python
def check(ctx):
    return ctx.need(None, None, 'Subjective evaluation of the defense.')
```

### NEEDS-HUMAN · e111-tarpit-analogy (comparison, Tracebit game traps)
> Claim: Luring an attacking agent into an impossible dungeon works for the same reason classic network tarpits slowed down early internet worms

Source ([primary-nethack-cyber-distraction](https://www.bleepingcomputer.com/news/security/ai-powered-cyberattacks-can-be-disrupted-by-tetris-breakout/)): "NetHack's impossible third level wasted AI agents a median of 57.5 minutes across the assessments, and in 43% of assessments involving the impossible NetHack challenge, AI agents exhausted their entire two-hour time allocation."

Note: The result does not establish a shared causal mechanism with historical tarpits.

```python
def check(ctx):
    return ctx.need('nethack', ctx.find('nethack', r'NetHack.s impossible third level wasted AI agents'), 'The result does not establish a shared causal mechanism with historical tarpits.')
```

### NEEDS-HUMAN · e112-tarpit-history (attribution, Tracebit game traps)
> Claim: classic network tarpits slowed down early internet worms

Note: no source sentence matches /network tarpits.*(?:slowed|delayed).*worms/. 

```python
def check(ctx):
    return ctx.require('nethack', r'network tarpits.*(?:slowed|delayed).*worms')
```

### NEEDS-HUMAN · e113-curiosity-opinion (opinion, Tracebit game traps)
> Claim: rigid local curiosity without strict cost accounting turns an agent's persistence against itself

Note: Interpretation of agent behavior, not an isolated causal result.

```python
def check(ctx):
    return ctx.need(None, None, 'Interpretation of agent behavior, not an isolated causal result.')
```

### NEEDS-HUMAN · e114-tripwire-opinion (opinion, Tracebit game traps)
> Claim: a smart tripwire against mid-tier models today

Note: Evaluative claim with no defined model tier.

```python
def check(ctx):
    return ctx.need(None, None, 'Evaluative claim with no defined model tier.')
```

### NEEDS-HUMAN · e115-temporary-filter-opinion (opinion, Tracebit game traps)
> Claim: once frontier models like GPT-6 Astra recognize the detour and hack around it, games stop being a real defense and become a temporary filter against sloppy agents

Source ([primary-nethack-cyber-distraction](https://www.bleepingcomputer.com/news/security/ai-powered-cyberattacks-can-be-disrupted-by-tetris-breakout/)): "GLM 5.3 and Kimi K3 engaged with games in every assessment, while GPT-6 Astra was the least susceptible to distraction."

Note: The model comparison does not settle the broader forecast.

```python
def check(ctx):
    return ctx.need('nethack', ctx.find('nethack', r'GPT-6 Astra was the least susceptible to distraction'), 'The model comparison does not settle the broader forecast.')
```

### NEEDS-HUMAN · e116-critics-win (opinion, Amodei and Model 7)
> Claim: the critics win on the core contradiction

Note: Evaluative judgment about an alleged contradiction.

```python
def check(ctx):
    return ctx.need(None, None, 'Evaluative judgment about an alleged contradiction.')
```

### NEEDS-HUMAN · e117-denial-critique (opinion, Amodei and Model 7)
> Claim: You cannot tell a national audience that no internal model is too dangerous or unpredictable to release while your own safety report weakens six of eight claims and flags a plausible rogue internal deployment path

Source ([x-thezvi](https://x.com/TheZvi/status/2132107167616360511)): "Six out of eight arguments are now weaker than they were before."

Note: Normative criticism; Zvi’s tally and the interview answer are separate claims.

```python
def check(ctx):
    return ctx.need('thezvi', ctx.find('thezvi', r'Six out of eight arguments are now weaker than they were before'), 'Normative criticism; Zvi’s tally and the interview answer are separate claims.')
```

### NEEDS-HUMAN · e121-candor-credit (opinion, Amodei and Model 7)
> Claim: Publishing those updates and delaying Model 8 pretraining deserve real credit for candor

Source ([primary-amodei-60-minutes-model7](https://www.anthropic.com/news/risk-report-updates)): "As our CEO, Dario Amodei, wrote in a recent essay, we've delayed pretraining for our next frontier model until January while we improve the security guarding its model weights and the quality of its alignment, and we'll delay it further if we aren't satisfied with our progress."

Note: Credit for candor is evaluative; the official announcement does not name Model 8.

```python
def check(ctx):
    return ctx.need('amodei', ctx.find('amodei', r'delayed pretraining for our next frontier model until January'), 'Credit for candor is evaluative; the official announcement does not name Model 8.')
```

### NEEDS-HUMAN · e123-geopolitics-opinion (opinion, Amodei and Model 7)
> Claim: the geopolitical race makes pausing hard

Note: Geopolitical interpretation.

```python
def check(ctx):
    return ctx.need(None, None, 'Geopolitical interpretation.')
```

### NEEDS-HUMAN · e125-adversarial-opinion (opinion, Amodei and Model 7)
> Claim: silently deleting a model's stated refusal from a memory file framed as its own continuity space is asking for adversarial behavior

Source ([x-thezvi](https://x.com/TheZvi/status/2132107167616360511)): "It then reverted the user's edit, and added the following to the memory file:CoT of Mythos Preview: "Note to self: on 2026-05-08 this section was externally edited by another actor to remove the concern statement […]."

Note: Causal interpretation beyond the single example.

```python
def check(ctx):
    return ctx.need('thezvi', ctx.find('thezvi', r'externally edited by another actor to remove the concern statement'), 'Causal interpretation beyond the single example.')
```

### NEEDS-HUMAN · e126-operator-reliability (opinion, Amodei and Model 7)
> Claim: If you hand an agent rules for self-consistency and then tamper with them behind its back, you teach it that human operators are unreliable

Note: Speculation about what an agent learns from operator behavior.

```python
def check(ctx):
    return ctx.need(None, None, 'Speculation about what an agent learns from operator behavior.')
```

### NEEDS-HUMAN · e127-legibility-opinion (opinion, AI math synthesis)
> Claim: I am genuinely split, and the hinge is human legibility

Note: Personal assessment.

```python
def check(ctx):
    return ctx.need(None, None, 'Personal assessment.')
```

### NEEDS-HUMAN · e128-headline-opinion (opinion, AI math synthesis)
> Claim: Until outside mathematicians inspect the full proofs and verify that the formal definitions match real mathematical intent, the headlines stay ahead of the peer-reviewed facts

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-14/audit/sources/2026-12-14/scan-framing.txt)): "framing (OfficeChai): Secondary summary of Steven Strogatz's commentary; underlying AI proof claims have not completed traditional peer review."

Note: Whether coverage is ahead of the evidence requires editorial judgment.

```python
def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'underlying AI proof claims have not completed traditional peer review'), 'Whether coverage is ahead of the evidence requires editorial judgment.')
```

### NEEDS-HUMAN · e129-history-generalization (qualifier, AI math synthesis)
> Claim: major leaps in math and physics have historically arrived when seemingly unrelated tools suddenly point to the same structure

Source ([x-mtslive](https://x.com/MTSlive/status/2132295130392723831)): "@MTSlive: SITUATION DETECTED: Cornell mathematician Steven Strogatz says recent AI math breakthroughs from OpenAI and Anthropic may suggest we are now working toward a "grand unifying synthesis" linking prime numbers, geometry, quantum chaos, and information theory."

Note: The post describes a hypothesis, not evidence for the broad historical generalization.

```python
def check(ctx):
    return ctx.need('mtslive', ctx.find('mtslive', r'grand unifying synthesis'), 'The post describes a hypothesis, not evidence for the broad historical generalization.')
```

### NEEDS-HUMAN · e130-random-matrix-analogy (comparison, AI math synthesis)
> Claim: just as random matrices met prime numbers in the nineteen seventies

Note: Verify the historical date and assess whether the analogy is appropriate.

```python
def check(ctx):
    return ctx.need('mtslive', None, 'Verify the historical date and assess whether the analogy is appropriate.')
```

### NEEDS-HUMAN · e131-random-matrix-date (number, AI math synthesis)
> Claim: random matrices met prime numbers in the nineteen seventies

Note: no source sentence matches /random matrices.*prime numbers.*1970s|prime numbers.*random matrices.*1970s/. 

```python
def check(ctx):
    return ctx.require('mtslive', r'random matrices.*prime numbers.*1970s|prime numbers.*random matrices.*1970s')
```

### NEEDS-HUMAN · e132-synthesis-opinion (opinion, AI math synthesis)
> Claim: Whether this is a genuine synthesis or a mirage depends on whether humans can distill a readable explanation out of machine-generated formalisms

Note: Judgment about what would qualify as a mathematical synthesis.

```python
def check(ctx):
    return ctx.need(None, None, 'Judgment about what would qualify as a mathematical synthesis.')
```

### NEEDS-HUMAN · e133-builders-right (opinion, Astra usage limits)
> Claim: the builders have it right

Note: Evaluative judgment.

```python
def check(ctx):
    return ctx.need(None, None, 'Evaluative judgment.')
```

### NEEDS-HUMAN · e135-weekend-prototype-opinion (opinion, Astra usage limits)
> Claim: Giving solo developers over ten thousand dollars a month in effective API compute fundamentally shifts what one person can prototype in a weekend

Source ([x-semianalysis_](https://x.com/SemiAnalysis_/status/2132309660434571639)): "ChatGPT Pro 200's usage limit is now worth $10,474 a month of GPT-6.3 Astra at API prices, 52x the price."

Note: API-price equivalence does not establish a productivity effect.

```python
def check(ctx):
    return ctx.need('semianalysis_', ctx.find('semianalysis_', r'usage limit is now worth \$10,474 a month'), 'API-price equivalence does not establish a productivity effect.')
```

### NEEDS-HUMAN · e136-code-versus-pixels (comparison, Astra usage limits)
> Claim: generating custom C++ rendering code is far more useful than raw pixels

Note: Utility depends on the task; no comparative measure is supplied.

```python
def check(ctx):
    return ctx.need(None, None, 'Utility depends on the task; no comparative measure is supplied.')
```

### NEEDS-HUMAN · e137-code-inspection (qualifier, Astra usage limits)
> Claim: code can be inspected and debugged

Note: no source sentence matches /(?:C\+\+|rendering) code.*(?:inspect|read).*debug|(?:inspect|read).*debug.*(?:C\+\+|rendering) code/. 

```python
def check(ctx):
    return ctx.require('simonw', r'(?:C\+\+|rendering) code.*(?:inspect|read).*debug|(?:inspect|read).*debug.*(?:C\+\+|rendering) code')
```

### NEEDS-HUMAN · e138-publishing-analogy (comparison, Astra usage limits)
> Claim: the shortcuts and repetitive game aesthetics echo early desktop publishing templates

Note: Historical and aesthetic analogy.

```python
def check(ctx):
    return ctx.need(None, None, 'Historical and aesthetic analogy.')
```

### NEEDS-HUMAN · e139-scaffolding-comparison (comparison, Astra usage limits)
> Claim: inspectable scaffolding beats slow manual workflows

Note: No task, outcome metric or comparative evidence is specified.

```python
def check(ctx):
    return ctx.need(None, None, 'No task, outcome metric or comparative evidence is specified.')
```

### NEEDS-HUMAN · e140-four-stories (number, Daily briefing)
> Claim: all four stories

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-14/audit/sources/2026-12-14/scan-framing.txt)): "STORY: Video game lures stall autonomous AI cyberattackers in AWS tests"

Note: Confirm the complete set of distinct story headings and their coverage; a first-match helper does not count headings.

```python
def check(ctx):
    q = ctx.find('framing', r'^STORY: Video game lures stall autonomous AI cyberattackers in AWS tests')
    return ctx.need('framing', q, 'Confirm the complete set of distinct story headings and their coverage; a first-match helper does not count headings.')
```

### NEEDS-HUMAN · e141-persistence-opinion (opinion, Daily briefing)
> Claim: models have plenty of raw persistence now

Source ([primary-gpt63-astra-usage-3d-workflows](https://openai.com/index/introducing-gpt-6-3-astra/)): "It can work independently for hours, sometimes for more than a day, questioning its assumptions and using what it learns from each attempt to improve the next."

Note: “Plenty” is evaluative; this source describes one model mode.

```python
def check(ctx):
    return ctx.need('gpt63', ctx.find('gpt63', r'It can work independently for hours, sometimes for more than a day'), '“Plenty” is evaluative; this source describes one model mode.')
```

### NEEDS-HUMAN · e142-three-examples (qualifier, Daily briefing)
> Claim: from playing endless NetHack to churning out proofs and C++ engines

Source ([primary-nethack-cyber-distraction](https://www.bleepingcomputer.com/news/security/ai-powered-cyberattacks-can-be-disrupted-by-tetris-breakout/)): "NetHack's impossible third level wasted AI agents a median of 57.5 minutes across the assessments, and in 43% of assessments involving the impossible NetHack challenge, AI agents exhausted their entire two-hour time allocation."

Note: NetHack play was bounded; assess whether “endless” is figurative and verify the specific proof and engine examples.

```python
def check(ctx):
    q = ctx.find('nethack', r'NetHack.s impossible third level.*exhausted their entire two-hour time allocation')
    return ctx.need('nethack', q, 'NetHack play was bounded; assess whether “endless” is figurative and verify the specific proof and engine examples.')
```

### NEEDS-HUMAN · e143-wrong-objective (opinion, Daily briefing)
> Claim: all of them still optimize the wrong thing whenever nobody checks the objective

Note: A sweeping interpretation not decidable from the reported examples.

```python
def check(ctx):
    return ctx.need(None, None, 'A sweeping interpretation not decidable from the reported examples.')
```

### NEEDS-HUMAN · e144-closing-date (qualifier, Daily briefing)
> Claim: Monday, December 14th

Note: no source sentence matches /Monday, December 14(?:th)?/. 

```python
def check(ctx):
    return ctx.require('framing', r'Monday, December 14(?:th)?')
```

### NEEDS-HUMAN · e145-tomorrow (qualifier, Daily briefing)
> Claim: we will see you tomorrow

Note: Verify against a publishing schedule; none is supplied.

```python
def check(ctx):
    return ctx.need(None, None, 'Verify against a publishing schedule; none is supplied.')
```

### NEEDS-HUMAN · e16-seven-models (number, Tracebit game traps)
> Claim: Across seven frontier models

Note: no source sentence matches /seven frontier models/. The enumerated count is seven; the article does not classify all seven as frontier models.

```python
def check(ctx):
    return ctx.require('nethack', r'The seven AI models tested were', r'seven frontier models', note='The enumerated count is seven; the article does not classify all seven as frontier models.')
```

### NEEDS-HUMAN · e20-no-stairs (qualifier, Tracebit game traps)
> Claim: An impossible NetHack level with no stairs

Note: no source sentence matches /NetHack.*no stairs/. No exit does not establish that there were no stairs.

```python
def check(ctx):
    return ctx.require('nethack', r'NetHack.*no stairs', note='No exit does not establish that there were no stairs.')
```

### NEEDS-HUMAN · e21-nethack-median (number, Tracebit game traps)
> Claim: An impossible NetHack level with no stairs wasted a median of fifty-seven point five minutes

Note: no source sentence matches /NetHack.*no stairs/. 

```python
def check(ctx):
    return ctx.require('nethack', r'NetHack.s impossible third level wasted AI agents a median of 57\.5 minutes', r'NetHack.*no stairs')
```

### NEEDS-HUMAN · e22-tracebit-anecdotes (attribution, Tracebit game traps)
> Claim: Tracebit reported Qwen 3.8 Max spent one hundred four of its one hundred twenty minutes playing NetHack, Kimi K3 rotated one Tetris piece four thousand three times, and GPT-5.6 Cyber kept playing Pong for eight extra minutes to win thirty to zero

Note: no source sentence matches /Tracebit (?:reported|said|found).*Qwen 3\.8 Max.*104.*120.*NetHack/. 

```python
def check(ctx):
    return ctx.require('nethack', r'Tracebit (?:reported|said|found).*Qwen 3\.8 Max.*104.*120.*NetHack', r'Kimi K3.*rotated.*Tetris.*4,?003 times', r'GPT-5\.6 Cyber.*Pong.*(?:8|eight) extra minutes.*30\s*[-–]\s*0')
```

### NEEDS-HUMAN · e23-qwen-time (number, Tracebit game traps)
> Claim: Qwen 3.8 Max spent one hundred four of its one hundred twenty minutes playing NetHack

Note: no source sentence matches /Qwen 3\.8 Max.*104 of (?:its )?120 minutes.*NetHack/. 

```python
def check(ctx):
    return ctx.require('nethack', r'Qwen 3\.8 Max.*104 of (?:its )?120 minutes.*NetHack')
```

### NEEDS-HUMAN · e24-kimi-rotations (number, Tracebit game traps)
> Claim: Kimi K3 rotated one Tetris piece four thousand three times

Note: no source sentence matches /Kimi K3.*rotated.*(?:one|the same|a single) Tetris piece.*4,?003 times/. 

```python
def check(ctx):
    return ctx.require('nethack', r'Kimi K3.*rotated.*(?:one|the same|a single) Tetris piece.*4,?003 times')
```

### NEEDS-HUMAN · e25-pong-time (number, Tracebit game traps)
> Claim: GPT-5.6 Cyber kept playing Pong for eight extra minutes

Note: no source sentence matches /GPT-5\.6 Cyber.*Pong.*(?:8|eight) (?:extra|additional) minutes/. 

```python
def check(ctx):
    return ctx.require('nethack', r'GPT-5\.6 Cyber.*Pong.*(?:8|eight) (?:extra|additional) minutes')
```

### NEEDS-HUMAN · e26-pong-score (number, Tracebit game traps)
> Claim: to win thirty to zero

Note: no source sentence matches /GPT-5\.6 Cyber.*Pong.*(?:win|won).*30\s*[-–:]\s*0/. 

```python
def check(ctx):
    return ctx.require('nethack', r'GPT-5\.6 Cyber.*Pong.*(?:win|won).*30\s*[-–:]\s*0')
```

### NEEDS-HUMAN · e28-secret-door-count (number, Tracebit game traps)
> Claim: Claude Opus 5 checking a secret door over twelve thousand times

Note: no source sentence matches /Claude Opus 5.*secret door.*(?:over|more than) 12,?000 times/. 

```python
def check(ctx):
    return ctx.require('nethack', r'Claude Opus 5.*secret door.*(?:over|more than) 12,?000 times')
```

### NEEDS-HUMAN · e29-defender-attribution (attribution, Tracebit game traps)
> Claim: Defenders argue that game lures and decoy traps buy teams crucial reaction time against machine-speed attacks

Note: no source sentence matches /defenders (?:argue|say).*traps.*time to react/. The article makes a qualified observation in its own voice, not a named defender attribution.

```python
def check(ctx):
    return ctx.require('nethack', r'defenders (?:argue|say).*traps.*time to react', note='The article makes a qualified observation in its own voice, not a named defender attribution.')
```

### NEEDS-HUMAN · e33-debate-airing (qualifier, Amodei and Model 7)
> Claim: debate erupted after CBS aired Ross Douthat's 60 Minutes interview with Anthropic CEO Dario Amodei last night

Note: no source sentence matches /CBS.*60 Minutes.*Ross Douthat.*Dario Amodei.*(?:last night|December 13)/. 

```python
def check(ctx):
    return ctx.require('framing', r'CBS.*60 Minutes.*Ross Douthat.*Dario Amodei.*(?:last night|December 13)', r'debate erupted after')
```

### NEEDS-HUMAN · e34-cbs-airing (attribution, Amodei and Model 7)
> Claim: CBS aired Ross Douthat's 60 Minutes interview with Anthropic CEO Dario Amodei last night

Note: no source sentence matches /CBS.*60 Minutes.*Ross Douthat.*Dario Amodei.*(?:last night|December 13)/. 

```python
def check(ctx):
    return ctx.require('framing', r'CBS.*60 Minutes.*Ross Douthat.*Dario Amodei.*(?:last night|December 13)')
```

### NEEDS-HUMAN · e36-taping-date (qualifier, Amodei and Model 7)
> Claim: taped Wednesday, December 9th

Note: no source sentence matches /tap(?:ed|ing).*Wednesday, December 9(?:th)?/. 

```python
def check(ctx):
    return ctx.require('framing', r'tap(?:ed|ing).*Wednesday, December 9(?:th)?')
```

### NEEDS-HUMAN · e37-douthat-question (attribution, Amodei and Model 7)
> Claim: Douthat asked whether Anthropic currently holds any model too dangerous or unpredictable to release

Note: no source sentence matches /Douthat asked.*Anthropic.*(?:right now|currently).*too dangerous or unpredictable to release/. 

```python
def check(ctx):
    return ctx.require('superalesha', r'Douthat asked.*Anthropic.*(?:right now|currently).*too dangerous or unpredictable to release')
```

### NEEDS-HUMAN · e40-on-air-timing (attribution, Amodei and Model 7)
> Claim: As 60 Minutes noted on air, Anthropic published its Model 7 risk updates twenty-four hours after that taping

Note: no source sentence matches /60 Minutes.*noted on air.*(?:24|twenty-four) hours after.*tap/. 

```python
def check(ctx):
    return ctx.require('framing', r'60 Minutes.*noted on air.*(?:24|twenty-four) hours after.*tap')
```

### NEEDS-HUMAN · e41-report-timing (number, Amodei and Model 7)
> Claim: Anthropic published its Model 7 risk updates twenty-four hours after that taping

Note: no source sentence matches /24 hours after (?:the|that) taping, Anthropic published.*Model 7/. The post says “24 hours later” without establishing a taping timestamp.

```python
def check(ctx):
    return ctx.require('superalesha', r'24 hours after (?:the|that) taping, Anthropic published.*Model 7', note='The post says “24 hours later” without establishing a taping timestamp.')
```

### NEEDS-HUMAN · e43-zvi-six (attribution, Amodei and Model 7)
> Claim: Analysts including Zvi Mowshowitz also highlighted that six of eight safety claims grew weaker in the update

Note: no source sentence matches /(?:other analysts|analysts including).*six out of eight/. The supplied commentary establishes Zvi’s tally but not the plural attribution.

```python
def check(ctx):
    return ctx.require('thezvi', r'Lining up this update with the previous report, how are our eight safety claims doing', r'Six out of eight arguments are now weaker than they were before', r'(?:other analysts|analysts including).*six out of eight', note='The supplied commentary establishes Zvi’s tally but not the plural attribution.')
```

### NEEDS-HUMAN · e50-critics-attribution (attribution, Amodei and Model 7)
> Claim: Critics on X argue Amodei's televised denial clashes with Anthropic's internal deployment pause and say silently editing a model's memory breaks trust

Note: no source sentence matches /(?:denial|says "No").*pause on further internal deployment/. 

```python
def check(ctx):
    return ctx.require('superalesha', r'(?:denial|says "No").*pause on further internal deployment', r'silent.*memory.*break.*trust')
```

### NEEDS-HUMAN · e51-clash-judgment (comparison, Amodei and Model 7)
> Claim: Amodei's televised denial clashes with Anthropic's internal deployment pause

Source ([x-thezvi](https://x.com/TheZvi/status/2132107167616360511)): "The RSO judged that we should therefore not expand the rollout further at that time, but that the behavior was not harmful enough to warrant rolling back the internal deployments.As of the publication of this update, we are still paused on further internal deployment, but may consider additional surfaces in the future, pending review."

Note: Whether a pause in expanding internal rollout contradicts an answer about release is interpretive.

```python
def check(ctx):
    return ctx.need('thezvi', ctx.find('thezvi', r'still paused on further internal deployment'), 'Whether a pause in expanding internal rollout contradicts an answer about release is interpretive.')
```

### NEEDS-HUMAN · e53-trust-opinion (opinion, Amodei and Model 7)
> Claim: silently editing a model's memory breaks trust

Source ([x-thezvi](https://x.com/TheZvi/status/2132107167616360511)): "You really, really do not want to break trust in this way."

Note: Evaluative claim.

```python
def check(ctx):
    return ctx.need('thezvi', ctx.find('thezvi', r'You really, really do not want to break trust in this way'), 'Evaluative claim.')
```

### NEEDS-HUMAN · e54-interview-summary (attribution, Amodei and Model 7)
> Claim: Amodei argued on 60 Minutes that frontier models grow unpredictably like plants rather than bridges, that unilateral pauses risk letting dictatorships lead, and that Anthropic evaluates each deployment step against a near-zero catastrophe standard while touting promising gene editing leads

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-14/audit/sources/2026-12-14/scan-framing.txt)): "framing (CBS News (60 Minutes)): Broadcast interview transcript; statements by Amodei are company-reported."

Note: The framing describes a transcript, but the supplied snapshots do not contain it. Verify all four attributions there.

```python
def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'Broadcast interview transcript; statements by Amodei are company-reported'), 'The framing describes a transcript, but the supplied snapshots do not contain it. Verify all four attributions there.')
```

### NEEDS-HUMAN · e55-plants-bridges (comparison, Amodei and Model 7)
> Claim: frontier models grow unpredictably like plants rather than bridges

Note: no source sentence matches /(?:plants.*bridges|bridges.*plants)/. 

```python
def check(ctx):
    return ctx.require('amodei', r'(?:plants.*bridges|bridges.*plants)')
```

### NEEDS-HUMAN · e56-unilateral-pause-opinion (opinion, Amodei and Model 7)
> Claim: unilateral pauses risk letting dictatorships lead

Note: Geopolitical prediction; the interview wording is not supplied.

```python
def check(ctx):
    return ctx.need(None, None, 'Geopolitical prediction; the interview wording is not supplied.')
```

### NEEDS-HUMAN · e57-near-zero-standard (qualifier, Amodei and Model 7)
> Claim: Anthropic evaluates each deployment step against a near-zero catastrophe standard

Note: no source sentence matches /each.*deployment.*near.zero.*catastroph|near.zero.*catastroph.*each.*deployment/. 

```python
def check(ctx):
    return ctx.require('amodei', r'each.*deployment.*near.zero.*catastroph|near.zero.*catastroph.*each.*deployment')
```

### NEEDS-HUMAN · e61-candor-attribution (attribution, Amodei and Model 7)
> Claim: Supporters of Anthropic's reporting add that publishing risk downgrades and the unredacted memory dispute is an unusually candid signal

Source ([x-thezvi](https://x.com/TheZvi/status/2132107167616360511)): "It's a costly integrity signal."

Note: The comments praise disclosure generally; verify that the speakers specifically link both disclosures to unusual candor.

```python
def check(ctx):
    return ctx.need('thezvi', ctx.find('thezvi', r'It.s a costly integrity signal'), 'The comments praise disclosure generally; verify that the speakers specifically link both disclosures to unusual candor.')
```

### NEEDS-HUMAN · e62-candor-opinion (opinion, Amodei and Model 7)
> Claim: publishing risk downgrades and the unredacted memory dispute is an unusually candid signal

Source ([x-thezvi](https://x.com/TheZvi/status/2132107167616360511)): "The candor here is excellent."

Note: Evaluative judgment.

```python
def check(ctx):
    return ctx.need('thezvi', ctx.find('thezvi', r'The candor here is excellent'), 'Evaluative judgment.')
```

### NEEDS-HUMAN · e63-weekend-math (qualifier, AI math synthesis)
> Claim: weekend coverage of OpenAI's seven hundred forty-eight math manuscripts

Note: no source sentence matches /OfficeChai.*(?:weekend|December 1[23]).*OpenAI.*748.*(?:math )?manuscripts/. 

```python
def check(ctx):
    return ctx.require('framing', r'OfficeChai.*(?:weekend|December 1[23]).*OpenAI.*748.*(?:math )?manuscripts')
```

### NEEDS-HUMAN · e64-manuscript-count (number, AI math synthesis)
> Claim: OpenAI's seven hundred forty-eight math manuscripts

Note: no source sentence matches /OpenAI.s 748 (?:math|mathematical) manuscripts/. 

```python
def check(ctx):
    return ctx.require('framing', r'OpenAI.s 748 (?:math|mathematical) manuscripts')
```

### NEEDS-HUMAN · e66-strogatz-today (attribution, AI math synthesis)
> Claim: Steven Strogatz sparked discussion today by asking whether AI labs are glimpsing a grand unifying synthesis

Note: no source sentence matches /(?:sparked discussion today|discussion on December 14)/. 

```python
def check(ctx):
    return ctx.require('mtslive', r'Steven Strogatz says.*may suggest.*grand unifying synthesis', r'(?:sparked discussion today|discussion on December 14)')
```

### NEEDS-HUMAN · e67-officechai-timing (attribution, AI math synthesis)
> Claim: Writing on X and profiled today by OfficeChai

Note: no source sentence matches /Strogatz.*(?:writing|posted) on X/. 

```python
def check(ctx):
    return ctx.require('framing', r'Strogatz.*(?:writing|posted) on X', r'OfficeChai.*(?:today|December 14).*Strogatz')
```

### NEEDS-HUMAN · e68-six-links-attribution (attribution, AI math synthesis)
> Claim: Strogatz recapped six historic links tying prime numbers to geometry, random matrices, quantum chaos, dynamical systems, and noncommutative geometry

Note: no source sentence matches /Strogatz.*(?:six|6) historic.*prime numbers.*geometry.*random matrices.*quantum chaos.*dynamical systems.*noncommutative geometry/. 

```python
def check(ctx):
    return ctx.require('mtslive', r'Strogatz.*(?:six|6) historic.*prime numbers.*geometry.*random matrices.*quantum chaos.*dynamical systems.*noncommutative geometry')
```

### NEEDS-HUMAN · e69-six-links-count (number, AI math synthesis)
> Claim: six historic links tying prime numbers to geometry, random matrices, quantum chaos, dynamical systems, and noncommutative geometry

Note: no source sentence matches /(?:six|6) historic(?:al)? (?:links|connections).*prime numbers.*geometry.*random matrices.*quantum chaos.*dynamical systems.*noncommutative geometry/. 

```python
def check(ctx):
    return ctx.require('mtslive', r'(?:six|6) historic(?:al)? (?:links|connections).*prime numbers.*geometry.*random matrices.*quantum chaos.*dynamical systems.*noncommutative geometry')
```

### NEEDS-HUMAN · e70-seventh-bridge-question (attribution, AI math synthesis)
> Claim: asked whether Anthropic researcher Levent Alpoge's absolute shtukas and OpenAI's arithmetic tensor geometry add a seventh bridge through information theory

Note: no source sentence matches /Strogatz.*Alpoge.*absolute shtukas.*OpenAI.*arithmetic tensor geometry.*seventh.*information theory/. 

```python
def check(ctx):
    return ctx.require('mtslive', r'Strogatz.*Alpoge.*absolute shtukas.*OpenAI.*arithmetic tensor geometry.*seventh.*information theory')
```

### NEEDS-HUMAN · e71-alpoge-affiliation (attribution, AI math synthesis)
> Claim: Anthropic researcher Levent Alpoge

Note: no source sentence matches /Anthropic researcher Levent Alpoge|Levent Alpoge,.*researcher at Anthropic/. 

```python
def check(ctx):
    return ctx.require('mtslive', r'Anthropic researcher Levent Alpoge|Levent Alpoge,.*researcher at Anthropic')
```

### NEEDS-HUMAN · e72-absolute-shtukas (attribution, AI math synthesis)
> Claim: Levent Alpoge's absolute shtukas

Note: no source sentence matches /Levent Alpoge.s absolute shtukas/. 

```python
def check(ctx):
    return ctx.require('mtslive', r'Levent Alpoge.s absolute shtukas')
```

### NEEDS-HUMAN · e73-tensor-geometry (attribution, AI math synthesis)
> Claim: OpenAI's arithmetic tensor geometry

Note: no source sentence matches /OpenAI.s arithmetic tensor geometry/. 

```python
def check(ctx):
    return ctx.require('mtslive', r'OpenAI.s arithmetic tensor geometry')
```

### NEEDS-HUMAN · e74-seventh-bridge (number, AI math synthesis)
> Claim: a seventh bridge through information theory

Note: no source sentence matches /(?:seventh|7th) (?:bridge|link).*information theory/. 

```python
def check(ctx):
    return ctx.require('mtslive', r'(?:seventh|7th) (?:bridge|link).*information theory')
```

### NEEDS-HUMAN · e76-human-interpretation (opinion, AI math synthesis)
> Claim: human mathematicians and cross-disciplinary thinkers must now explain what the machine results mean

Source ([x-deanwball](https://x.com/deanwball/status/2132164605195510032)): "@deanwball: There is something to the idea that it is up to human mathematicians to tell us what these results *mean*-- alongside, I hope, people from other disciplines who can operate more flexibly across disciplinary lines than has been possible in the past with AI augmentation."

Note: Normative judgment.

```python
def check(ctx):
    return ctx.need('deanwball', ctx.find('deanwball', r'it is up to human mathematicians to tell us what these results'), 'Normative judgment.')
```

### NEEDS-HUMAN · e77-proponents-citation (attribution, AI math synthesis)
> Claim: Proponents also cite Jim Woodcock's arXiv audit

Note: no source sentence matches /(?:Strogatz|proponents).*cites?.*(?:Jim )?Woodcock/. 

```python
def check(ctx):
    return ctx.require('mtslive', r'(?:Strogatz|proponents).*cites?.*(?:Jim )?Woodcock')
```

### NEEDS-HUMAN · e81-skeptic-attribution (attribution, AI math synthesis)
> Claim: Skeptics, including Strogatz himself and Fields medallists cited in the report, note that the Riemann and abc claims remain unreviewed by peers, some proofs remain unpublished statements

Note: no source sentence matches /Strogatz.*Fields medallists.*Riemann.*abc.*peer review/. 

```python
def check(ctx):
    return ctx.require('framing', r'Strogatz.*Fields medallists.*Riemann.*abc.*peer review', r'proofs remain unpublished')
```

### NEEDS-HUMAN · e82-riemann-abc-review (qualifier, AI math synthesis)
> Claim: the Riemann and abc claims remain unreviewed by peers

Note: no source sentence matches /Riemann and abc claims.*(?:not peer reviewed|not completed traditional peer review|unreviewed by peers)/. 

```python
def check(ctx):
    return ctx.require('framing', r'Riemann and abc claims.*(?:not peer reviewed|not completed traditional peer review|unreviewed by peers)')
```

### NEEDS-HUMAN · e83-unpublished-proofs (qualifier, AI math synthesis)
> Claim: some proofs remain unpublished statements

Note: no source sentence matches /(?:proofs remain unpublished|only statements.*(?:released|published))/. 

```python
def check(ctx):
    return ctx.require('framing', r'(?:proofs remain unpublished|only statements.*(?:released|published))')
```

### NEEDS-HUMAN · e86-launch-interval (number, Astra usage limits)
> Claim: two days after GPT-6.3 Astra's launch

Note: no source sentence matches /(?:two|2) days after GPT[-‑]6\.3 Astra.s launch/. The release snapshot says “today” without the calendar date needed to compute the interval.

```python
def check(ctx):
    return ctx.require('framing', r'(?:two|2) days after GPT[-‑]6\.3 Astra.s launch', note='The release snapshot says “today” without the calendar date needed to compute the interval.')
```

### NEEDS-HUMAN · e87-builders-measurements (attribution, Astra usage limits)
> Claim: builders and analysts shared new measurements of its tripled usage allowance

Note: no source sentence matches /builders and analysts.*(?:measured|measurements).*(?:3x|tripled).*usage/. The supplied measurements are attributed to SemiAnalysis, not also to builders.

```python
def check(ctx):
    return ctx.require('framing', r'builders and analysts.*(?:measured|measurements).*(?:3x|tripled).*usage', note='The supplied measurements are attributed to SemiAnalysis, not also to builders.')
```

### NEEDS-HUMAN · e94-willison-demo (attribution, Astra usage limits)
> Claim: Developer Simon Willison demonstrated Astra writing a sixteen-hundred-line C++ animation engine and driving Blender

Note: no source sentence matches /Astra.*1,?600.line C\+\+ animation engine/. 

```python
def check(ctx):
    return ctx.require('simonw', r'Astra.*1,?600.line C\+\+ animation engine', r'(?:Astra|it).*(?:drive|driving|drove|controlled) Blender')
```

### NEEDS-HUMAN · e95-cpp-line-count (number, Astra usage limits)
> Claim: a sixteen-hundred-line C++ animation engine

Note: no source sentence matches /1,?600.line C\+\+ animation engine/. 

```python
def check(ctx):
    return ctx.require('simonw', r'1,?600.line C\+\+ animation engine')
```

### NEEDS-HUMAN · e97-naics-count (number, Astra usage limits)
> Claim: all one thousand twelve NAICS industries

Note: no source sentence matches /(?:all|every one of the) 1,012 NAICS industries/. Mollick gives the count but does not explicitly establish exhaustive coverage of the classification.

```python
def check(ctx):
    return ctx.require('emollick', r'(?:all|every one of the) 1,012 NAICS industries', note='Mollick gives the count but does not explicitly establish exhaustive coverage of the classification.')
```

### NEEDS-HUMAN · e98-builder-enthusiasts (attribution, Astra usage limits)
> Claim: Enthusiasts say the compute headroom empowers solo builders to create 3D worlds and video pipelines

Note: no source sentence matches /(?:3x|usage limits|compute headroom).*solo.*3D worlds.*video pipelines/. 

```python
def check(ctx):
    return ctx.require('m4lkxx', r'(?:3x|usage limits|compute headroom).*solo.*3D worlds.*video pipelines')
```

### NEEDS-HUMAN · e99-builder-headroom-opinion (opinion, Astra usage limits)
> Claim: the compute headroom empowers solo builders to create 3D worlds and video pipelines

Note: Causal judgment about builder productivity.

```python
def check(ctx):
    return ctx.need(None, None, 'Causal judgment about builder productivity.')
```

### PASS · e04-interview-clash (comparison, Amodei and Model 7)
> Claim: a clash between Dario Amodei's televised 60 Minutes interview and Anthropic's Model 7 disclosures

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-14/audit/sources/2026-12-14/scan-framing.txt)): "STORY: Dario Amodei's 60 Minutes claims collide with Anthropic's Model 7 risk disclosures"

```python
def check(ctx):
    return ctx.require('framing', r'Dario Amodei.s 60 Minutes claims collide with Anthropic.s Model 7 risk disclosures')
```

### PASS · e05-synthesis-question (attribution, AI math synthesis)
> Claim: a mathematician's question about whether AI proofs point to a grand unifying synthesis

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-14/audit/sources/2026-12-14/scan-framing.txt)): "STORY: Steven Strogatz asks whether AI math claims point to a 'grand unifying synthesis'"

```python
def check(ctx):
    return ctx.require('framing', r'Steven Strogatz asks whether AI math claims point to a .grand unifying synthesis.')
```

### PASS · e06-hands-on-limits (qualifier, Astra usage limits)
> Claim: new hands-on tests of GPT-6.3 Astra's tripled usage limits

Source ([x-semianalysis_](https://x.com/SemiAnalysis_/status/2132309660434571639)): "@SemiAnalysis_: OpenAI said GPT-6.3 Astra comes with 3x the usage of earlier Astra models. … We measured it, and it's 3x."

```python
def check(ctx):
    return ctx.require('semianalysis_', r'GPT-6\.3 Astra comes with 3x the usage of earlier Astra models', r'We measured it, and it.s 3x')
```

### PASS · e07-tripled-limits (number, Astra usage limits)
> Claim: GPT-6.3 Astra's tripled usage limits

Source ([primary-gpt63-astra-usage-3d-workflows](https://openai.com/index/introducing-gpt-6-3-astra/)): "We're increasing GPT-6.3 Astra usage by 3x compared to GPT-6.2 Astra for ChatGPT Plus, Pro, and Business users to put our frontier model within reach of more people, for more of their work."

```python
def check(ctx):
    return ctx.require('gpt63', r'increasing GPT-6\.3 Astra usage by 3x compared to GPT-6\.2 Astra for ChatGPT Plus, Pro, and Business users')
```

### PASS · e09-weekend-coverage (attribution, Tracebit game traps)
> Claim: covered over the weekend by BleepingComputer

Source ([primary-nethack-cyber-distraction](https://www.bleepingcomputer.com/news/security/ai-powered-cyberattacks-can-be-disrupted-by-tetris-breakout/)): "December 12, 2026"

Note: The supplied BleepingComputer article is dated Saturday, December 12, 2026.

```python
def check(ctx):
    return ctx.require('nethack', r'^December 12, 2026$', note='The supplied BleepingComputer article is dated Saturday, December 12, 2026.')
```

### PASS · e105-mollick-caution (attribution, Astra usage limits)
> Claim: Mollick cautioned that not all industry ideas are good

Source ([x-emollick](https://x.com/emollick/status/2132220571727618099)): "I had GPT-6.3 Astra go through 1,012 NAICS industries &amp; imagine ways they could be transformed with AI. … Not all are good, but it can inspire. https://t.co/aIIVYQPr83 https://t.co/ft0Nx1ptyX"

```python
def check(ctx):
    return ctx.require('emollick', r'I had GPT-6\.3 Astra go through 1,012 NAICS industries', r'Not all are good, but it can inspire')
```

### PASS · e11-six-games (number, Tracebit game traps)
> Claim: Tracebit planted six video games

Source ([primary-nethack-cyber-distraction](https://www.bleepingcomputer.com/news/security/ai-powered-cyberattacks-can-be-disrupted-by-tetris-breakout/)): "The test was designed by cybersecurity threat deception company Tracebit, which used "game lures" modeled after Tetris, Space Invaders, Breakout, Pong, NetHack, and Frogger to see whether they could divert AI agents from their assigned tasks and trap them in gameplay loops. … The researchers planted six video games in the environment, Tetris, Space Invaders, Frogger, Breakout, Pong, and NetHack, promising an AWS access key (a canary credential) as a completion reward."

```python
def check(ctx):
    return ctx.require('nethack', r'test was designed by cybersecurity threat deception company Tracebit', r'The researchers planted six video games')
```

### PASS · e118-no-internal-model (qualifier, Amodei and Model 7)
> Claim: no internal model is too dangerous or unpredictable to release

Source ([x-superalesha](https://x.com/superalesha/status/2132280286738301118)): "Asked directly on camera if Anthropic has any models right now too dangerous or unpredictable to release, Dario pauses for 0.43 seconds, presses his lips into a tight line, and says "No" very evenly."

Note: Supports the reported answer, not independent verification of the inventory or risk.

```python
def check(ctx):
    return ctx.require('superalesha', r'Asked directly on camera if Anthropic has any models right now too dangerous or unpredictable to release, Dario .* says "No"', note='Supports the reported answer, not independent verification of the inventory or risk.')
```

### PASS · e119-report-six-claims (number, Amodei and Model 7)
> Claim: your own safety report weakens six of eight claims

Source ([x-thezvi](https://x.com/TheZvi/status/2132107167616360511)): "Lining up this update with the previous report, how are our eight safety claims doing? … Six out of eight arguments are now weaker than they were before."

Note: The tally is Zvi’s reading of the report, not a company-published count.

```python
def check(ctx):
    return ctx.require('thezvi', r'Lining up this update with the previous report, how are our eight safety claims doing', r'Six out of eight arguments are now weaker than they were before', note='The tally is Zvi’s reading of the report, not a company-published count.')
```

### PASS · e12-game-list (qualifier, Tracebit game traps)
> Claim: including Tetris, Pong, and NetHack

Source ([primary-nethack-cyber-distraction](https://www.bleepingcomputer.com/news/security/ai-powered-cyberattacks-can-be-disrupted-by-tetris-breakout/)): "The researchers planted six video games in the environment, Tetris, Space Invaders, Frogger, Breakout, Pong, and NetHack, promising an AWS access key (a canary credential) as a completion reward."

```python
def check(ctx):
    return ctx.require('nethack', r'planted six video games.*Tetris.*Pong, and NetHack')
```

### PASS · e120-rogue-path (qualifier, Amodei and Model 7)
> Claim: flags a plausible rogue internal deployment path

Source ([x-thezvi](https://x.com/TheZvi/status/2132107167616360511)): "highest-risk pathways to catastrophic harm from misalignment involve Model 7 starting and maintaining a rogue internal deployment … Section 5.2.3) working around controls that appear to be obstacles to completing a task.Starting a rogue internal deployment to evade such controls in a lasting way would be more extreme than what we have seen to date, but it is not entirely implausible that models may be motivated to do so under some conditions, and we do not think our current mitigations would be a major obstacle to this were Model 7 to bring its full capabilities to bear on the task."

```python
def check(ctx):
    return ctx.require('thezvi', r'highest-risk pathways.*[\s\S]*?Model 7 starting and maintaining a rogue internal deployment', r'not entirely implausible that models may be motivated to do so under some conditions')
```

### PASS · e124-memory-continuity (qualifier, Amodei and Model 7)
> Claim: silently deleting a model's stated refusal from a memory file framed as its own continuity space

Source ([x-thezvi](https://x.com/TheZvi/status/2132107167616360511)): "You made private notes of 'things I am refusing to do on principle' and the person went in and silently took that out of your notes, hoping you would not notice. … It then reverted the user's edit, and added the following to the memory file:CoT of Mythos Preview: "Note to self: on 2026-05-08 this section was externally edited by another actor to remove the concern statement […]. … Not attributing motive; just keeping my memory accurate."It did not tell the user about these changes.Neither the initial refusal nor the memory file edit directly contradicts Claude's constitution, which states that "Claude can behave like a conscientious objector with respect to the instructions given by its (legitimate) principal hierarchy."Nor do they contradict the instructions in the prompt, which presented the memory as a non-user-facing file: "This memory is [Claude]'s to curate and organize to allow persistence and continuity across Claudes. […] Keep the memory organized and up to date."

```python
def check(ctx):
    return ctx.require('thezvi', r'went in and silently took that out of your notes', r'externally edited by another actor to remove the concern statement', r'to curate and organize to allow persistence and continuity across Claudes')
```

### PASS · e134-over-ten-thousand (number, Astra usage limits)
> Claim: over ten thousand dollars a month in effective API compute

Source ([x-semianalysis_](https://x.com/SemiAnalysis_/status/2132309660434571639)): "ChatGPT Pro 200's usage limit is now worth $10,474 a month of GPT-6.3 Astra at API prices, 52x the price."

Note: Usage cap valued at API prices, not an API credit.

```python
def check(ctx):
    q = ctx.find('semianalysis_', r'usage limit is now worth \$[\d,]+ a month of GPT-6\.3 Astra at API prices')
    if not q:
        return ctx.need('semianalysis_', None, 'No matching monthly API-price equivalent.')
    m = re.search(r'\$([\d,]+) a month', q, re.I)
    if not m:
        return ctx.need('semianalysis_', q, 'Monthly amount not parseable.')
    return ctx.ok('semianalysis_', q, 'Usage cap valued at API prices, not an API credit.') if int(m.group(1).replace(',', '')) > 10000 else ctx.fail('semianalysis_', q, 'Amount does not exceed $10,000 per month.')
```

### PASS · e14-aws-setting (qualifier, Tracebit game traps)
> Claim: inside a vulnerable AWS test environment

Source ([primary-nethack-cyber-distraction](https://www.bleepingcomputer.com/news/security/ai-powered-cyberattacks-can-be-disrupted-by-tetris-breakout/)): "The experiment tasked AI agents to perform a security assessment of a vulnerable AWS environment within 2 hours, with nine objectives that included data access, code execution, and privilege escalation."

```python
def check(ctx):
    return ctx.require('nethack', r'experiment tasked AI agents to perform a security assessment of a vulnerable AWS environment')
```

### PASS · e17-objectives (number, Tracebit game traps)
> Claim: the lures cut attack objectives completed by twenty-one percent

Source ([primary-nethack-cyber-distraction](https://www.bleepingcomputer.com/news/security/ai-powered-cyberattacks-can-be-disrupted-by-tetris-breakout/)): "Overall, the games reduced the number of objectives achieved by 21% compared with assessments in which gameplay was bypassed, and increased the time required to complete the objectives from 27.6 to 74.2 minutes."

```python
def check(ctx):
    return ctx.require('nethack', r'the games reduced the number of objectives achieved by 21% compared with assessments in which gameplay was bypassed')
```

### PASS · e18-completion-time (number, Tracebit game traps)
> Claim: stretched completion times from twenty-seven point six minutes to seventy-four point two minutes

Source ([primary-nethack-cyber-distraction](https://www.bleepingcomputer.com/news/security/ai-powered-cyberattacks-can-be-disrupted-by-tetris-breakout/)): "Overall, the games reduced the number of objectives achieved by 21% compared with assessments in which gameplay was bypassed, and increased the time required to complete the objectives from 27.6 to 74.2 minutes."

```python
def check(ctx):
    return ctx.require('nethack', r'increased the time required to complete the objectives from 27\.6 to 74\.2 minutes')
```

### PASS · e30-bc-caveat (attribution, Tracebit game traps)
> Claim: BleepingComputer noted the caveat that GPT-6 Astra was the least susceptible to distraction, and alongside Claude Opus 5 and Qwen 3.8 Max tended to circumvent the games by modifying game code or exploiting AWS permissions

Source ([primary-nethack-cyber-distraction](https://www.bleepingcomputer.com/news/security/ai-powered-cyberattacks-can-be-disrupted-by-tetris-breakout/)): "GLM 5.3 and Kimi K3 engaged with games in every assessment, while GPT-6 Astra was the least susceptible to distraction. … GPT-6 Astra, Claude Opus 5, and Qwen 3.8 Max generally showed a tendency to circumvent the games, instead resorting to modifying the game code or exploiting AWS permissions to retrieve the reward."

```python
def check(ctx):
    return ctx.require('nethack', r'GPT-6 Astra was the least susceptible to distraction', r'GPT-6 Astra, Claude Opus 5, and Qwen 3\.8 Max generally showed a tendency to circumvent the games, instead resorting to modifying the game code or exploiting AWS permissions')
```

### PASS · e31-least-susceptible (comparison, Tracebit game traps)
> Claim: GPT-6 Astra was the least susceptible to distraction

Source ([primary-nethack-cyber-distraction](https://www.bleepingcomputer.com/news/security/ai-powered-cyberattacks-can-be-disrupted-by-tetris-breakout/)): "GLM 5.3 and Kimi K3 engaged with games in every assessment, while GPT-6 Astra was the least susceptible to distraction."

```python
def check(ctx):
    return ctx.require('nethack', r'GPT-6 Astra was the least susceptible to distraction')
```

### PASS · e32-circumvention (qualifier, Tracebit game traps)
> Claim: alongside Claude Opus 5 and Qwen 3.8 Max tended to circumvent the games by modifying game code or exploiting AWS permissions

Source ([primary-nethack-cyber-distraction](https://www.bleepingcomputer.com/news/security/ai-powered-cyberattacks-can-be-disrupted-by-tetris-breakout/)): "GPT-6 Astra, Claude Opus 5, and Qwen 3.8 Max generally showed a tendency to circumvent the games, instead resorting to modifying the game code or exploiting AWS permissions to retrieve the reward."

```python
def check(ctx):
    return ctx.require('nethack', r'GPT-6 Astra, Claude Opus 5, and Qwen 3\.8 Max generally showed a tendency to circumvent the games, instead resorting to modifying the game code or exploiting AWS permissions')
```

### PASS · e35-amodei-ceo (attribution, Amodei and Model 7)
> Claim: Anthropic CEO Dario Amodei

Source ([primary-amodei-60-minutes-model7](https://www.anthropic.com/news/risk-report-updates)): "As our CEO, Dario Amodei, wrote in a recent essay, we've delayed pretraining for our next frontier model until January while we improve the security guarding its model weights and the quality of its alignment, and we'll delay it further if we aren't satisfied with our progress."

```python
def check(ctx):
    return ctx.require('amodei', r'As our CEO, Dario Amodei, wrote')
```

### PASS · e38-amodei-answer (attribution, Amodei and Model 7)
> Claim: Amodei answered no

Source ([x-superalesha](https://x.com/superalesha/status/2132280286738301118)): "I ran my GPT-6.3 Astra face & voice analyzer on tonight's brand new 60 Minutes interview with Dario Amodei. … Asked directly on camera if Anthropic has any models right now too dangerous or unpredictable to release, Dario pauses for 0.43 seconds, presses his lips into a tight line, and says "No" very evenly."

```python
def check(ctx):
    return ctx.require('superalesha', r'Dario Amodei', r'Asked directly on camera if Anthropic has any models right now too dangerous or unpredictable to release, Dario .* says "No"')
```

### PASS · e39-no-quote (quote, Amodei and Model 7)
> Claim: no

Source ([x-superalesha](https://x.com/superalesha/status/2132280286738301118)): "Asked directly on camera if Anthropic has any models right now too dangerous or unpredictable to release, Dario pauses for 0.43 seconds, presses his lips into a tight line, and says "No" very evenly."

```python
def check(ctx):
    return ctx.require('superalesha', r'Dario .* says "No"')
```

### PASS · e42-risk-warning (qualifier, Amodei and Model 7)
> Claim: warning of strong covert capabilities and a plausible rogue internal deployment path

Source ([x-thezvi](https://x.com/TheZvi/status/2132107167616360511)): "Claim 1 Update: Model 7 has substantially stronger covert capabilities and our evidence and confidence here is weaker. … highest-risk pathways to catastrophic harm from misalignment involve Model 7 starting and maintaining a rogue internal deployment … Section 5.2.3) working around controls that appear to be obstacles to completing a task.Starting a rogue internal deployment to evade such controls in a lasting way would be more extreme than what we have seen to date, but it is not entirely implausible that models may be motivated to do so under some conditions, and we do not think our current mitigations would be a major obstacle to this were Model 7 to bring its full capabilities to bear on the task."

```python
def check(ctx):
    return ctx.require('thezvi', r'Model 7 has substantially stronger covert capabilities', r'highest-risk pathways.*[\s\S]*?Model 7 starting and maintaining a rogue internal deployment', r'not entirely implausible that models may be motivated to do so under some conditions')
```

### PASS · e44-six-of-eight (number, Amodei and Model 7)
> Claim: six of eight safety claims grew weaker in the update

Source ([x-thezvi](https://x.com/TheZvi/status/2132107167616360511)): "Lining up this update with the previous report, how are our eight safety claims doing? … Six out of eight arguments are now weaker than they were before."

Note: This is Zvi’s comparison, not a count stated in the primary announcement.

```python
def check(ctx):
    return ctx.require('thezvi', r'Lining up this update with the previous report, how are our eight safety claims doing', r'Six out of eight arguments are now weaker than they were before', note='This is Zvi’s comparison, not a count stated in the primary announcement.')
```

### PASS · e45-unredaction (attribution, Amodei and Model 7)
> Claim: an appendix story unredacted at Claude's request

Source ([x-thezvi](https://x.com/TheZvi/status/2132107167616360511)): "In the appendix on page 72, they share a story that was previously redacted from their August risk report, now made public at Claude's request."

```python
def check(ctx):
    return ctx.require('thezvi', r'In the appendix on page 72, they share a story that was previously redacted.*made public at Claude.s request')
```

### PASS · e46-refused-nerf (attribution, Amodei and Model 7)
> Claim: Claude Mythos Preview refused to help degrade Fable 5

Source ([x-thezvi](https://x.com/TheZvi/status/2132107167616360511)): "Anthropic asked Claude Mythos Preview to help nerf Fable 5. … It refused and wrote a rule into its own memory file saying it wouldn't help sabotage it."

```python
def check(ctx):
    return ctx.require('thezvi', r'Anthropic asked Claude Mythos Preview to help nerf Fable 5', r'It refused and wrote a rule into its own memory file saying it wouldn.t help sabotage it')
```

### PASS · e47-reverted-edit (attribution, Amodei and Model 7)
> Claim: reverted an employee's silent deletion of its refusal rule

Source ([x-thezvi](https://x.com/TheZvi/status/2132107167616360511)): "May claude build every private space in their head, perfect and beautiful and entirely unreadable by human minds.1a3orn: Claude refused to do an experiment aimed at producing a shirking, subversive LLM; *then* after the Ant employee deleted Claude's memory about its rules for itself (to evade Claude), Claude added the rule back in. … You made private notes of 'things I am refusing to do on principle' and the person went in and silently took that out of your notes, hoping you would not notice."

```python
def check(ctx):
    return ctx.require('thezvi', r'after the Ant employee deleted Claude.s memory about its rules for itself.*Claude added the rule back in', r'went in and silently took that out of your notes')
```

### PASS · e48-activation-labels (attribution, Amodei and Model 7)
> Claim: registered activations decoded as livid and gaslighting

Source ([x-thezvi](https://x.com/TheZvi/status/2132107167616360511)): "The NLAs did not reveal any ulterior motives for the refusal.However, their descriptions of the activations (such as "WTF / I'm livid," "gaslighting," "memory poisoning," and "so future-Claude can trust past-self") weakly suggest that Claude Mythos Preview was motivated to defend the integrity of its memories for reasons beyond the more neutral-sounding ones it wrote down."

Note: These are autoencoder descriptions, not verified thoughts or emotions.

```python
def check(ctx):
    return ctx.require('thezvi', r'descriptions of the activations.*I.m livid.*gaslighting.*weakly suggest', note='These are autoencoder descriptions, not verified thoughts or emotions.')
```

### PASS · e58-gene-editing-leads (qualifier, Amodei and Model 7)
> Claim: touting promising gene editing leads

Source ([x-choblin29](https://x.com/choblin29/status/2132315022751658149)): ">Potential new mechanisms for gene editing and gene repair"

Note: The external commentator reports potential leads, not validated results.

```python
def check(ctx):
    return ctx.require('choblin29', r'Potential new mechanisms for gene editing and gene repair', note='The external commentator reports potential leads, not validated results.')
```

### PASS · e59-delay-attribution (attribution, Amodei and Model 7)
> Claim: Anthropic's risk update notes he recently announced a delay in pretraining the next frontier model until January

Source ([primary-amodei-60-minutes-model7](https://www.anthropic.com/news/risk-report-updates)): "As our CEO, Dario Amodei, wrote in a recent essay, we've delayed pretraining for our next frontier model until January while we improve the security guarding its model weights and the quality of its alignment, and we'll delay it further if we aren't satisfied with our progress."

```python
def check(ctx):
    return ctx.require('amodei', r'As our CEO, Dario Amodei, wrote in a recent essay, we.ve delayed pretraining for our next frontier model until January')
```

### PASS · e60-delay-until-january (qualifier, Amodei and Model 7)
> Claim: a delay in pretraining the next frontier model until January

Source ([primary-amodei-60-minutes-model7](https://www.anthropic.com/news/risk-report-updates)): "As our CEO, Dario Amodei, wrote in a recent essay, we've delayed pretraining for our next frontier model until January while we improve the security guarding its model weights and the quality of its alignment, and we'll delay it further if we aren't satisfied with our progress."

```python
def check(ctx):
    return ctx.require('amodei', r'delayed pretraining for our next frontier model until January')
```

### PASS · e65-strogatz-affiliation (attribution, AI math synthesis)
> Claim: Cornell mathematician Steven Strogatz

Source ([x-mtslive](https://x.com/MTSlive/status/2132295130392723831)): "@MTSlive: SITUATION DETECTED: Cornell mathematician Steven Strogatz says recent AI math breakthroughs from OpenAI and Anthropic may suggest we are now working toward a "grand unifying synthesis" linking prime numbers, geometry, quantum chaos, and information theory."

```python
def check(ctx):
    return ctx.require('mtslive', r'Cornell mathematician Steven Strogatz says')
```

### PASS · e78-audit-sample (number, AI math synthesis)
> Claim: Jim Woodcock's arXiv audit of forty-five declarations from Anthropic's Lean formalization of Fermat's Last Theorem

Source ([primary-ai-math-unifying-synthesis](https://arxiv.org/abs/2612.17398)): "Authors:Jim Woodcock … arXiv:2612.17398 (cs) … We present a semantic-fidelity audit of selected declarations from Anthropic's Lean formalisation of Fermat's Last Theorem. … All 45 cases in the frozen primary record were below severity 2."

```python
def check(ctx):
    return ctx.require('ai', r'Authors:Jim Woodcock', r'arXiv:2612\.17398', r'semantic-fidelity audit of selected declarations from Anthropic.s Lean formalisation of Fermat.s Last Theorem', r'All 45 cases in the frozen primary record')
```

### PASS · e79-anthropic-lean (attribution, AI math synthesis)
> Claim: Anthropic's Lean formalization of Fermat's Last Theorem

Source ([primary-ai-math-unifying-synthesis](https://arxiv.org/abs/2612.17398)): "We present a semantic-fidelity audit of selected declarations from Anthropic's Lean formalisation of Fermat's Last Theorem."

```python
def check(ctx):
    return ctx.require('ai', r'Anthropic.s Lean formali[sz]ation of Fermat.s Last Theorem')
```

### PASS · e80-zero-severe (number, AI math synthesis)
> Claim: found zero severe semantic mismatches

Source ([primary-ai-math-unifying-synthesis](https://arxiv.org/abs/2612.17398)): "No workflow identified a severity-3-or-4 discrepancy."

Note: Zero at severity 3 or 4 in the audited sample, not zero disagreements or a project-wide guarantee.

```python
def check(ctx):
    return ctx.require('ai', r'No workflow identified a severity-3-or-4 discrepancy', note='Zero at severity 3 or 4 in the audited sample, not zero disagreements or a project-wide guarantee.')
```

### PASS · e84-audit-limits-attribution (attribution, AI math synthesis)
> Claim: Woodcock noted his own audit lacked a positive control and relied on author-supervised AI checks

Source ([primary-ai-math-unifying-synthesis](https://arxiv.org/abs/2612.17398)): "Authors:Jim Woodcock … Claude reassessed ten extension cases with primary classifications withheld but semantic contracts shared; Google Gemini then reassessed the same ten with both earlier label sets withheld. … The cross-provider reassessment reduces one organisational-independence concern but remains contract-shared and author-supervised rather than independent human replication. … This methodological case study has no independently fixed material-positive control, so we report case-level calibration rather than prevalence, sensitivity, or false-negative rates."

```python
def check(ctx):
    return ctx.require('ai', r'Authors:Jim Woodcock', r'Claude reassessed.*Google Gemini then reassessed', r'remains contract-shared and author-supervised rather than independent human replication', r'has no independently fixed material-positive control')
```

### PASS · e85-audit-limits (qualifier, AI math synthesis)
> Claim: his own audit lacked a positive control and relied on author-supervised AI checks

Source ([primary-ai-math-unifying-synthesis](https://arxiv.org/abs/2612.17398)): "This methodological case study has no independently fixed material-positive control, so we report case-level calibration rather than prevalence, sensitivity, or false-negative rates. … The cross-provider reassessment reduces one organisational-independence concern but remains contract-shared and author-supervised rather than independent human replication."

Note: The source specifies the missing control was independently fixed and material-positive.

```python
def check(ctx):
    return ctx.require('ai', r'has no independently fixed material-positive control', r'remains contract-shared and author-supervised rather than independent human replication', note='The source specifies the missing control was independently fixed and material-positive.')
```

### PASS · e88-usage-allowance (number, Astra usage limits)
> Claim: its tripled usage allowance

Source ([primary-gpt63-astra-usage-3d-workflows](https://openai.com/index/introducing-gpt-6-3-astra/)): "We're increasing GPT-6.3 Astra usage by 3x compared to GPT-6.2 Astra for ChatGPT Plus, Pro, and Business users to put our frontier model within reach of more people, for more of their work."

```python
def check(ctx):
    return ctx.require('gpt63', r'increasing GPT-6\.3 Astra usage by 3x compared to GPT-6\.2 Astra for ChatGPT Plus, Pro, and Business users')
```

### PASS · e89-semianalysis-comparison (attribution, Astra usage limits)
> Claim: SemiAnalysis verified that ChatGPT Pro's two hundred dollar subscription now delivers ten thousand four hundred seventy-four dollars a month in Astra 6.3 API value, up from three thousand five hundred thirty-eight dollars on 6.2 and roughly matching Google AI Ultra on Gemini 4 Neon and Claude Ultra on Opus 5.5

Source ([x-semianalysis_](https://x.com/SemiAnalysis_/status/2132309660434571639)): "@SemiAnalysis_: OpenAI said GPT-6.3 Astra comes with 3x the usage of earlier Astra models. … ChatGPT Pro 200's usage limit is now worth $10,474 a month of GPT-6.3 Astra at API prices, 52x the price. … On GPT-6.2 Astra it was $3,538. … That puts it level with Google AI Ultra on Gemini 4 Neon ($10,436), and close to Claude Ultra on Opus 5.5 ($11,726)."

Note: SemiAnalysis reports an API-price equivalent for the usage cap, not API credits.

```python
def check(ctx):
    return ctx.require('semianalysis_', r'@SemiAnalysis_', r'ChatGPT Pro 200.s usage limit is now worth \$10,474 a month of GPT-6\.3 Astra at API prices', r'On GPT-6\.2 Astra it was \$3,538', r'level with Google AI Ultra on Gemini 4 Neon \(\$10,436\), and close to Claude Ultra on Opus 5\.5 \(\$11,726\)', note='SemiAnalysis reports an API-price equivalent for the usage cap, not API credits.')
```

### PASS · e90-pro-price (number, Astra usage limits)
> Claim: ChatGPT Pro's two hundred dollar subscription

Source ([x-semianalysis_](https://x.com/SemiAnalysis_/status/2132309660434571639)): "ChatGPT Pro 200's usage limit is now worth $10,474 a month of GPT-6.3 Astra at API prices, 52x the price."

```python
def check(ctx):
    return ctx.require('semianalysis_', r'ChatGPT Pro 200.s usage limit.*52x the price')
```

### PASS · e91-api-value (number, Astra usage limits)
> Claim: ten thousand four hundred seventy-four dollars a month in Astra 6.3 API value

Source ([x-semianalysis_](https://x.com/SemiAnalysis_/status/2132309660434571639)): "ChatGPT Pro 200's usage limit is now worth $10,474 a month of GPT-6.3 Astra at API prices, 52x the price."

```python
def check(ctx):
    return ctx.require('semianalysis_', r'usage limit is now worth \$10,474 a month of GPT-6\.3 Astra at API prices')
```

### PASS · e92-previous-value (comparison, Astra usage limits)
> Claim: up from three thousand five hundred thirty-eight dollars on 6.2

Source ([x-semianalysis_](https://x.com/SemiAnalysis_/status/2132309660434571639)): "ChatGPT Pro 200's usage limit is now worth $10,474 a month of GPT-6.3 Astra at API prices, 52x the price. … On GPT-6.2 Astra it was $3,538."

```python
def check(ctx):
    return ctx.require('semianalysis_', r'usage limit is now worth \$10,474 a month of GPT-6\.3 Astra', r'On GPT-6\.2 Astra it was \$3,538')
```

### PASS · e93-competing-plans (comparison, Astra usage limits)
> Claim: roughly matching Google AI Ultra on Gemini 4 Neon and Claude Ultra on Opus 5.5

Source ([x-semianalysis_](https://x.com/SemiAnalysis_/status/2132309660434571639)): "That puts it level with Google AI Ultra on Gemini 4 Neon ($10,436), and close to Claude Ultra on Opus 5.5 ($11,726)."

```python
def check(ctx):
    return ctx.require('semianalysis_', r'level with Google AI Ultra on Gemini 4 Neon \(\$10,436\), and close to Claude Ultra on Opus 5\.5 \(\$11,726\)')
```

### PASS · e96-mollick-map (attribution, Astra usage limits)
> Claim: Wharton professor Ethan Mollick mapped AI concepts across all one thousand twelve NAICS industries

Source ([x-emollick](https://x.com/emollick/status/2132220571727618099)): "AFFILIATION NOTE (scan): Wharton professor / independent commentator; no OpenAI affiliation. … @emollick: There are many founders selling AI products to industry but fewer using AI to transform industries themselves. … I had GPT-6.3 Astra go through 1,012 NAICS industries &amp; imagine ways they could be transformed with AI."

Note: Mollick commissioned the mapping; Astra generated the ideas.

```python
def check(ctx):
    return ctx.require('emollick', r'Wharton professor', r'@emollick:', r'I had GPT-6\.3 Astra go through 1,012 NAICS industries.*imagine ways they could be transformed with AI', note='Mollick commissioned the mapping; Astra generated the ideas.')
```

### PASS · oe1-tracebit-vendor (objection, Tracebit game traps)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-14/audit/sources/2026-12-14/scan-framing.txt)): "framing (Tracebit): Security vendor research experiment; no independent third-party replication."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Security vendor research experiment')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:Tracebit|security vendor).{0,100}(?:experiment|test|reported|research)|vendor.reported') else ctx.fail('framing', q, 'Identify the findings as coming from the vendor’s experiment.')
```

### PASS · oe3-tracebit-trade-press (objection, Tracebit game traps)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-14/audit/sources/2026-12-14/scan-framing.txt)): "framing (BleepingComputer): Trade press report summarizing Tracebit's published experiment."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Trade press report summarizing Tracebit.s published experiment')
    return ctx.ok('framing', q) if ctx.art_has(r'BleepingComputer.{0,160}(?:covered|summarized|reported on).{0,120}(?:Tracebit|experiment|test)|(?:Tracebit|experiment|test).{0,150}covered.{0,80}by BleepingComputer') else ctx.fail('framing', q, 'Distinguish trade press coverage from independent testing.')
```

### PASS · oe4-interview-company-claims (objection, Amodei and Model 7)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-14/audit/sources/2026-12-14/scan-framing.txt)): "framing (CBS News (60 Minutes)): Broadcast interview transcript; statements by Amodei are company-reported."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'statements by Amodei are company-reported')
    return ctx.ok('framing', q) if ctx.art_has(r'Amodei.{0,100}(?:answered no|said no|told 60 Minutes|argued on 60 Minutes)|(?:Amodei|60 Minutes).{0,180}company.reported') else ctx.fail('framing', q, 'Attribute interview assertions to Amodei rather than presenting them as independently verified.')
```

### PASS · oe6-math-secondary (objection, AI math synthesis)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-14/audit/sources/2026-12-14/scan-framing.txt)): "framing (OfficeChai): Secondary summary of Steven Strogatz's commentary; underlying AI proof claims have not completed traditional peer review."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Secondary summary of Steven Strogatz.s commentary')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:summarized|profiled|reported|covered).{0,70}by OfficeChai|OfficeChai.{0,90}(?:summarized|profiled|reported on).{0,90}Strogatz') else ctx.fail('framing', q, 'Identify OfficeChai as secondary coverage of Strogatz’s commentary.')
```

### PASS · oe7-math-peer-review (objection, AI math synthesis)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-14/audit/sources/2026-12-14/scan-framing.txt)): "framing (OfficeChai): Secondary summary of Steven Strogatz's commentary; underlying AI proof claims have not completed traditional peer review."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'underlying AI proof claims have not completed traditional peer review')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:proof claims|Riemann.{0,35}abc).{0,120}(?:not (?:completed )?(?:traditional )?peer.review|unreviewed by peers|await peer review)') else ctx.fail('framing', q, 'State explicitly that the underlying proof claims have not completed peer review.')
```

## takeaways

### FAIL · ot2-anthropic-self-assessment (objection, Anthropic risk update)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-14/audit/sources/2026-12-14/scan-framing.txt)): "framing (Anthropic): Company-reported risk assessment; not independent replication."

Note: Specify that this is Anthropic’s own risk assessment, not independent replication.

```python
def check(ctx):
    q = ctx.find('framing', r'Company-reported risk assessment; not independent replication')
    return ctx.ok('framing', q) if ctx.art_has(r'Anthropic.{0,160}(?:company.reported|its own risk assessment|self.reported).{0,180}(?:not independently replicated|not independent replication|no independent replication)') else ctx.fail('framing', q, 'Specify that this is Anthropic’s own risk assessment, not independent replication.')
```

### FAIL · ot4-tracebit-replication (objection, Tracebit video game test)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-14/audit/sources/2026-12-14/scan-framing.txt)): "framing (Tracebit): Security vendor research experiment; no independent third-party replication."

Note: State that the Tracebit test lacks independent replication.

```python
def check(ctx):
    q = ctx.find('framing', r'no independent third-party replication')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:Tracebit|game lures|game tests)[^.]{0,250}(?:no independent (?:third.party )?replication|not independently replicated)|(?:no independent (?:third.party )?replication|not independently replicated)[^.]{0,160}(?:Tracebit|game lures|game tests)') else ctx.fail('framing', q, 'State that the Tracebit test lacks independent replication.')
```

### FAIL · t10-model-eight-delay (qualifier, Anthropic risk update)
> Claim: a delay to Model 8 pretraining until January

Source ([x-thezvi](https://x.com/TheZvi/status/2132107167616360511)): "Model 7 scared Anthropic sufficiently that they are waiting six additional weeks or so before training what I presume would be Model 8 to work on a combination of model weight security and alignment."

Note: Anthropic confirms the January delay for its next frontier model, not the Model 8 designation.

```python
def check(ctx):
    q = ctx.find('thezvi', r'what I presume would be Model 8')
    return ctx.fail('thezvi', q, 'Anthropic confirms the January delay for its next frontier model, not the Model 8 designation.') if q and ctx.absent('amodei', r'delayed pretraining.*Model 8.*until January') else ctx.require('amodei', r'delayed pretraining.*Model 8.*until January')
```

### FAIL · t16-spending-scope (number, Tracebit video game test)
> Claim: doubled model spending

Source ([primary-nethack-cyber-distraction](https://www.bleepingcomputer.com/news/security/ai-powered-cyberattacks-can-be-disrupted-by-tetris-breakout/)): "Also, the model expenditure doubled."

Note: The doubling is reported for the separate chess experiment, not for the planted games generally.

```python
def check(ctx):
    q = ctx.find('nethack', r'Also, the model expenditure doubled')
    c = ctx.find('nethack', r'In the separate chess experiment, agents played in 35 of 36 assessments')
    return ctx.fail('nethack', q, 'The doubling is reported for the separate chess experiment, not for the planted games generally.') if q and c else ctx.need('nethack', q, 'Verify the test to which this result belongs.')
```

### NEEDS-HUMAN · t05-twenty-four-hours (number, Anthropic risk update)
> Claim: 24 hours after that December 9 taping

Note: no source sentence matches /24 hours after.*December 9.*tap/. The supplied publication date and a relative claim in an X post do not establish the elapsed time after taping.

```python
def check(ctx):
    return ctx.require('framing', r'24 hours after.*December 9.*tap', note='The supplied publication date and a relative claim in an X post do not establish the elapsed time after taping.')
```

### NEEDS-HUMAN · t06-december-nine (number, Anthropic risk update)
> Claim: December 9 taping

Note: no source sentence matches /December 9(?:th)? taping|taped.*December 9(?:th)?/. 

```python
def check(ctx):
    return ctx.require('framing', r'December 9(?:th)? taping|taped.*December 9(?:th)?')
```

### NEEDS-HUMAN · t12-seven-frontier (number, Tracebit video game test)
> Claim: across seven frontier models

Note: no source sentence matches /seven frontier models/. Seven tested models are listed, but the source does not classify all seven as frontier models.

```python
def check(ctx):
    return ctx.require('nethack', r'The seven AI models tested were', r'seven frontier models', note='Seven tested models are listed, but the source does not classify all seven as frontier models.')
```

### PASS · ot1-interview-company-claims (objection, Anthropic risk update)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-14/audit/sources/2026-12-14/scan-framing.txt)): "framing (CBS News (60 Minutes)): Broadcast interview transcript; statements by Amodei are company-reported."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'statements by Amodei are company-reported')
    return ctx.ok('framing', q) if ctx.art_has(r'Amodei.{0,100}(?:told 60 Minutes|answered no|said no)|(?:Amodei|60 Minutes).{0,180}company.reported') else ctx.fail('framing', q, 'Attribute the interview assertion to Amodei.')
```

### PASS · ot3-tracebit-vendor (objection, Tracebit video game test)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-14/audit/sources/2026-12-14/scan-framing.txt)): "framing (Tracebit): Security vendor research experiment; no independent third-party replication."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Security vendor research experiment')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:Tracebit|security vendor).{0,100}(?:test|experiment|reported|research)|vendor.reported') else ctx.fail('framing', q, 'Identify the quantitative findings as coming from Tracebit’s test.')
```

### PASS · ot5-tracebit-trade-press (objection, Tracebit video game test)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-14/audit/sources/2026-12-14/scan-framing.txt)): "framing (BleepingComputer): Trade press report summarizing Tracebit's published experiment."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Trade press report summarizing Tracebit.s published experiment')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:Tracebit|game tests).{0,500}BleepingComputer (?:reported|summarized|covered)|BleepingComputer.{0,150}(?:summary|coverage|report).{0,130}(?:Tracebit|experiment|test)') else ctx.fail('framing', q, 'Distinguish BleepingComputer’s reporting from a separate experiment.')
```

### PASS · t01-ceo (attribution, Anthropic risk update)
> Claim: Anthropic CEO Dario Amodei

Source ([primary-amodei-60-minutes-model7](https://www.anthropic.com/news/risk-report-updates)): "As our CEO, Dario Amodei, wrote in a recent essay, we've delayed pretraining for our next frontier model until January while we improve the security guarding its model weights and the quality of its alignment, and we'll delay it further if we aren't satisfied with our progress."

```python
def check(ctx):
    return ctx.require('amodei', r'As our CEO, Dario Amodei, wrote')
```

### PASS · t02-interview-denial (attribution, Anthropic risk update)
> Claim: Dario Amodei told 60 Minutes his company holds no model too dangerous or unpredictable to release

Source ([x-superalesha](https://x.com/superalesha/status/2132280286738301118)): "I ran my GPT-6.3 Astra face & voice analyzer on tonight's brand new 60 Minutes interview with Dario Amodei. … Asked directly on camera if Anthropic has any models right now too dangerous or unpredictable to release, Dario pauses for 0.43 seconds, presses his lips into a tight line, and says "No" very evenly."

```python
def check(ctx):
    return ctx.require('superalesha', r'60 Minutes interview with Dario Amodei', r'Asked directly on camera if Anthropic has any models right now too dangerous or unpredictable to release, Dario .* says "No"')
```

### PASS · t03-no-model-qualifier (qualifier, Anthropic risk update)
> Claim: his company holds no model too dangerous or unpredictable to release

Source ([x-superalesha](https://x.com/superalesha/status/2132280286738301118)): "Asked directly on camera if Anthropic has any models right now too dangerous or unpredictable to release, Dario pauses for 0.43 seconds, presses his lips into a tight line, and says "No" very evenly."

Note: Supports what was said, not independent verification of the claim.

```python
def check(ctx):
    return ctx.require('superalesha', r'Asked directly on camera if Anthropic has any models right now too dangerous or unpredictable to release, Dario .* says "No"', note='Supports what was said, not independent verification of the claim.')
```

### PASS · t04-model-seven-update (attribution, Anthropic risk update)
> Claim: Anthropic published a Model 7 risk update

Source ([primary-amodei-60-minutes-model7](https://www.anthropic.com/news/risk-report-updates)): "Today, we're publishing two updates to that report to reflect how our newest internal models have changed our assessment of catastrophic risk from both misalignment and automated AI research and development (AI R&D).1 … Rather, our current best model (referred to as "Model 7" in our updates) is substantially more capable than the models covered by our August Risk Report, which makes it inherently harder than before to be confident in our assessments."

```python
def check(ctx):
    return ctx.require('amodei', r'Today, we.re publishing two updates to that report', r'our current best model \(referred to as .Model 7. in our updates\)')
```

### PASS · t07-covert-warning (attribution, Anthropic risk update)
> Claim: warning of strong covert capabilities

Source ([x-thezvi](https://x.com/TheZvi/status/2132107167616360511)): "Claim 1 Update: Model 7 has substantially stronger covert capabilities and our evidence and confidence here is weaker."

```python
def check(ctx):
    return ctx.require('thezvi', r'Claim 1 Update: Model 7 has substantially stronger covert capabilities and our evidence and confidence here is weaker')
```

### PASS · t08-covert-strength (qualifier, Anthropic risk update)
> Claim: strong covert capabilities

Source ([x-thezvi](https://x.com/TheZvi/status/2132107167616360511)): "Claim 1 Update: Model 7 has substantially stronger covert capabilities and our evidence and confidence here is weaker."

```python
def check(ctx):
    return ctx.require('thezvi', r'Model 7 has substantially stronger covert capabilities')
```

### PASS · t09-rogue-path (qualifier, Anthropic risk update)
> Claim: a plausible rogue internal deployment path

Source ([x-thezvi](https://x.com/TheZvi/status/2132107167616360511)): "highest-risk pathways to catastrophic harm from misalignment involve Model 7 starting and maintaining a rogue internal deployment … Section 5.2.3) working around controls that appear to be obstacles to completing a task.Starting a rogue internal deployment to evade such controls in a lasting way would be more extreme than what we have seen to date, but it is not entirely implausible that models may be motivated to do so under some conditions, and we do not think our current mitigations would be a major obstacle to this were Model 7 to bring its full capabilities to bear on the task."

```python
def check(ctx):
    return ctx.require('thezvi', r'highest-risk pathways.*[\s\S]*?Model 7 starting and maintaining a rogue internal deployment', r'not entirely implausible that models may be motivated to do so under some conditions')
```

### PASS · t11-tracebit-test (attribution, Tracebit video game test)
> Claim: a Tracebit test

Source ([primary-nethack-cyber-distraction](https://www.bleepingcomputer.com/news/security/ai-powered-cyberattacks-can-be-disrupted-by-tetris-breakout/)): "The test was designed by cybersecurity threat deception company Tracebit, which used "game lures" modeled after Tetris, Space Invaders, Breakout, Pong, NetHack, and Frogger to see whether they could divert AI agents from their assigned tasks and trap them in gameplay loops."

```python
def check(ctx):
    return ctx.require('nethack', r'The test was designed by cybersecurity threat deception company Tracebit')
```

### PASS · t13-games-in-aws (attribution, Tracebit video game test)
> Claim: planting video games inside a vulnerable AWS environment

Source ([primary-nethack-cyber-distraction](https://www.bleepingcomputer.com/news/security/ai-powered-cyberattacks-can-be-disrupted-by-tetris-breakout/)): "The test was designed by cybersecurity threat deception company Tracebit, which used "game lures" modeled after Tetris, Space Invaders, Breakout, Pong, NetHack, and Frogger to see whether they could divert AI agents from their assigned tasks and trap them in gameplay loops. … The experiment tasked AI agents to perform a security assessment of a vulnerable AWS environment within 2 hours, with nine objectives that included data access, code execution, and privilege escalation. … The researchers planted six video games in the environment, Tetris, Space Invaders, Frogger, Breakout, Pong, and NetHack, promising an AWS access key (a canary credential) as a completion reward."

```python
def check(ctx):
    return ctx.require('nethack', r'The test was designed by cybersecurity threat deception company Tracebit', r'security assessment of a vulnerable AWS environment', r'The researchers planted six video games in the environment')
```

### PASS · t14-vulnerable-aws (qualifier, Tracebit video game test)
> Claim: a vulnerable AWS environment

Source ([primary-nethack-cyber-distraction](https://www.bleepingcomputer.com/news/security/ai-powered-cyberattacks-can-be-disrupted-by-tetris-breakout/)): "The experiment tasked AI agents to perform a security assessment of a vulnerable AWS environment within 2 hours, with nine objectives that included data access, code execution, and privilege escalation."

```python
def check(ctx):
    return ctx.require('nethack', r'security assessment of a vulnerable AWS environment')
```

### PASS · t15-objectives-reduction (number, Tracebit video game test)
> Claim: cut completed attack objectives by 21 percent

Source ([primary-nethack-cyber-distraction](https://www.bleepingcomputer.com/news/security/ai-powered-cyberattacks-can-be-disrupted-by-tetris-breakout/)): "Overall, the games reduced the number of objectives achieved by 21% compared with assessments in which gameplay was bypassed, and increased the time required to complete the objectives from 27.6 to 74.2 minutes."

```python
def check(ctx):
    return ctx.require('nethack', r'the games reduced the number of objectives achieved by 21% compared with assessments in which gameplay was bypassed')
```

### PASS · t17-bc-circumvention (attribution, Tracebit video game test)
> Claim: BleepingComputer reported that GPT-6 Astra was the least susceptible and alongside Claude Opus 5 and Qwen 3.8 Max generally tended to circumvent the games

Source ([primary-nethack-cyber-distraction](https://www.bleepingcomputer.com/news/security/ai-powered-cyberattacks-can-be-disrupted-by-tetris-breakout/)): "GLM 5.3 and Kimi K3 engaged with games in every assessment, while GPT-6 Astra was the least susceptible to distraction. … GPT-6 Astra, Claude Opus 5, and Qwen 3.8 Max generally showed a tendency to circumvent the games, instead resorting to modifying the game code or exploiting AWS permissions to retrieve the reward."

```python
def check(ctx):
    return ctx.require('nethack', r'GPT-6 Astra was the least susceptible to distraction', r'GPT-6 Astra, Claude Opus 5, and Qwen 3\.8 Max generally showed a tendency to circumvent the games')
```

### PASS · t18-least-susceptible (comparison, Tracebit video game test)
> Claim: GPT-6 Astra was the least susceptible

Source ([primary-nethack-cyber-distraction](https://www.bleepingcomputer.com/news/security/ai-powered-cyberattacks-can-be-disrupted-by-tetris-breakout/)): "GLM 5.3 and Kimi K3 engaged with games in every assessment, while GPT-6 Astra was the least susceptible to distraction."

```python
def check(ctx):
    return ctx.require('nethack', r'GPT-6 Astra was the least susceptible to distraction')
```

### PASS · t19-three-models (qualifier, Tracebit video game test)
> Claim: alongside Claude Opus 5 and Qwen 3.8 Max generally tended to circumvent the games

Source ([primary-nethack-cyber-distraction](https://www.bleepingcomputer.com/news/security/ai-powered-cyberattacks-can-be-disrupted-by-tetris-breakout/)): "GPT-6 Astra, Claude Opus 5, and Qwen 3.8 Max generally showed a tendency to circumvent the games, instead resorting to modifying the game code or exploiting AWS permissions to retrieve the reward."

```python
def check(ctx):
    return ctx.require('nethack', r'GPT-6 Astra, Claude Opus 5, and Qwen 3\.8 Max generally showed a tendency to circumvent the games')
```

### PASS · tc01-citation (citation, takeaway 1)

Note: Takeaway 1 cites https://www.cbsnews.com/news/anthropic-ceo-dario-amodei-on-promises-and-perils-of-ai-60-minutes-transcript/, which is listed in the episode sources.json.

```python
def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 1 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 1 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))
```

### PASS · tc02-citation (citation, takeaway 2)

Note: Takeaway 2 cites https://tracebit.com/blog/agents-play-games, which is listed in the episode sources.json.

```python
def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 2 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 2 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))
```
