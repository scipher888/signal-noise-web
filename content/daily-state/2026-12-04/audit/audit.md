# Executable audit, Daily State of AI 2026-12-04

Each claim is tested by a deterministic Python check against snapshotted source texts and X posts. PASS = the source sentence quoted supports the claim; FAIL = the source contradicts it or a required caveat is missing; NEEDS-HUMAN = opinion or not decidable by string/number match.

| artifact | PASS | FAIL | NEEDS-HUMAN | ERROR |
|---|---|---|---|---|
| episode | 58 | 10 | 20 | 0 |
| takeaways | 16 | 5 | 2 | 0 |

## Sources
- `primary-mistral-crash-dynamics`: [Introducing Mistral Crash Dynamics](https://mistral.ai/news/mistral-crash-dynamics/) (sha256 cfac9dae3259…)
- `x-mistralai`: [X post by @MistralAI (Mistral)](https://x.com/MistralAI/status/2128797376907206781) (sha256 cbb34d40260b…)
- `primary-medgemma-2-clinical-workflows`: [Introducing MedGemma 2: Our most capable open model for health AI developers](https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers/) (sha256 ecc114f60f23…)
- `x-googledeepmind`: [X post by @GoogleDeepMind (Google DeepMind)](https://x.com/GoogleDeepMind/status/2128536778009108496) (sha256 916c8b5ba8df…)
- `scan-framing`: [Morning X-first scan: verification framing per story](https://www.signalandnoise.email/content/daily-state/2026-12-04/audit/sources/2026-12-04/scan-framing.txt) (sha256 f95e9af012eb…)

## episode

### FAIL · e01-engine-mount (qualifier, Opening)
> Claim: If an engine mount snaps during a frontal collision, the engine can break loose, slam into the firewall, and change how the entire cabin crumples.

Source ([primary-mistral-crash-dynamics](https://mistral.ai/news/mistral-crash-dynamics/)): "If an engine mount fails, for example, the engine can break loose and push into the firewall, changing how the cabin deforms.."

Note: Push into the firewall and change cabin deformation do not establish slamming or whole-cabin crumpling.

```python
def check(ctx):
    q = ctx.find('mistral', r'If an engine mount fails.*break loose and push into the firewall, changing how the cabin deforms')
    return ctx.fail('mistral', q, 'Push into the firewall and change cabin deformation do not establish slamming or whole-cabin crumpling.') if q else ctx.need('mistral', None, 'Verify the mechanical example.')
```

### FAIL · e16-late-testing-only (qualifier, Crashtral)
> Claim: engineers can only afford them late in a program

Source ([primary-mistral-crash-dynamics](https://mistral.ai/news/mistral-crash-dynamics/)): "Physical crash tests are the final reference, but each requires a single-use prototype, so they are reserved for a small number of designs."

Note: The restriction is on how many designs are tested, not a categorical affordability cutoff by program stage.

```python
def check(ctx):
    q = ctx.find('mistral', r'Physical crash tests are the final reference.*reserved for a small number of designs')
    return ctx.fail('mistral', q, 'The restriction is on how many designs are tested, not a categorical affordability cutoff by program stage.') if q else ctx.need('mistral', None, 'Verify the timing restriction.')
```

### FAIL · e18-millimeter-accuracy (qualifier, Crashtral)
> Claim: with millimeter-scale accuracy

Source ([primary-mistral-crash-dynamics](https://mistral.ai/news/mistral-crash-dynamics/)): "In our evaluations, the model predicts structural deformation with millimeter-scale accuracy and carries what it learns from one vehicle to the next, with an architecture that scales to production-vehicle requirements."

Note: The accuracy is a company evaluation result, not an unqualified guarantee.

```python
def check(ctx):
    q = ctx.find('mistral', r'In our evaluations, the model predicts structural deformation with millimeter-scale accuracy')
    if not q:
        return ctx.need('mistral', None, 'Verify what the accuracy applies to.')
    if not ctx.art_has(r'(?:in Mistral.s (?:tests|evaluations)|Mistral (?:reports|says|found)|company[- ](?:run|reported) tests)[^.?!]{0,180}millimeter[- ]scale|millimeter[- ]scale[^.?!]{0,180}(?:in Mistral.s (?:tests|evaluations)|in company tests)'):
        return ctx.fail('mistral', q, 'The accuracy is a company evaluation result, not an unqualified guarantee.')
    return ctx.ok('mistral', q, 'Reported accuracy applies to structural deformation.')
```

### FAIL · e26-failing-mount-loads (qualifier, Crashtral)
> Claim: the network tracks how a single failing mount shifts loads across the frame

Source ([primary-mistral-crash-dynamics](https://mistral.ai/news/mistral-crash-dynamics/)): "If an engine mount fails, for example, the engine can break loose and push into the firewall, changing how the cabin deforms.."

Note: A motivating example of connector behavior is not a demonstrated network prediction of mount-specific load redistribution.

```python
def check(ctx):
    q = ctx.find('mistral', r'If an engine mount fails.*changing how the cabin deforms')
    return ctx.fail('mistral', q, 'A motivating example of connector behavior is not a demonstrated network prediction of mount-specific load redistribution.') if q else ctx.need('mistral', None, 'Verify the specific network capability.')
```

### FAIL · e40-truck-metrics-report (attribution, Crashtral)
> Claim: Across held-out truck crashes, Mistral reports fourteen percent lower error on Occupant Load Criterion, twenty-three percent lower on peak deceleration, and nineteen percent lower on velocity change compared with baseline physics networks.

Source ([primary-mistral-crash-dynamics](https://mistral.ai/news/mistral-crash-dynamics/)): "On all three, our model is more accurate than every baseline of the same size: its errors are 14% lower than the best baseline for OLC, 23% lower for peak deceleration, and 19% lower for ΔV."

Note: The figures are against the best same-size baseline, not baseline physics networks without a size qualifier.

```python
def check(ctx):
    q = ctx.find('mistral', r'our model is more accurate than every baseline of the same size: its errors are 14% lower than the best baseline for OLC, 23% lower for peak deceleration, and 19% lower for ΔV')
    if not q or ctx.absent('mistral', r'Mean relative error over 873 held-out pickup truck crashes'):
        return ctx.need('mistral', q, 'Verify the benchmark results and population.')
    return ctx.fail('mistral', q, 'The figures are against the best same-size baseline, not baseline physics networks without a size qualifier.')
```

### FAIL · e45-physics-baselines (qualifier, Crashtral)
> Claim: compared with baseline physics networks

Source ([primary-mistral-crash-dynamics](https://mistral.ai/news/mistral-crash-dynamics/)): "On all three, our model is more accurate than every baseline of the same size: its errors are 14% lower than the best baseline for OLC, 23% lower for peak deceleration, and 19% lower for ΔV."

Note: The comparator for the percentages is the best same-size baseline.

```python
def check(ctx):
    q = ctx.find('mistral', r'every baseline of the same size: its errors are 14% lower than the best baseline')
    return ctx.fail('mistral', q, 'The comparator for the percentages is the best same-size baseline.') if q else ctx.need('mistral', None, 'Verify the comparator.')
```

### FAIL · e59-download-milestone-timing (number, MedGemma 2)
> Claim: Eighteen months after the first MedGemma passed ten million downloads

Source ([primary-medgemma-2-clinical-workflows](https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers/)): "MedGemma has been downloaded over 10 million times by more than 60,000 unique users, who have contributed more than 1,000 derivative models."

Note: The source reports the cumulative milestone by the announcement, not that it was crossed 18 months earlier.

```python
def check(ctx):
    q = ctx.find('medgemma', r'MedGemma has been downloaded over 10 million times')
    return ctx.fail('medgemma', q, 'The source reports the cumulative milestone by the announcement, not that it was crossed 18 months earlier.') if q else ctx.need('medgemma', None, 'Verify the date of the milestone.')
```

### FAIL · e64-exact-citations (qualifier, MedGemma 2)
> Claim: cite exact passages from PubMed or local care guidelines so providers can check every claim

Source ([primary-medgemma-2-clinical-workflows](https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers/)): "Grounding and citing clinical sources: To keep up with evolving medical knowledge, we trained MedGemma 2 to anchor answers in supplied references, like institutional guidelines or biomedical literature, and cite passages so clinicians can verify responses against the source."

Note: The source describes supplied references, not a PubMed integration or guaranteed citation coverage for every claim.

```python
def check(ctx):
    q = ctx.find('medgemma', r'anchor answers in supplied references, like institutional guidelines or biomedical literature, and cite passages')
    return ctx.fail('medgemma', q, 'The source describes supplied references, not a PubMed integration or guaranteed citation coverage for every claim.') if q else ctx.need('medgemma', None, 'Verify source types and citation coverage.')
```

### FAIL · oe4-crashtral-not-independent (objection, Crashtral)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-04/audit/sources/2026-12-04/scan-framing.txt)): "framing (Mistral AI): Official Mistral AI blog post and technical summary; pre-release preview with Stellantis and TCS evaluations underway, not independent replication."

Note: Distinguish Crashtral preview and partner evaluations from independent replication.

```python
def check(ctx):
    q = ctx.find('framing', r'not independent replication')
    return ctx.ok('framing', q) if ctx.art_has(r'not independently (?:replicated|validated|verified)|no independent (?:replication|validation|verification)|not independent replication|independent (?:replication|validation|verification) (?:is still needed|has yet to happen)') else ctx.fail('framing', q, 'Distinguish Crashtral preview and partner evaluations from independent replication.')
```

### FAIL · oe6-medgemma-not-diagnostic (objection, MedGemma 2)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-04/audit/sources/2026-12-04/scan-framing.txt)): "framing (Google Research): Official Google Research technical companion post reporting company-run clinical tool-use benchmarks and explicit non-clinical-diagnostic disclaimers."

Note: State the limitation on direct clinical diagnosis or treatment; validation language alone is not the disclaimer.

```python
def check(ctx):
    q = ctx.find('framing', r'explicit non-clinical-diagnostic disclaimers')
    return ctx.ok('framing', q) if ctx.art_has(r'not (?:intended|for|validated|approved|to be used)[^.?!]{0,110}(?:diagnos|direct clinical use|treatment decisions)|non[- ]clinical[- ]diagnostic|(?:must not|should not)[^.?!]{0,100}(?:diagnos|directly inform treatment)') else ctx.fail('framing', q, 'State the limitation on direct clinical diagnosis or treatment; validation language alone is not the disclaimer.')
```

### NEEDS-HUMAN · e02-text-vocabulary (qualifier, Opening)
> Claim: Standard text models have no vocabulary for that kind of mechanical failure

Source ([primary-mistral-crash-dynamics](https://mistral.ai/news/mistral-crash-dynamics/)): "But for physical products, AI has to learn the physics that shapes them."

Note: Learning physics is not the same as lacking vocabulary; verify what the claim means.

```python
def check(ctx):
    return ctx.need('mistral', ctx.find('mistral', r'AI has to learn the physics that shapes them'), 'Learning physics is not the same as lacking vocabulary; verify what the claim means.')
```

### NEEDS-HUMAN · e03-chatbot-privacy (qualifier, Opening)
> Claim: standard chatbots struggle to query a fragmented patient database or run a verified clinical formula without exposing private records

Source ([primary-medgemma-2-clinical-workflows](https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers/)): "To be effective in real clinical applications, AI systems need to reference a patient's evolving history in electronic health records (EHRs) and picture archiving and communication systems (PACS), while consulting continually updating sources like terminology servers, drug interaction databases, biomedical literature, and institutional guidelines."

Note: No comparative evidence for standard chatbots or the stated privacy limitation.

```python
def check(ctx):
    return ctx.need('medgemma', ctx.find('medgemma', r'AI systems need to reference a patient.s evolving history'), 'No comparative evidence for standard chatbots or the stated privacy limitation.')
```

### NEEDS-HUMAN · e04-episode-date (number, Opening)
> Claim: Friday, December 4th, 2026

Note: no source sentence matches /Friday, December 4(?:th)?, 2026/. The scan must establish the episode date and weekday, not the date of a story.

```python
def check(ctx):
    return ctx.require('framing', r'Friday, December 4(?:th)?, 2026', note='The scan must establish the episode date and weekday, not the date of a story.')
```

### NEEDS-HUMAN · e05-release-window (number, Opening)
> Claim: Over the past twenty-four hours, Mistral previewed Crashtral and Google DeepMind released MedGemma 2

Source ([primary-medgemma-2-clinical-workflows](https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers/)): "December 3, 2026"

Note: A calendar date without both announcement times and the episode cutoff does not establish a 24-hour window.

```python
def check(ctx):
    return ctx.need('medgemma', ctx.find('medgemma', r'December 3, 2026'), 'A calendar date without both announcement times and the episode cutoff does not establish a 24-hour window.')
```

### NEEDS-HUMAN · e08-smoother-prose (opinion, Opening)
> Claim: High-stakes industries do not need AI that speaks smoother prose.

Note: Editorial judgment.

```python
def check(ctx):
    return ctx.need(None, None, 'Editorial judgment.')
```

### NEEDS-HUMAN · e09-native-grammar (opinion, Opening)
> Claim: They need models that encode the native grammar of specialized work and run inside the firewalls where sensitive data already lives.

Note: Editorial judgment about industry needs.

```python
def check(ctx):
    return ctx.need(None, None, 'Editorial judgment about industry needs.')
```

### NEEDS-HUMAN · e10-paris-preview (attribution, Crashtral)
> Claim: from Paris, Mistral previewed Mistral Crash Dynamics

Note: no source sentence matches /(?:announc\w*|preview\w*).*from Paris|from Paris.*(?:announc\w*|preview\w*)/. The announcement location must be sourced.

```python
def check(ctx):
    return ctx.require('mistral', r'announcing Mistral Crash Dynamics, aka Crashtral', r'(?:announc\w*|preview\w*).*from Paris|from Paris.*(?:announc\w*|preview\w*)', note='The announcement location must be sourced.')
```

### NEEDS-HUMAN · e15-single-use-prototypes (qualifier, Crashtral)
> Claim: physical crash tests destroy prototypes

Note: no source sentence matches /Physical crash tests.*(?:destroy|destructively test).*prototype/. Single-use establishes that the prototype cannot be reused for another test, not necessarily that it is destroyed.

```python
def check(ctx):
    return ctx.require('mistral', r'Physical crash tests.*(?:destroy|destructively test).*prototype', note='Single-use establishes that the prototype cannot be reused for another test, not necessarily that it is destroyed.')
```

### NEEDS-HUMAN · e20-breakthrough (opinion, Crashtral)
> Claim: The breakthrough lies in how Crashtral reads a car.

Note: Editorial assessment of novelty.

```python
def check(ctx):
    return ctx.need(None, None, 'Editorial assessment of novelty.')
```

### NEEDS-HUMAN · e46-revealing-demo (opinion, Crashtral)
> Claim: Even more revealing is the workflow demo inside Mistral Vibe.

Source ([primary-mistral-crash-dynamics](https://mistral.ai/news/mistral-crash-dynamics/)): "An integration with Mistral Vibe shows what agentic engineering could look like: engineers step through a predicted crash frame by frame and zoom in on fields such as plastic strain."

Note: Whether the demo is more revealing is editorial.

```python
def check(ctx):
    return ctx.need('mistral', ctx.find('mistral', r'An integration with Mistral Vibe shows'), 'Whether the demo is more revealing is editorial.')
```

### NEEDS-HUMAN · e48-pickup-prompt (attribution, Crashtral)
> Claim: An engineer asks the agent to crash-test a pickup prototype

Note: no source sentence matches /(?:an|the) engineer asked Vibe/. The official account reports the prompt but does not identify the operator as an engineer.

```python
def check(ctx):
    return ctx.require('mistralai', r'we asked Vibe: .Crash-test my custom pickup prototype', r'(?:an|the) engineer asked Vibe', note='The official account reports the prompt but does not identify the operator as an engineer.')
```

### NEEDS-HUMAN · e54-x-engineers (attribution, Crashtral)
> Claim: engineers on X quickly asked two pointed questions

Source ([x-mistralai](https://x.com/MistralAI/status/2128797376907206781)): "If Crashtral is a learned surrogate, did the fixed front rails get checked against a full FE solver run?"

Note: The replies show the questions, but not the commenters’ occupations or elapsed time.

```python
def check(ctx):
    return ctx.need('mistralai', ctx.find('mistralai', r'did the fixed front rails get checked against a full FE solver run'), 'The replies show the questions, but not the commenters’ occupations or elapsed time.')
```

### NEEDS-HUMAN · e56-private-network-question (attribution, Crashtral)
> Claim: whether teams can run the agent inside private networks so proprietary CAD files never leave the building

Source ([x-mistralai](https://x.com/MistralAI/status/2128797376907206781)): "Can teams run this inside their own environment?"

Note: The reply asks about running in their own environment and mentions CAD IP, but does not specify private networks or strictly on-premises file retention.

```python
def check(ctx):
    q = ctx.find('mistralai', r'Can teams run this inside their own environment\?')
    return ctx.need('mistralai', q, 'The reply asks about running in their own environment and mentions CAD IP, but does not specify private networks or strictly on-premises file retention.')
```

### NEEDS-HUMAN · e72-litert-memory (number, MedGemma 2)
> Claim: quantizes to roughly four to five gigabytes via LiteRT-LM

Source ([primary-medgemma-2-clinical-workflows](https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers/)): "Inference memory ~58 GB ~18 GB ~4-5 GB"

Note: The table gives inference memory, not checkpoint size. Verify which quantity the artifact means.

```python
def check(ctx):
    q = ctx.find('medgemma', r'Inference memory\s*~58 GB\s*~18 GB\s*~4[–-]5 GB')
    return ctx.need('medgemma', q, 'The table gives inference memory, not checkpoint size. Verify which quantity the artifact means.')
```

### NEEDS-HUMAN · e74-partner-deployments (attribution, MedGemma 2)
> Claim: earlier MedGemma deployments like Jacaranda Health's two-way maternal SMS service in Tanzania and triage tools at AIIMS in New Delhi

Note: no source sentence matches /Jacaranda Health.*(?:two-way|bidirectional).*SMS.*Tanzania|Tanzania.*Jacaranda Health.*(?:two-way|bidirectional).*SMS/. General references to partner deployments do not verify the names, locations or workflows.

```python
def check(ctx):
    return ctx.require('medgemma', r'Jacaranda Health.*(?:two-way|bidirectional).*SMS.*Tanzania|Tanzania.*Jacaranda Health.*(?:two-way|bidirectional).*SMS', r'AIIMS.*New Delhi.*triage|triage.*AIIMS.*New Delhi', note='General references to partner deployments do not verify the names, locations or workflows.')
```

### NEEDS-HUMAN · e78-eu-device-qualification (qualifier, MedGemma 2)
> Claim: in the EU, software informing diagnosis or treatment usually counts as a medical device

Source ([x-googledeepmind](https://x.com/GoogleDeepMind/status/2128536778009108496)): "In the EU, software that informs diagnosis or treatment is usually a medical device, so the regulatory work lands on the builder, not on Google."

Note: The X reply supports the attribution, not independent verification of the legal rule.

```python
def check(ctx):
    q = ctx.find('googledeepmind', r'In the EU, software that informs diagnosis or treatment is usually a medical device')
    return ctx.need('googledeepmind', q, 'The X reply supports the attribution, not independent verification of the legal rule.')
```

### NEEDS-HUMAN · e79-builder-regulation (qualifier, MedGemma 2)
> Claim: leaving regulatory work to the app builder

Source ([x-googledeepmind](https://x.com/GoogleDeepMind/status/2128536778009108496)): "In the EU, software that informs diagnosis or treatment is usually a medical device, so the regulatory work lands on the builder, not on Google."

Note: The reply states this allocation; verify the applicable legal responsibilities separately.

```python
def check(ctx):
    q = ctx.find('googledeepmind', r'the regulatory work lands on the builder, not on Google')
    return ctx.need('googledeepmind', q, 'The reply states this allocation; verify the applicable legal responsibilities separately.')
```

### NEEDS-HUMAN · e80-editorial-close (opinion, Closing)
> Claim: When AI speaks in meshes, queries, and sandboxed code inside local walls, it starts fitting how real work actually happens.

Note: Editorial synthesis.

```python
def check(ctx):
    return ctx.need(None, None, 'Editorial synthesis.')
```

### NEEDS-HUMAN · e81-friday-signoff (qualifier, Closing)
> Claim: the Daily State of AI for Friday

Note: no source sentence matches /Daily State of AI for Friday|Friday.{0,40}Daily State of AI/. 

```python
def check(ctx):
    return ctx.require('framing', r'Daily State of AI for Friday|Friday.{0,40}Daily State of AI')
```

### NEEDS-HUMAN · e82-next-episode (qualifier, Closing)
> Claim: we will see you tomorrow

Note: Verify against the publication schedule; this is a forward-looking sign-off.

```python
def check(ctx):
    return ctx.need(None, None, 'Verify against the publication schedule; this is a forward-looking sign-off.')
```

### PASS · e06-mistral-preview (attribution, Crashtral)
> Claim: Mistral previewed Crashtral

Source ([primary-mistral-crash-dynamics](https://mistral.ai/news/mistral-crash-dynamics/)): "Crashtral is part of Mistral's specialized 'Forged models' and is available as an early preview."

```python
def check(ctx):
    return ctx.require('mistral', r'Crashtral is part of Mistral.s specialized.*available as an early preview')
```

### PASS · e07-deepmind-release (attribution, MedGemma 2)
> Claim: Google DeepMind released MedGemma 2

Source ([x-googledeepmind](https://x.com/GoogleDeepMind/status/2128536778009108496)): "AFFILIATION NOTE (scan): Official Google DeepMind account; company-reported release. … @GoogleDeepMind: MedGemma 2 is our most advanced multimodal open model for health AI developers."

```python
def check(ctx):
    return ctx.require('googledeepmind', r'Official Google DeepMind account; company-reported release', r'@GoogleDeepMind: MedGemma 2 is our')
```

### PASS · e11-crashtral-name (qualifier, Crashtral)
> Claim: Mistral Crash Dynamics, called Crashtral

Source ([primary-mistral-crash-dynamics](https://mistral.ai/news/mistral-crash-dynamics/)): "Mistral Crash Dynamics, aka Crashtral, is a physics foundation model."

```python
def check(ctx):
    return ctx.require('mistral', r'Mistral Crash Dynamics, aka Crashtral')
```

### PASS · e12-first-physics-model (number, Crashtral)
> Claim: its first physics foundation model

Source ([primary-mistral-crash-dynamics](https://mistral.ai/news/mistral-crash-dynamics/)): "Today we're announcing Mistral Crash Dynamics, aka Crashtral, our first physics foundation model and the next model in our Forged family."

```python
def check(ctx):
    return ctx.require('mistral', r'Crashtral, our first physics foundation model')
```

### PASS · e13-fea-runtime (number, Crashtral)
> Claim: Normally, simulating a full-vehicle frontal crash with finite element analysis takes hours across hundreds of processor cores

Source ([primary-mistral-crash-dynamics](https://mistral.ai/news/mistral-crash-dynamics/)): "Before that, finite element analysis (FEA) simulations evaluate the same metrics across thousands of variants. … Each full-vehicle run takes hours on hundreds or thousands of CPU cores of a high-performance computing (HPC) cluster, and up to 24 hours for the most detailed models. … Full-vehicle frontal impact"

```python
def check(ctx):
    return ctx.require('mistral', r'finite element analysis \(FEA\) simulations', r'Each full-vehicle run takes hours on hundreds or thousands of CPU cores', r'Full-vehicle frontal impact')
```

### PASS · e14-finest-mesh-runtime (number, Crashtral)
> Claim: up to twenty-four hours for the finest production meshes

Source ([primary-mistral-crash-dynamics](https://mistral.ai/news/mistral-crash-dynamics/)): "Each full-vehicle run takes hours on hundreds or thousands of CPU cores of a high-performance computing (HPC) cluster, and up to 24 hours for the most detailed models."

Note: Check whether the most detailed models here correspond to the finest production meshes.

```python
def check(ctx):
    return ctx.require('mistral', r'up to 24 hours for the most detailed models', note='Check whether the most detailed models here correspond to the finest production meshes.')
```

### PASS · e17-trajectory-seconds (number, Crashtral)
> Claim: Crashtral predicts a full crash trajectory in seconds

Source ([primary-mistral-crash-dynamics](https://mistral.ai/news/mistral-crash-dynamics/)): "Crashtral predicts a vehicle's full crash trajectory in a frontal impact scenario and generalizes crash physics across vehicles. … Most importantly, it provides crash predictions in seconds, so engineers could start from one pre-trained model and explore many more designs before committing to high-fidelity simulations and physical prototypes for validation."

```python
def check(ctx):
    return ctx.require('mistral', r'Crashtral predicts a vehicle.s full crash trajectory in a frontal impact scenario', r'it provides crash predictions in seconds')
```

### PASS · e19-open-weights-date (number, Crashtral)
> Claim: an open-weights release on Hugging Face in January 2027

Source ([primary-mistral-crash-dynamics](https://mistral.ai/news/mistral-crash-dynamics/)): "This model preview will be released with open weights on Hugging Face in January 2027."

```python
def check(ctx):
    return ctx.require('mistral', r'will be released with open weights on Hugging Face in January 2027')
```

### PASS · e21-armadillo (attribution, Crashtral)
> Claim: Built on an architecture Mistral calls Armadillo

Source ([primary-mistral-crash-dynamics](https://mistral.ai/news/mistral-crash-dynamics/)): "We benchmarked the Armadillo architecture, on which Crashtral is based, against several state-of-the-art neural network architectures for physics simulation of different sizes."

```python
def check(ctx):
    return ctx.require('mistral', r'We benchmarked the Armadillo architecture, on which Crashtral is based')
```

### PASS · e22-model-size (number, Crashtral)
> Claim: the one point five billion parameter model

Source ([primary-mistral-crash-dynamics](https://mistral.ai/news/mistral-crash-dynamics/)): "Its largest version, at 1.5 billion parameters, learns crash physics across vehicles and is the most accurate."

```python
def check(ctx):
    return ctx.require('mistral', r'Its largest version, at 1\.5 billion parameters')
```

### PASS · e23-mesh-compression (number, Crashtral)
> Claim: compresses a mesh of more than twenty million nodes into a few thousand tokens

Source ([primary-mistral-crash-dynamics](https://mistral.ai/news/mistral-crash-dynamics/)): "over 20 million nodes) and scales to even larger meshes across multiple NVIDIA GPUs. Crash insight earlier in development. With accurate predictions in seconds, engineers can explore more variants and design spaces early in product development and run high-fidelity simulations and physical tests on the most promising ones. The problem: why engineers can't simulate every design To understand what Crashtral changes, start with how vehicles are designed today. Designing a new car or truck takes thousands of iterations, each with small changes to geometry and material properties. At various stages of development, engineers evaluate safety metrics that assess how much risk a collision poses to the occupants inside the vehicle. These metrics are assessed in two ways. Physical crash tests are the final reference, but each requires a single-use prototype, so they are reserved for a small number of designs. Before that, finite element analysis (FEA) simulations evaluate the same metrics across thousands of variants. Each full-vehicle run takes hours on hundreds or thousands of CPU cores of a high-performance computing (HPC) cluster, and up to 24 hours for the most detailed models. Even with thousands of runs across a multi-year program, engineers can simulate only the designs their compute budget allows, and the bottleneck returns with every new vehicle. How Crashtral works As an AI model trained on 40,000 of these FEA simulations, Crashtral removes this bottleneck from the vehicle development cycle. Instead of starting over for each new vehicle, it transfers its learned physics to unseen geometries and higher-fidelity simulations, and its architecture accommodates industrial-scale meshes. Crashtral reads a vehicle as several thousand tokens. Inspired by the structure of FEA simulations, Crashtral organizes information into a hierarchy of nodes, elements, and parts in a transformer architecture, reducing a vehicle mesh of millions of nodes to a few thousand tokens"

```python
def check(ctx):
    s = ctx.find('mistral', r'over 20 million nodes.*(?:few|several) thousand tokens|(?:few|several) thousand tokens.*over 20 million nodes')
    if s:
        return ctx.ok('mistral', s)
    q = ctx.find('mistral', r'reducing a vehicle mesh of millions of nodes to a few thousand tokens')
    return ctx.fail('mistral', q, 'The token-count statement does not specify meshes over 20 million nodes; that figure describes supported mesh scale separately.') if q else ctx.need('mistral', None, 'Verify both figures for the same mesh.')
```

### PASS · e24-mesh-grouping (qualifier, Crashtral)
> Claim: It groups neighboring mesh elements into patches and parts

Source ([primary-mistral-crash-dynamics](https://mistral.ai/news/mistral-crash-dynamics/)): "Crashtral groups a vehicle mesh into patches of neighboring elements and into parts, and represents each, as well as every weld and joint, as a token."

```python
def check(ctx):
    return ctx.require('mistral', r'groups a vehicle mesh into patches of neighboring elements and into parts')
```

### PASS · e25-connector-tokens (qualifier, Crashtral)
> Claim: assigns dedicated tokens to welds, joints, and connectors

Source ([primary-mistral-crash-dynamics](https://mistral.ai/news/mistral-crash-dynamics/)): "We therefore introduced specialized tokens for welds, joints and other connectors that exchange information with the rest of the vehicle."

```python
def check(ctx):
    return ctx.require('mistral', r'specialized tokens for welds, joints and other connectors')
```

### PASS · e27-decoder-outputs (qualifier, Crashtral)
> Claim: Separate decoders output node displacement, von Mises stress, and plastic strain

Source ([primary-mistral-crash-dynamics](https://mistral.ai/news/mistral-crash-dynamics/)): "A motion decoder predicts how each part and patch moves; an element decoder and a node decoder then predict the stress and strain of every element and the displacement of every node. … Separately, its element-based representation allows engineers to query von Mises stress and plastic strain, showing where the material is most loaded and where it has permanently deformed, at any deformable shell element and every 5 ms of the crash."

```python
def check(ctx):
    return ctx.require('mistral', r'an element decoder and a node decoder then predict the stress and strain of every element and the displacement of every node', r'von Mises stress and plastic strain.*every 5 ms')
```

### PASS · e28-output-stride (number, Crashtral)
> Claim: every five milliseconds

Source ([primary-mistral-crash-dynamics](https://mistral.ai/news/mistral-crash-dynamics/)): "Node displacement, plus von Mises stress and plastic strain for every deformable shell element, at a 5 ms stride"

```python
def check(ctx):
    return ctx.require('mistral', r'Node displacement, plus von Mises stress and plastic strain.*at a 5 ms stride')
```

### PASS · e29-mistral-training (attribution, Crashtral)
> Claim: Mistral trained Crashtral on over forty thousand simulations across eight vehicles.

Source ([primary-mistral-crash-dynamics](https://mistral.ai/news/mistral-crash-dynamics/)): "To test it, we generated more than 40,000 full-vehicle crash simulations across eight vehicle designs and trained Crashtral in three sizes, from 29 million to 1.5 billion parameters."

```python
def check(ctx):
    return ctx.require('mistral', r'we generated more than 40,000 full-vehicle crash simulations across eight vehicle designs and trained Crashtral')
```

### PASS · e30-simulation-count (number, Crashtral)
> Claim: over forty thousand simulations

Source ([primary-mistral-crash-dynamics](https://mistral.ai/news/mistral-crash-dynamics/)): "To test it, we generated more than 40,000 full-vehicle crash simulations across eight vehicle designs and trained Crashtral in three sizes, from 29 million to 1.5 billion parameters."

```python
def check(ctx):
    return ctx.require('mistral', r'generated more than 40,000 full-vehicle crash simulations')
```

### PASS · e31-vehicle-count (number, Crashtral)
> Claim: across eight vehicles

Source ([primary-mistral-crash-dynamics](https://mistral.ai/news/mistral-crash-dynamics/)): "To test it, we generated more than 40,000 full-vehicle crash simulations across eight vehicle designs and trained Crashtral in three sizes, from 29 million to 1.5 billion parameters."

```python
def check(ctx):
    return ctx.require('mistral', r'full-vehicle crash simulations across eight vehicle designs and trained Crashtral')
```

### PASS · e32-comparison-model-size (number, Crashtral)
> Claim: At one point five billion parameters

Source ([primary-mistral-crash-dynamics](https://mistral.ai/news/mistral-crash-dynamics/)): "At 1.5 billion parameters, a single Crashtral model trained on all eight vehicles is more accurate than the specialists, by 2.7% for displacement and 4.8% for plastic strain, and on par for stress."

```python
def check(ctx):
    return ctx.require('mistral', r'At 1\.5 billion parameters, a single Crashtral model')
```

### PASS · e33-specialist-comparison (comparison, Crashtral)
> Claim: one shared model beats eight single-vehicle specialists trained with the same compute by two point seven percent on displacement and four point eight percent on plastic strain

Source ([primary-mistral-crash-dynamics](https://mistral.ai/news/mistral-crash-dynamics/)): "We compared each size with eight specialist models, one per vehicle, trained with the same total compute. … At 1.5 billion parameters, a single Crashtral model trained on all eight vehicles is more accurate than the specialists, by 2.7% for displacement and 4.8% for plastic strain, and on par for stress."

```python
def check(ctx):
    return ctx.require('mistral', r'eight specialist models, one per vehicle, trained with the same total compute', r'a single Crashtral model trained on all eight vehicles is more accurate than the specialists, by 2\.7% for displacement and 4\.8% for plastic strain')
```

### PASS · e34-equal-compute (qualifier, Crashtral)
> Claim: trained with the same compute

Source ([primary-mistral-crash-dynamics](https://mistral.ai/news/mistral-crash-dynamics/)): "We compared each size with eight specialist models, one per vehicle, trained with the same total compute."

```python
def check(ctx):
    return ctx.require('mistral', r'eight specialist models, one per vehicle, trained with the same total compute')
```

### PASS · e35-displacement-improvement (number, Crashtral)
> Claim: two point seven percent on displacement

Source ([primary-mistral-crash-dynamics](https://mistral.ai/news/mistral-crash-dynamics/)): "At 1.5 billion parameters, a single Crashtral model trained on all eight vehicles is more accurate than the specialists, by 2.7% for displacement and 4.8% for plastic strain, and on par for stress."

```python
def check(ctx):
    return ctx.require('mistral', r'more accurate than the specialists, by 2\.7% for displacement')
```

### PASS · e36-strain-improvement (number, Crashtral)
> Claim: four point eight percent on plastic strain

Source ([primary-mistral-crash-dynamics](https://mistral.ai/news/mistral-crash-dynamics/)): "At 1.5 billion parameters, a single Crashtral model trained on all eight vehicles is more accurate than the specialists, by 2.7% for displacement and 4.8% for plastic strain, and on par for stress."

```python
def check(ctx):
    return ctx.require('mistral', r'more accurate than the specialists, by 2\.7% for displacement and 4\.8% for plastic strain')
```

### PASS · e37-unseen-truck (comparison, Crashtral)
> Claim: On an unseen truck, it reaches target accuracy with forty-four simulations instead of one hundred eight for a single-vehicle pre-trained model

Source ([primary-mistral-crash-dynamics](https://mistral.ai/news/mistral-crash-dynamics/)): "On an unseen truck, a model pre-trained on eight vehicles needed 44 simulations to reach the target accuracy, compared with 108 for the best model pre-trained on a single vehicle."

```python
def check(ctx):
    return ctx.require('mistral', r'On an unseen truck, a model pre-trained on eight vehicles needed 44 simulations to reach the target accuracy, compared with 108 for the best model pre-trained on a single vehicle')
```

### PASS · e38-finer-mesh-data (comparison, Crashtral)
> Claim: needs eighteen times fewer simulations than training from scratch on a mesh five times finer

Source ([primary-mistral-crash-dynamics](https://mistral.ai/news/mistral-crash-dynamics/)): "On a mesh five times finer than the finest vehicle mesh in the pre-training corpus, Crashtral reaches benchmark displacement accuracy with 18 times fewer simulations than training from scratch, and predicts the Occupant Load Criterion (OLC), a key occupant-safety metric, within 1 g of the reference value with nearly 19 times fewer."

```python
def check(ctx):
    return ctx.require('mistral', r'On a mesh five times finer than the finest vehicle mesh in the pre-training corpus, Crashtral reaches benchmark displacement accuracy with 18 times fewer simulations than training from scratch')
```

### PASS · e39-mesh-fineness (comparison, Crashtral)
> Claim: a mesh five times finer

Source ([primary-mistral-crash-dynamics](https://mistral.ai/news/mistral-crash-dynamics/)): "On a mesh five times finer than the finest vehicle mesh in the pre-training corpus, Crashtral reaches benchmark displacement accuracy with 18 times fewer simulations than training from scratch, and predicts the Occupant Load Criterion (OLC), a key occupant-safety metric, within 1 g of the reference value with nearly 19 times fewer."

```python
def check(ctx):
    return ctx.require('mistral', r'a mesh five times finer than the finest vehicle mesh in the pre-training corpus')
```

### PASS · e41-held-out-trucks (qualifier, Crashtral)
> Claim: Across held-out truck crashes

Source ([primary-mistral-crash-dynamics](https://mistral.ai/news/mistral-crash-dynamics/)): "Mean relative error over 873 held-out pickup truck crashes; whiskers: 95% confidence interval."

```python
def check(ctx):
    return ctx.require('mistral', r'Mean relative error over 873 held-out pickup truck crashes')
```

### PASS · e42-olc-error (comparison, Crashtral)
> Claim: fourteen percent lower error on Occupant Load Criterion

Source ([primary-mistral-crash-dynamics](https://mistral.ai/news/mistral-crash-dynamics/)): "Occupant Load Criterion (OLC): the constant deceleration experienced by the occupant during impact. … On all three, our model is more accurate than every baseline of the same size: its errors are 14% lower than the best baseline for OLC, 23% lower for peak deceleration, and 19% lower for ΔV."

```python
def check(ctx):
    return ctx.require('mistral', r'Occupant Load Criterion \(OLC\): the constant deceleration', r'errors are 14% lower than the best baseline for OLC')
```

### PASS · e43-peak-error (comparison, Crashtral)
> Claim: twenty-three percent lower on peak deceleration

Source ([primary-mistral-crash-dynamics](https://mistral.ai/news/mistral-crash-dynamics/)): "On all three, our model is more accurate than every baseline of the same size: its errors are 14% lower than the best baseline for OLC, 23% lower for peak deceleration, and 19% lower for ΔV."

```python
def check(ctx):
    return ctx.require('mistral', r'errors are 14% lower than the best baseline for OLC, 23% lower for peak deceleration')
```

### PASS · e44-velocity-error (comparison, Crashtral)
> Claim: nineteen percent lower on velocity change

Source ([primary-mistral-crash-dynamics](https://mistral.ai/news/mistral-crash-dynamics/)): "Velocity change (ΔV): how much the vehicle's speed changes over the crash. … On all three, our model is more accurate than every baseline of the same size: its errors are 14% lower than the best baseline for OLC, 23% lower for peak deceleration, and 19% lower for ΔV."

```python
def check(ctx):
    return ctx.require('mistral', r'Velocity change \(ΔV\): how much', r'errors are .*19% lower for ΔV')
```

### PASS · e47-vibe-demo (qualifier, Crashtral)
> Claim: the workflow demo inside Mistral Vibe

Source ([primary-mistral-crash-dynamics](https://mistral.ai/news/mistral-crash-dynamics/)): "An integration with Mistral Vibe shows what agentic engineering could look like: engineers step through a predicted crash frame by frame and zoom in on fields such as plastic strain."

```python
def check(ctx):
    return ctx.require('mistral', r'An integration with Mistral Vibe shows what agentic engineering could look like')
```

### PASS · e49-three-dimensional-view (attribution, Crashtral)
> Claim: clicks straight into a three-dimensional view

Source ([x-mistralai](https://x.com/MistralAI/status/2128797376907206781)): "It ran the crash and answered with links that open it in 3D."

```python
def check(ctx):
    return ctx.require('mistralai', r'answered with links that open it in 3D')
```

### PASS · e50-stress-probes (attribution, Crashtral)
> Claim: places stress probes on the front rails

Source ([x-mistralai](https://x.com/MistralAI/status/2128797376907206781)): "We isolated the front rails and set probes to read the stress."

```python
def check(ctx):
    return ctx.require('mistralai', r'We isolated the front rails and set probes to read the stress')
```

### PASS · e51-reinforcement-review (attribution, Crashtral)
> Claim: reviews proposed reinforcements

Source ([primary-mistral-crash-dynamics](https://mistral.ai/news/mistral-crash-dynamics/)): "In the example shown in the video above, Vibe identified a weak point in a vehicle's front frame and proposed reinforcements, and engineers compared the reinforced design with the original."

```python
def check(ctx):
    return ctx.require('mistral', r'Vibe identified a weak point.*proposed reinforcements, and engineers compared the reinforced design with the original')
```

### PASS · e52-stellantis-evaluation (attribution, Crashtral)
> Claim: Stellantis is evaluating Crashtral against its own crash data

Source ([primary-mistral-crash-dynamics](https://mistral.ai/news/mistral-crash-dynamics/)): "As a longstanding partner, Stellantis is helping pioneer the industrial validation of physics foundation models by evaluating Crashtral against its own crash reference data."

```python
def check(ctx):
    return ctx.require('mistral', r'Stellantis is .*evaluating Crashtral against its own crash reference data')
```

### PASS · e53-tcs-feasibility (attribution, Crashtral)
> Claim: Tata Consultancy Services is exploring a feasibility collaboration

Source ([primary-mistral-crash-dynamics](https://mistral.ai/news/mistral-crash-dynamics/)): "Among them, Tata Consultancy Services (TCS) and Mistral are exploring a collaboration to evaluate Crashtral through feasibility studies on industrial crash-engineering workflows."

```python
def check(ctx):
    return ctx.require('mistral', r'Tata Consultancy Services \(TCS\) and Mistral are exploring a collaboration to evaluate Crashtral through feasibility studies')
```

### PASS · e55-solver-question (attribution, Crashtral)
> Claim: whether Vibe's reinforced frame was verified against a full finite element solver

Source ([x-mistralai](https://x.com/MistralAI/status/2128797376907206781)): "If Crashtral is a learned surrogate, did the fixed front rails get checked against a full FE solver run?"

```python
def check(ctx):
    return ctx.require('mistralai', r'did the fixed front rails get checked against a full FE solver run')
```

### PASS · e57-google-teams (attribution, MedGemma 2)
> Claim: Google DeepMind and Google Research tackled the parallel problem in medicine with MedGemma 2

Source ([primary-medgemma-2-clinical-workflows](https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers/)): "We thank the many people who contributed to this work, including the engineering and cross-functional members of the Health AI, Google Cloud, Google AI Edge, Google DeepMind, and Google Research teams. … MedGemma 2 brings native tool calling to this problem."

```python
def check(ctx):
    return ctx.require('medgemma', r'contributed to this work, including.*Google DeepMind, and Google Research teams', r'MedGemma 2 brings native tool calling to this problem')
```

### PASS · e58-gemma-base (qualifier, MedGemma 2)
> Claim: MedGemma 2, built on Gemma 4

Source ([primary-medgemma-2-clinical-workflows](https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers/)): "Built on Gemma 4, it adds native medical tool calling and grounding capabilities and comes in two sizes tailored for servers and edge devices."

```python
def check(ctx):
    return ctx.require('medgemma', r'Built on Gemma 4, it adds native medical tool calling')
```

### PASS · e60-download-count (number, MedGemma 2)
> Claim: the first MedGemma passed ten million downloads

Source ([primary-medgemma-2-clinical-workflows](https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers/)): "MedGemma has been downloaded over 10 million times by more than 60,000 unique users, who have contributed more than 1,000 derivative models."

```python
def check(ctx):
    return ctx.require('medgemma', r'MedGemma has been downloaded over 10 million times')
```

### PASS · e61-native-tool-shift (comparison, MedGemma 2)
> Claim: version two shifts from simple question-answering to native tool calling

Source ([primary-medgemma-2-clinical-workflows](https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers/)): "Built on Gemma 4, it moves beyond MedGemma 1 and 1.5's simple question-answering to help developers build more complex tool-enabled workflows. … MedGemma 2 brings native tool calling to this problem."

```python
def check(ctx):
    return ctx.require('medgemma', r'moves beyond MedGemma 1 and 1\.5.s simple question-answering', r'MedGemma 2 brings native tool calling')
```

### PASS · e62-ehr-queries (qualifier, MedGemma 2)
> Claim: Applications built on MedGemma 2 write SQL and FHIR queries to inspect electronic health records

Source ([primary-medgemma-2-clinical-workflows](https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers/)): "Accessing patient records: MedGemma 2 can generate SQL and FHIR (Fast Healthcare Interoperability Resources) queries to retrieve and reason over a patient's longitudinal history. … Combining chain-of-thought reasoning with structured function calling, it can be adapted into applications that identify when more information is needed, invoke the right tool, and process results across one or more turns."

```python
def check(ctx):
    return ctx.require('medgemma', r'MedGemma 2 can generate SQL and FHIR .*queries to retrieve and reason over a patient.s longitudinal history', r'adapted into applications that identify when more information is needed')
```

### PASS · e63-sandboxed-risk-scores (qualifier, MedGemma 2)
> Claim: generate Python code to compute clinical risk scores inside an isolated sandbox

Source ([primary-medgemma-2-clinical-workflows](https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers/)): "Generating code to evaluate clinical scores and formulas: MedGemma 2 can write Python code that developers can run in a sandbox and validate before deployment. … Within a lightweight harness, MedGemma 2 is used to extract case inputs and generate Python code, which is then executed by the harness in an isolated sandbox."

```python
def check(ctx):
    return ctx.require('medgemma', r'Generating code to evaluate clinical scores and formulas: MedGemma 2 can write Python code that developers can run in a sandbox', r'generate Python code, which is then executed by the harness in an isolated sandbox')
```

### PASS · e65-google-evaluations (attribution, MedGemma 2)
> Claim: In Google's evaluations against base Gemma 4

Source ([primary-medgemma-2-clinical-workflows](https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers/)): "We evaluated MedGemma 2 across several representative tool-use workflows, using a lightweight harness where needed: … Performance comparison of MedGemma 2 and Gemma 4 (E4B and 26B MoE) across four clinical tool-use and agentic EHR benchmarks."

```python
def check(ctx):
    return ctx.require('medgemma', r'We evaluated MedGemma 2 across several representative tool-use workflows', r'Performance comparison of MedGemma 2 and Gemma 4 \(E4B and 26B MoE\)')
```

### PASS · e66-moe-size (number, MedGemma 2)
> Claim: the twenty-six billion parameter Mixture-of-Experts build

Source ([primary-medgemma-2-clinical-workflows](https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers/)): "Multimodal input and text output, offered in two sizes: 26-billion-parameter Mixture-of-Experts model activating 4B parameters per token (26B MoE) and Effective 4-billion-parameter model (E4B)."

```python
def check(ctx):
    return ctx.require('medgemma', r'26-billion-parameter Mixture-of-Experts model')
```

### PASS · e67-active-parameters-gpu (number, MedGemma 2)
> Claim: activates four billion parameters per token on one eighty-gigabyte server GPU

Source ([primary-medgemma-2-clinical-workflows](https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers/)): "Activating only 4B of its 26B parameters per token, it delivers significantly more clinical capabilities than a 4B model, with faster responses and higher throughput than a dense 26B model. … At 16-bit precision, it runs on a single 80 GB+ GPU such as an NVIDIA RTX PRO 6000, H100, or A100."

Note: The supported server configuration is one GPU with at least 80 GB at 16-bit precision.

```python
def check(ctx):
    return ctx.require('medgemma', r'Activating only 4B of its 26B parameters per token', r'At 16-bit precision, it runs on a single 80 GB\+ GPU', note='The supported server configuration is one GPU with at least 80 GB at 16-bit precision.')
```

### PASS · e68-sql-f1-gain (comparison, MedGemma 2)
> Claim: a relative thirty-one percent F1 gain on SQL record retrieval

Source ([primary-medgemma-2-clinical-workflows](https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers/)): "On AgentEHR, an SQL-based EHR benchmark, MedGemma 2 improves F1 score over Gemma 4 by a relative 31% for 26B MoE and achieves over 2.5x the F1 score for E4B."

```python
def check(ctx):
    return ctx.require('medgemma', r'On AgentEHR, an SQL-based EHR benchmark, MedGemma 2 improves F1 score over Gemma 4 by a relative 31% for 26B MoE')
```

### PASS · e69-calculation-accuracy-gain (comparison, MedGemma 2)
> Claim: a relative ten percent accuracy gain on clinical calculations

Source ([primary-medgemma-2-clinical-workflows](https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers/)): "On MedCalc-Bench, a clinical calculation benchmark (evaluated on the MedCalc-Bench-Verified subset), MedGemma 2 improves relative accuracy over Gemma 4 by 10% for 26B MoE and by 56% for E4B."

```python
def check(ctx):
    return ctx.require('medgemma', r'On MedCalc-Bench, a clinical calculation benchmark \(evaluated on the MedCalc-Bench-Verified subset\), MedGemma 2 improves relative accuracy over Gemma 4 by 10% for 26B MoE')
```

### PASS · e70-e4b-sql-f1 (comparison, MedGemma 2)
> Claim: The compact E4B version more than doubles the base F1 score on SQL tasks

Source ([primary-medgemma-2-clinical-workflows](https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers/)): "On AgentEHR, an SQL-based EHR benchmark, MedGemma 2 improves F1 score over Gemma 4 by a relative 31% for 26B MoE and achieves over 2.5x the F1 score for E4B."

```python
def check(ctx):
    return ctx.require('medgemma', r'On AgentEHR, an SQL-based EHR benchmark,.*F1 score over Gemma 4.*over 2\.5x the F1 score for E4B')
```

### PASS · e71-e4b-calculation-gain (comparison, MedGemma 2)
> Claim: jumps a relative fifty-six percent on calculations

Source ([primary-medgemma-2-clinical-workflows](https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers/)): "On MedCalc-Bench, a clinical calculation benchmark (evaluated on the MedCalc-Bench-Verified subset), MedGemma 2 improves relative accuracy over Gemma 4 by 10% for 26B MoE and by 56% for E4B."

```python
def check(ctx):
    return ctx.require('medgemma', r'On MedCalc-Bench, a clinical calculation benchmark.*improves relative accuracy over Gemma 4 by 10% for 26B MoE and by 56% for E4B')
```

### PASS · e73-offline-mobile (qualifier, MedGemma 2)
> Claim: run completely offline on phones and tablets

Source ([primary-medgemma-2-clinical-workflows](https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers/)): "Android & iOS phones, tablets, desktops (macOS, Windows, Linux) - CPU, GPU, and Pixel TPU … To build and test offline mobile & desktop applications across Android, iOS, and desktop (CPU, GPU, Pixel TPU)"

Note: Support is for local E4B inference; connected tools may still require a network.

```python
def check(ctx):
    return ctx.require('medgemma', r'Android & iOS phones, tablets, desktops', r'To build and test offline mobile & desktop applications across Android, iOS, and desktop', note='Support is for local E4B inference; connected tools may still require a network.')
```

### PASS · e75-local-data (qualifier, MedGemma 2)
> Claim: the open weights let clinics keep data local

Source ([primary-medgemma-2-clinical-workflows](https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers/)): "Because MedGemma is open, developers can adapt it into applications on their own infrastructure, right where patient data is processed."

```python
def check(ctx):
    return ctx.require('medgemma', r'Because MedGemma is open, developers can adapt it into applications on their own infrastructure, right where patient data is processed')
```

### PASS · e76-preliminary-outputs (attribution, MedGemma 2)
> Claim: Google stresses that outputs remain preliminary and require clinical validation

Source ([primary-medgemma-2-clinical-workflows](https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers/)): "All model outputs should be considered preliminary and require independent verification, clinical correlation, and further investigation through established research and development methodologies. … HAI-DEF models are not intended to be used without appropriate validation, adaptation and/or making meaningful modification by developers for their specific use case."

```python
def check(ctx):
    return ctx.require('medgemma', r'All model outputs should be considered preliminary and require independent verification, clinical correlation', r'not intended to be used without appropriate validation')
```

### PASS · e77-eu-reply (attribution, MedGemma 2)
> Claim: one X reply noted that in the EU, software informing diagnosis or treatment usually counts as a medical device, leaving regulatory work to the app builder

Source ([x-googledeepmind](https://x.com/GoogleDeepMind/status/2128536778009108496)): "In the EU, software that informs diagnosis or treatment is usually a medical device, so the regulatory work lands on the builder, not on Google."

```python
def check(ctx):
    return ctx.require('googledeepmind', r'In the EU, software that informs diagnosis or treatment is usually a medical device, so the regulatory work lands on the builder, not on Google')
```

### PASS · oe1-crashtral-company-reported (objection, Crashtral)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-04/audit/sources/2026-12-04/scan-framing.txt)): "framing (Mistral AI): Official Mistral AI blog post and technical summary; pre-release preview with Stellantis and TCS evaluations underway, not independent replication."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Official Mistral AI blog post and technical summary')
    return ctx.ok('framing', q) if ctx.art_has(r'company[- ]reported|(?:Mistral (?:reports|says)|in Mistral.s (?:tests|evaluations))[^.!?]{0,180}(?:Crashtral|crash|error|displacement)|Mistral reports fourteen percent') else ctx.fail('framing', q, 'Identify the Crashtral evidence as company-reported.')
```

### PASS · oe2-crashtral-preview (objection, Crashtral)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-04/audit/sources/2026-12-04/scan-framing.txt)): "framing (Mistral AI): Official Mistral AI blog post and technical summary; pre-release preview with Stellantis and TCS evaluations underway, not independent replication."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'pre-release preview with Stellantis and TCS evaluations underway')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:previewed|pre-release preview|early preview)[^.!?]{0,100}(?:Crashtral|Mistral Crash Dynamics)|Crashtral[^.!?]{0,100}(?:early preview|pre-release preview)') else ctx.fail('framing', q, 'Identify Crashtral as a preview.')
```

### PASS · oe3-crashtral-partner-evaluation (objection, Crashtral)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-04/audit/sources/2026-12-04/scan-framing.txt)): "framing (Mistral AI): Official Mistral AI blog post and technical summary; pre-release preview with Stellantis and TCS evaluations underway, not independent replication."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'with Stellantis and TCS evaluations underway')
    if ctx.art_has(r'Stellantis[^.!?]{0,120}(?:evaluat|test)') and ctx.art_has(r'(?:Tata Consultancy Services|TCS)[^.!?]{0,120}(?:explor|feasibility|evaluat)'):
        return ctx.ok('framing', q)
    return ctx.fail('framing', q, 'Describe partner work as evaluation or feasibility, not completed validation.')
```

### PASS · oe5-medgemma-company-reported (objection, MedGemma 2)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-04/audit/sources/2026-12-04/scan-framing.txt)): "framing (Google Research): Official Google Research technical companion post reporting company-run clinical tool-use benchmarks and explicit non-clinical-diagnostic disclaimers."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Official Google Research technical companion post reporting company-run clinical tool-use benchmarks')
    return ctx.ok('framing', q) if ctx.art_has(r'in Google.s (?:own )?(?:evaluations|benchmarks|tests)|Google[- ]run (?:tests|benchmarks)|Google (?:reports|reported)[^.!?]{0,160}(?:31|thirty-one|F1)') else ctx.fail('framing', q, 'Attribute MedGemma benchmark results to Google’s own evaluations.')
```

## takeaways

### FAIL · ot3-crashtral-partner-evaluation (objection, Crashtral)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-04/audit/sources/2026-12-04/scan-framing.txt)): "framing (Mistral AI): Official Mistral AI blog post and technical summary; pre-release preview with Stellantis and TCS evaluations underway, not independent replication."

Note: Carry the ongoing evaluation and feasibility status of the partner work.

```python
def check(ctx):
    q = ctx.find('framing', r'with Stellantis and TCS evaluations underway')
    if ctx.art_has(r'Stellantis[^.!?]{0,120}(?:evaluat|test)') and ctx.art_has(r'(?:Tata Consultancy Services|TCS)[^.!?]{0,120}(?:explor|feasibility|evaluat)'):
        return ctx.ok('framing', q)
    return ctx.fail('framing', q, 'Carry the ongoing evaluation and feasibility status of the partner work.')
```

### FAIL · ot4-crashtral-not-independent (objection, Crashtral)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-04/audit/sources/2026-12-04/scan-framing.txt)): "framing (Mistral AI): Official Mistral AI blog post and technical summary; pre-release preview with Stellantis and TCS evaluations underway, not independent replication."

Note: State that the Crashtral results have not been independently replicated.

```python
def check(ctx):
    q = ctx.find('framing', r'not independent replication')
    return ctx.ok('framing', q) if ctx.art_has(r'not independently (?:replicated|validated|verified)|no independent (?:replication|validation|verification)|not independent replication|independent (?:replication|validation|verification) (?:is still needed|has yet to happen)') else ctx.fail('framing', q, 'State that the Crashtral results have not been independently replicated.')
```

### FAIL · ot5-medgemma-company-reported (objection, MedGemma 2)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-04/audit/sources/2026-12-04/scan-framing.txt)): "framing (Google Research): Official Google Research technical companion post reporting company-run clinical tool-use benchmarks and explicit non-clinical-diagnostic disclaimers."

Note: Identify the MedGemma performance claim as a company benchmark.

```python
def check(ctx):
    q = ctx.find('framing', r'Official Google Research technical companion post reporting company-run clinical tool-use benchmarks')
    return ctx.ok('framing', q) if ctx.art_has(r'in Google.s (?:own )?(?:evaluations|benchmarks|tests)|Google[- ]run (?:tests|benchmarks)|Google (?:reports|reported)[^.!?]{0,160}(?:31|F1)|(?:31|F1)[^.!?]{0,100}(?:company[- ]reported|in Google.s (?:tests|benchmarks))') else ctx.fail('framing', q, 'Identify the MedGemma performance claim as a company benchmark.')
```

### FAIL · ot6-medgemma-not-diagnostic (objection, MedGemma 2)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-04/audit/sources/2026-12-04/scan-framing.txt)): "framing (Google Research): Official Google Research technical companion post reporting company-run clinical tool-use benchmarks and explicit non-clinical-diagnostic disclaimers."

Note: Carry the disclaimer against using model outputs for direct clinical diagnosis or treatment decisions.

```python
def check(ctx):
    q = ctx.find('framing', r'explicit non-clinical-diagnostic disclaimers')
    return ctx.ok('framing', q) if ctx.art_has(r'not (?:intended|for|validated|approved|to be used)[^.?!]{0,110}(?:diagnos|direct clinical use|treatment decisions)|non[- ]clinical[- ]diagnostic|(?:must not|should not)[^.?!]{0,100}(?:diagnos|directly inform treatment)') else ctx.fail('framing', q, 'Carry the disclaimer against using model outputs for direct clinical diagnosis or treatment decisions.')
```

### FAIL · t10-native-clinical-tools (qualifier, MedGemma 2)
> Claim: native SQL, FHIR, and sandboxed clinical calculation tools

Source ([primary-medgemma-2-clinical-workflows](https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers/)): "Generating code to evaluate clinical scores and formulas: MedGemma 2 can write Python code that developers can run in a sandbox and validate before deployment."

Note: Tool calling is native; the model generates queries and code, while external application infrastructure executes them.

```python
def check(ctx):
    q = ctx.find('medgemma', r'MedGemma 2 can write Python code that developers can run in a sandbox')
    return ctx.fail('medgemma', q, 'Tool calling is native; the model generates queries and code, while external application infrastructure executes them.') if q else ctx.need('medgemma', None, 'Verify whether execution is included or supplied by the developer.')
```

### NEEDS-HUMAN · t08-x-verification-deployment (attribution, Crashtral)
> Claim: engineers on X asked for full solver verification and private deployment

Source ([x-mistralai](https://x.com/MistralAI/status/2128797376907206781)): "If Crashtral is a learned surrogate, did the fixed front rails get checked against a full FE solver run?"

Note: The solver and own-environment questions appear in the replies, but the commenters’ occupations are not established.

```python
def check(ctx):
    q = ctx.find('mistralai', r'did the fixed front rails get checked against a full FE solver run')
    return ctx.need('mistralai', q, 'The solver and own-environment questions appear in the replies, but the commenters’ occupations are not established.')
```

### NEEDS-HUMAN · t15-validation-compliance (qualifier, MedGemma 2)
> Claim: requiring local validation and builder-managed compliance

Source ([primary-medgemma-2-clinical-workflows](https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers/)): "HAI-DEF models are not intended to be used without appropriate validation, adaptation and/or making meaningful modification by developers for their specific use case."

Note: Use-case validation is explicit; verify the scope and allocation of compliance duties for the intended jurisdiction and application.

```python
def check(ctx):
    q = ctx.find('medgemma', r'not intended to be used without appropriate validation, adaptation and/or making meaningful modification by developers for their specific use case')
    return ctx.need('medgemma', q, 'Use-case validation is explicit; verify the scope and allocation of compliance duties for the intended jurisdiction and application.')
```

### PASS · ot1-crashtral-company-reported (objection, Crashtral)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-04/audit/sources/2026-12-04/scan-framing.txt)): "framing (Mistral AI): Official Mistral AI blog post and technical summary; pre-release preview with Stellantis and TCS evaluations underway, not independent replication."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Official Mistral AI blog post and technical summary')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:truck crash|Crashtral)[^.?!]{0,140}(?:in company tests|company[- ]reported|Mistral.s (?:tests|evaluations))|Mistral reports[^.?!]{0,120}(?:truck|crash)') else ctx.fail('framing', q, 'Attribute Crashtral performance to Mistral or its company tests.')
```

### PASS · ot2-crashtral-preview (objection, Crashtral)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-04/audit/sources/2026-12-04/scan-framing.txt)): "framing (Mistral AI): Official Mistral AI blog post and technical summary; pre-release preview with Stellantis and TCS evaluations underway, not independent replication."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'pre-release preview with Stellantis and TCS evaluations underway')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:previewed|pre-release preview|early preview)[^.!?]{0,100}(?:Crashtral|Mistral Crash Dynamics)|Crashtral[^.!?]{0,100}(?:early preview|pre-release preview)') else ctx.fail('framing', q, 'Identify Crashtral as a preview.')
```

### PASS · t01-mistral-preview (attribution, Crashtral)
> Claim: Mistral previewed Crashtral

Source ([primary-mistral-crash-dynamics](https://mistral.ai/news/mistral-crash-dynamics/)): "Crashtral is part of Mistral's specialized 'Forged models' and is available as an early preview."

```python
def check(ctx):
    return ctx.require('mistral', r'Crashtral is part of Mistral.s specialized.*available as an early preview')
```

### PASS · t02-parameter-count (number, Crashtral)
> Claim: 1.5-billion-parameter

Source ([primary-mistral-crash-dynamics](https://mistral.ai/news/mistral-crash-dynamics/)): "Its largest version, at 1.5 billion parameters, learns crash physics across vehicles and is the most accurate."

```python
def check(ctx):
    return ctx.require('mistral', r'Its largest version, at 1\.5 billion parameters')
```

### PASS · t03-physics-model (qualifier, Crashtral)
> Claim: physics model

Source ([primary-mistral-crash-dynamics](https://mistral.ai/news/mistral-crash-dynamics/)): "Mistral Crash Dynamics, aka Crashtral, is a physics foundation model."

```python
def check(ctx):
    return ctx.require('mistral', r'Mistral Crash Dynamics, aka Crashtral, is a physics foundation model')
```

### PASS · t04-full-frontal-crashes (qualifier, Crashtral)
> Claim: predicts full frontal vehicle crashes

Source ([primary-mistral-crash-dynamics](https://mistral.ai/news/mistral-crash-dynamics/)): "Crashtral predicts a vehicle's full crash trajectory in a frontal impact scenario and generalizes crash physics across vehicles. … Full-vehicle frontal impact"

Note: Prediction of a specified impact trajectory, not prediction of whether a crash will occur.

```python
def check(ctx):
    return ctx.require('mistral', r'Crashtral predicts a vehicle.s full crash trajectory in a frontal impact scenario', r'Full-vehicle frontal impact', note='Prediction of a specified impact trajectory, not prediction of whether a crash will occur.')
```

### PASS · t05-seconds-versus-hours (comparison, Crashtral)
> Claim: in seconds instead of hours

Source ([primary-mistral-crash-dynamics](https://mistral.ai/news/mistral-crash-dynamics/)): "It predicts in seconds how a vehicle structure deforms in a frontal impact and generalizes crash physics across vehicles. … Each full-vehicle run takes hours on hundreds or thousands of CPU cores of a high-performance computing (HPC) cluster, and up to 24 hours for the most detailed models."

```python
def check(ctx):
    return ctx.require('mistral', r'It predicts in seconds how a vehicle structure deforms in a frontal impact', r'Each full-vehicle run takes hours on hundreds or thousands of CPU cores')
```

### PASS · t06-truck-error-reduction (comparison, Crashtral)
> Claim: cuts truck crash metric errors

Source ([primary-mistral-crash-dynamics](https://mistral.ai/news/mistral-crash-dynamics/)): "On all three, our model is more accurate than every baseline of the same size: its errors are 14% lower than the best baseline for OLC, 23% lower for peak deceleration, and 19% lower for ΔV. … Mean relative error over 873 held-out pickup truck crashes; whiskers: 95% confidence interval."

```python
def check(ctx):
    return ctx.require('mistral', r'our model is more accurate than every baseline of the same size: its errors are 14% lower than the best baseline for OLC, 23% lower for peak deceleration, and 19% lower for ΔV', r'Mean relative error over 873 held-out pickup truck crashes')
```

### PASS · t07-company-tests (qualifier, Crashtral)
> Claim: in company tests

Source ([primary-mistral-crash-dynamics](https://mistral.ai/news/mistral-crash-dynamics/)): "We benchmarked the Armadillo architecture, on which Crashtral is based, against several state-of-the-art neural network architectures for physics simulation of different sizes. … On all three, our model is more accurate than every baseline of the same size: its errors are 14% lower than the best baseline for OLC, 23% lower for peak deceleration, and 19% lower for ΔV."

```python
def check(ctx):
    return ctx.require('mistral', r'We benchmarked the Armadillo architecture, on which Crashtral is based', r'our model is more accurate than every baseline of the same size')
```

### PASS · t09-google-release (attribution, MedGemma 2)
> Claim: Google Research and Google DeepMind released MedGemma 2

Source ([primary-medgemma-2-clinical-workflows](https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers/)): "Fereshteh Mahvar and Maddie Traverse, Software Engineers, Google Research … Today, we are thrilled to announce the general availability of MedGemma 2, our most capable open model for health AI developers. … We thank the many people who contributed to this work, including the engineering and cross-functional members of the Health AI, Google Cloud, Google AI Edge, Google DeepMind, and Google Research teams."

```python
def check(ctx):
    return ctx.require('medgemma', r'Software Engineers, Google Research', r'we are thrilled to announce the general availability of MedGemma 2', r'contributed to this work, including.*Google DeepMind, and Google Research teams')
```

### PASS · t11-e4b-offline-support (qualifier, MedGemma 2)
> Claim: offline E4B support

Source ([primary-medgemma-2-clinical-workflows](https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers/)): "MedGemma 2 E4B is built for mobile devices and offline workstations."

```python
def check(ctx):
    return ctx.require('medgemma', r'MedGemma 2 E4B is built for mobile devices and offline workstations')
```

### PASS · t12-relative-sql-f1 (number, MedGemma 2)
> Claim: relative 31 percent SQL F1 gain

Source ([primary-medgemma-2-clinical-workflows](https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers/)): "On AgentEHR, an SQL-based EHR benchmark, MedGemma 2 improves F1 score over Gemma 4 by a relative 31% for 26B MoE and achieves over 2.5x the F1 score for E4B."

```python
def check(ctx):
    return ctx.require('medgemma', r'On AgentEHR, an SQL-based EHR benchmark, MedGemma 2 improves F1 score over Gemma 4 by a relative 31%')
```

### PASS · t13-moe-benchmark-variant (qualifier, MedGemma 2)
> Claim: on 26B MoE

Source ([primary-medgemma-2-clinical-workflows](https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers/)): "On AgentEHR, an SQL-based EHR benchmark, MedGemma 2 improves F1 score over Gemma 4 by a relative 31% for 26B MoE and achieves over 2.5x the F1 score for E4B."

```python
def check(ctx):
    return ctx.require('medgemma', r'On AgentEHR, an SQL-based EHR benchmark,.*by a relative 31% for 26B MoE')
```

### PASS · t14-sql-f1-versus-base (comparison, MedGemma 2)
> Claim: relative 31 percent SQL F1 gain on 26B MoE over base Gemma 4

Source ([primary-medgemma-2-clinical-workflows](https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers/)): "On AgentEHR, an SQL-based EHR benchmark, MedGemma 2 improves F1 score over Gemma 4 by a relative 31% for 26B MoE and achieves over 2.5x the F1 score for E4B. … Performance comparison of MedGemma 2 and Gemma 4 (E4B and 26B MoE) across four clinical tool-use and agentic EHR benchmarks."

```python
def check(ctx):
    return ctx.require('medgemma', r'On AgentEHR, an SQL-based EHR benchmark, MedGemma 2 improves F1 score over Gemma 4 by a relative 31% for 26B MoE', r'Performance comparison of MedGemma 2 and Gemma 4 \(E4B and 26B MoE\)')
```

### PASS · tc01-citation (citation, takeaway 1)

Note: Takeaway 1 cites https://mistral.ai/news/mistral-crash-dynamics/, which is listed in the episode sources.json.

```python
def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 1 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 1 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))
```

### PASS · tc02-citation (citation, takeaway 2)

Note: Takeaway 2 cites https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers/, which is listed in the episode sources.json.

```python
def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 2 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 2 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))
```
