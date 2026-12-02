# Executable audit, Daily State of AI 2026-12-02

Each claim is tested by a deterministic Python check against snapshotted source texts and X posts. PASS = the source sentence quoted supports the claim; FAIL = the source contradicts it or a required caveat is missing; NEEDS-HUMAN = opinion or not decidable by string/number match.

| artifact | PASS | FAIL | NEEDS-HUMAN | ERROR |
|---|---|---|---|---|
| episode | 48 | 9 | 35 | 0 |
| takeaways | 20 | 1 | 6 | 0 |

## Sources
- `primary-amazon-ergo-open-weights`: [Open-Weight LLM - Amazon Ergo - AWS](https://aws.amazon.com/products/ergo/) (sha256 be9c37e9d7c4…)
- `x-nmatt0`: [X post by @nmatt0 (Matt Brown)](https://x.com/nmatt0/status/2127887962679697664) (sha256 c8e70686861e…)
- `x-natolambert`: [X post by @natolambert (Nathan Lambert)](https://x.com/natolambert/status/2127927365929972024) (sha256 1337bbea7c13…)
- `x-ramez`: [X post by @ramez (Ramez Naam)](https://x.com/ramez/status/2127986763235041293) (sha256 bb2d0a249bf7…)
- `primary-deepmind-cellgemma-open`: [google/cellgemma-e4b Model Card](https://huggingface.co/google/cellgemma-e4b) (sha256 fc2693fe5842…)
- `x-googledeepmind`: [X post by @GoogleDeepMind (Google DeepMind)](https://x.com/GoogleDeepMind/status/2127810443485851867) (sha256 f9fcce692dfb…)
- `primary-pocketrl-single-gpu-rlvr`: [PocketRL: Training a 7B Language Model with Reinforcement Learning on One RTX 5090](https://arxiv.org/abs/2611.37942) (sha256 a6898d48dd3f…)
- `x-singularityhack`: [X post by @singularityhack (0xJustice.eth 👹🔥)](https://x.com/singularityhack/status/2127851545601404993) (sha256 40473bd8ad08…)
- `x-jeffbezos`: [X post by @JeffBezos](https://x.com/JeffBezos/status/2127828099622695164) (sha256 44b97e84378c…)
- `scan-framing`: [Morning X-first scan: verification framing per story](https://www.signalandnoise.email/content/daily-state/2026-12-02/audit/sources/2026-12-02/scan-framing.txt) (sha256 5b31797cd48e…)

## episode

### FAIL · e27-gpu-rental-rate (number, PocketRL)
> Claim: GPU rentals run roughly thirty cents an hour

Source ([x-singularityhack](https://x.com/singularityhack/status/2127851545601404993)): "@Marcinald (0 likes): @MathmoKiwi @singularityhack you can rent for 30 cents per hour"

Note: A reply saying a card can be rented at that rate is narrower than a claim about typical GPU rental prices.

```python
def check(ctx):
    q = ctx.find('singularityhack', r'@Marcinald.*you can rent for 30 cents per hour')
    if q:
        return ctx.fail('singularityhack', q, 'A reply saying a card can be rented at that rate is narrower than a claim about typical GPU rental prices.')
    return ctx.need('singularityhack', None, 'No representative rental-price evidence found.')
```

### FAIL · e38-residual-versus-background (comparison, CellGemma)
> Claim: Rather than wasting capacity predicting thousands of steady background genes, CellGemma only ranks the genes that shift up or down from a dataset average

Source ([primary-deepmind-cellgemma-open](https://huggingface.co/google/cellgemma-e4b)): "Rather than predicting the full response, CellGemma predicts the residual from a mean-shift baseline."

Note: The source contrasts the full response with residuals from a mean-shift prediction; it does not say that thousands of steady genes were wasting capacity or that the baseline is raw average expression.

```python
def check(ctx):
    q = ctx.find('deepmind', r'Rather than predicting the full response, CellGemma predicts the residual from a mean-shift baseline')
    if q:
        return ctx.fail('deepmind', q, 'The source contrasts the full response with residuals from a mean-shift prediction; it does not say that thousands of steady genes were wasting capacity or that the baseline is raw average expression.')
    return ctx.need('deepmind', None, 'Verify the baseline and the claimed avoided predictions.')
```

### FAIL · e58-bedrock-standard-throughput (number, Ergo)
> Claim: On Bedrock, Ergo runs at over four hundred tokens per second

Source ([primary-amazon-ergo-open-weights](https://aws.amazon.com/products/ergo/)): "Amazon Ergo generates 400 output tokens per second on Amazon Bedrock, helping your agents spend less time waiting and more time working."

Note: AWS states 400 output tokens per second, not over 400, for standard service.

```python
def check(ctx):
    return ctx.support_or_contradict('amazon', r'Amazon Ergo generates (?:over|more than) 400 output tokens per second on Amazon Bedrock', r'Amazon Ergo generates 400 output tokens per second on Amazon Bedrock', 'AWS states 400 output tokens per second, not over 400, for standard service.')
```

### FAIL · e59-nitro-enclave-scope (qualifier, Ergo)
> Claim: inside zero-data-retention AWS Nitro enclaves

Source ([primary-amazon-ergo-open-weights](https://aws.amazon.com/products/ergo/)): "It runs on infrastructure built on AWS Nitro, which provides zero operator access (ZOA), meaning no one at Amazon can access customers' workloads."

Note: AWS says Nitro-based infrastructure with zero operator access and separately states zero data retention on Bedrock. It does not claim execution inside Nitro Enclaves.

```python
def check(ctx):
    q = ctx.find('amazon', r'It runs on infrastructure built on AWS Nitro, which provides zero operator access')
    z = ctx.find('amazon', r'In Amazon Bedrock, Amazon Ergo runs with zero data retention')
    if q and z:
        return ctx.fail('amazon', q, 'AWS says Nitro-based infrastructure with zero operator access and separately states zero data retention on Bedrock. It does not claim execution inside Nitro Enclaves.')
    return ctx.need('amazon', q or z, 'Verify enclave execution separately from Nitro infrastructure and retention policy.')
```

### FAIL · e80-lambert-naam-attribution (attribution, Ergo)
> Claim: As researcher Nathan Lambert and analyst Ramez Naam observed on X, cloud giants now have every incentive to fund giant open weights that drive compute demand

Source ([x-ramez](https://x.com/ramez/status/2127986763235041293)): "@ramez: With https://t.co/4HHPlpIPh9, you can use Amazon's new open model, Ergo, in a completely secure and private enclave, where no one, including Amazon, can see your prompts or output."

Note: Lambert discusses support for cloud businesses or products. Naam’s supplied post discusses a private hosting option, not hyperscaler funding incentives or compute demand.

```python
def check(ctx):
    q = ctx.find('ramez', r'you can use Amazon.s new open model, Ergo, in a completely secure and private enclave')
    if q and ctx.find('natolambert', r'release strong models to support their cloud businesses \(or products\)'):
        return ctx.fail('ramez', q, 'Lambert discusses support for cloud businesses or products. Naam’s supplied post discusses a private hosting option, not hyperscaler funding incentives or compute demand.')
    return ctx.need('ramez', q, 'Verify both named people made the attributed observation.')
```

### FAIL · e82-single-card-versus-cloud (comparison, Open-weight AI)
> Claim: The gap between four dollars on one card and a trillion parameters in the cloud

Source ([primary-pocketrl-single-gpu-rlvr](https://arxiv.org/abs/2611.37942)): "This enables us to train a competitive 7B model in less than 8 hours on a single RTX 5090 for just $4.71, less than 9% of the cost of training comparable models."

Note: The one-card run cost $4.71, not $4. To the nearest whole dollar it is $5. Ergo is available in the cloud but is not cloud-only.

```python
def check(ctx):
    q = ctx.find('pocketrl', r'on a single RTX 5090 for just \$4\.71\b')
    if q and ctx.find('jeffbezos', r'1\.1 trillion parameter mixture-of-experts model') and ctx.find('amazon', r'run on Amazon Bedrock or deploy yourself'):
        return ctx.fail('pocketrl', q, 'The one-card run cost $4.71, not $4. To the nearest whole dollar it is $5. Ergo is available in the cloud but is not cloud-only.')
    return ctx.need('pocketrl', q, 'Verify the stated cost, parameter scale, and deployment setting.')
```

### FAIL · oe4-cellgemma-model-card-provenance (objection, CellGemma)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-02/audit/sources/2026-12-02/scan-framing.txt)): "framing (Hugging Face (Google DeepMind)): Developer-reported model card under Apache 2.0 license."

Note: Identify the technical model-card claims as coming from CellGemma’s developer documentation.

```python
def check(ctx):
    q = ctx.find('framing', r'Developer-reported model card under Apache 2\.0 license')
    if not ctx.art_has(r'\b(?:Google )?DeepMind(?:.s)? (?:own )?model card\b|\bdeveloper[- ]reported model card\b|\bCellGemma(?:.s)? model card\b'):
        return ctx.fail('framing', q, 'Identify the technical model-card claims as coming from CellGemma’s developer documentation.')
    return ctx.ok('framing', q)
```

### FAIL · oe6-pocketrl-author-reported (objection, PocketRL)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-02/audit/sources/2026-12-02/scan-framing.txt)): "framing (arXiv): Author-reported arXiv preprint; open-source codebase announced without independent replication yet."

Note: Attribute the main PocketRL performance figures to the authors or their preprint.

```python
def check(ctx):
    q = ctx.find('framing', r'Author-reported arXiv preprint')
    if not ctx.art_has(r'\bauthor[- ]reported\b|\b(?:the authors|Chung and Du|the (?:PocketRL )?preprint) (?:report(?:s)?|claim(?:s)?|say(?:s)?)\b|\baccording to (?:the (?:PocketRL )?(?:authors|preprint)|Chung and Du)\b'):
        return ctx.fail('framing', q, 'Attribute the main PocketRL performance figures to the authors or their preprint.')
    return ctx.ok('framing', q)
```

### FAIL · oe7-pocketrl-no-independent-replication (objection, PocketRL)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-02/audit/sources/2026-12-02/scan-framing.txt)): "framing (arXiv): Author-reported arXiv preprint; open-source codebase announced without independent replication yet."

Note: Disclose that the PocketRL results have not been independently replicated.

```python
def check(ctx):
    q = ctx.find('framing', r'without independent replication yet')
    if not ctx.art_has(r'\b(?:no|without) independent replication\b|\bnot (?:yet )?independently (?:replicated|reproduced)\b|\bhas yet to be independently (?:replicated|reproduced)\b'):
        return ctx.fail('framing', q, 'Disclose that the PocketRL results have not been independently replicated.')
    return ctx.ok('framing', q)
```

### NEEDS-HUMAN · e02-cloud-weight-size (number, Daily State of AI)
> Claim: six hundred twenty-six gigabytes of weights built for an enterprise cloud

Source ([primary-amazon-ergo-open-weights](https://aws.amazon.com/products/ergo/)): "Amazon Ergo is an open weight model that you can run on Amazon Bedrock or deploy yourself using weights downloaded from Hugging Face."

Note: Verify the weight size and the claimed enterprise-cloud design intent; Bedrock availability alone establishes neither.

```python
def check(ctx):
    q = ctx.find('amazon', r'\b626\s*(?:GB|gigabytes)\b.*\bweights\b|\bweights\b.*\b626\s*(?:GB|gigabytes)\b')
    return ctx.need('amazon', q or ctx.find('amazon', r'run on Amazon Bedrock or deploy yourself'), 'Verify the weight size and the claimed enterprise-cloud design intent; Bedrock availability alone establishes neither.')
```

### NEEDS-HUMAN · e03-opposite-ends (comparison, Daily State of AI)
> Claim: Those two numbers sit at opposite ends

Note: The two figures measure different things: a training-run cost and a weight footprint. The claim supplies no common scale.

```python
def check(ctx):
    return ctx.need(None, None, 'The two figures measure different things: a training-run cost and a weight footprint. The claim supplies no common scale.')
```

### NEEDS-HUMAN · e04-episode-date (number, Daily State of AI)
> Claim: Wednesday, December 2nd, 2026

Note: no source sentence matches /\bWednesday,?\s+December\s+2(?:nd)?,?\s+2026\b/. Verify the episode date in a dated source; a paper submission date does not establish it.

```python
def check(ctx):
    return ctx.require('framing', r'\bWednesday,?\s+December\s+2(?:nd)?,?\s+2026\b', note='Verify the episode date in a dated source; a paper submission date does not establish it.')
```

### NEEDS-HUMAN · e05-show-name (attribution, Daily State of AI)
> Claim: on the Daily State of AI

Note: no source sentence matches /\bDaily State of AI\b/. The show name needs a source identification independent of the artifact.

```python
def check(ctx):
    return ctx.require('framing', r'\bDaily State of AI\b', note='The show name needs a source identification independent of the artifact.')
```

### NEEDS-HUMAN · e06-hardware-economics-split (comparison, Open-weight AI)
> Claim: Instead of one race toward bigger chatbots, open-weight AI is splitting along hardware economics

Note: The releases illustrate different hardware trade-offs but do not establish a field-wide split or a prior single race.

```python
def check(ctx):
    return ctx.need(None, None, 'The releases illustrate different hardware trade-offs but do not establish a field-wide split or a prior single race.')
```

### NEEDS-HUMAN · e07-single-desk-gpu-camp (qualifier, Open-weight AI)
> Claim: One camp is stripping memory and wasted tokens out of specialized models so researchers can work on a single desk GPU

Source ([primary-pocketrl-single-gpu-rlvr](https://arxiv.org/abs/2611.37942)): "Together, these methods reduce memory use for training a 7B model by 84%."

Note: A memory reduction in one project does not establish a coordinated camp or show that token savings enabled single-GPU operation.

```python
def check(ctx):
    q = ctx.find('pocketrl', r'reduce memory use for training a 7B model by 84%')
    return ctx.need('pocketrl', q, 'A memory reduction in one project does not establish a coordinated camp or show that token savings enabled single-GPU operation.')
```

### NEEDS-HUMAN · e08-hyperscaler-design-intent (qualifier, Open-weight AI)
> Claim: trillion-parameter open weights designed to pull agent workloads onto hyperscaler infrastructure

Source ([primary-amazon-ergo-open-weights](https://aws.amazon.com/products/ergo/)): "Amazon Ergo is built for software engineering and agentic workflows."

Note: Agentic design and hosted availability do not establish an intent to draw workloads onto a hyperscaler.

```python
def check(ctx):
    q = ctx.find('amazon', r'built for software engineering and agentic workflows')
    return ctx.need('amazon', q, 'Agentic design and hosted availability do not establish an intent to draw workloads onto a hyperscaler.')
```

### NEEDS-HUMAN · e11-rlvr-standard-for-math (qualifier, PocketRL)
> Claim: Reinforcement learning with verifiable rewards has become standard for sharpening math and reasoning models

Source ([primary-pocketrl-single-gpu-rlvr](https://arxiv.org/abs/2611.37942)): "Abstract:It is now common to post-train large language models with reinforcement learning with verifiable rewards (RLVR), but its heavy memory use, and hence high cost, is an important bottleneck for RLVR research and a major expense in training frontier models."

Note: The abstract says RLVR post-training is common for LLMs, not that it is standard specifically for math and reasoning models.

```python
def check(ctx):
    q = ctx.find('pocketrl', r'It is now common to post-train large language models with reinforcement learning with verifiable rewards')
    return ctx.need('pocketrl', q, 'The abstract says RLVR post-training is common for LLMs, not that it is standard specifically for math and reasoning models.')
```

### NEEDS-HUMAN · e12-multi-gpu-usual-requirement (qualifier, PocketRL)
> Claim: keeping full optimizer states and separate inference weights usually demands expensive multi-GPU clusters

Source ([primary-pocketrl-single-gpu-rlvr](https://arxiv.org/abs/2611.37942)): "Abstract:It is now common to post-train large language models with reinforcement learning with verifiable rewards (RLVR), but its heavy memory use, and hence high cost, is an important bottleneck for RLVR research and a major expense in training frontier models."

Note: A memory and cost bottleneck does not establish how often the stated setup requires a multi-GPU cluster.

```python
def check(ctx):
    q = ctx.find('pocketrl', r'heavy memory use, and hence high cost, is an important bottleneck')
    return ctx.need('pocketrl', q, 'A memory and cost bottleneck does not establish how often the stated setup requires a multi-GPU cluster.')
```

### NEEDS-HUMAN · e14-run-time-card-and-cost (number, PocketRL)
> Claim: finish post-training on one RTX 5090 in under eight hours for four dollars and seventy-one cents in rented compute

Source ([primary-pocketrl-single-gpu-rlvr](https://arxiv.org/abs/2611.37942)): "This enables us to train a competitive 7B model in less than 8 hours on a single RTX 5090 for just $4.71, less than 9% of the cost of training comparable models."

Note: The abstract gives time, card count, and cost, but does not identify the charge as rented compute.

```python
def check(ctx):
    q = ctx.find('pocketrl', r'train a competitive 7B model in less than 8 hours on a single RTX 5090 for just \$4\.71\b')
    r = ctx.find('pocketrl', r'\brent\w*\b.*\$4\.71|\$4\.71.*\brent\w*\b')
    if q and r and ctx.find('pocketrl', r'common to post-train large language models with reinforcement learning with verifiable rewards'):
        return ctx.ok('pocketrl', q, 'The abstract gives the run figures; the rental statement corroborates the cost basis.')
    return ctx.need('pocketrl', q, 'The abstract gives time, card count, and cost, but does not identify the charge as rented compute.')
```

### NEEDS-HUMAN · e25-x-reality-checks (attribution, PocketRL)
> Claim: Critics on X quickly added two reality checks

Source ([x-singularityhack](https://x.com/singularityhack/status/2127851545601404993)): "@Einkaufskorbens (10 likes): @singularityhack Someone finetune a pretrained 7b model for some steps to make it better at a specific task."

Note: The replies contain both objections, but the snapshot does not provide timestamps to verify “quickly.”

```python
def check(ctx):
    q = ctx.find('singularityhack', r'@Einkaufskorbens.*finetune a pretrained 7b model')
    r = ctx.find('singularityhack', r'@MathmoKiwi.*buy an RTX 5090 for \$4\.71')
    return ctx.need('singularityhack', q or r, 'The replies contain both objections, but the snapshot does not provide timestamps to verify “quickly.”')
```

### NEEDS-HUMAN · e28-card-purchase-cost (comparison, PocketRL)
> Claim: buying an RTX 5090 is still far from four dollars

Source ([x-singularityhack](https://x.com/singularityhack/status/2127851545601404993)): "Where can I buy an RTX 5090 for $4.71? ;-)"

Note: The rhetorical reply distinguishes a purchase from a run, but no purchase price is supplied.

```python
def check(ctx):
    q = ctx.find('singularityhack', r'Where can I buy an RTX 5090 for \$4\.71')
    return ctx.need('singularityhack', q, 'The rhetorical reply distinguishes a purchase from a run, but no purchase price is supplied.')
```

### NEEDS-HUMAN · e29-parallel-restraint (comparison, CellGemma)
> Claim: Google DeepMind used a parallel lesson in restraint for biology

Source ([primary-deepmind-cellgemma-open](https://huggingface.co/google/cellgemma-e4b)): "CellGemma is a lightweight, open model built by Google DeepMind on the Gemma 4 E4B architecture, fine-tuned for predicting cellular responses to perturbations."

Note: The parallel with PocketRL is an editorial analogy, not a stated design relationship.

```python
def check(ctx):
    q = ctx.find('deepmind', r'CellGemma is a lightweight, open model built by Google DeepMind')
    return ctx.need('deepmind', q, 'The parallel with PocketRL is an editorial analogy, not a stated design relationship.')
```

### NEEDS-HUMAN · e34-tokenization-comparison (comparison, CellGemma)
> Claim: Instead of letting a general tokenizer chop unfamiliar gene names into subword pieces, DeepMind added nearly twenty thousand dedicated human gene tokens

Source ([primary-deepmind-cellgemma-open](https://huggingface.co/google/cellgemma-e4b)): "CellGemma is built on Gemma 4 E4B and extends the base tokenizer with 20K human protein-coding gene symbols."

Note: The tokenization contrast is supported for the added symbols, but the rounded 20K does not establish a count just below 20,000.

```python
def check(ctx):
    q = ctx.find('deepmind', r'extends the base tokenizer with 20K human protein-coding gene symbols')
    s = ctx.find('deepmind', r'Each gene is encoded as a single token instead of being split into subword pieces')
    return ctx.need('deepmind', q or s, 'The tokenization contrast is supported for the added symbols, but the rounded 20K does not establish a count just below 20,000.')
```

### NEEDS-HUMAN · e35-gene-token-attribution (attribution, CellGemma)
> Claim: DeepMind added nearly twenty thousand dedicated human gene tokens

Source ([primary-deepmind-cellgemma-open](https://huggingface.co/google/cellgemma-e4b)): "CellGemma is built on Gemma 4 E4B and extends the base tokenizer with 20K human protein-coding gene symbols."

Note: The model card attributes the extension to DeepMind but gives a rounded 20K, not a verified count below 20,000.

```python
def check(ctx):
    q = ctx.find('deepmind', r'extends the base tokenizer with 20K human protein-coding gene symbols')
    a = ctx.find('deepmind', r'Authors:\s*Google DeepMind')
    return ctx.need('deepmind', q or a, 'The model card attributes the extension to DeepMind but gives a rounded 20K, not a verified count below 20,000.')
```

### NEEDS-HUMAN · e36-gene-token-count (number, CellGemma)
> Claim: nearly twenty thousand dedicated human gene tokens

Source ([x-googledeepmind](https://x.com/GoogleDeepMind/status/2127810443485851867)): "@galinilin (0 likes): @GoogleDeepMind Heads-up if you run this with llama.cpp: CellGemma's 20,256 gene-symbol tokens don't survive a stock GGUF conversion, so genes get split into sub-words the model never saw."

Note: The model card rounds to 20K; the only exact count in the snapshot is an unverified reply and is above 20,000.

```python
def check(ctx):
    q = ctx.find('googledeepmind', r"CellGemma's 20,256 gene-symbol tokens")
    return ctx.need('googledeepmind', q, 'The model card rounds to 20K; the only exact count in the snapshot is an unverified reply and is above 20,000.')
```

### NEEDS-HUMAN · e37-ranked-cell-and-perturbation-input (qualifier, CellGemma)
> Claim: turning each cell into an ordered gene sentence paired with drug structures or protein networks

Source ([primary-deepmind-cellgemma-open](https://huggingface.co/google/cellgemma-e4b)): "the baseline cell, as a ranked list of its top 1,000 expressed genes (Source:)"

Note: Verify the claimed protein-network input; the ranked cell and drug-structure inputs do not establish it.

```python
def check(ctx):
    q = ctx.find('deepmind', r'the baseline cell, as a ranked list of its top 1,000 expressed genes')
    r = ctx.find('deepmind', r'drug name, SMILES and concentration for small molecules')
    s = ctx.find('deepmind', r'Gene knockdown: followed by that gene.s knowledge-graph sentence')
    if s:
        return ctx.fail('deepmind', s, 'The documented genetic input is a knowledge-graph sentence, not a protein network supplied as input.')
    return ctx.need('deepmind', q or r, 'Verify the claimed protein-network input; the ranked cell and drug-structure inputs do not establish it.')
```

### NEEDS-HUMAN · e39-background-gene-count (number, CellGemma)
> Claim: thousands of steady background genes

Note: no source sentence matches /\bthousands of (?:steady|unchanged|stable) (?:background )?genes\b/. The number of input genes and vocabulary size do not count steady background genes.

```python
def check(ctx):
    return ctx.require('deepmind', r'\bthousands of (?:steady|unchanged|stable) (?:background )?genes\b', note='The number of input genes and vocabulary size do not count steady background genes.')
```

### NEEDS-HUMAN · e43-all-splits-beat-baseline (comparison, CellGemma)
> Claim: beat the baseline average across all thirty-two benchmark splits on ten datasets

Source ([primary-deepmind-cellgemma-open](https://huggingface.co/google/cellgemma-e4b)): "CellGemma's performance has been validated across 10 perturbation benchmarks spanning 32 held-out generalization splits (including unseen perturbations, unseen drug mechanisms of action, unseen donors, unseen cell lines, and unseen combinations)."

Note: The count sentence alone does not prove a win on every split; verify the full table if it is not available as a single match.

```python
def check(ctx):
    q = ctx.find('deepmind', r'validated across 10 perturbation benchmarks spanning 32 held-out generalization splits')
    table = ctx.find('deepmind', r'(?s)Dataset\s+Split\s+CellGemma\s+Mean Shift Baseline\s+Tahoe.*?Cross-Study\s+0\.28\s*±\s*0\.09\s+0\.05\s*±\s*0\.05')
    if table:
        rows = re.findall(r'(\d+\.\d+)\s*±\s*\d+\.\d+\s+(\d+\.\d+)\s*±\s*\d+\.\d+', table)
        if len(rows) == 32:
            if any(float(model) <= float(base) for model, base in rows):
                return ctx.fail('deepmind', table, 'At least one CellGemma point estimate does not exceed its mean-shift baseline.')
            if q:
                return ctx.ok('deepmind', table, 'All 32 paired point estimates exceed the mean-shift baseline; this is not a significance test.')
    return ctx.need('deepmind', q, 'The count sentence alone does not prove a win on every split; verify the full table if it is not available as a single match.')
```

### NEEDS-HUMAN · e45-biologists-on-x (attribution, CellGemma)
> Claim: as biologists on X noted, virtual screening is a filter rather than a verdict, and every promising cancer compound still has to prove itself in real cells

Source ([x-googledeepmind](https://x.com/GoogleDeepMind/status/2127810443485851867)): "@ChakibBouabd (0 likes): @GoogleDeepMind Virtual screening is a filter, not a verdict."

Note: The reply supports the filter analogy, but the snapshot does not establish that its author is a biologist or attribute the universal cancer-compound claim to biologists on X.

```python
def check(ctx):
    q = ctx.find('googledeepmind', r'Virtual screening is a filter, not a verdict')
    return ctx.need('googledeepmind', q, 'The reply supports the filter analogy, but the snapshot does not establish that its author is a biologist or attribute the universal cancer-compound claim to biologists on X.')
```

### NEEDS-HUMAN · e48-amazon-opposite-direction (comparison, Ergo)
> Claim: Amazon's release heads in the exact opposite direction

Source ([primary-amazon-ergo-open-weights](https://aws.amazon.com/products/ergo/)): "A frontier open weight model for software engineering and agentic workflows"

Note: “Exact opposite” is an editorial contrast without a defined comparison axis.

```python
def check(ctx):
    q = ctx.find('amazon', r'frontier open weight model for software engineering and agentic workflows')
    return ctx.need('amazon', q, '“Exact opposite” is an editorial contrast without a defined comparison axis.')
```

### NEEDS-HUMAN · e54-quantized-weight-size (number, Ergo)
> Claim: Even heavily quantized, the weights take six hundred twenty-six gigabytes

Note: no source sentence matches /\bquantiz\w*\b.*\b626\s*(?:GB|gigabytes)\b|\b626\s*(?:GB|gigabytes)\b.*\bquantiz\w*\b/. Parameter count alone does not verify a particular quantized weight footprint.

```python
def check(ctx):
    return ctx.require('amazon', r'\bquantiz\w*\b.*\b626\s*(?:GB|gigabytes)\b|\b626\s*(?:GB|gigabytes)\b.*\bquantiz\w*\b', note='Parameter count alone does not verify a particular quantized weight footprint.')
```

### NEEDS-HUMAN · e55-full-precision-size (number, Ergo)
> Claim: full precision tops two point two terabytes

Note: no source sentence matches /\bfull.precision\b.*(?:over|more than|exceeds|tops)\s+2\.2\s*(?:TB|terabytes)\b/. The weight dtype and storage basis are not established by parameter count alone.

```python
def check(ctx):
    return ctx.require('amazon', r'\bfull.precision\b.*(?:over|more than|exceeds|tops)\s+2\.2\s*(?:TB|terabytes)\b', note='The weight dtype and storage basis are not established by parameter count alone.')
```

### NEEDS-HUMAN · e56-few-local-hosters (qualifier, Ergo)
> Claim: Few teams will host that locally

Source ([primary-amazon-ergo-open-weights](https://aws.amazon.com/products/ergo/)): "Amazon Ergo is an open weight model that you can run on Amazon Bedrock or deploy yourself using weights downloaded from Hugging Face."

Note: The option to self-host does not quantify or forecast uptake.

```python
def check(ctx):
    q = ctx.find('amazon', r'run on Amazon Bedrock or deploy yourself')
    return ctx.need('amazon', q, 'The option to self-host does not quantify or forecast uptake.')
```

### NEEDS-HUMAN · e57-amazon-benefit (opinion, Ergo)
> Claim: which suits Amazon fine

Note: Editorial inference about Amazon’s interests.

```python
def check(ctx):
    return ctx.need(None, None, 'Editorial inference about Amazon’s interests.')
```

### NEEDS-HUMAN · e67-four-global-wins-breakdown (comparison, Ergo)
> Claim: Globally, its four wins over rivals rely on three internal Amazon benchmarks plus FrontierSWE v2 at thirty-one point five percent

Source ([primary-amazon-ergo-open-weights](https://aws.amazon.com/products/ergo/)): "Among all open weight models we compared, it ranks first on four of those seven benchmarks."

Note: AWS states four wins in its comparison set but does not identify the winning rows or give the FrontierSWE v2 score in this snapshot. It does not establish a universal global ranking.

```python
def check(ctx):
    q = ctx.find('amazon', r'Among all open weight models we compared, it ranks first on four of those seven benchmarks')
    return ctx.need('amazon', q, 'AWS states four wins in its comparison set but does not identify the winning rows or give the FrontierSWE v2 score in this snapshot. It does not establish a universal global ranking.')
```

### NEEDS-HUMAN · e69-frontierswe-score (number, Ergo)
> Claim: FrontierSWE v2 at thirty-one point five percent

Note: no source sentence matches /FrontierSWE v2\s*[:=–—-]?\s*(?:Ergo\s*[:=]?\s*)?31\.5\s*%/. The benchmark name alone does not verify the score.

```python
def check(ctx):
    return ctx.require('amazon', r'FrontierSWE v2\s*[:=–—-]?\s*(?:Ergo\s*[:=]?\s*)?31\.5\s*%', note='The benchmark name alone does not verify the score.')
```

### NEEDS-HUMAN · e70-kimi-three-leads (comparison, Ergo)
> Claim: China's Kimi K3.1 Pro leads on DeepSWE, Terminal-Bench 4.0, and ProgramBench

Source ([primary-amazon-ergo-open-weights](https://aws.amazon.com/products/ergo/)): "At launch, we tested it on four public coding benchmarks, DeepSWE, FrontierSWE v2, Terminal-Bench 4.0, and ProgramBench, and on our three internal FMR-Bench benchmarks, AI SWE, Ultra Long Horizon, and Code Quality."

Note: The public test list does not identify Kimi or the winner of any row.

```python
def check(ctx):
    q = ctx.find('amazon', r'four public coding benchmarks, DeepSWE, FrontierSWE v2, Terminal-Bench 4\.0, and ProgramBench')
    return ctx.need('amazon', q, 'The public test list does not identify Kimi or the winner of any row.')
```

### NEEDS-HUMAN · e71-kimi-country-attribution (attribution, Ergo)
> Claim: China's Kimi K3.1 Pro

Note: no source sentence matches /China(?:'s|’s) Kimi K3\.1 Pro|Kimi K3\.1 Pro.*(?:Chinese|China-based) (?:developer|company)/. The exact model and national attribution are not given in the benchmark summary.

```python
def check(ctx):
    return ctx.require('amazon', r"China(?:'s|’s) Kimi K3\.1 Pro|Kimi K3\.1 Pro.*(?:Chinese|China-based) (?:developer|company)", note='The exact model and national attribution are not given in the benchmark summary.')
```

### NEEDS-HUMAN · e72-ergo-text-only (qualifier, Ergo)
> Claim: Ergo is also text-only

Note: no source sentence matches /\btext[- ]only\b|supported modalities\s*[:=]?\s*text\s*\(only\)/. Text-token pricing does not establish exclusive modality support.

```python
def check(ctx):
    return ctx.require('amazon', r'\btext[- ]only\b|supported modalities\s*[:=]?\s*text\s*\(only\)', note='Text-token pricing does not establish exclusive modality support.')
```

### NEEDS-HUMAN · e73-forced-reasoning (qualifier, Ergo)
> Claim: forces reasoning tokens on every prompt

Note: no source sentence matches /\breasoning tokens\b.*(?:every|all) (?:prompt|request)s?\b|\balways\b.*\breasoning tokens\b|\breasoning\b.*cannot be disabled/. Needs evidence that reasoning is mandatory, not merely supported.

```python
def check(ctx):
    return ctx.require('amazon', r'\breasoning tokens\b.*(?:every|all) (?:prompt|request)s?\b|\balways\b.*\breasoning tokens\b|\breasoning\b.*cannot be disabled', note='Needs evidence that reasoning is mandatory, not merely supported.')
```

### NEEDS-HUMAN · e81-cloud-incentives-opinion (opinion, Ergo)
> Claim: cloud giants now have every incentive to fund giant open weights that drive compute demand

Source ([x-natolambert](https://x.com/natolambert/status/2127927365929972024)): "@natolambert: The most reasonable path for American open weights is for hyperscalers like Amazon, Microsoft, meta, Google to release strong models to support their cloud businesses (or products)."

Note: An analyst’s strategic judgment does not establish that cloud providers have every incentive or that compute demand will rise.

```python
def check(ctx):
    q = ctx.find('natolambert', r'release strong models to support their cloud businesses \(or products\)')
    return ctx.need('natolambert', q, 'An analyst’s strategic judgment does not establish that cloud providers have every incentive or that compute demand will rise.')
```

### NEEDS-HUMAN · e83-no-contradiction (opinion, Open-weight AI)
> Claim: is no contradiction

Note: Editorial interpretation of the two deployment approaches.

```python
def check(ctx):
    return ctx.need(None, None, 'Editorial interpretation of the two deployment approaches.')
```

### NEEDS-HUMAN · e84-machine-room-ends (opinion, Open-weight AI)
> Claim: Open AI now serves both ends of the machine room

Note: This is an editorial metaphor; “Open AI” is also ambiguous with the company name.

```python
def check(ctx):
    return ctx.need(None, None, 'This is an editorial metaphor; “Open AI” is also ambiguous with the company name.')
```

### NEEDS-HUMAN · e85-tomorrow-signoff (qualifier, Daily State of AI)
> Claim: we will see you tomorrow

Note: Verify the next episode’s schedule; the supplied sources do not document it.

```python
def check(ctx):
    return ctx.need(None, None, 'Verify the next episode’s schedule; the supplied sources do not document it.')
```

### PASS · e01-single-card-cost (number, Daily State of AI)
> Claim: Four dollars and seventy-one cents on one consumer graphics card

Source ([primary-pocketrl-single-gpu-rlvr](https://arxiv.org/abs/2611.37942)): "This enables us to train a competitive 7B model in less than 8 hours on a single RTX 5090 for just $4.71, less than 9% of the cost of training comparable models."

Note: This is the reported cost of the run, not of buying the card.

```python
def check(ctx):
    return ctx.require('pocketrl', r'on a single RTX 5090 for just \$4\.71\b', note='This is the reported cost of the run, not of buying the card.')
```

### PASS · e09-pocketrl-preprint (qualifier, PocketRL)
> Claim: an arXiv preprint called PocketRL

Source ([primary-pocketrl-single-gpu-rlvr](https://arxiv.org/abs/2611.37942)): "Title:PocketRL: Training a 7B Language Model with Reinforcement Learning on One RTX 5090 … arXiv:2611.37942 (cs)"

```python
def check(ctx):
    return ctx.require('pocketrl', r'Title:\s*PocketRL: Training a 7B Language Model', r'arXiv:2611\.37942\b')
```

### PASS · e10-pocketrl-authors (attribution, PocketRL)
> Claim: open-sourced by researchers Stephen Chung and Wenyu Du

Source ([primary-pocketrl-single-gpu-rlvr](https://arxiv.org/abs/2611.37942)): "Authors:Stephen Chung, Wenyu Du … We open-source our PocketRL code base."

```python
def check(ctx):
    return ctx.require('pocketrl', r'Authors:\s*Stephen Chung,\s*Wenyu Du\b', r'We open-source our PocketRL code base')
```

### PASS · e13-seven-billion-memory-cut (number, PocketRL)
> Claim: PocketRL cuts memory use for a seven-billion-parameter model by eighty-four percent

Source ([primary-pocketrl-single-gpu-rlvr](https://arxiv.org/abs/2611.37942)): "Together, these methods reduce memory use for training a 7B model by 84%."

```python
def check(ctx):
    return ctx.require('pocketrl', r'reduce memory use for training a 7B model by 84%')
```

### PASS · e15-four-card-run (number, PocketRL)
> Claim: training a twenty-seven-billion-parameter model on four cards without CPU offloading

Source ([primary-pocketrl-single-gpu-rlvr](https://arxiv.org/abs/2611.37942)): "We introduce PocketRL, a low-cost, memory-efficient RLVR code base that trains a 7B model on a single RTX 5090 and a 27B model on only four, without CPU offloading."

```python
def check(ctx):
    return ctx.require('pocketrl', r'a single RTX 5090 and a 27B model on only four, without CPU offloading')
```

### PASS · e16-no-cpu-offload (qualifier, PocketRL)
> Claim: without CPU offloading

Source ([primary-pocketrl-single-gpu-rlvr](https://arxiv.org/abs/2611.37942)): "We introduce PocketRL, a low-cost, memory-efficient RLVR code base that trains a 7B model on a single RTX 5090 and a 27B model on only four, without CPU offloading."

```python
def check(ctx):
    return ctx.require('pocketrl', r'a 27B model on only four, without CPU offloading')
```

### PASS · e17-two-techniques (number, PocketRL)
> Claim: Two engineering tricks drive the drop

Source ([primary-pocketrl-single-gpu-rlvr](https://arxiv.org/abs/2611.37942)): "PocketRL combines two ideas. … Together, these methods reduce memory use for training a 7B model by 84%."

```python
def check(ctx):
    return ctx.require('pocketrl', r'PocketRL combines two ideas', r'Together, these methods reduce memory use for training a 7B model by 84%')
```

### PASS · e18-activation-fitted-projection (comparison, PocketRL)
> Claim: instead of random gradient compression, PocketRL projects each layer's gradients and optimizer state onto a small basis fitted to its input activations

Source ([primary-pocketrl-single-gpu-rlvr](https://arxiv.org/abs/2611.37942)): "First, we project each layer's gradient and optimizer state onto a small basis fitted to the layer's input activations by a QR factorisation, which we call ActGRA, and show that such a basis retains far more of the gradient than the random projections used in prior work."

```python
def check(ctx):
    return ctx.require('pocketrl', r"project each layer's gradient and optimizer state onto a small basis fitted to the layer's input activations.*random projections used in prior work")
```

### PASS · e19-sixteen-bit-rounding (number, PocketRL)
> Claim: trains directly on sixteen-bit weights using half an extra byte per weight to track rounding errors

Source ([primary-pocketrl-single-gpu-rlvr](https://arxiv.org/abs/2611.37942)): "Second, we propose training on 16-bit weights with half an extra byte per weight that carries the rounding error, which prevents small updates from being lost."

```python
def check(ctx):
    return ctx.require('pocketrl', r'training on 16-bit weights with half an extra byte per weight that carries the rounding error')
```

### PASS · e20-inference-weight-reuse (qualifier, PocketRL)
> Claim: reuses those exact weights for inference

Source ([primary-pocketrl-single-gpu-rlvr](https://arxiv.org/abs/2611.37942)): "The same 16-bit weights are used for inference, which saves further memory."

```python
def check(ctx):
    return ctx.require('pocketrl', r'The same 16-bit weights are used for inference')
```

### PASS · e21-grok-summary-attribution (attribution, PocketRL)
> Claim: According to a Grok benchmark summary shared in an X thread amplifying the paper

Source ([x-singularityhack](https://x.com/singularityhack/status/2127851545601404993)): "@grok (2 likes): @CoronaKibosh @singularityhack PocketRL-7B (new) vs base Qwen2.5-Math-7B (old): … AFFILIATION NOTE (scan): Independent X commentator amplifying the preprint; not a peer-reviewed replication."

```python
def check(ctx):
    return ctx.require('singularityhack', r'@grok\s*\(2 likes\):\s*@CoronaKibosh\s+@singularityhack\s+PocketRL-7B \(new\) vs base Qwen2\.5-Math-7B \(old\)', r'Independent X commentator amplifying the preprint')
```

### PASS · e22-math-five-hundred-scores (number, PocketRL)
> Claim: raised a Qwen 2.5 Math 7B model from thirty point two percent to seventy-nine point nine percent on MATH-500

Source ([x-singularityhack](https://x.com/singularityhack/status/2127851545601404993)): "@grok (2 likes): @CoronaKibosh @singularityhack PocketRL-7B (new) vs base Qwen2.5-Math-7B (old): … MATH-500: 79.9% vs 30.2%"

Note: These are the new-versus-base figures in the Grok reply.

```python
def check(ctx):
    return ctx.require('singularityhack', r'PocketRL-7B \(new\) vs base Qwen2\.5-Math-7B \(old\)', r'MATH-500:\s*79\.9%\s+vs\s+30\.2%', note='These are the new-versus-base figures in the Grok reply.')
```

### PASS · e23-comparable-model-cost (comparison, PocketRL)
> Claim: matching comparable seven-billion-parameter reasoning models that cost fifty-four to over a thousand dollars to train

Source ([x-singularityhack](https://x.com/singularityhack/status/2127851545601404993)): "Six-math avg: 43.0% vs 13.4% … Matches the mean of other released 7B RL models (42.1% avg) at far lower cost ($4.71 vs $54-$1077) and 84% less memory."

Note: The comparison is to the other models’ mean, not a match on every benchmark or to every model.

```python
def check(ctx):
    return ctx.require('singularityhack', r'Six-math avg:\s*43\.0%\s+vs\s+13\.4%', r'Matches the mean of other released 7B RL models \(42\.1% avg\) at far lower cost \(\$4\.71 vs \$54[–—-]\$1077\)', note='The comparison is to the other models’ mean, not a match on every benchmark or to every model.')
```

### PASS · e24-comparison-cost-range (number, PocketRL)
> Claim: fifty-four to over a thousand dollars to train

Source ([x-singularityhack](https://x.com/singularityhack/status/2127851545601404993)): "Matches the mean of other released 7B RL models (42.1% avg) at far lower cost ($4.71 vs $54-$1077) and 84% less memory."

Note: This is the training-cost comparison reported by Grok.

```python
def check(ctx):
    return ctx.require('singularityhack', r'other released 7B RL models.*far lower cost \(\$4\.71 vs \$54[–—-]\$1077\)', note='This is the training-cost comparison reported by Grok.')
```

### PASS · e26-post-training-not-scratch (comparison, PocketRL)
> Claim: PocketRL post-trains an already pretrained model rather than building one from scratch

Source ([x-singularityhack](https://x.com/singularityhack/status/2127851545601404993)): "@Einkaufskorbens (10 likes): @singularityhack Someone finetune a pretrained 7b model for some steps to make it better at a specific task. … @grok (2 likes): @CoronaKibosh @singularityhack PocketRL-7B (new) vs base Qwen2.5-Math-7B (old):"

```python
def check(ctx):
    return ctx.require('singularityhack', r'@Einkaufskorbens.*finetune a pretrained 7b model', r'PocketRL-7B \(new\) vs base Qwen2\.5-Math-7B \(old\)')
```

### PASS · e30-cellgemma-license-and-base (qualifier, CellGemma)
> Claim: CellGemma, released under an Apache 2.0 license on Gemma 4 E4B

Source ([primary-deepmind-cellgemma-open](https://huggingface.co/google/cellgemma-e4b)): "License: Apache 2.0 | Authors: Google DeepMind … CellGemma is a lightweight, open model built by Google DeepMind on the Gemma 4 E4B architecture, fine-tuned for predicting cellular responses to perturbations."

```python
def check(ctx):
    return ctx.require('deepmind', r'License:\s*Apache 2\.0\b', r'CellGemma is a lightweight, open model built by Google DeepMind on the Gemma 4 E4B architecture')
```

### PASS · e31-effective-parameters (number, CellGemma)
> Claim: carries four point five billion effective parameters

Source ([primary-deepmind-cellgemma-open](https://huggingface.co/google/cellgemma-e4b)): "Effective Parameters 4.5B"

```python
def check(ctx):
    return ctx.require('deepmind', r'Effective Parameters\s+4\.5B\b')
```

### PASS · e32-workstation-gpu (qualifier, CellGemma)
> Claim: a research lab can run it on one modern workstation GPU

Source ([x-googledeepmind](https://x.com/GoogleDeepMind/status/2127810443485851867)): "Apache 2.0 on Hugging Face, and it runs on one workstation GPU."

Note: This is a reply’s claim; it does not specify a GPU model or memory requirement.

```python
def check(ctx):
    return ctx.require('googledeepmind', r'it runs on one workstation GPU', note='This is a reply’s claim; it does not specify a GPU model or memory requirement.')
```

### PASS · e33-cell-response-scope (comparison, CellGemma)
> Claim: Rather than holding conversations, CellGemma predicts how human cells react to drugs, gene edits, and immune signals before scientists run wet-lab experiments

Source ([primary-deepmind-cellgemma-open](https://huggingface.co/google/cellgemma-e4b)): "CellGemma is a non-conversational model. … It was pre-trained on non-perturbation single-cell RNA-seq data from scBaseCount, HCA, and CellxGene on tasks such as cell type annotation, then fine-tuned on 10 public perturbation datasets spanning small-molecule treatments, single and combinatorial CRISPR perturbations, cytokines, and clinical studies. … In Silico Compound Screening: Computes predicted transcriptional shifts across diverse small molecules to prioritize lead compounds prior to in vitro testing."

Note: The model predicts gene-expression responses, not every kind of cellular response.

```python
def check(ctx):
    return ctx.require('deepmind', r'CellGemma is a non-conversational model', r'fine-tuned on 10 public perturbation datasets spanning small-molecule treatments, single and combinatorial CRISPR perturbations, cytokines', r'prioritize lead compounds prior to in vitro testing', note='The model predicts gene-expression responses, not every kind of cellular response.')
```

### PASS · e40-ranked-residual-baseline (qualifier, CellGemma)
> Claim: CellGemma only ranks the genes that shift up or down from a dataset average

Source ([primary-deepmind-cellgemma-open](https://huggingface.co/google/cellgemma-e4b)): "a dataset-wide mean-shift prediction, as a ranked gene list (Mean Global prediction:). … Output: A ranked list of residual differentially expressed genes relative to the mean-shift prediction (+GENE for upregulated, -GENE for downregulated)."

Note: “Dataset average” here means the dataset-wide mean-shift prediction, not raw average expression.

```python
def check(ctx):
    return ctx.require('deepmind', r'a dataset-wide mean-shift prediction, as a ranked gene list', r'Output:\s*A ranked list of residual differentially expressed genes relative to the mean-shift prediction \(\+GENE for upregulated, -GENE for downregulated\)', note='“Dataset average” here means the dataset-wide mean-shift prediction, not raw average expression.')
```

### PASS · e41-lightweight-decoders (qualifier, CellGemma)
> Claim: passing those shifts to lightweight decoders

Source ([primary-deepmind-cellgemma-open](https://huggingface.co/google/cellgemma-e4b)): "Stage 2 (ExpressionDecoder): Lightweight dataset-specific MLP decoders (decoders/<dataset>/) that map Stage 1 ranked gene outputs and baseline expression into continuous post-perturbation gene expression and log-fold change (LFC) vectors."

```python
def check(ctx):
    return ctx.require('deepmind', r'Lightweight dataset-specific MLP decoders.*map Stage 1 ranked gene outputs and baseline expression into continuous post-perturbation gene expression')
```

### PASS · e42-deepmind-benchmark-attribution (attribution, CellGemma)
> Claim: DeepMind reports it beat the baseline average across all thirty-two benchmark splits on ten datasets

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-02/audit/sources/2026-12-02/scan-framing.txt)): "framing (Google DeepMind): Lab-reported overview; benchmark results across 32 evaluations are developer-reported."

Note: This verifies attribution only. The comparison and dataset count are checked separately.

```python
def check(ctx):
    return ctx.require('framing', r'benchmark results across 32 evaluations are developer-reported', note='This verifies attribution only. The comparison and dataset count are checked separately.')
```

### PASS · e44-benchmark-split-count (number, CellGemma)
> Claim: all thirty-two benchmark splits on ten datasets

Source ([primary-deepmind-cellgemma-open](https://huggingface.co/google/cellgemma-e4b)): "CellGemma's performance has been validated across 10 perturbation benchmarks spanning 32 held-out generalization splits (including unseen perturbations, unseen drug mechanisms of action, unseen donors, unseen cell lines, and unseen combinations). … It was pre-trained on non-perturbation single-cell RNA-seq data from scBaseCount, HCA, and CellxGene on tasks such as cell type annotation, then fine-tuned on 10 public perturbation datasets spanning small-molecule treatments, single and combinatorial CRISPR perturbations, cytokines, and clinical studies."

```python
def check(ctx):
    return ctx.require('deepmind', r'validated across 10 perturbation benchmarks spanning 32 held-out generalization splits', r'fine-tuned on 10 public perturbation datasets')
```

### PASS · e46-screening-is-a-filter (comparison, CellGemma)
> Claim: virtual screening is a filter rather than a verdict

Source ([x-googledeepmind](https://x.com/GoogleDeepMind/status/2127810443485851867)): "@ChakibBouabd (0 likes): @GoogleDeepMind Virtual screening is a filter, not a verdict."

```python
def check(ctx):
    return ctx.require('googledeepmind', r'Virtual screening is a filter, not a verdict')
```

### PASS · e47-lab-validation (qualifier, CellGemma)
> Claim: every promising cancer compound still has to prove itself in real cells

Source ([primary-deepmind-cellgemma-open](https://huggingface.co/google/cellgemma-e4b)): "In Silico Compound Screening: Computes predicted transcriptional shifts across diverse small molecules to prioritize lead compounds prior to in vitro testing. … All biological hypotheses and candidate targets should be independently validated in laboratory settings."

Note: This supports experimental confirmation of screening hits, not clinical efficacy.

```python
def check(ctx):
    return ctx.require('deepmind', r'In Silico Compound Screening:.*prioritize lead compounds prior to in vitro testing', r'All biological hypotheses and candidate targets should be independently validated in laboratory settings', note='This supports experimental confirmation of screening hits, not clinical efficacy.')
```

### PASS · e49-frontier-model-research-team (attribution, Ergo)
> Claim: Ergo, built by Amazon Frontier Model Research

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-02/audit/sources/2026-12-02/scan-framing.txt)): "framing (Hugging Face (Amazon FMR)): Developer-reported model card and benchmarks; includes some public leaderboard rows alongside internal FMR-Bench runs."

Note: The scan identifies Amazon FMR as the developer; the AWS page’s FMR-Bench name alone would not establish team authorship.

```python
def check(ctx):
    return ctx.require('framing', r'Hugging Face \(Amazon FMR\).*Developer-reported model card', note='The scan identifies Amazon FMR as the developer; the AWS page’s FMR-Bench name alone would not establish team authorship.')
```

### PASS · e50-total-parameters-and-moe (number, Ergo)
> Claim: a one point one trillion parameter mixture-of-experts coding model

Source ([x-jeffbezos](https://x.com/JeffBezos/status/2127828099622695164)): "1.1 trillion parameter mixture-of-experts model, 55 billion active parameters per token."

Note: AWS identifies software engineering as a target use.

```python
def check(ctx):
    q = ctx.find('jeffbezos', r'1\.1 trillion parameter mixture-of-experts model')
    c = ctx.find('amazon', r'frontier open weight model for software engineering and agentic workflows')
    if q and c:
        return ctx.ok('jeffbezos', q, 'AWS identifies software engineering as a target use.')
    return ctx.need('jeffbezos', q, 'Verify both model size and architecture and the coding focus.')
```

### PASS · e51-moe-coding-model (qualifier, Ergo)
> Claim: mixture-of-experts coding model

Source ([primary-amazon-ergo-open-weights](https://aws.amazon.com/products/ergo/)): "Total parameters, mixture-of-experts transformer … Amazon Ergo is built for software engineering and agentic workflows."

```python
def check(ctx):
    return ctx.require('amazon', r'Total parameters, mixture-of-experts transformer', r'Amazon Ergo is built for software engineering and agentic workflows')
```

### PASS · e52-active-parameters (number, Ergo)
> Claim: fifty-five billion active parameters per token

Source ([x-jeffbezos](https://x.com/JeffBezos/status/2127828099622695164)): "1.1 trillion parameter mixture-of-experts model, 55 billion active parameters per token."

```python
def check(ctx):
    return ctx.require('jeffbezos', r'55 billion active parameters per token')
```

### PASS · e53-context-window (number, Ergo)
> Claim: a one-million-token context window

Source ([primary-amazon-ergo-open-weights](https://aws.amazon.com/products/ergo/)): "1M Context window in tokens"

Note: Context length, not the 128K maximum output length.

```python
def check(ctx):
    return ctx.require('amazon', r'\b1M\s+Context window in tokens', note='Context length, not the 128K maximum output length.')
```

### PASS · e60-turbo-throughput (number, Ergo)
> Claim: a preview Turbo mode hitting two thousand two hundred

Source ([primary-amazon-ergo-open-weights](https://aws.amazon.com/products/ergo/)): "In Turbo mode, available in limited preview, Ergo generates 2,200 output tokens per second."

```python
def check(ctx):
    return ctx.require('amazon', r'In Turbo mode, available in limited preview, Ergo generates 2,200 output tokens per second')
```

### PASS · e61-turbo-preview (qualifier, Ergo)
> Claim: a preview Turbo mode

Source ([primary-amazon-ergo-open-weights](https://aws.amazon.com/products/ergo/)): "In Turbo mode, available in limited preview, Ergo generates 2,200 output tokens per second."

```python
def check(ctx):
    return ctx.require('amazon', r'In Turbo mode, available in limited preview')
```

### PASS · e62-input-price (number, Ergo)
> Claim: one dollar per million input tokens

Source ([primary-amazon-ergo-open-weights](https://aws.amazon.com/products/ergo/)): "Ergo is priced at $1 per million input tokens, $3 per million output tokens, and $0.03 per million cached input tokens."

```python
def check(ctx):
    return ctx.require('amazon', r'Ergo is priced at \$1 per million input tokens')
```

### PASS · e63-output-price (number, Ergo)
> Claim: three dollars per million output tokens

Source ([primary-amazon-ergo-open-weights](https://aws.amazon.com/products/ergo/)): "Ergo is priced at $1 per million input tokens, $3 per million output tokens, and $0.03 per million cached input tokens."

```python
def check(ctx):
    return ctx.require('amazon', r'\$3 per million output tokens')
```

### PASS · e64-amazon-rank-attribution (attribution, Ergo)
> Claim: Amazon reports Ergo ranks first among American open-weight coding models across all seven benchmarks it tested

Source ([primary-amazon-ergo-open-weights](https://aws.amazon.com/products/ergo/)): "Among U.S. open weight models, Ergo ranks first on all seven coding benchmarks."

Note: This is AWS’s report, not independent confirmation.

```python
def check(ctx):
    return ctx.require('amazon', r'Among U\.S\. open weight models, Ergo ranks first on all seven coding benchmarks', note='This is AWS’s report, not independent confirmation.')
```

### PASS · e65-us-rank-scope (comparison, Ergo)
> Claim: Ergo ranks first among American open-weight coding models across all seven benchmarks it tested

Source ([primary-amazon-ergo-open-weights](https://aws.amazon.com/products/ergo/)): "Among U.S. open weight models, Ergo ranks first on all seven coding benchmarks."

```python
def check(ctx):
    return ctx.require('amazon', r'Among U\.S\. open weight models, Ergo ranks first on all seven coding benchmarks')
```

### PASS · e66-seven-benchmarks (number, Ergo)
> Claim: all seven benchmarks it tested

Source ([primary-amazon-ergo-open-weights](https://aws.amazon.com/products/ergo/)): "At launch, we tested it on four public coding benchmarks, DeepSWE, FrontierSWE v2, Terminal-Bench 4.0, and ProgramBench, and on our three internal FMR-Bench benchmarks, AI SWE, Ultra Long Horizon, and Code Quality. … Among U.S. open weight models, Ergo ranks first on all seven coding benchmarks."

```python
def check(ctx):
    return ctx.require('amazon', r'At launch, we tested it on four public coding benchmarks.*our three internal FMR-Bench benchmarks', r'all seven coding benchmarks')
```

### PASS · e68-amazon-internal-count (number, Ergo)
> Claim: three internal Amazon benchmarks

Source ([primary-amazon-ergo-open-weights](https://aws.amazon.com/products/ergo/)): "At launch, we tested it on four public coding benchmarks, DeepSWE, FrontierSWE v2, Terminal-Bench 4.0, and ProgramBench, and on our three internal FMR-Bench benchmarks, AI SWE, Ultra Long Horizon, and Code Quality."

```python
def check(ctx):
    return ctx.require('amazon', r'our three internal FMR-Bench benchmarks')
```

### PASS · e74-informal-test (qualifier, Ergo)
> Claim: In informal developer tests

Source ([x-nmatt0](https://x.com/nmatt0/status/2127887962679697664)): "AFFILIATION NOTE (scan): Independent developer sharing preliminary informal testing; not a formal benchmark replication."

```python
def check(ctx):
    return ctx.require('nmatt0', r'Independent developer sharing preliminary informal testing;\s*not a formal benchmark replication')
```

### PASS · e75-matt-brown-results (attribution, Ergo)
> Claim: Matt Brown reported it ran roughly twice as fast as Opus 4.8 on a small three-run case and logged zero refusals on a separate private set

Source ([x-nmatt0](https://x.com/nmatt0/status/2127887962679697664)): "In my simple unscientific test case it completed in about half the time as Opus 4.8. (n=3): … In my larger private benchmark set, Ergo did extremely well and had ZERO refusals. https://t.co/gC81T0eyhJ"

Note: The snapshot identifies @nmatt0 as Matt Brown; these are self-reported results from distinct sets.

```python
def check(ctx):
    return ctx.require('nmatt0', r'completed in about half the time as Opus 4\.8\.\s*\(n=3\)', r'In my larger private benchmark set, Ergo did extremely well and had ZERO refusals', note='The snapshot identifies @nmatt0 as Matt Brown; these are self-reported results from distinct sets.')
```

### PASS · e76-half-completion-time (comparison, Ergo)
> Claim: ran roughly twice as fast as Opus 4.8 on a small three-run case

Source ([x-nmatt0](https://x.com/nmatt0/status/2127887962679697664)): "In my simple unscientific test case it completed in about half the time as Opus 4.8. (n=3):"

Note: This compares elapsed time on one case, not general throughput.

```python
def check(ctx):
    return ctx.require('nmatt0', r'simple unscientific test case it completed in about half the time as Opus 4\.8\.\s*\(n=3\)', note='This compares elapsed time on one case, not general throughput.')
```

### PASS · e77-three-run-sample (number, Ergo)
> Claim: a small three-run case

Source ([x-nmatt0](https://x.com/nmatt0/status/2127887962679697664)): "In my simple unscientific test case it completed in about half the time as Opus 4.8. (n=3):"

```python
def check(ctx):
    return ctx.require('nmatt0', r'test case it completed in about half the time as Opus 4\.8\.\s*\(n=3\)')
```

### PASS · e78-zero-refusals (number, Ergo)
> Claim: logged zero refusals on a separate private set

Source ([x-nmatt0](https://x.com/nmatt0/status/2127887962679697664)): "In my simple unscientific test case it completed in about half the time as Opus 4.8. (n=3): … In my larger private benchmark set, Ergo did extremely well and had ZERO refusals. https://t.co/gC81T0eyhJ"

```python
def check(ctx):
    return ctx.require('nmatt0', r'simple unscientific test case.*Opus 4\.8', r'In my larger private benchmark set, Ergo did extremely well and had ZERO refusals')
```

### PASS · e79-distinct-private-set (qualifier, Ergo)
> Claim: a separate private set

Source ([x-nmatt0](https://x.com/nmatt0/status/2127887962679697664)): "In my simple unscientific test case it completed in about half the time as Opus 4.8. (n=3): … In my larger private benchmark set, Ergo did extremely well and had ZERO refusals. https://t.co/gC81T0eyhJ"

```python
def check(ctx):
    return ctx.require('nmatt0', r'In my simple unscientific test case', r'In my larger private benchmark set')
```

### PASS · oe1-ergo-company-reported (objection, Ergo)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-02/audit/sources/2026-12-02/scan-framing.txt)): "framing (AWS): Company-reported product page, pricing, and relative open-weight benchmark claims."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Company-reported product page, pricing, and relative open-weight benchmark claims')
    if not ctx.art_has(r'\bAmazon reports Ergo\b|\b(?:Amazon|AWS|company|developer)[- ]reported\b.{0,65}\bbenchmarks?\b|\baccording to (?:Amazon|AWS)\b.{0,100}\b(?:benchmarks?|ranks)\b'):
        return ctx.fail('framing', q, 'Identify the Ergo benchmark claims as Amazon’s own reporting.')
    return ctx.ok('framing', q)
```

### PASS · oe2-ergo-internal-and-public (objection, Ergo)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-02/audit/sources/2026-12-02/scan-framing.txt)): "framing (Hugging Face (Amazon FMR)): Developer-reported model card and benchmarks; includes some public leaderboard rows alongside internal FMR-Bench runs."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'public leaderboard rows alongside internal FMR-Bench runs')
    if not ctx.art_has(r'\b(?:three|3) internal Amazon benchmarks\b|\binternal (?:Amazon |FMR-Bench )?(?:benchmarks?|runs|tests)\b') or not ctx.art_has(r'\bpublic (?:coding )?(?:benchmarks?|tests|leaderboard rows)\b|\bFrontierSWE v2\b'):
        return ctx.fail('framing', q, 'Distinguish Amazon’s internal runs from public benchmark evidence.')
    return ctx.ok('framing', q)
```

### PASS · oe3-cellgemma-developer-reporting (objection, CellGemma)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-02/audit/sources/2026-12-02/scan-framing.txt)): "framing (Google DeepMind): Lab-reported overview; benchmark results across 32 evaluations are developer-reported."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Lab-reported overview; benchmark results across 32 evaluations are developer-reported')
    if not ctx.art_has(r'\bDeepMind reports (?:it|CellGemma)\b|\b(?:developer|lab|DeepMind)[- ]reported\b.{0,65}\b(?:CellGemma|benchmarks?|evaluations)\b|\baccording to (?:Google )?DeepMind(?:.s model card)?\b'):
        return ctx.fail('framing', q, 'Attribute CellGemma’s benchmark evidence to its developer, Google DeepMind.')
    return ctx.ok('framing', q)
```

### PASS · oe5-pocketrl-preprint-status (objection, PocketRL)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-02/audit/sources/2026-12-02/scan-framing.txt)): "framing (arXiv): Author-reported arXiv preprint; open-source codebase announced without independent replication yet."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Author-reported arXiv preprint')
    if not ctx.art_has(r'\barXiv preprint\b|\bPocketRL\b[^.!?]{0,100}\b(?:preprint|not (?:yet )?peer[- ]reviewed)\b'):
        return ctx.fail('framing', q, 'Identify PocketRL as a preprint or explicitly state that it is not peer reviewed.')
    return ctx.ok('framing', q)
```

## takeaways

### FAIL · ot5-pocketrl-no-independent-replication (objection, PocketRL)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-02/audit/sources/2026-12-02/scan-framing.txt)): "framing (arXiv): Author-reported arXiv preprint; open-source codebase announced without independent replication yet."

Note: Disclose that the PocketRL results have not been independently replicated.

```python
def check(ctx):
    q = ctx.find('framing', r'without independent replication yet')
    if not ctx.art_has(r'\b(?:no|without) independent replication\b|\bnot (?:yet )?independently (?:replicated|reproduced)\b|\bhas yet to be independently (?:replicated|reproduced)\b'):
        return ctx.fail('framing', q, 'Disclose that the PocketRL results have not been independently replicated.')
    return ctx.ok('framing', q)
```

### NEEDS-HUMAN · t04-bedrock-design-intent (qualifier, Amazon Ergo)
> Claim: built to drive Bedrock cloud workloads

Source ([primary-amazon-ergo-open-weights](https://aws.amazon.com/products/ergo/)): "Amazon Ergo is built for software engineering and agentic workflows."

Note: Support for Bedrock inference does not establish that driving Bedrock workloads was the purpose for building Ergo.

```python
def check(ctx):
    q = ctx.find('amazon', r'Amazon Ergo is built for software engineering and agentic workflows')
    return ctx.need('amazon', q, 'Support for Bedrock inference does not establish that driving Bedrock workloads was the purpose for building Ergo.')
```

### NEEDS-HUMAN · t07-kimi-head-to-head (comparison, Amazon Ergo)
> Claim: trails Kimi K3.1 Pro on three of four public coding tests

Source ([primary-amazon-ergo-open-weights](https://aws.amazon.com/products/ergo/)): "At launch, we tested it on four public coding benchmarks, DeepSWE, FrontierSWE v2, Terminal-Bench 4.0, and ProgramBench, and on our three internal FMR-Bench benchmarks, AI SWE, Ultra Long Horizon, and Code Quality."

Note: The number of public tests is supported, but the snapshot does not supply the Kimi-versus-Ergo rows.

```python
def check(ctx):
    q = ctx.find('amazon', r'we tested it on four public coding benchmarks')
    return ctx.need('amazon', q, 'The number of public tests is supported, but the snapshot does not supply the Kimi-versus-Ergo rows.')
```

### NEEDS-HUMAN · t08-three-of-four-losses (number, Amazon Ergo)
> Claim: three of four public coding tests

Source ([primary-amazon-ergo-open-weights](https://aws.amazon.com/products/ergo/)): "At launch, we tested it on four public coding benchmarks, DeepSWE, FrontierSWE v2, Terminal-Bench 4.0, and ProgramBench, and on our three internal FMR-Bench benchmarks, AI SWE, Ultra Long Horizon, and Code Quality."

Note: Four public tests are confirmed. The “three” in this source counts internal tests, not public losses to Kimi.

```python
def check(ctx):
    q = ctx.find('amazon', r'four public coding benchmarks.*three internal FMR-Bench benchmarks')
    return ctx.need('amazon', q, 'Four public tests are confirmed. The “three” in this source counts internal tests, not public losses to Kimi.')
```

### NEEDS-HUMAN · t10-text-only-modality (qualifier, Amazon Ergo)
> Claim: remains text-only

Note: no source sentence matches /\btext[- ]only\b|supported modalities\s*[:=]?\s*text\s*\(only\)/. The supplied AWS specifications do not list modalities.

```python
def check(ctx):
    return ctx.require('amazon', r'\btext[- ]only\b|supported modalities\s*[:=]?\s*text\s*\(only\)', note='The supplied AWS specifications do not list modalities.')
```

### NEEDS-HUMAN · t15-one-rented-card (number, PocketRL)
> Claim: one rented RTX 5090

Source ([primary-pocketrl-single-gpu-rlvr](https://arxiv.org/abs/2611.37942)): "We introduce PocketRL, a low-cost, memory-efficient RLVR code base that trains a 7B model on a single RTX 5090 and a 27B model on only four, without CPU offloading."

Note: One RTX 5090 is confirmed; its rental status is not.

```python
def check(ctx):
    q = ctx.find('pocketrl', r'trains a 7B model on a single RTX 5090')
    r = ctx.find('pocketrl', r'(?:single|one) rented RTX 5090|rent(?:ed|ing) (?:a|one|an) RTX 5090')
    if q and r:
        return ctx.ok('pocketrl', r)
    return ctx.need('pocketrl', q, 'One RTX 5090 is confirmed; its rental status is not.')
```

### NEEDS-HUMAN · t16-rental-status (qualifier, PocketRL)
> Claim: rented RTX 5090

Source ([x-singularityhack](https://x.com/singularityhack/status/2127851545601404993)): "@Marcinald (0 likes): @MathmoKiwi @singularityhack you can rent for 30 cents per hour"

Note: The reply suggests a rental option; it does not establish that the reported run used a rented card.

```python
def check(ctx):
    q = ctx.find('pocketrl', r'rented RTX 5090|rent(?:ed|ing) (?:a|one|an) RTX 5090')
    if q:
        return ctx.ok('pocketrl', q)
    return ctx.need('singularityhack', ctx.find('singularityhack', r'you can rent for 30 cents per hour'), 'The reply suggests a rental option; it does not establish that the reported run used a rented card.')
```

### PASS · ot1-ergo-company-reported (objection, Amazon Ergo)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-02/audit/sources/2026-12-02/scan-framing.txt)): "framing (AWS): Company-reported product page, pricing, and relative open-weight benchmark claims."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Company-reported product page, pricing, and relative open-weight benchmark claims')
    if not ctx.art_has(r'\b(?:company|Amazon|AWS|developer)[- ]reported\s+(?:(?:coding|performance)\s+)?benchmarks?\b|\bAmazon reports\b[^.!?]{0,100}\b(?:benchmarks?|tests|ranks)\b'):
        return ctx.fail('framing', q, 'Identify the Ergo benchmark evidence as company-reported.')
    return ctx.ok('framing', q)
```

### PASS · ot2-ergo-public-internal-scope (objection, Amazon Ergo)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-02/audit/sources/2026-12-02/scan-framing.txt)): "framing (Hugging Face (Amazon FMR)): Developer-reported model card and benchmarks; includes some public leaderboard rows alongside internal FMR-Bench runs."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'public leaderboard rows alongside internal FMR-Bench runs')
    public = ctx.art_has(r'\b(?:three|3) of (?:four|4) public coding (?:tests|benchmarks)\b')
    internal = ctx.art_has(r'\binternal (?:Amazon |FMR-Bench )?(?:benchmarks?|runs|tests)\b')
    broader = ctx.art_has(r'\ball (?:seven|7)\b|\b(?:four|4) (?:global )?wins\b|\branks first\b')
    if not public or (broader and not internal):
        return ctx.fail('framing', q, 'Scope the Kimi comparison to public tests and disclose internal runs if citing the broader ranking.')
    return ctx.ok('framing', q)
```

### PASS · ot3-pocketrl-preprint-status (objection, PocketRL)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-02/audit/sources/2026-12-02/scan-framing.txt)): "framing (arXiv): Author-reported arXiv preprint; open-source codebase announced without independent replication yet."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Author-reported arXiv preprint')
    if not ctx.art_has(r'\barXiv preprint\b|\bPocketRL\b[^.!?]{0,100}\b(?:preprint|not (?:yet )?peer[- ]reviewed)\b'):
        return ctx.fail('framing', q, 'Identify the PocketRL evidence as a preprint or explicitly state that it is not peer reviewed.')
    return ctx.ok('framing', q)
```

### PASS · ot4-pocketrl-author-reported (objection, PocketRL)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-02/audit/sources/2026-12-02/scan-framing.txt)): "framing (arXiv): Author-reported arXiv preprint; open-source codebase announced without independent replication yet."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Author-reported arXiv preprint')
    if not ctx.art_has(r'\bauthor[- ]reported\b|\b(?:the authors|Chung and Du|the (?:PocketRL )?preprint) (?:report(?:s)?|claim(?:s)?|say(?:s)?)\b|\baccording to (?:the (?:PocketRL )?(?:authors|preprint)|Chung and Du)\b|\bin an arXiv preprint,?\s+PocketRL\b'):
        return ctx.fail('framing', q, 'Tie the reported performance figures to the authors or their preprint.')
    return ctx.ok('framing', q)
```

### PASS · t01-amazon-release (attribution, Amazon Ergo)
> Claim: Amazon released Ergo

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-02/audit/sources/2026-12-02/scan-framing.txt)): "STORY: Amazon releases 1.1T open-weight coding model Ergo"

```python
def check(ctx):
    return ctx.require('framing', r'STORY:\s*Amazon releases 1\.1T open-weight coding model Ergo')
```

### PASS · t02-total-parameter-count (number, Amazon Ergo)
> Claim: 1.1-trillion-parameter

Source ([x-jeffbezos](https://x.com/JeffBezos/status/2127828099622695164)): "1.1 trillion parameter mixture-of-experts model, 55 billion active parameters per token."

```python
def check(ctx):
    return ctx.require('jeffbezos', r'\b1\.1 trillion parameter mixture-of-experts model')
```

### PASS · t03-open-weight-coding (qualifier, Amazon Ergo)
> Claim: open-weight coding model

Source ([primary-amazon-ergo-open-weights](https://aws.amazon.com/products/ergo/)): "A frontier open weight model for software engineering and agentic workflows"

```python
def check(ctx):
    return ctx.require('amazon', r'frontier open weight model for software engineering and agentic workflows')
```

### PASS · t05-token-prices (number, Amazon Ergo)
> Claim: one dollar input and three dollars output per million tokens

Source ([primary-amazon-ergo-open-weights](https://aws.amazon.com/products/ergo/)): "Ergo is priced at $1 per million input tokens, $3 per million output tokens, and $0.03 per million cached input tokens."

```python
def check(ctx):
    return ctx.require('amazon', r'Ergo is priced at \$1 per million input tokens, \$3 per million output tokens')
```

### PASS · t06-company-benchmarks (attribution, Amazon Ergo)
> Claim: company-reported benchmarks

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-02/audit/sources/2026-12-02/scan-framing.txt)): "framing (AWS): Company-reported product page, pricing, and relative open-weight benchmark claims."

```python
def check(ctx):
    return ctx.require('framing', r'Company-reported product page, pricing, and relative open-weight benchmark claims')
```

### PASS · t09-public-coding-benchmarks (qualifier, Amazon Ergo)
> Claim: public coding tests

Source ([primary-amazon-ergo-open-weights](https://aws.amazon.com/products/ergo/)): "At launch, we tested it on four public coding benchmarks, DeepSWE, FrontierSWE v2, Terminal-Bench 4.0, and ProgramBench, and on our three internal FMR-Bench benchmarks, AI SWE, Ultra Long Horizon, and Code Quality."

```python
def check(ctx):
    return ctx.require('amazon', r'four public coding benchmarks, DeepSWE, FrontierSWE v2, Terminal-Bench 4\.0, and ProgramBench')
```

### PASS · t11-arxiv-preprint (attribution, PocketRL)
> Claim: In an arXiv preprint

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-02/audit/sources/2026-12-02/scan-framing.txt)): "framing (arXiv): Author-reported arXiv preprint; open-source codebase announced without independent replication yet."

```python
def check(ctx):
    return ctx.require('framing', r'Author-reported arXiv preprint; open-source codebase announced without independent replication yet')
```

### PASS · t12-rl-memory-cut (number, PocketRL)
> Claim: PocketRL cuts reinforcement-learning memory use by 84 percent

Source ([primary-pocketrl-single-gpu-rlvr](https://arxiv.org/abs/2611.37942)): "We introduce PocketRL, a low-cost, memory-efficient RLVR code base that trains a 7B model on a single RTX 5090 and a 27B model on only four, without CPU offloading. … Together, these methods reduce memory use for training a 7B model by 84%."

Note: The 84% figure applies to the reported 7B RLVR setup, not reinforcement learning in general.

```python
def check(ctx):
    return ctx.require('pocketrl', r'We introduce PocketRL, a low-cost, memory-efficient RLVR code base', r'reduce memory use for training a 7B model by 84%', note='The 84% figure applies to the reported 7B RLVR setup, not reinforcement learning in general.')
```

### PASS · t13-seven-billion-post-training (qualifier, PocketRL)
> Claim: post-train a 7-billion-parameter model

Source ([primary-pocketrl-single-gpu-rlvr](https://arxiv.org/abs/2611.37942)): "Abstract:It is now common to post-train large language models with reinforcement learning with verifiable rewards (RLVR), but its heavy memory use, and hence high cost, is an important bottleneck for RLVR research and a major expense in training frontier models. … We introduce PocketRL, a low-cost, memory-efficient RLVR code base that trains a 7B model on a single RTX 5090 and a 27B model on only four, without CPU offloading."

```python
def check(ctx):
    return ctx.require('pocketrl', r'common to post-train large language models with reinforcement learning with verifiable rewards', r'PocketRL, a low-cost, memory-efficient RLVR code base that trains a 7B model')
```

### PASS · t14-seven-billion-model-size (number, PocketRL)
> Claim: 7-billion-parameter

Source ([primary-pocketrl-single-gpu-rlvr](https://arxiv.org/abs/2611.37942)): "We introduce PocketRL, a low-cost, memory-efficient RLVR code base that trains a 7B model on a single RTX 5090 and a 27B model on only four, without CPU offloading."

```python
def check(ctx):
    return ctx.require('pocketrl', r'RLVR code base that trains a 7B model on a single RTX 5090')
```

### PASS · t17-under-eight-hours (number, PocketRL)
> Claim: under eight hours

Source ([primary-pocketrl-single-gpu-rlvr](https://arxiv.org/abs/2611.37942)): "This enables us to train a competitive 7B model in less than 8 hours on a single RTX 5090 for just $4.71, less than 9% of the cost of training comparable models."

```python
def check(ctx):
    return ctx.require('pocketrl', r'train a competitive 7B model in less than 8 hours')
```

### PASS · t18-four-seventy-one (number, PocketRL)
> Claim: for 4.71 dollars

Source ([primary-pocketrl-single-gpu-rlvr](https://arxiv.org/abs/2611.37942)): "This enables us to train a competitive 7B model in less than 8 hours on a single RTX 5090 for just $4.71, less than 9% of the cost of training comparable models."

```python
def check(ctx):
    return ctx.require('pocketrl', r'on a single RTX 5090 for just \$4\.71\b')
```

### PASS · t19-critic-attribution (attribution, PocketRL)
> Claim: critics note it fine-tunes an existing pretrained model rather than training from scratch

Source ([x-singularityhack](https://x.com/singularityhack/status/2127851545601404993)): "@Einkaufskorbens (10 likes): @singularityhack Someone finetune a pretrained 7b model for some steps to make it better at a specific task."

Note: An X critic explicitly makes this distinction; the snapshot does not establish broad agreement.

```python
def check(ctx):
    return ctx.require('singularityhack', r'@Einkaufskorbens.*finetune a pretrained 7b model', note='An X critic explicitly makes this distinction; the snapshot does not establish broad agreement.')
```

### PASS · t20-not-training-from-scratch (qualifier, PocketRL)
> Claim: fine-tunes an existing pretrained model rather than training from scratch

Source ([x-singularityhack](https://x.com/singularityhack/status/2127851545601404993)): "@Einkaufskorbens (10 likes): @singularityhack Someone finetune a pretrained 7b model for some steps to make it better at a specific task. … @grok (2 likes): @CoronaKibosh @singularityhack PocketRL-7B (new) vs base Qwen2.5-Math-7B (old):"

```python
def check(ctx):
    return ctx.require('singularityhack', r'finetune a pretrained 7b model', r'PocketRL-7B \(new\) vs base Qwen2\.5-Math-7B \(old\)')
```

### PASS · tc01-citation (citation, takeaway 1)

Note: Takeaway 1 cites https://huggingface.co/Amazon-FMR/Ergo, which is listed in the episode sources.json.

```python
def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 1 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 1 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))
```

### PASS · tc02-citation (citation, takeaway 2)

Note: Takeaway 2 cites https://arxiv.org/abs/2611.37942, which is listed in the episode sources.json.

```python
def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 2 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 2 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))
```
