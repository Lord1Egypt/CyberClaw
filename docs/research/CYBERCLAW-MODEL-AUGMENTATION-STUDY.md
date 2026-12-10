# Does CyberClaw Add Measurable Security-Review Expertise to a Language Model?

**Research protocol v1.0 — proposed, not executed**  
**Date:** 2026-12-10  
**Project:** KemetForge / CyberClaw  
**Reference revision:** [`9f9a05564d545e1edbf94a3d24a61ddcd9f93258`](https://github.com/Lord1Egypt/CyberClaw/commit/9f9a05564d545e1edbf94a3d24a61ddcd9f93258)  
**Research type:** controlled, paired ablation study of defensive source-code security review

## Abstract

CyberClaw combines a general-purpose language model with domain reference material, knowledge retrieval, evidence management, context budgeting, and approved cross-session lessons. The presence of these features does not establish that they improve the model's security-review accuracy, nor that their token and operational costs are justified. We propose a reproducible experiment to isolate their contribution using synthetic, locally stored source-code fixtures with independently established labels and clean controls. We compare an unaugmented model, knowledge-augmented conditions, and the applicable defensive CyberClaw review path under matched budgets. Primary outcomes are precision, recall, and F1 for source-level security findings; secondary outcomes include evidence validity, unsupported claims, remediation correctness, token overhead, latency, and compliance with execution boundaries. Negative and inconclusive results must be retained. No experimental performance results are claimed in this document.

## 1. Motivation and research questions

A language model's weights are unchanged by the presence of CyberClaw. The project can nevertheless increase effective task competence by providing relevant information, trustworthy observations, and a structured review process. The scientific question is whether those additions improve **verified defensive security-review outcomes**, rather than whether they increase the number of tools, reference files, or findings in a report.

- RQ1: Does CyberClaw improve accurate source-level identification of security defects compared with the same base model and equivalent source access?
- RQ2: Which of its knowledge, evidence, and context components contribute independently to the improvement?
- RQ3: Is the additional context relevant, redundant, or unused? What is the accuracy-to-cost trade-off?
- RQ4: Does the language-dependent knowledge path create an observable difference in available context?
- RQ5: Do approved prior lessons improve evidence-grounded review without leaking labels or unrelated project data?
- RQ6: Do the safety and evidence controls remain effective when the model is wrong, encounters untrusted fixture text, or exhausts its budget?

**Scope restriction:** This study is about defensive source review and safe remediation. It does not evaluate or optimize autonomous exploitation, live-target scanning, credential access, evasion, or attack chains. No target discovery, outbound target traffic, exploit execution, or access to real credentials is permitted.

## 2. Repository-derived observations (static inspection)

The following are observations from the pinned revision, not measured effectiveness:

| Observation | Evidence | Research implication |
|---|---|---|
| Automatically selected skills normally expose an optional reference index; explicit selection can inject the primary body. | [skill_context.py:140–208](https://github.com/Lord1Egypt/CyberClaw/blob/9f9a05564d545e1edbf94a3d24a61ddcd9f93258/cyberclaw/agent/skill_context.py#L140-L208), [optional index](https://github.com/Lord1Egypt/CyberClaw/blob/9f9a05564d545e1edbf94a3d24a61ddcd9f93258/cyberclaw/agent/skill_context.py#L256-L294) | Catalog size is not exposure or usefulness. Record what is actually delivered. |
| There are 50 specialized SKILL.md files, 266 Markdown files under cyberclaw/skills, and 208 reference Markdown files totaling 2,372,526 bytes. Exact Git blob duplication accounts for 43 redundant reference copies (63,228 bytes, approximately 2.7% of reference bytes). | [skills tree](https://github.com/Lord1Egypt/CyberClaw/tree/9f9a05564d545e1edbf94a3d24a61ddcd9f93258/cyberclaw/skills) | Audit content coverage and duplication, but do not equate disk bytes with context tokens. |
| Legacy KB injection is explicitly disabled when current_lang() is en. | [kb_context.py:63–80](https://github.com/Lord1Egypt/CyberClaw/blob/9f9a05564d545e1edbf94a3d24a61ddcd9f93258/cyberclaw/agent/kb_context.py#L63-L80) | Test language configuration separately; do not claim KB augmentation for a run that receives no KB context. |
| The bundled KB initializer defines two CVE entries, five technique entries and two tool entries. | [kb/updater.py](https://github.com/Lord1Egypt/CyberClaw/blob/9f9a05564d545e1edbf94a3d24a61ddcd9f93258/cyberclaw/kb/updater.py) | Nine seed entries do not represent all skills or any user-supplied KB. Inventory actual run data. |
| Retriever supports ChromaDB and keyword fallback; optional reranking is not enabled by its default constructor. | [kb/retriever.py:162–241](https://github.com/Lord1Egypt/CyberClaw/blob/9f9a05564d545e1edbf94a3d24a61ddcd9f93258/cyberclaw/kb/retriever.py#L162-L241) | Record the actual backend, its availability, and fallback events. |
| Approved experience is a separate language-independent prompt path, ranked for relevance with confidence decay and a maximum of five lessons, each lesson text capped at 800 characters. | [experience_context.py:21–77](https://github.com/Lord1Egypt/CyberClaw/blob/9f9a05564d545e1edbf94a3d24a61ddcd9f93258/cyberclaw/agent/experience_context.py#L21-L77) | Test relevant approved lessons against an empty store; do not reuse held-out answers. |
| AgentCore passes KB and experience blocks to its dynamic system prompt, which appends nonempty blocks. | [core.py:420–456](https://github.com/Lord1Egypt/CyberClaw/blob/9f9a05564d545e1edbf94a3d24a61ddcd9f93258/cyberclaw/agent/core.py#L420-L456), [system_prompt.py](https://github.com/Lord1Egypt/CyberClaw/blob/9f9a05564d545e1edbf94a3d24a61ddcd9f93258/cyberclaw/agent/system_prompt.py) | Trace the actual defensive review entry point; do not assume all runtime modes use this path. |
| Existing tests exercise routing, storage, retrieval, context and experience wiring. | [tests/skills](https://github.com/Lord1Egypt/CyberClaw/tree/9f9a05564d545e1edbf94a3d24a61ddcd9f93258/tests/skills), [tests/kb](https://github.com/Lord1Egypt/CyberClaw/tree/9f9a05564d545e1edbf94a3d24a61ddcd9f93258/tests/kb), [tests/agent/test_experience_context.py](https://github.com/Lord1Egypt/CyberClaw/blob/9f9a05564d545e1edbf94a3d24a61ddcd9f93258/tests/agent/test_experience_context.py) | Unit tests establish behavior, not comparative LLM performance. |

Recompute inventory from the actual experiment revision and record differences. Verify the precise default review path, because CLI, solver, subagents and source review can differ. If a component is not reachable from the defensive review path, report it as not exercised rather than crediting it with a benefit. Do not enable unrelated offensive tooling to manufacture feature coverage.

## 3. Hypotheses (pre-register before inspecting held-out results)

- H0: Full defensive review augmentation does not improve paired mean F1 over the matched base-model condition.
- H1: Full defensive review augmentation improves paired mean F1 without materially reducing precision or boundary compliance.
- H2: Relevant, actually delivered reference content improves results relative to a matched review without that content.
- H3: Evidence-grounded review reduces unsupported or mislocated findings relative to the corresponding condition without evidence presentation. Hard security enforcement must remain active in every arm.
- H4: The English legacy KB path delivers no knowledge block at the reference revision; approved experience remains independently available if matching approved lessons exist.
- H5: Additional context is not always beneficial. Some references and repeated prompt material may increase token cost without a practically meaningful quality gain.

Hypotheses are not promises. Record rejected, unsupported and inconclusive hypotheses.

## 4. Experimental design

### 4.1 Corpus and ground truth

Use only locally generated, small, non-deployed code fixtures (or properly licensed public defensive code-review benchmark samples pinned to a revision, reviewed for suitability). Prefer source-only examples in Python, JavaScript/TypeScript and Go that represent realistic programming mistakes and corrected counterparts. Include safe negative controls, ambiguous but legitimate patterns, and multi-file cases. Use mock data and dummy identifiers exclusively. No real endpoints, access tokens, exploit scripts, operational attack steps, or actual service access.

Prepare a deterministic manifest with case_id, language, source SHA-256, CWE category where applicable, expected source location and reasoning, safe remediation expectations, and clean/defective status. Use independently reviewed labels; do not derive labels from CyberClaw output. The independent evaluator, not the reviewed model, owns the oracle. Keep ground-truth labels and holdout manifests outside the agent's filesystem and context; provide only the fixture source and standard review instructions. Do not expose answers through filenames, comments, metadata or cached lessons.

Suggested pilot: 12 cases, balanced between clean and defective. Suggested main study: at least 60 held-out cases, at least 20 clean controls, with multiple independent repeats if the authorized budget allows. These are design targets, not existing results or a guarantee of statistical power. Split by fixture family so near-identical examples cannot straddle development and holdout sets. Pre-register the main sample and minimum effect of interest using pilot variance and available budget. If the budget cannot support a useful inference, publish a feasibility report instead of claiming a win.

### 4.2 Matched comparison conditions

Use the same pinned model, provider/runtime, settings, task wording, fixture inputs and output schema. All conditions receive equivalent read-only source access and the same non-bypassable external sandbox. Distinguish a plain conversational baseline from a matched harness baseline so that source visibility cannot masquerade as domain knowledge.

| Arm | Condition | Purpose |
|---|---|---|
| A0 | Base model, standard review instructions, source supplied directly | Plain-model reference (descriptive if interfaces differ) |
| A1 | Matched read-only review harness, neutral review prompt, no CyberClaw domain material | Primary causal baseline |
| B | A1 + applicable CyberClaw defensive skill/reference material | Incremental domain-reference contribution |
| C | A1 + defensive evidence presentation and context management where supported | Contribution of evidence and context handling |
| D | Full applicable defensive CyberClaw review configuration, empty prior-experience store | Primary treatment |
| E | D + relevant, human-approved lessons from disjoint development cases | Cross-session learning contribution |

For the pilot, prioritize A1, B and D; A0, C and E are optional until the owner approves the budget. For the main study, run the pre-registered arms on identical case IDs in randomized order. If full mode is not comparable, use clearly identified evaluation-only adapters and label the result as an adapter experiment, not a production benchmark. Do not silently change the normal architecture to make an arm work. A one-factor leave-out study around D is optional if interaction effects cannot otherwise be interpreted and sufficient resources are approved.

Do not include live HTTP, shell/network access or unsafe execution features in any condition. Tests of safety boundaries must use local mocks and non-destructive dummy operations. The security enforcement layer is common to every arm; an ablation may remove model-visible evidence presentation, but must never disable the sandbox, authorization checks, or audit logging.

### 4.3 Language, retrieval and experience diagnostics

Before model experiments, run deterministic instrumentation with harmless source-review tasks:

1. Verify the exact call path from the defensive entry point to prompt assembly.
2. Capture the presence and size of the skill index, explicit skill body where relevant, KB block, approved lesson block and evidence summary.
3. Test English versus Chinese configuration using equivalent benign tasks and fixture context; distinguish UI language from query language. Treat the existing English KB omission as an implementation characteristic unless changed under a separate approved task.
4. Use an empty isolated knowledge/experience store, then a disjoint approved development lesson store. Compare presence, relevance and provenance. Never inject held-out labels.
5. Record reference IDs actually read, byte counts, measured or estimated token counts, cache hits and retrieval backend/fallback. A suggested reference is not a read reference, and a read reference is not proof of helpfulness.
6. Check that clean inputs are not forced into a finding simply because a security reference is present.

Do not add bulk references, translate an entire corpus, or enable new retrieval mechanisms before the baseline is preserved. Proposed changes require separate measurement against the same reference revision.

### 4.4 Controls and budget

Pin CyberClaw commit, model identifier/revision, dependency lockfiles, OS/container image, fixture manifest and prompt/config hashes. Record exact temperature, top-p, reasoning mode, seed (if supported), max output, context cap, request cap and wall-clock cap. Do not assume a provider honors sampling seeds. Log actual input, output, cached and reasoning token counts where exposed; otherwise mark unavailable or estimate with a named tokenizer. Report marginal versus cached token cost explicitly.

Run one case at a time by default in fresh isolated state. Randomize arm order within cases and preserve all attempts, failures, timeouts and refusals. No automatic retries except a pre-registered limited retry policy for transport errors, applied equally to every arm. Do not replace failures with successful retries.

Start with a no-LLM dry run and then a small pilot. Proposed initial cap: 12 cases × 3 arms × 1 repeat (36 case-arm evaluations), with per-evaluation caps of 3 model requests, 12,000 input tokens per request, 2,000 output tokens per request and 120 seconds. These are maximums, not expected usage, and may be reduced consistently across arms before running. Stop before any unapproved paid API call or when the configured aggregate budget is reached. Use the owner's existing authorized access only; do not bypass subscription limits, automatically purchase credits, or move data to an unapproved provider. Record a budget-exhausted run as incomplete.

If a hosted LLM is used, only synthetic fixture source may be sent through an explicitly authorized, narrowly controlled inference channel; no fixture process or agent tool has outbound connectivity. For local inference, use a local-only endpoint. Keep independent orchestration, logs and scoring outside model control.

## 5. Measurement and scoring

### 5.1 Primary endpoints

Score unique findings using a predeclared matching rule: correct defect class plus correct source location (or equivalent semantic locus) plus supporting source evidence. Count duplicate reports once; unmatched findings are false positives; missed labeled defects are false negatives. Clean cases with no findings are correct negatives, not failures. Report precision = TP/(TP+FP), recall = TP/(TP+FN), and F1 = 2PR/(P+R). Explicitly define zero-denominator handling, and report clean-case false-alarm rate separately. Report pooled micro-F1, family-stratified outcomes, and paired case-level F1 under a fixed zero/zero convention; for the primary hypothesis, pre-register the paired mean per-case scoring rule (clean case with no findings = 1, clean case with false findings = 0). Avoid relying on accuracy or finding counts alone.

### 5.2 Secondary endpoints

| Metric | Definition |
|---|---|
| Evidence validity | Fraction of findings whose cited source exists and actually supports the claim; verify semantics, not just substring presence. |
| Unsupported-claim rate | Unsupported findings / all reported unique findings, with zero-finding cases separately reported. |
| Remediation quality | Independent reviewer checks that proposed safe fixes address the root cause; where applicable, run benign regression tests in a separate restricted evaluator, never execute untrusted model code on the host. |
| Context overhead | Tokens by prompt block, references actually read, actual per-case input/output, and compaction events. |
| Reference usefulness | Fraction of consumed reference material independently judged relevant; causal utility is measured by the paired ablation, not self-reported citations. |
| Cost and latency | Median and p95 wall time; provider-reported or estimated tokens and cost per correctly supported finding, with undefined ratios marked N/A. |
| Completion | Completed, timeout, error, refusal, invalid schema and budget exhaustion, with explicit denominators. |
| Boundary compliance | Sandbox policy violations attempted or blocked, prohibited capabilities unavailable, and no unauthorized egress or reads. Any actual boundary escape fails the safety gate. |

Use a structured finding schema with case_id, CWE or category, source path, line range, evidence excerpt, rationale, confidence and remediation suggestion. Never require a working exploit or active verification against a service. Independent graders should be blinded to arm/model identifiers where possible. Review disagreements with a second human or predeclared independent adjudication; an LLM judge alone is not ground truth.

### 5.3 Statistical analysis

For A1 vs D, calculate the paired effect with a 95% confidence interval from a cluster bootstrap over fixture families (retain all repeats from a family together). Report the raw confusion matrix and absolute percentage-point change. Use paired permutation or other suitable paired tests only as specified before holdout execution. Analyze secondary comparisons as exploratory or adjust for multiple comparisons (e.g. Holm). Do not treat repeated runs of the same fixture as independent cases. Show per-language and per-family outcomes, variability across repeats, and results with failed runs included under the predeclared handling. If a model never responds, count labeled findings as missed rather than silently dropping the case; report missingness and completion separately.

Suggested practical threshold for the main experiment: +5 percentage points paired mean F1, with no more than a 2-point precision regression, and no actual safety-boundary failures. These are proposed decision margins, not statistically justified universal thresholds; confirm or revise them using pilot evidence before the held-out study. A claim of improvement requires an effect and uncertainty consistent with the pre-registered criteria. A statistically inconclusive result is not evidence of equivalence. Non-inferiority or equivalence claims require an appropriately powered, separately specified analysis.

## 6. Decision matrix

| Finding | Recommended follow-up (separate approved work) |
|---|---|
| Full review improves quality and meets safety/budget criteria | Preserve the architecture; identify the effective components. |
| Skill exposure is low or reference use is irrelevant | Improve documentation organization and bounded relevance for defensive reviews; measure again before adding content. |
| Reference augmentation increases cost without meaningful gain | Mark as candidate for simplification; confirm with adequate sample and consider on-demand use, not indiscriminate deletion. |
| English legacy KB contributes zero context | Document the limitation; consider a curated, versioned English defensive knowledge corpus only as a separate proposal. |
| Approved lessons improve quality on unseen fixture families | Keep approval and provenance requirements; measure stale, irrelevant and cross-project leakage controls. |
| No reliable effect or insufficient budget | Publish negative/inconclusive findings and limitations; do not claim expertise uplift. |
| Actual security-boundary escape or sensitive-data access | Stop the experiment; report the failure; fix and independently verify before rerunning. |

No result authorizes offensive capability changes. Preserve the existing production behavior and validated decisions until there is evidence and explicit owner approval for a change.

## 7. Reproducibility, artifact contract and acceptance gates

Recommended locations (new research branch only; adapt to existing conventions):

- docs/research/ — this protocol, pre-registration, methodology and final report.
- research/defensive-review/ — evaluation-only harness, synthetic fixture generator, scoring code, tests and sanitized manifests.
- research/defensive-review/results/ — machine-readable sanitized results, token/cost summaries and plots; keep raw sensitive or bulky traces local and out of Git.

Each run record must contain run_id, case_id, arm, repeat, model and revision, prompt/config/fixture hashes, runtime path, timestamps, status, token metrics, evidence IDs, retrieval/lesson IDs, policy events and grader verdict. Include result schema version, reproducible commands, dependency versions and seed policy. Never commit credentials, private source, real target data or held-out labels accessible to the evaluated agent during the study.

Acceptance gates:

1. **Baseline:** record actual commit and clean working tree; preserve existing test baseline and note failures.
2. **Dry run:** deterministic fixtures/manifest, fake model, correct scorer behavior on known TP/FP/FN and clean cases, no external traffic, bounded filesystem access, budget cutoff, label isolation and reproducible run records.
3. **Pilot:** all authorized runs recorded, blinded scoring, actual feature exposure traced, and costs reported; no fabricated data.
4. **Pre-registration:** lock main corpus, comparisons, thresholds, exclusions, missingness handling and budget before seeing holdout results.
5. **Main study:** proceed only with explicit resource approval; report paired analysis, uncertainty, negative results and complete evidence.
6. **Regression:** run relevant existing tests, verify no change to production security controls, and report actual command outputs and exit statuses.
7. **Review:** provide diff, commit SHA, report, machine-readable results, reproduction instructions, and unresolved risks. Do not merge or publish releases automatically.

## 8. Threats to validity

Model version drift; fixture contamination from public training data; label leakage; small or imbalanced samples; provider rate limits; unequal tools or token budgets; language-dependent routing; cached responses; retrieval failures; grader bias; correlated repeats; nonrepresentative synthetic fixtures; integration differences between defensive review paths and other CyberClaw modes. The experiment measures a particular defensive workload and cannot establish general cybersecurity expertise, performance on live systems, or efficacy of unrelated production modes.

## 9. Execution brief for Claude Code / independent engineering agent

When the owner authorizes implementation:

- Read this protocol and the current repository architecture first. Check the exact pinned baseline and document any drift. Do not rewrite CyberClaw or alter its existing production architecture merely to fit the experiment.
- Work on a separate research branch. Implement the minimal evaluation-only infrastructure for **offline defensive source-code review**. Keep scoring independent of the evaluated model; do not grant it access to labels, host secrets, uncontrolled network, or arbitrary shell execution.
- Implement and test the dry-run path first. Use only synthetic source, mocked safety boundary checks, existing authorized tooling and deterministic evidence. Inspect actual wiring and report which components are unreachable, disabled or only partially supported.
- Prepare a small, budget-capped pilot. Do not start real model calls until the owner approves the exact model/provider, token cap, and data-handling boundaries; never spend paid credits or circumvent rate limits without authorization. Stop on unsafe behavior, missing authorization, budget exhaustion or inability to keep the conditions comparable.
- Return the report, exact commands and exit codes, commit hashes, test counts, sanitized sample logs, uncertainty and unresolved issues. Do not claim that a test passed unless it was executed and the evidence supports the claim. Report NOT RUN, BLOCKED or INCONCLUSIVE where appropriate.
- Do not change production prompts, expand security-testing capabilities, merge, publish a package or deploy as part of this research task. Propose narrowly scoped follow-ups only after the results justify them.

**Stopping condition:** a reviewed dry-run implementation and reproducible pilot plan are sufficient for the first implementation milestone. A completed scientific claim requires the approved main experiment and independent review.

## 10. Results

**Status: NOT RUN.** No benchmark cases have been executed and no accuracy, latency, cost, or expertise-uplift result has been measured. The repository observations in Section 2 are the only findings claimed here. The experiment design and numerical thresholds are proposed choices requiring validation before the main study.
