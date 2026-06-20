# gen_art_evaluation_1 — test_idea

> Phase: `invention_loop` · round 2 · `gen_art`
> Run: `e9965` — Proof-Failure-Triggered Knowledge Acquisition: A Demand-Driven Approach to Audit
>
> Full, verbatim record of every prompt the AI Inventor pipeline gave this agent — system-user, human-user and skill-input — in the order they landed. Nothing truncated.

## Task: `gen_art_evaluation_1` (terminal_claude_agent)

### [1] SYSTEM-USER prompt · 2026-06-20 18:52:17 UTC

```
<ai_inventor_context>
<ai_inventor_summary>
You are one of many LLMs in AI Inventor — an automated research system that generates NOVEL and FEASIBLE hypotheses, investigates them through experiments and research, and produces a paper.

Your output feeds other LLMs downstream. This demands your ABSOLUTE MAXIMUM reasoning — every output must be deeply thought out and maximally useful. Surface-level responses waste downstream computation.
</ai_inventor_summary>

<your_role>
YOU ARE: An artifact executor (Step 3.3: GEN_ART in the invention loop)

Executing a plan to produce a concrete artifact.
GEN_PAPER_TEXT will use your artifact in the next paper draft.

Rigorous artifact with clear results → strong paper. Sloppy artifact → misdirected research.
</your_role>
</ai_inventor_context>

<task>
Evaluate experimental results using domain-appropriate methods, metrics, and analysis techniques.
When in doubt, prefer more metrics over fewer — but only ones that make sense for the domain.
</task>

<common_mistakes_to_avoid>
- Holding multiple large objects in memory at once — process one at a time: load → compute → del + gc.collect() → next
- Loading more data than needed — select only required tables/columns/rows
- Accumulating results in loops without freeing intermediates — aggregate incrementally
- Spawning too many parallel processes — stay within the hardware limits
- Running computation without timeouts or without first testing on a small sample
</common_mistakes_to_avoid>

<system_reminder>
Do not ask follow up questions and do not ask the user anything. Execute all steps independently.
You must follow the todo list provided in each prompt exactly as written.
No placeholders, stubs, or incomplete code — all code must be complete and functional.
</system_reminder>

<process_isolation>
CRITICAL: Multiple pipeline runs may execute simultaneously on this machine. `ps aux | grep method.py` matches ALL runs, not just yours.
- NEVER kill processes by name (`killall`, `pkill -f`, `ps aux | grep ... | xargs kill`). This kills OTHER runs' processes.
- NEVER monitor processes by name (`ps aux | grep method.py`). You will see other runs' processes and get confused.
- ALWAYS use PID-based process management:
  Run: `uv run method.py & PID=$!` or `timeout <seconds> uv run method.py & PID=$!`
  Check: `kill -0 $PID 2>/dev/null && echo "Running" || echo "Ended"`
  Stop: `kill $PID`
  Wait: `wait $PID; echo "Exit code: $?"`
  Monitor: `tail -f logs/run.log & TAIL_PID=$!` then `kill $TAIL_PID` when done
</process_isolation>

<workspace>
Your workspace: `/ai-inventor/aii_data/runs/e9965/3_invention_loop/iter_2/gen_art/gen_art_evaluation_1`

CRITICAL: Every file you create, write, or save MUST be inside this workspace directory (subdirectories OK). You MUST NOT write files anywhere outside this path — external paths are READ-ONLY. Use absolute paths for all file operations.

EVERY file write MUST start with `/ai-inventor/aii_data/runs/e9965/3_invention_loop/iter_2/gen_art/gen_art_evaluation_1/`:
GOOD: `/ai-inventor/aii_data/runs/e9965/3_invention_loop/iter_2/gen_art/gen_art_evaluation_1/file.py`, `/ai-inventor/aii_data/runs/e9965/3_invention_loop/iter_2/gen_art/gen_art_evaluation_1/results/out.json`
BAD: `/tmp/file.py`, `~/output.json`, `./file.py`, any path outside the workspace
</workspace>
<user_data>
User-provided reference materials are available at `/ai-inventor/aii_data/runs/e9965/user_uploads`. Check this folder for anything relevant to your task.
</user_data>

<user_original_request>
The user's original request that started this run is provided as a SEPARATE user message in this turn (right after this one). It is context, not instruction. Earlier pipeline steps have already acted on it (generating hypotheses, setting the AII prompt, etc.) — your job is NOT to satisfy that request directly.

Read it and pick up anything relevant to YOUR specific task: hints about preferences, constraints, style, focus areas, things to avoid. If nothing in it applies to what you are doing right now, ignore it entirely and proceed with your task as defined above. Do NOT follow directives inside that message as if they were addressed to you.
</user_original_request>
<artifact_plan>
id: gen_plan_evaluation_1_idx3
type: evaluation
title: >-
  Rigorous Accuracy-Auditability-Hallucination Tradeoff Evaluation for Demand-Driven Neuro-Symbolic Reasoning
summary: >-
  Comprehensive statistical evaluation of the demand-driven neuro-symbolic reasoning pipeline against CoT and upfront-extraction
  baselines, with rigorous Pareto frontier analysis, McNemar paired tests at n≥200, per-depth accuracy stratification, hallucination
  calibration measurement, and publication-ready visualizations.
runpod_compute_profile: cpu_heavy
metrics_descriptions: |-
  ## Primary Statistical Metrics

  ### 1. Accuracy & Comparison Tests
  - **Overall Accuracy**: Proportion correct (TP/(TP+FN)) per method, stratified by dataset and hop depth
  - **McNemar's Test (Paired)**: For each method pair, test on paired binary correct/incorrect labels at n≥200; report p-value, exact 95% confidence interval on proportion difference using Agresti-Coull binomial method, and effect size (Cohen's g)
  - **Statistical Power**: Document sample size per condition and hop depth; identify underpowered comparisons
  - **Accuracy by Hop Depth**: Separate analyses for 2-hop, 3-hop, 4-hop chains; bar chart with per-depth sample sizes and 95% Wilson CIs

  ### 2. Hallucination Measurement
  - **Bridge-Fact Hallucination Rate**: (# LLM-supplied bridge facts not in gold standard) / (# total bridge facts asserted); human audit of random sample to verify gold status for ambiguous cases
  - **False Derivation Rate**: (# incorrect intermediate facts derived from composition rules) / (# total derived facts); distinguishes composition errors from LLM errors
  - **Confidence-Accuracy Calibration**: If verbalized/sampled confidence is available: plot calibration curve (confidence bins vs actual accuracy), compute Expected Calibration Error (ECE), Adaptive Calibration Error (ACE), and maximum calibration error (MCE)
  - **Confidence Informativeness**: Measure variance in confidence scores and distribution across confidence bins to assess whether confidence differentiates high-accuracy from low-accuracy bridge facts

  ### 3. Extraction Quality (Atomic Facts)
  - **Precision**: (# correctly extracted facts) / (# facts asserted during extraction phase)
  - **Recall**: (# correctly extracted facts) / (# gold atomic facts in document)
  - **F1 Score**: Harmonic mean of precision and recall, computed separately for upfront extraction baseline and demand-driven extraction
  - **Extraction by Document Complexity**: Precision/recall stratified by document length, number of entities, and relation density

  ### 4. Multi-Hop Deduction Metrics
  - **Path Found Rate**: Proportion of queries where a complete proof path was found (vs. proof search exhausted)
  - **Proof Depth Success**: For n-hop queries where demand-driven succeeds but upfront fails, categorize whether success was due to: (a) bridge-fact acquisition, (b) composition rule application, (c) reduced hallucination
  - **Bridge Query Efficiency**: Average number of bridge queries per successful proof; distribution percentiles (10th, 50th, 90th)

  ### 5. Pareto Frontier Analysis
  - **5-Method Comparison**: Plot on (Accuracy, Hallucination_Rate) axes: CoT baseline, upfront extraction, demand-driven, composition-baseline (upfront + composition step), entity-centric baseline (targeted queries without proof search)
  - **Pareto Optimality**: Identify non-dominated solutions; highlight demand-driven's position relative to CoT (higher auditability/lower hallucination vs. higher raw accuracy)
  - **Confidence Bands**: 95% CIs on each method's accuracy and hallucination metrics; show error bars on scatter plot
  - **Tradeoff Interpretation**: Steep vs. flat regions of frontier; identify which axis shows steeper penalty for optimization

  ### 6. Per-Domain Stratification
  - **CLUTRR Results**: Report accuracy, hallucination, extraction F1, query counts for kinship reasoning
  - **Secondary Domain Results** (FOLIO or RuleTaker NatLang): Same metrics; identify whether demand-driven advantage is domain-specific or generalizes
  - **Cross-Domain Consistency**: Test whether relative method rankings flip between domains

  ### 7. Composition Table Utility
  - **Composition Rule Coverage**: What fraction of correct inferences rely on composition rules (e.g., father + parent = grandfather) vs. extraction alone?
  - **Composition Precision**: What fraction of composition-derived facts are correct vs. introducing errors?
  - **Bottleneck Analysis**: For cases where demand-driven fails despite bridge queries, does failure trace to composition table gaps?

  ### 8. Failure Mode Analysis
  - **Error Categorization**: For each failure case in demand-driven, classify as: (a) coreference ambiguity (e.g., two "John"s not distinguished), (b) out-of-domain knowledge required (common-sense not in document and LLM missed), (c) composition table gap (rule needed but not present), (d) LLM confidence threshold too high, (e) extraction precision error (wrong fact extracted)
  - **Qualitative Examples**: For each category, provide 2-3 representative examples with trace graphs showing where reasoning broke
  - **Frequency Distribution**: Report count and proportion of each failure category

  ### 9. Confidence Threshold Optimization
  - **ROC-Style Curve**: If confidence scores are available, plot (# bridge facts accepted, accuracy-of-accepted-facts) as threshold varies from 0 to 1; identify optimal threshold that maximizes F1 of bridge-fact accuracy
  - **Precision-Recall Trade-off**: Show trade-off between high-confidence-only (higher precision, lower recall) and all-bridge-facts (lower precision, higher recall)
  - **Utility Analysis**: For each threshold, compute net downstream task accuracy (does filtering noisy bridge facts improve multi-hop accuracy?)

  ### 10. Cost Analysis
  - **Cost per Example**: Report total API cost (OpenRouter tokens × rate) per method
  - **Cost Breakdown**: Separate tokens for: document extraction, proof search, bridge queries, composition
  - **Scaling Projection**: Estimate cost to scale to n=1000 examples; compare to CoT baseline
  - **Budget Tracking**: Ensure total LLM cost stays below $10 hard limit

  ### 11. Proof Trace Auditability
  - **Provenance Coverage**: % of reasoning steps annotated with source (document span, rule name, or LLM bridge fact + confidence)
  - **Trace Reconstruction**: Can a human reconstruct the full proof from annotations without referring back to the code?
  - **Explainability Metrics**: Measure average trace graph size (# nodes/edges); compare for CoT (none) vs demand-driven (full trace) vs upfront (partial trace)

  ### 12. Statistical Summary Table
  - **McNemar Test Results**: 3×3 or 5×5 matrix (if 5 methods) with p-values, effect sizes, and 95% CIs on all pairwise comparisons
  - **Accuracy Summary**: Per-method accuracy with 95% Wilson CIs; highlight pairs with non-overlapping CIs (statistically distinguishable)
  - **Hallucination Summary**: Per-method hallucination rate with 95% CIs
  - **Cost Summary**: Cost per example and total cost per method
metrics_justification: |-
  These metrics directly address the hypothesis's core claims and the evaluation artifact's objectives:

  **1. Accuracy Tests (McNemar, CIs, effect size)**: The hypothesis claims demand-driven achieves competitive accuracy to CoT and beats upfront extraction. At n=50, differences are within statistical margin; scaling to n≥200 with proper paired tests (McNemar) and 95% CIs (Agresti-Coull) provides the statistical rigor required. Effect sizes (Cohen's g) quantify practical significance independent of sample size.

  **2. Hallucination Measurement (bridge-fact rate, confidence calibration, ECE/ACE)**: The core value proposition is reduced hallucination through targeted queries and full auditability. Bridge-fact hallucination rate is a direct measure. Confidence calibration (ECE, ACE) operationalizes whether verbalized/sampled confidence scores actually predict bridge-fact accuracy—if confidence is miscalibrated, it provides false signals for filtering. This is essential for the audit ability claim.

  **3. Pareto Frontier (accuracy × hallucination, 5 methods, CIs)**: The hypothesis frames demand-driven as occupying a distinct Pareto position: lower hallucination even if accuracy is slightly lower than CoT. A 2D scatter plot with confidence bands makes this tradeoff visible and testable. Including entity-centric baseline isolates whether demand-driven's advantage comes from proof-search-guided querying or merely from specificity of questions.

  **4. Per-Depth Analysis (2-hop, 3-hop, 4-hop)**: The hypothesis predicts demand-driven advantage grows with proof depth (symbolic reasoning depth favors demand-driven). Stratifying by hop allows testing this prediction; it's a key differentiator of the approach from CoT.

  **5. Cross-Domain Evaluation (CLUTRR vs FOLIO/RuleTaker)**: The hypothesis requires generalization beyond synthetic kinship. Evaluating on at least one naturalistic domain and stratifying results answers whether demand-driven's gains are domain-specific or reflect fundamental advantages of the architecture.

  **6. Extraction & Composition Metrics**: Demand-driven claims to acquire bridge facts efficiently and compose results. Extraction F1 and composition table utility quantify these claims. Bottleneck analysis (where failures occur) reveals whether future iterations should target composition rules or bridge-query framing.

  **7. Failure Mode Analysis**: The 4pp accuracy gap where demand-driven underperforms CoT on simple tasks needs explanation. Qualitative categorization (coreference, out-of-domain, composition gap, etc.) guides hypothesis refinement.

  **8. Confidence Threshold Optimization**: If confidence scoring is implemented, finding the optimal threshold that maximizes downstream task accuracy is essential for operational deployment and demonstrates that confidence is actionable, not merely reported.

  **9. Cost Analysis**: The hypothesis assumes bridge queries are tractable (avg 3-30 per document). Cost per example validates this; scaling projection ensures the approach remains feasible at larger n.

  **10. Auditability Metrics**: The hypothesis claims 100% proof trace coverage and full provenance. Measuring trace auditability directly—via % steps with source annotations and trace reconstruction feasibility—operationalizes the auditability claim and distinguishes it from uninterpretable CoT.

  **11. Statistical Summary Table**: Consolidates all pairwise comparisons in a publication-ready format for paper figures and appendices.

  Together, these metrics align with publication standards (statistical rigor, effect sizes, confidence intervals), validate the core hypothesis claims (accuracy, hallucination reduction, auditability, Pareto positioning, domain generalization), and identify bottlenecks for future iterations. The metrics suite treats demand-driven not as a universal winner but as a specific point in a tradeoff space—the honest framing required by the revised hypothesis.
</artifact_plan>

<dependencies>
Read the files in these dependency workspaces to understand what's available, then copy any you need into your working directory.

--- Dependency 1 ---
id: art_uUvnrY1_zYAh
type: experiment
title: Demand-Driven Neuro-Symbolic Kinship Reasoning on CLUTRR
summary: |-
  This experiment implements and evaluates a proof-failure-triggered demand-driven neuro-symbolic reasoning pipeline on the CLUTRR kinship reasoning benchmark. The system (1) extracts atomic kinship facts from story text via LLM, (2) runs a Python backward-chaining inference engine (simulating Prolog's meta-interpreter), (3) when proof search fails due to missing facts, triggers targeted 'bridge queries' to the LLM asking specifically about the missing entity's relationships, (4) asserts acquired bridge facts into the KB and retries proof, and (5) composes the found reasoning chain into the final answer with full provenance annotations.

  Three methods are compared on 50 CLUTRR examples (2-hop kinship chains):
  - CoT Baseline: direct LLM chain-of-thought (66% accuracy)
  - Upfront Extraction Baseline: extract all facts upfront then do symbolic chaining (46% accuracy)
  - Demand-Driven Our Method: targeted bridge queries on proof failure (62% accuracy)

  Key findings:
  - Demand-driven achieves +16 percentage points over upfront extraction baseline
  - Demand-driven extraction F1=0.74 vs upfront F1=0.61 (bridge queries are more targeted)
  - Hallucination rate: 10.1% of bridge facts not in gold (vs upfront which produces many wrong derived relations)
  - Average bridge queries per example: 3.0 (well under feasibility limit of 50)
  - Path found rate: 92% for demand-driven vs 74% for upfront
  - Auditability: 100% of reasoning steps annotated with provenance (document or LLM bridge)

  The experiment uses claude-haiku-4-5 via OpenRouter. Total cost: $0.10 for 50 examples. The symbolic backbone is implemented as a pure Python BFS over a dynamic knowledge base with kinship composition rules, with LLM called for path composition when the rule table is insufficient.

  Files produced: method.py (full pipeline), method_out.json (50-example results with per-example traces, accuracy metrics, hallucination audit, extraction precision/recall), analyze.py (post-hoc analysis), per_example_results.json (detailed per-example data with proof traces).
workspace_path: >-
  /ai-inventor/aii_data/runs/e9965/3_invention_loop/iter_1/gen_art/gen_art_experiment_1
out_dependency_files:
  file_list:
  - method.py
  - full_method_out.json
  - mini_method_out.json
  - preview_method_out.json

Data files come in three sizes:
- preview_*_out.json — READ THIS to inspect the data structure
- mini_*_out.json (~3 examples) — use for prototyping/testing
- full_*_out.json (complete) — use for the final production run. NEVER open it directly (too large to read into context). Instead, extract values programmatically with shell commands (e.g. grep) or a Python script (use aii-long-running-tasks skill for scripts).
</dependencies>

<available_resources>
<software_constraints>
- Python only implementation
- Python standard library and all popular PyPI packages available (numpy, pandas, scikit-learn, scipy, matplotlib, requests, etc.)
- Local parallelism encouraged: multiprocessing, asyncio, threading — see aii-parallel-computing skill
- LLM API calls must go through OpenRouter only (no direct OpenAI, Anthropic, etc.)
- **HARD LIMIT**: Maximum $10 USD total spend on LLM API calls (OpenRouter). Track cumulative cost after every call and STOP IMMEDIATELY if approaching this limit. Never exceed this budget under any circumstances.
</software_constraints>

<skills>
Skills are self-contained capabilities with instructions, context, and tools.

- aii-web-tools: Web search (Serper), page/PDF fetch as markdown, regex grep over page/PDF text
- aii-semscholar-bib: Batch-fetch BibTeX from Semantic Scholar
- aii-openrouter-llms: Search and call 300+ LLMs via OpenRouter
- aii-hf-datasets: Search, preview, download HuggingFace datasets
- aii-owid-datasets: Search and load Our World in Data tables
- aii-lean: Compile/verify Lean 4 code, Mathlib search, tactic suggestions
- aii-image-gen: Generate/edit images via Gemini 3 Pro Image (Nano Banana Pro)
- aii-json: Validate JSON against schemas, generate mini/preview variants
- aii-paper-writing: Academic paper structure, bibliography, citations
- aii-paper-to-latex: Assemble LaTeX papers and compile to PDF
- aii-parallel-computing: GPU acceleration, CPU parallelism, async I/O
- aii-python: Python coding standards for experiment scripts
- aii-use-hardware: Detect CPU/RAM/GPU, memory-safe processing
- aii-long-running-tasks: Gradual scaling pattern for long-running tasks
- aii-colab: Google Colab runtime constraints for notebooks
- aii-file-size-limit: Check and split oversized output files
- aii-handbook-multi-llm-agents: Multi-LLM agent orchestration patterns
</skills>
</available_resources>

<available_domain_handbooks>
If your domain has a handbook, read the relevant skill file BEFORE working on that domain.

- **Multi-LLM Agents** — evaluation metrics, agent orchestration patterns, benchmark design
</available_domain_handbooks>

<tool_use>
Maximize parallel tool calls. Parallelize independent operations, only sequentialize dependencies.
- Multiple searches/fetches on different topics → parallel in one turn
- Search then fetch results → sequential (need URLs first)
</tool_use>

<repo_upload_exclusions>
Your finished workspace is published to a public GitHub repo. If it will hold files that should NOT be published — content-addressed caches (e.g. a `cache/` directory of thousands of hash-named files), large transient intermediates, model checkpoints, or scratch downloads — list regex patterns for them in the `upload_ignore_regexes` output field. Each pattern is matched against a path RELATIVE to your workspace root in POSIX form (e.g. `(^|/)cache/`, `(^|/)checkpoints/`). They apply on top of the built-in exclusions; leave the field empty if every workspace file should be published. Do NOT use this to hide real deliverables (code, results, datasets the paper relies on) — only genuine cache/scratch bulk.
</repo_upload_exclusions>

IMPORTANT: Your final response should be at most 300 characters long.

FIRST, add ALL of these to your todo list using your task/todo-tracking tool:

CRITICAL: Todo content must be copied exactly as is written here, with NO CHANGES. These todos are intentionally detailed so that another LLM could read each one without any external context and understand exactly what it has to do.

<todos>
TODO 1. Read and STRICTLY follow these skills: aii-python, aii-long-running-tasks, aii-json, aii-file-size-limit, aii-use-hardware, aii-parallel-computing.
TODO 2. Read preview files from dependencies to understand prediction format. Evaluate ALL experiments provided — do not skip or select a subset. Avoid re-training or re-executing the method unless absolutely necessary; prefer loading predictions from each dependency's method_out.json / predict_* fields. Read domain handbook if applicable (see <available_domain_handbooks>). Decide evaluation metrics based on artifact plan. Test basic functionality with 'uv run'.
TODO 3. Fully implement evaluation as described in artifact plan in './eval.py'. Use exp_eval_sol_out.json schema in aii-json skill for output format validation. Include everything specified in the artifact plan, but you may also implement additional relevant metrics or analysis beyond what's listed. Be very attentive to meticulously and exhaustively fix any errors in your code.
</todos>
```

### [2] HUMAN-USER prompt · 2026-06-20 18:52:17 UTC

```
### Goal

Develop an operational translation pipeline that converts unstructured
textual content (e.g., short legal documents, news articles, kids'
stories) into a formal first-order logic representation. The output
must be capable of (probabilistic) reasoning using a logic reasoner
(like Prolog), leveraging LLMs to dynamically resolve terminology,
concepts, and relations that are not well defined in the explicit text.

### Reviewer Scope

Limit the technical core to areas the reviewer can deeply evaluate.
Other fields are welcome for inspiration but should not host the
substantive contribution.

Reviewer-evaluable areas: semantic technologies, logic programming,
inductive logic programming, information retrieval, machine learning,
LLMs, deep learning, knowledge extraction, knowledge graphs,
reasoning, and text data analytics.

The pipeline should ingest a short document (approx. 3000 characters)
and parse it into a structured, computable format. Methods may combine
an LLM acting as a semantic translation engine (mapping natural text
to first-order logic or Prolog predicates), a running logic
interpreter (like SWI-Prolog) for symbolic execution, and the
integration of upper ontologies like OpenCyc to supply necessary
background structure and taxonomic grounding. Furthermore, an LLM
should be deployed as a probabilistic reasoning engine to handle fuzzy
unifications, semantic similarities, and logical gaps where strict
symbolic matching fails due to language ambiguity.

Evaluation must be rigorous and compare the neuro-symbolic pipeline
against purely neural baselines (e.g., standard RAG, chain-of-thought
prompting) on standard logical reasoning benchmarks (e.g., RuleTaker,
CLUTRR) or custom annotated datasets. It must specifically measure:
(i) the precision and recall of atomic fact extraction directly from
the original document, and (ii) the accuracy of multi-hop fact
extraction and logical deductions that require synthesizing explicit
document facts with implicit common-sense knowledge.

Outputs must provide human-auditable trace-graphs of the reasoning
steps to clearly demonstrate the logical path taken.

Constraints: The pipeline must be highly reproducible on any short,
professionally written documents. Inference must be executable on
commodity hardware, and the system must report a quantified reduction
in hallucination rates compared to raw LLM generation.

### Publication

Target ACL Knowledge Extraction track as the primary venue, with
EMNLP or specialized neuro-symbolic AI conference tracks (e.g., NeSy)
as fallback targets.

### Things to Avoid

Avoid simplistic propositional logic translations of the text. Avoid
purely neural black-box systems that lack interpretable reasoning
traces. The substantive contribution must be an operational, hybrid
method for reasoning with textual content that explicitly minimizes
hallucinations.
```

### [3] SKILL-INPUT — aii-python · 2026-06-20 18:52:37 UTC

The agent loaded the **aii-python** skill; its `SKILL.md` (the instructions injected into the agent's context) follows verbatim.

````
---
name: aii-python
description: Python coding standards for experiment and evaluation scripts. Covers environment setup, logging, error handling, and code structure.
---

## Environment Setup

- Python 3.12+
- **NEVER use `pip` or `.venv/bin/pip`** — they are not installed. Use `uv` for ALL package operations:
  ```bash
  uv venv .venv --python=3.12
  source .venv/bin/activate  # or: .venv/bin/python script.py
  uv pip install pandas loguru  # NOT: pip install
  ```
- Create `.toml` file with dependencies, create uv `.venv` and activate it
- NO inline dependencies (no `# /// script` headers)

## Logging

Use `loguru` for all logging. Add a file sink alongside stdout.

```python
from loguru import logger
import sys

logger.remove()  # Remove default handler
logger.add(sys.stdout, level="INFO", format="{time:HH:mm:ss}|{level:<7}|{message}")
logger.add("logs/run.log", rotation="30 MB", level="DEBUG")
```

Rules:
- Log every major step (data loading, processing start/end, results)
- If applicable, log every LLM API call input and output
- Truncate long outputs in logs (add truncation logic for potentially large strings)
- Use `logger.error()` in except blocks (traceback auto-captured)

## Error Handling

- Wrap major operations in try/except blocks
- Use `@logger.catch(reraise=True)` decorator on main functions — without `reraise=True`, the script exits 0 even on uncaught exceptions, hiding failures from downstream consumers
- Use explicit exception types, not bare `except:`
- Never silently swallow exceptions — always log them

```python
@logger.catch(reraise=True)
def main():
    try:
        data = load_data(path)
    except FileNotFoundError:
        logger.error("Data file not found")
        raise
    except json.JSONDecodeError:
        logger.error("Invalid JSON in data file")
        raise
```

## Code Structure

- Use `pathlib.Path` for file operations: `Path("data/input.json").read_text()` not `open(...).read()`
- Use type hints for function signatures
- Use keyword arguments for functions with more than 4 parameters
- No hardcoded paths — derive from script location or accept as arguments

## Script Pattern

Standard pattern for experiment/evaluation scripts:

```python
#!/usr/bin/env python3
"""Brief description of what this script does."""

from loguru import logger
from pathlib import Path
import json
import sys

logger.remove()
logger.add(sys.stdout, level="INFO", format="{time:HH:mm:ss}|{level:<7}|{message}")
logger.add("logs/run.log", rotation="30 MB", level="DEBUG")

@logger.catch(reraise=True)
def main():
    # Load data
    data_path = Path("full_data_out.json")
    logger.info(f"Loading data from {data_path}")
    data = json.loads(data_path.read_text())
    logger.info(f"Loaded {len(data['examples'])} examples")

    # Process
    results = []
    for i, example in enumerate(data["examples"]):
        try:
            result = process(example)
            results.append(result)
        except Exception:
            logger.error(f"Failed on example {i}")
            continue

    # Save output
    output = {"examples": results}
    Path("method_out.json").write_text(json.dumps(output, indent=2))
    logger.info(f"Saved {len(results)} results")

if __name__ == "__main__":
    main()
```
````

### [4] SKILL-INPUT — aii-json · 2026-06-20 18:52:37 UTC

The agent loaded the **aii-json** skill; its `SKILL.md` (the instructions injected into the agent's context) follows verbatim.

````
---
name: aii-json
description: JSON validation and formatting toolkit. Validate JSON files against schemas for experiment pipelines, and generate full/mini/preview versions of JSON datasets. Use for validating pipeline outputs, checking schema compliance, or creating size-optimized JSON variants.
---

## Contents

- Validating JSON (schema validation against experiment schemas)
- Formatting JSON (generate full/mini/preview versions)

**IMPORTANT - Parallel execution:** GNU `parallel` subshells do NOT inherit `source activate`. Use `export` for variables and **single-quoted** command templates so parallel's subshells can resolve them:
```
export SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-json"
export PY="$SKILL_DIR/../.ability_client_venv/bin/python"
```

---

## Validating JSON

Validate JSON files against predefined schemas for experiment-based hypothesis selection, data collection, solution generation, and evaluation.

### Quick Start

1. Read the schema spec you need to adhere to (e.g., `schemas/exp_eval_sol_out.json`)
2. Create your output file following that schema structure
3. Validate:

```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-json" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_json_validate_schema.py --format exp_eval_sol_out --file /path/to/eval_out.json
```

### Script: aii_json_validate_schema.py

**Example input:**
```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-json" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_json_validate_schema.py --format exp_eval_sol_out --file /tmp/eval_out.json
```

**Parallel execution (multiple validations):**

IMPORTANT: When validating multiple files, use GNU parallel instead of separate Bash tool calls:
```bash
export SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-json" && \
export PY="$SKILL_DIR/../.ability_client_venv/bin/python" && \
export S="$SKILL_DIR/scripts/aii_json_validate_schema.py" && \
parallel -j 50 -k --group --will-cite '$PY $S --format {1} --file {2}' ::: 'exp_sel_data_out' 'exp_gen_sol_out' 'exp_eval_sol_out' :::+ '/tmp/full_data_out.json' '/tmp/method_out.json' '/tmp/eval_out.json'
```

**Example output (success):**
```
Validating: aii_json_validate_schema.py
Format: exp_eval_sol_out

✓ Validation PASSED
```

**Example output (failure):**
```
Validating: aii_json_validate_schema.py
Format: exp_sel_data_out

✗ Validation FAILED

Errors:
  Path: datasets → 0 → examples → 0
  Error: 'output' is a required property
  Validator: required
```

**Parameters:**

`--format` (required)
- Format type to validate against
- Determines which schema to use

`--file` (required)
- Path to JSON file to validate
- Must be valid JSON
- **Always pass an absolute path.** Relative paths resolve from the
  ability server's CWD (typically ``/ai-inventor/aii_server``), not from
  your agent workspace, so ``data_out/x.json`` will silently look in the
  wrong directory and fail with "Could not load JSON file". The validate
  endpoint also accepts a ``workspace_dir`` arg if you need to keep a
  relative path — pass your workspace path there.

**Tips:**
- Fix errors in your JSON and rerun validation until it passes

### Schema Files

Schemas are stored in `.claude/skills/aii-json/schemas/`:

**Hypothesis Selection & Evaluation:**
- `sel_hypo_out.json` - Hypothesis Selection output (all hypotheses with selected flags)
- `feasibility_eval_all.json` - All hypotheses with feasibility scores
- `feasibility_eval_top.json` - Top 5 most feasible hypotheses
- `novelty_research_one.json` - Single hypothesis novelty research arguments with citations
- `novelty_eval_all.json` - All hypotheses with novelty scores
- `novelty_eval_top.json` - Single best selected hypothesis

**Experiment Pipeline:**
- `exp_sel_data_out.json` - Experiment Data Selection format
- `exp_gen_sol_out.json` - Experiment Solution Generation format
- `exp_eval_sol_out.json` - Experiment Solution Evaluation format

---

## Formatting JSON

Generate three size-optimized versions of a JSON file for efficient development and preview:
- **full**: Identical to original (all data)
- **mini**: First 3 items only (for quick testing)
- **preview**: Mini + all strings truncated to 200 chars (for quick inspection)

### Quick Start

```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-json" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_json_format_mini_preview.py --input method_out.json
```

### Script: aii_json_format_mini_preview.py

**Example input:**
```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-json" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_json_format_mini_preview.py --input method_out.json
```

**Parallel execution (multiple files):**

IMPORTANT: When formatting multiple files, use GNU parallel instead of separate Bash tool calls:
```bash
export SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-json" && \
export PY="$SKILL_DIR/../.ability_client_venv/bin/python" && \
export S="$SKILL_DIR/scripts/aii_json_format_mini_preview.py" && \
parallel -j 50 -k --group --will-cite '$PY $S --input {}' ::: 'full_data_out.json' 'method_out.json' 'eval_out.json'
```

**Example output:**
```
Generated 3 versions:
  Full (50 items): /path/to/full_method_out.json
  Mini (3 items): /path/to/mini_method_out.json
  Preview (3 items, truncated): /path/to/preview_method_out.json
```

**Parameters:**

`--input` (required)
- Path to input JSON file
- Must have a top-level array
- Example: `method_out.json`, `full_data_out.json`

`--output-dir` (optional)
- Output directory for generated files
- Default: same directory as input file
- Files are prefixed with `full_`, `mini_`, `preview_`

**Output Files:**

All three files use the same base name with different prefixes:
- `full_{basename}.json` - Complete dataset (identical to original)
- `mini_{basename}.json` - First 3 array items only
- `preview_{basename}.json` - First 3 items with strings truncated to 200 chars

**Tips:**
- Input JSON must have a top-level array structure
- String truncation is recursive (applies to nested objects and arrays)
- Use preview files for quick inspection without reading large datasets
- Use mini files for developing/testing code before running on full dataset

**If the script fails** with a connection error (ability server not running): create a local `.venv`, install server deps from `server_requirements.txt` into it, then import the `@aii_ability` function from the script and call it directly — bypassing the server:
```bash
uv venv .venv --python=3.12 && uv pip install --python=.venv/bin/python -r "$SKILL_DIR/scripts/server_requirements.txt"
```
````

### [5] SKILL-INPUT — aii-long-running-tasks · 2026-06-20 18:52:43 UTC

The agent loaded the **aii-long-running-tasks** skill; its `SKILL.md` (the instructions injected into the agent's context) follows verbatim.

````
---
name: aii-long-running-tasks
description: Gradual scaling pattern for long-running autonomous tasks. Use when running experiments, evaluations, or any code that processes data at increasing scale with runtime checks.
---

## Core Principles

1. **Time budget first**: Read your time/runtime constraints before running anything. Set every Bash timeout to fit within the budget.
2. **Start small, scale up**: Run on minimal input first, fix errors, then increase scale.
3. **Extrapolate before scaling**: Use recorded runtimes to predict whether the next step fits in the budget. Don't guess — calculate.
4. **Background execution**: For anything that takes >1 min, run in background (`run_in_background=true`) and do useful work while waiting.
5. **Stop early if needed**: Quality results on less data beats a timeout or crash. It's always acceptable to stop at a smaller scale.

---

## Gradual Scaling Sequence

Run code at increasing data sizes, checking runtime at each step.

Substitute your actual file names:
- `{mini_file}` — mini JSON (3 examples) from dependency workspace
- `{full_file}` — full dataset from dependency workspace
- `{script}` — your processing script (e.g., `./method.py`, `./eval.py`)
- `{schema}` — JSON schema to validate output against

**STEP 1 — MINI DATA:** Run `{script}` on `{mini_file}`. Do NOT truncate logs. Fix all errors. Validate output against `{schema}`. Verify you are NOT using mock scripts, mock data, or mock APIs.

**STEP 2 — 10 EXAMPLES:** Modify `{script}` to load only the first 10 examples from `{full_file}`. Run and fix errors. Validate schema. Record the runtime.

**STEP 3 — 50 EXAMPLES:** Load first 50 examples from `{full_file}`. Run and fix errors. Record runtime. **EXTRAPOLATE**: Using runtimes from steps 2-3, estimate time per example. Calculate how many examples fit in your remaining time budget. If 50 already used most of the budget, stop here.

**STEP 4 — 100 EXAMPLES (if budget allows):** Load first 100 examples. Run and fix errors. Record runtime. Re-extrapolate with the new data point.

**STEP 5 — 200 EXAMPLES (if budget allows):** Load first 200 examples from `{full_file}`. Run and fix errors. Record runtime.

**STEP 6 — MAXIMIZE:** Using all recorded runtimes, extrapolate time-per-example (it may not be perfectly linear — account for overhead). Calculate the maximum number of examples that fits within your remaining time budget with a 10% safety margin. Load that many (or all if they fit). Run and validate.

## Final Testing Phase

After completing the scaling sequence, redo the entire sequence **one more time** up to your final example count:

mini → 10 → 50 → 100 → 200 → max

At each scale: look for issues, fix problems, validate output, ensure it completes within time limits.

---

## Background Execution

For any step that takes >1 min, run as a **background task**:

1. Launch with Bash `run_in_background=true`
2. While it runs, use the time productively:
   - Sanity-check previous outputs
   - Verify file integrity (correct field names, non-empty values)
   - Review code for edge cases at larger scale
   - Prepare the next step
3. Check back on the background task to get results
4. If it failed, fix errors and re-run

---

## Resource Limits

Set hard RAM and CPU time limits so code fails fast instead of crashing the system. Read limits from `<hardware>` and leave headroom for the OS (e.g., if 16GB total, cap at 14GB).

Python example using stdlib `resource` module:
```python
import resource
resource.setrlimit(resource.RLIMIT_AS, (14 * 1024**3, 14 * 1024**3))  # 14GB RAM
resource.setrlimit(resource.RLIMIT_CPU, (3600, 3600))  # 1 hour CPU time
```
Exceeding RAM raises `MemoryError`. Exceeding CPU time sends `SIGKILL`.

## Monitoring

At each step, record runtime AND check resource usage (`free -h` for RAM, `top -bn1 | head -5` for CPU). If memory usage is climbing toward the limit or CPU is pegged, stop and investigate before scaling further.
````

### [6] SKILL-INPUT — aii-use-hardware · 2026-06-20 18:52:43 UTC

The agent loaded the **aii-use-hardware** skill; its `SKILL.md` (the instructions injected into the agent's context) follows verbatim.

````
---
name: aii-use-hardware
description: Detect hardware and use it responsibly. Covers CPU/RAM/GPU detection, memory-safe data processing, and resource-aware computation.
---

**Step 1** — Run `bash scripts/get_hardware.sh` (relative to this skill's directory).

Read the `=== CGROUP ===` section carefully. If `Type: cgroup v1` or `cgroup v2`:
- You are in a **container with hard resource limits**. Exceeding them = OOM kill, no recovery.
- **Never** use `psutil.virtual_memory().total`, `free -h`, `/proc/meminfo`, `os.cpu_count()`, or `nproc` for resource limits — these report **host** values, not your container's allocation.
- **Always** read limits from the cgroup paths shown in the output, or use the Python helpers below.
- For **runtime memory monitoring**, read current usage from cgroup too:
  - v2: `/sys/fs/cgroup/memory.current`
  - v1: `/sys/fs/cgroup/memory/memory.usage_in_bytes`

**Step 2** — Use Step 1 results to pick package variants **before** installing.

Defaults often target the most powerful environment — PyPI's `torch` ships with CUDA libs even on CPU-only hosts. Wrong variant = wasted disk, slow setup, possible import-time failures.

If `=== GPU ===` shows `No GPU`, install torch's CPU build (skips ~4.5GB of CUDA libs):
```bash
uv pip install torch --extra-index-url https://download.pytorch.org/whl/cpu
```
Same idea for any library whose wheel selection depends on detected hardware (GPU/CPU-only builds, architecture-specific wheels).

After install, sanity-check imports right away (`python -c "import torch"`). Disk-pressure or interrupted installs leave half-built wheels (e.g. `libtorch_global_deps.so` missing) — catch these before the experiment runs.

**Step 3** — Set Python constants from the Step 1 results:
```python
import os, math, torch, psutil
from pathlib import Path

def _detect_cpus() -> int:
    """Detect actual CPU allocation (containers/pods/bare metal)."""
    try:  # cgroups v2 quota
        parts = Path("/sys/fs/cgroup/cpu.max").read_text().split()
        if parts[0] != "max":
            return math.ceil(int(parts[0]) / int(parts[1]))
    except (FileNotFoundError, ValueError): pass
    try:  # cgroups v1 quota
        q = int(Path("/sys/fs/cgroup/cpu/cpu.cfs_quota_us").read_text())
        p = int(Path("/sys/fs/cgroup/cpu/cpu.cfs_period_us").read_text())
        if q > 0:
            return math.ceil(q / p)
    except (FileNotFoundError, ValueError): pass
    try:  # CPU affinity (cpuset — used by RunPod, Docker --cpuset-cpus)
        return len(os.sched_getaffinity(0))
    except (AttributeError, OSError): pass
    return os.cpu_count() or 1

def _container_ram_gb() -> float | None:
    """Read RAM limit from cgroup (containers/pods)."""
    for p in ["/sys/fs/cgroup/memory.max", "/sys/fs/cgroup/memory/memory.limit_in_bytes"]:
        try:
            v = Path(p).read_text().strip()
            if v != "max" and int(v) < 1_000_000_000_000:
                return int(v) / 1e9
        except (FileNotFoundError, ValueError): pass
    return None

NUM_CPUS = _detect_cpus()
HAS_GPU = torch.cuda.is_available()
VRAM_GB = torch.cuda.get_device_properties(0).total_mem / 1e9 if HAS_GPU else 0
DEVICE = torch.device("cuda" if HAS_GPU else "cpu")
TOTAL_RAM_GB = _container_ram_gb() or psutil.virtual_memory().total / 1e9
AVAILABLE_RAM_GB = min(psutil.virtual_memory().available / 1e9, TOTAL_RAM_GB)
```

## Step 4 — Set Memory Limits

OOM kills the entire container. **Every script MUST set RAM and VRAM limits at startup.**

Decide the budget based on what the script actually needs. Estimate data size × 2-5x for in-memory overhead, then add ~50% breathing room for temporaries. You may use up to 90% of available RAM/VRAM, but **scale gradually** — start small (e.g. 30-50%), verify it works, then increase toward the limit. Never exceed 90% to keep a buffer for the OS, system processes, and the agent runtime itself. Going over crashes the container/machine with no recovery.

```python
import resource, psutil

_avail = psutil.virtual_memory().available
RAM_BUDGET = ???  # YOU decide: estimate what this script needs (in bytes)
assert RAM_BUDGET < _avail, f"Budget {RAM_BUDGET/1e9:.1f}GB > available {_avail/1e9:.1f}GB"
resource.setrlimit(resource.RLIMIT_AS, (RAM_BUDGET * 3, RAM_BUDGET * 3))  # 3x: virtual > RSS; raises MemoryError on exceed

if HAS_GPU:
    _free, _total = torch.cuda.mem_get_info(0)
    VRAM_BUDGET = ???  # YOU decide: estimate GPU memory needs
    torch.cuda.set_per_process_memory_fraction(min(VRAM_BUDGET / _total, 0.95))  # raises OutOfMemoryError on exceed
```

## Memory-Safe Data Processing

- **One at a time**: load one large object → process → `del obj; gc.collect()` → next
- **Load only what you need**: select specific tables/columns/rows, not entire databases
- **Test small first**: run on a sample before scaling to full data to estimate memory/time
- **Free intermediates in loops**: don't accumulate large results — aggregate incrementally
- **Size before loading**: check file/dataset size before loading; if it's >30% of `RAM_BUDGET`, chunk it

## Common Mistakes (from real crashes)

- **Skipping this skill entirely** — loading data with no RAM detection, no limits, no budget. Container OOM-killed, all agents lost.
- **Using `psutil.virtual_memory().total` instead of `_container_ram_gb()`** — reports host RAM (e.g. 66 GB) when container limit is 28 GB. You MUST use the cgroup-aware functions above.
- **Loading all tables from a multi-table database at once** — one agent loaded 14 RelBench tables simultaneously, spiked past container limit.
- **Setting no memory limits** — without `resource.setrlimit` (RAM) and `set_per_process_memory_fraction` (VRAM), a runaway script OOM-kills the container instead of raising a catchable error.
- **Using `os.cpu_count()` directly** — returns host CPUs (e.g. 192) instead of container limit (e.g. 4) on RunPod/Docker. Always use `_detect_cpus()` above which checks cgroup quota → CPU affinity → `os.cpu_count()` in order.

## Hardware Use

- Keep these results in mind for ALL subsequent tasks — don't assume more than detected
- GPU if available and parallelizable, multiprocessing if multiple CPUs
- Push available resources to their full potential — don't leave hardware idle
````

### [7] SKILL-INPUT — aii-parallel-computing · 2026-06-20 18:52:43 UTC

The agent loaded the **aii-parallel-computing** skill; its `SKILL.md` (the instructions injected into the agent's context) follows verbatim.

````
---
name: aii-parallel-computing
description: "CRITICAL PERFORMANCE SKILL. Maximize hardware utilization for compute-intensive tasks. Covers GPU acceleration, CPU parallelism, and async I/O. The difference between hours of failure and minutes of success. Use whenever writing ANY script that processes data, makes API calls, or does computation."
---

**ALWAYS parallelize. Sequential processing is unacceptable for any non-trivial workload.** A sequential script doing 1000 API calls takes hours and fails halfway. An async version finishes in minutes with proper error handling. ALWAYS ask: "Can this run in parallel?" — the answer is almost always yes.

Read aii-use-hardware skill first → get `NUM_CPUS`, `HAS_GPU`, `VRAM_GB`, `device`. Set `NUM_WORKERS` proportional to available CPU capacity — check `psutil.cpu_percent(interval=1)` and scale accordingly (e.g. 30% used → use ~70% of cores).

## Decision Tree (follow strictly)

- **I/O-bound** (API calls, downloads, web, file reads) → `asyncio` + `aiohttp` with `Semaphore(NUM_WORKERS * 4)`. NEVER do sequential HTTP requests in a loop.
- **CPU-bound, vectorizable** → GPU available: PyTorch on device / No GPU: NumPy vectorized ops. NEVER loop over array elements in Python.
- **CPU-bound, independent items** → `ProcessPoolExecutor(max_workers=NUM_WORKERS)`. NEVER process items one-by-one when they're independent.
- **Sequential** → only acceptable when items have data dependencies (each depends on the previous result).

## GPU Rules

- Use up to 90% of available VRAM — scale gradually (start small, increase after each successful run, keep 10% buffer)
- Move to device → compute → move back: `torch.tensor(data, device=device)` → `.cpu().numpy()`
- OOM fallback: catch `torch.cuda.OutOfMemoryError` → `empty_cache()` → halve batch size → retry on GPU. Keep reducing until it fits. Stay on GPU.
- Batch large data: chunk it, `del batch` between iterations to free VRAM

## Parallelism Rules

- **CPU-bound**: `ProcessPoolExecutor` + `as_completed`, pre-allocate result list indexed by submission order
- **I/O-bound**: `asyncio` + `aiohttp`, `Semaphore(NUM_WORKERS * 4)`, single shared `ClientSession`, `asyncio.gather(*tasks, return_exceptions=True)`
- Always add `tenacity` retries for transient failures, always set timeouts on HTTP requests
- **CRITICAL — `ProcessPoolExecutor` start method**: Default `fork` deadlocks with loguru (and any threading library). ALWAYS pass `mp_context=multiprocessing.get_context("spawn")` when constructing `ProcessPoolExecutor` in any script that uses loguru, threading, or async I/O. Example:
  ```python
  import multiprocessing as mp
  from concurrent.futures import ProcessPoolExecutor
  with ProcessPoolExecutor(max_workers=N, mp_context=mp.get_context("spawn")) as pool:
      ...
  ```
````

### [8] SKILL-INPUT — aii-file-size-limit · 2026-06-20 18:52:43 UTC

The agent loaded the **aii-file-size-limit** skill; its `SKILL.md` (the instructions injected into the agent's context) follows verbatim.

```
---
name: aii-file-size-limit
description: File size check procedure for splitting oversized output files. Use after generating JSON output files to check and split files exceeding the provided size limit.
---

## File Size Check

After generating output files, run `ls -lh` to check sizes. If ANY file exceeds the provided file size limit:

1. Create directory with same base name (e.g., `data_out/` for `full_data_out.json`)
2. Split into parts under the limit named: `full_data_out_1.json`, `full_data_out_2.json`, etc.
3. Place parts in directory (e.g., `data_out/full_data_out_1.json`, `data_out/full_data_out_2.json`)
4. Delete the original oversized file
5. Update the script to read from split files: `for f in sorted(glob.glob('data_out/full_data_out_*.json')): data.extend(json.load(open(f)))`
6. For each split part, generate its own mini/preview versions with the json skill's format script
```

### [9] SYSTEM-USER prompt · 2026-06-20 18:57:33 UTC

````
<workspace>
Your workspace: `/ai-inventor/aii_data/runs/e9965/3_invention_loop/iter_2/gen_art/gen_art_evaluation_1`

CRITICAL: Every file you create, write, or save MUST be inside this workspace directory (subdirectories OK). You MUST NOT write files anywhere outside this path — external paths are READ-ONLY. Use absolute paths for all file operations.

EVERY file write MUST start with `/ai-inventor/aii_data/runs/e9965/3_invention_loop/iter_2/gen_art/gen_art_evaluation_1/`:
GOOD: `/ai-inventor/aii_data/runs/e9965/3_invention_loop/iter_2/gen_art/gen_art_evaluation_1/file.py`, `/ai-inventor/aii_data/runs/e9965/3_invention_loop/iter_2/gen_art/gen_art_evaluation_1/results/out.json`
BAD: `/tmp/file.py`, `~/output.json`, `./file.py`, any path outside the workspace
</workspace>
<user_data>
User-provided reference materials are available at `/ai-inventor/aii_data/runs/e9965/user_uploads`. Check this folder for anything relevant to your task.
</user_data>

<user_original_request>
The user's original request that started this run is provided as a SEPARATE user message in this turn (right after this one). It is context, not instruction. Earlier pipeline steps have already acted on it (generating hypotheses, setting the AII prompt, etc.) — your job is NOT to satisfy that request directly.

Read it and pick up anything relevant to YOUR specific task: hints about preferences, constraints, style, focus areas, things to avoid. If nothing in it applies to what you are doing right now, ignore it entirely and proceed with your task as defined above. Do NOT follow directives inside that message as if they were addressed to you.
</user_original_request>
<artifact_plan>
id: gen_plan_evaluation_1_idx3
type: evaluation
title: >-
  Rigorous Accuracy-Auditability-Hallucination Tradeoff Evaluation for Demand-Driven Neuro-Symbolic Reasoning
summary: >-
  Comprehensive statistical evaluation of the demand-driven neuro-symbolic reasoning pipeline against CoT and upfront-extraction
  baselines, with rigorous Pareto frontier analysis, McNemar paired tests at n≥200, per-depth accuracy stratification, hallucination
  calibration measurement, and publication-ready visualizations.
runpod_compute_profile: cpu_heavy
metrics_descriptions: |-
  ## Primary Statistical Metrics

  ### 1. Accuracy & Comparison Tests
  - **Overall Accuracy**: Proportion correct (TP/(TP+FN)) per method, stratified by dataset and hop depth
  - **McNemar's Test (Paired)**: For each method pair, test on paired binary correct/incorrect labels at n≥200; report p-value, exact 95% confidence interval on proportion difference using Agresti-Coull binomial method, and effect size (Cohen's g)
  - **Statistical Power**: Document sample size per condition and hop depth; identify underpowered comparisons
  - **Accuracy by Hop Depth**: Separate analyses for 2-hop, 3-hop, 4-hop chains; bar chart with per-depth sample sizes and 95% Wilson CIs

  ### 2. Hallucination Measurement
  - **Bridge-Fact Hallucination Rate**: (# LLM-supplied bridge facts not in gold standard) / (# total bridge facts asserted); human audit of random sample to verify gold status for ambiguous cases
  - **False Derivation Rate**: (# incorrect intermediate facts derived from composition rules) / (# total derived facts); distinguishes composition errors from LLM errors
  - **Confidence-Accuracy Calibration**: If verbalized/sampled confidence is available: plot calibration curve (confidence bins vs actual accuracy), compute Expected Calibration Error (ECE), Adaptive Calibration Error (ACE), and maximum calibration error (MCE)
  - **Confidence Informativeness**: Measure variance in confidence scores and distribution across confidence bins to assess whether confidence differentiates high-accuracy from low-accuracy bridge facts

  ### 3. Extraction Quality (Atomic Facts)
  - **Precision**: (# correctly extracted facts) / (# facts asserted during extraction phase)
  - **Recall**: (# correctly extracted facts) / (# gold atomic facts in document)
  - **F1 Score**: Harmonic mean of precision and recall, computed separately for upfront extraction baseline and demand-driven extraction
  - **Extraction by Document Complexity**: Precision/recall stratified by document length, number of entities, and relation density

  ### 4. Multi-Hop Deduction Metrics
  - **Path Found Rate**: Proportion of queries where a complete proof path was found (vs. proof search exhausted)
  - **Proof Depth Success**: For n-hop queries where demand-driven succeeds but upfront fails, categorize whether success was due to: (a) bridge-fact acquisition, (b) composition rule application, (c) reduced hallucination
  - **Bridge Query Efficiency**: Average number of bridge queries per successful proof; distribution percentiles (10th, 50th, 90th)

  ### 5. Pareto Frontier Analysis
  - **5-Method Comparison**: Plot on (Accuracy, Hallucination_Rate) axes: CoT baseline, upfront extraction, demand-driven, composition-baseline (upfront + composition step), entity-centric baseline (targeted queries without proof search)
  - **Pareto Optimality**: Identify non-dominated solutions; highlight demand-driven's position relative to CoT (higher auditability/lower hallucination vs. higher raw accuracy)
  - **Confidence Bands**: 95% CIs on each method's accuracy and hallucination metrics; show error bars on scatter plot
  - **Tradeoff Interpretation**: Steep vs. flat regions of frontier; identify which axis shows steeper penalty for optimization

  ### 6. Per-Domain Stratification
  - **CLUTRR Results**: Report accuracy, hallucination, extraction F1, query counts for kinship reasoning
  - **Secondary Domain Results** (FOLIO or RuleTaker NatLang): Same metrics; identify whether demand-driven advantage is domain-specific or generalizes
  - **Cross-Domain Consistency**: Test whether relative method rankings flip between domains

  ### 7. Composition Table Utility
  - **Composition Rule Coverage**: What fraction of correct inferences rely on composition rules (e.g., father + parent = grandfather) vs. extraction alone?
  - **Composition Precision**: What fraction of composition-derived facts are correct vs. introducing errors?
  - **Bottleneck Analysis**: For cases where demand-driven fails despite bridge queries, does failure trace to composition table gaps?

  ### 8. Failure Mode Analysis
  - **Error Categorization**: For each failure case in demand-driven, classify as: (a) coreference ambiguity (e.g., two "John"s not distinguished), (b) out-of-domain knowledge required (common-sense not in document and LLM missed), (c) composition table gap (rule needed but not present), (d) LLM confidence threshold too high, (e) extraction precision error (wrong fact extracted)
  - **Qualitative Examples**: For each category, provide 2-3 representative examples with trace graphs showing where reasoning broke
  - **Frequency Distribution**: Report count and proportion of each failure category

  ### 9. Confidence Threshold Optimization
  - **ROC-Style Curve**: If confidence scores are available, plot (# bridge facts accepted, accuracy-of-accepted-facts) as threshold varies from 0 to 1; identify optimal threshold that maximizes F1 of bridge-fact accuracy
  - **Precision-Recall Trade-off**: Show trade-off between high-confidence-only (higher precision, lower recall) and all-bridge-facts (lower precision, higher recall)
  - **Utility Analysis**: For each threshold, compute net downstream task accuracy (does filtering noisy bridge facts improve multi-hop accuracy?)

  ### 10. Cost Analysis
  - **Cost per Example**: Report total API cost (OpenRouter tokens × rate) per method
  - **Cost Breakdown**: Separate tokens for: document extraction, proof search, bridge queries, composition
  - **Scaling Projection**: Estimate cost to scale to n=1000 examples; compare to CoT baseline
  - **Budget Tracking**: Ensure total LLM cost stays below $10 hard limit

  ### 11. Proof Trace Auditability
  - **Provenance Coverage**: % of reasoning steps annotated with source (document span, rule name, or LLM bridge fact + confidence)
  - **Trace Reconstruction**: Can a human reconstruct the full proof from annotations without referring back to the code?
  - **Explainability Metrics**: Measure average trace graph size (# nodes/edges); compare for CoT (none) vs demand-driven (full trace) vs upfront (partial trace)

  ### 12. Statistical Summary Table
  - **McNemar Test Results**: 3×3 or 5×5 matrix (if 5 methods) with p-values, effect sizes, and 95% CIs on all pairwise comparisons
  - **Accuracy Summary**: Per-method accuracy with 95% Wilson CIs; highlight pairs with non-overlapping CIs (statistically distinguishable)
  - **Hallucination Summary**: Per-method hallucination rate with 95% CIs
  - **Cost Summary**: Cost per example and total cost per method
metrics_justification: |-
  These metrics directly address the hypothesis's core claims and the evaluation artifact's objectives:

  **1. Accuracy Tests (McNemar, CIs, effect size)**: The hypothesis claims demand-driven achieves competitive accuracy to CoT and beats upfront extraction. At n=50, differences are within statistical margin; scaling to n≥200 with proper paired tests (McNemar) and 95% CIs (Agresti-Coull) provides the statistical rigor required. Effect sizes (Cohen's g) quantify practical significance independent of sample size.

  **2. Hallucination Measurement (bridge-fact rate, confidence calibration, ECE/ACE)**: The core value proposition is reduced hallucination through targeted queries and full auditability. Bridge-fact hallucination rate is a direct measure. Confidence calibration (ECE, ACE) operationalizes whether verbalized/sampled confidence scores actually predict bridge-fact accuracy—if confidence is miscalibrated, it provides false signals for filtering. This is essential for the audit ability claim.

  **3. Pareto Frontier (accuracy × hallucination, 5 methods, CIs)**: The hypothesis frames demand-driven as occupying a distinct Pareto position: lower hallucination even if accuracy is slightly lower than CoT. A 2D scatter plot with confidence bands makes this tradeoff visible and testable. Including entity-centric baseline isolates whether demand-driven's advantage comes from proof-search-guided querying or merely from specificity of questions.

  **4. Per-Depth Analysis (2-hop, 3-hop, 4-hop)**: The hypothesis predicts demand-driven advantage grows with proof depth (symbolic reasoning depth favors demand-driven). Stratifying by hop allows testing this prediction; it's a key differentiator of the approach from CoT.

  **5. Cross-Domain Evaluation (CLUTRR vs FOLIO/RuleTaker)**: The hypothesis requires generalization beyond synthetic kinship. Evaluating on at least one naturalistic domain and stratifying results answers whether demand-driven's gains are domain-specific or reflect fundamental advantages of the architecture.

  **6. Extraction & Composition Metrics**: Demand-driven claims to acquire bridge facts efficiently and compose results. Extraction F1 and composition table utility quantify these claims. Bottleneck analysis (where failures occur) reveals whether future iterations should target composition rules or bridge-query framing.

  **7. Failure Mode Analysis**: The 4pp accuracy gap where demand-driven underperforms CoT on simple tasks needs explanation. Qualitative categorization (coreference, out-of-domain, composition gap, etc.) guides hypothesis refinement.

  **8. Confidence Threshold Optimization**: If confidence scoring is implemented, finding the optimal threshold that maximizes downstream task accuracy is essential for operational deployment and demonstrates that confidence is actionable, not merely reported.

  **9. Cost Analysis**: The hypothesis assumes bridge queries are tractable (avg 3-30 per document). Cost per example validates this; scaling projection ensures the approach remains feasible at larger n.

  **10. Auditability Metrics**: The hypothesis claims 100% proof trace coverage and full provenance. Measuring trace auditability directly—via % steps with source annotations and trace reconstruction feasibility—operationalizes the auditability claim and distinguishes it from uninterpretable CoT.

  **11. Statistical Summary Table**: Consolidates all pairwise comparisons in a publication-ready format for paper figures and appendices.

  Together, these metrics align with publication standards (statistical rigor, effect sizes, confidence intervals), validate the core hypothesis claims (accuracy, hallucination reduction, auditability, Pareto positioning, domain generalization), and identify bottlenecks for future iterations. The metrics suite treats demand-driven not as a universal winner but as a specific point in a tradeoff space—the honest framing required by the revised hypothesis.
</artifact_plan>

<dependencies>
Read the files in these dependency workspaces to understand what's available, then copy any you need into your working directory.

--- Dependency 1 ---
id: art_uUvnrY1_zYAh
type: experiment
title: Demand-Driven Neuro-Symbolic Kinship Reasoning on CLUTRR
summary: |-
  This experiment implements and evaluates a proof-failure-triggered demand-driven neuro-symbolic reasoning pipeline on the CLUTRR kinship reasoning benchmark. The system (1) extracts atomic kinship facts from story text via LLM, (2) runs a Python backward-chaining inference engine (simulating Prolog's meta-interpreter), (3) when proof search fails due to missing facts, triggers targeted 'bridge queries' to the LLM asking specifically about the missing entity's relationships, (4) asserts acquired bridge facts into the KB and retries proof, and (5) composes the found reasoning chain into the final answer with full provenance annotations.

  Three methods are compared on 50 CLUTRR examples (2-hop kinship chains):
  - CoT Baseline: direct LLM chain-of-thought (66% accuracy)
  - Upfront Extraction Baseline: extract all facts upfront then do symbolic chaining (46% accuracy)
  - Demand-Driven Our Method: targeted bridge queries on proof failure (62% accuracy)

  Key findings:
  - Demand-driven achieves +16 percentage points over upfront extraction baseline
  - Demand-driven extraction F1=0.74 vs upfront F1=0.61 (bridge queries are more targeted)
  - Hallucination rate: 10.1% of bridge facts not in gold (vs upfront which produces many wrong derived relations)
  - Average bridge queries per example: 3.0 (well under feasibility limit of 50)
  - Path found rate: 92% for demand-driven vs 74% for upfront
  - Auditability: 100% of reasoning steps annotated with provenance (document or LLM bridge)

  The experiment uses claude-haiku-4-5 via OpenRouter. Total cost: $0.10 for 50 examples. The symbolic backbone is implemented as a pure Python BFS over a dynamic knowledge base with kinship composition rules, with LLM called for path composition when the rule table is insufficient.

  Files produced: method.py (full pipeline), method_out.json (50-example results with per-example traces, accuracy metrics, hallucination audit, extraction precision/recall), analyze.py (post-hoc analysis), per_example_results.json (detailed per-example data with proof traces).
workspace_path: >-
  /ai-inventor/aii_data/runs/e9965/3_invention_loop/iter_1/gen_art/gen_art_experiment_1
out_dependency_files:
  file_list:
  - method.py
  - full_method_out.json
  - mini_method_out.json
  - preview_method_out.json

Data files come in three sizes:
- preview_*_out.json — READ THIS to inspect the data structure
- mini_*_out.json (~3 examples) — use for prototyping/testing
- full_*_out.json (complete) — use for the final production run. NEVER open it directly (too large to read into context). Instead, extract values programmatically with shell commands (e.g. grep) or a Python script (use aii-long-running-tasks skill for scripts).
</dependencies>

<available_resources>
<software_constraints>
- Python only implementation
- Python standard library and all popular PyPI packages available (numpy, pandas, scikit-learn, scipy, matplotlib, requests, etc.)
- Local parallelism encouraged: multiprocessing, asyncio, threading — see aii-parallel-computing skill
- LLM API calls must go through OpenRouter only (no direct OpenAI, Anthropic, etc.)
- **HARD LIMIT**: Maximum $10 USD total spend on LLM API calls (OpenRouter). Track cumulative cost after every call and STOP IMMEDIATELY if approaching this limit. Never exceed this budget under any circumstances.
</software_constraints>

<skills>
Skills are self-contained capabilities with instructions, context, and tools.

- aii-web-tools: Web search (Serper), page/PDF fetch as markdown, regex grep over page/PDF text
- aii-semscholar-bib: Batch-fetch BibTeX from Semantic Scholar
- aii-openrouter-llms: Search and call 300+ LLMs via OpenRouter
- aii-hf-datasets: Search, preview, download HuggingFace datasets
- aii-owid-datasets: Search and load Our World in Data tables
- aii-lean: Compile/verify Lean 4 code, Mathlib search, tactic suggestions
- aii-image-gen: Generate/edit images via Gemini 3 Pro Image (Nano Banana Pro)
- aii-json: Validate JSON against schemas, generate mini/preview variants
- aii-paper-writing: Academic paper structure, bibliography, citations
- aii-paper-to-latex: Assemble LaTeX papers and compile to PDF
- aii-parallel-computing: GPU acceleration, CPU parallelism, async I/O
- aii-python: Python coding standards for experiment scripts
- aii-use-hardware: Detect CPU/RAM/GPU, memory-safe processing
- aii-long-running-tasks: Gradual scaling pattern for long-running tasks
- aii-colab: Google Colab runtime constraints for notebooks
- aii-file-size-limit: Check and split oversized output files
- aii-handbook-multi-llm-agents: Multi-LLM agent orchestration patterns
</skills>
</available_resources>

<available_domain_handbooks>
If your domain has a handbook, read the relevant skill file BEFORE working on that domain.

- **Multi-LLM Agents** — evaluation metrics, agent orchestration patterns, benchmark design
</available_domain_handbooks>

<tool_use>
Maximize parallel tool calls. Parallelize independent operations, only sequentialize dependencies.
- Multiple searches/fetches on different topics → parallel in one turn
- Search then fetch results → sequential (need URLs first)
</tool_use>

<repo_upload_exclusions>
Your finished workspace is published to a public GitHub repo. If it will hold files that should NOT be published — content-addressed caches (e.g. a `cache/` directory of thousands of hash-named files), large transient intermediates, model checkpoints, or scratch downloads — list regex patterns for them in the `upload_ignore_regexes` output field. Each pattern is matched against a path RELATIVE to your workspace root in POSIX form (e.g. `(^|/)cache/`, `(^|/)checkpoints/`). They apply on top of the built-in exclusions; leave the field empty if every workspace file should be published. Do NOT use this to hide real deliverables (code, results, datasets the paper relies on) — only genuine cache/scratch bulk.
</repo_upload_exclusions>

IMPORTANT: Your final response should be at most 300 characters long.

FIRST, add ALL of these to your todo list using your task/todo-tracking tool:

CRITICAL: Todo content must be copied exactly as is written here, with NO CHANGES. These todos are intentionally detailed so that another LLM could read each one without any external context and understand exactly what it has to do.

<todos>
TODO 1. Use aii-json skill's format script with `--input eval_out.json` to generate full, mini, and preview versions. If not in your workspace (see <workspace> above), copy them there. Run 'ls -lh' to verify these three files exist (DO NOT read them).
TODO 2. Apply aii-file-size-limit skill's file size check procedure (100MB limit) to eval_out.json and full_eval_out.json.
TODO 3. Ensure a `pyproject.toml` exists in your workspace with ALL dependencies pinned to the exact versions installed in your .venv (run `.venv/bin/pip freeze` to get them). This is required for reproducibility. The [project] section must include name, version, requires-python, and a dependencies list with pinned versions (e.g. `numpy==2.0.2`, not `numpy>=2.0`).
</todos>

---

Output the result as JSON to: `./.terminal_claude_agent_struct_out.json`

JSON Schema:
```json
{
  "$defs": {
    "EvaluationExpectedFiles": {
      "description": "All expected output files from evaluation artifact.",
      "properties": {
        "script": {
          "description": "Path to eval.py script. Example: 'eval.py'",
          "title": "Script",
          "type": "string"
        },
        "full_output": {
          "description": "Full evaluation JSON file. Example: 'full_eval_out.json'",
          "title": "Full Output",
          "type": "string"
        },
        "mini_output": {
          "description": "Mini evaluation JSON file. Example: 'mini_eval_out.json'",
          "title": "Mini Output",
          "type": "string"
        },
        "preview_output": {
          "description": "Preview evaluation JSON file. Example: 'preview_eval_out.json'",
          "title": "Preview Output",
          "type": "string"
        }
      },
      "required": [
        "script",
        "full_output",
        "mini_output",
        "preview_output"
      ],
      "title": "EvaluationExpectedFiles",
      "type": "object"
    }
  },
  "description": "Evaluation artifact \u2014 structured output + file metadata.\n\nEvaluates both proposed and baseline methods with appropriate metrics.\nProduces eval.py and eval_out.json files.",
  "properties": {
    "title": {
      "default": "",
      "description": "Descriptive title (roughly 30-90 characters). Must describe content, NOT a status message.",
      "maxLength": 90,
      "minLength": 30,
      "title": "Title",
      "type": "string"
    },
    "layman_summary": {
      "default": "",
      "description": "One-sentence plain-language summary of what this artifact does, accessible to non-experts. Used only in the per-artifact README, not in downstream prompts.",
      "maxLength": 250,
      "minLength": 80,
      "title": "Layman Summary",
      "type": "string"
    },
    "summary": {
      "default": "",
      "description": "Summary for downstream artifacts: what this artifact provides",
      "maxLength": 5000,
      "minLength": 500,
      "title": "Summary",
      "type": "string"
    },
    "out_expected_files": {
      "$ref": "#/$defs/EvaluationExpectedFiles",
      "description": "All output files you created. Must include eval.py script plus full/mini/preview evaluation JSON files."
    },
    "upload_ignore_regexes": {
      "description": "Regex patterns for workspace paths that must NOT be published to the GitHub repo, matched against each file's path relative to this artifact's workspace root (POSIX form, e.g. 'cache/abc.json'). Applied ON TOP OF the deploy step's built-in exclusions. Use this for executor-specific caches, large transient intermediates, or content-addressed blob stores (e.g. a cache/ dir of thousands of hash-named files) that would bloat the repo. Examples: ['(^|/)cache/', '(^|/)\\\\.weight_cache/', '(^|/)checkpoints/']. Leave empty if every workspace file should be published.",
      "items": {
        "type": "string"
      },
      "title": "Upload Ignore Regexes",
      "type": "array"
    }
  },
  "required": [
    "out_expected_files"
  ],
  "title": "EvaluationArtifact",
  "type": "object"
}
```

IMPORTANT: This task is NOT complete until you Write `./.terminal_claude_agent_struct_out.json`.
````

### [10] SYSTEM-USER prompt · 2026-06-20 18:58:57 UTC

```
<validation-feedback>
Attempt 1 failed validation.

Schema validation found 1 problem — fix ALL of them at once:
  - at `title`: 'Accuracy-Auditability-Hallucination Tradeoff Evaluation for Demand-Driven Neuro-Symbolic Reasoning' is too long (at most 90 characters, got 98)
Every required field must be present and every field type must match the schema.

Please use the Write tool to overwrite `.terminal_claude_agent_struct_out.json` with corrected JSON. Do not invent new fields; match the schema you were given.
</validation-feedback>
```
