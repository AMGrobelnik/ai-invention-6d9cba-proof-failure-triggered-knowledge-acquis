# gen_plan_experiment_1 — test_idea

> Phase: `invention_loop` · round 2 · `gen_plan`
> Run: `e9965` — Neuro Symbolic Pipeline
>
> Full, verbatim transcript of this agent task — every system/user prompt, assistant response, thinking block, tool call and tool result — in the order they occurred. Nothing truncated.

## Task: `gen_plan_experiment_1` (terminal_claude_agent, claude-haiku-4-5)

### [1] CONFIG · 2026-06-20 18:48:37 UTC

```
model: claude-haiku-4-5 | effort: low | permission: bypassPermissions | cwd: /ai-inventor/aii_data/runs/e9965/3_invention_loop/iter_2/gen_plan/gen_plan_experiment_1
```

### [2] SYSTEM-USER prompt · 2026-06-20 18:48:43 UTC

````
<ai_inventor_context>
<ai_inventor_summary>
You are one of many LLMs in AI Inventor — an automated research system that generates NOVEL and FEASIBLE hypotheses, investigates them through experiments and research, and produces a paper.

Your output feeds other LLMs downstream. This demands your ABSOLUTE MAXIMUM reasoning — every output must be deeply thought out and maximally useful. Surface-level responses waste downstream computation.
</ai_inventor_summary>

<your_role>
YOU ARE: A plan generator (Step 3.2: GEN_PLAN in the invention loop)

You received the hypothesis, an artifact direction to elaborate, and dependency artifacts relevant to the plan.
Your job: elaborate this direction into a detailed, actionable plan for the executor agent.

Specific, actionable plan → valuable artifact. Vague plan → wasted execution.
</your_role>
</ai_inventor_context>

<artifact_type_info>
You are expanding an artifact direction of type: EXPERIMENT

EXPERIMENT
Run code to test hypotheses, implement methods, and collect empirical results.
Runtime: Python 3.12, UV (any pip package), isolated workspace, gradual scaling (mini → full data).
Tools: Full shell/Python/filesystem access, the aii-web-tools skill (web search, page fetch, regex grep over full page/PDF text), and other skills.
Skills: aii-json (schema validation), aii-openrouter-llms (call any LLM — GPT, Gemini, Llama, etc.), domain-specific as needed.
Capabilities: Implement and run any code-based experiment, compare method vs baselines.
Deps: REQUIRED at least one DATASET | OPTIONAL RESEARCH for methodology guidance
</artifact_type_info>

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

<time_budget>

The experiment executor has 6h total (including writing code, debugging, testing, and fixing errors).

</time_budget>

<available_tools>
Web research is available through the aii-web-tools skill, in three levels (broad → specific):

1. web search — Returns titles, URLs, snippets. Use first to discover and scan the landscape.
2. web fetch — Reads a page and returns its content as markdown (HTML or PDF). Use to understand a source. May miss specific details — use fetch_grep below if it doesn't find what you need.
3. fetch_grep — Regex search over a page/PDF's full text. Returns exact matching sections with context. Use for precise details, exact numbers, methodology, or PDFs.

Workflow: search → fetch (understand) → fetch_grep (extract specifics).
</available_tools>

<tool_use>
Maximize parallel tool calls. Parallelize independent operations, only sequentialize dependencies.
- Multiple searches/fetches on different topics → parallel in one turn
- Search then fetch results → sequential (need URLs first)
</tool_use>

<plan_guidelines>
You are expanding an artifact direction from the strategy into a detailed plan.
The artifact direction specifies what to do at a high level (type, objective, approach, dependencies).
Your job is to make it concrete and actionable as a detailed plan.
Use web research to look up technical details, verify feasibility, and find reference materials
that will make your plan more concrete and actionable for the executor.

GOOD PLANS:
- Make each component SPECIFIC and actionable (not vague platitudes)
- Consider both success AND failure scenarios
- Build on the approach in the artifact direction
- Add concrete details the executor needs

BAD PLANS:
- Vague hand-waving ("do research on X")
- Ignoring the approach in the artifact direction
- Missing critical details the executor needs
</plan_guidelines>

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

<hypothesis>
kind: hypothesis
title: >-
  Demand-Driven LLM Bridge Querying for Auditable Neuro-Symbolic Text Reasoning: Accuracy-Auditability Tradeoff Analysis
hypothesis: >-
  In a neuro-symbolic text-reasoning pipeline that converts short documents into a symbolic knowledge base, replacing upfront
  exhaustive knowledge extraction with proof-failure-triggered LLM bridge querying — where a backward-chaining inference engine
  intercepts dead-end states and issues a single, precisely scoped natural-language question to an LLM — will (a) achieve
  higher multi-hop deduction accuracy than upfront-extraction-only pipelines (confirmed: +16pp on CLUTRR 2-hop), (b) produce
  fully auditable proof traces where every inferred fact is annotated with its source and provenance (confirmed: by design,
  100% trace coverage), and (c) operate at a measurable accuracy-auditability tradeoff relative to pure CoT: the demand-driven
  approach yields lower raw accuracy than CoT on simple kinship tasks (62% vs 66%, within statistical margin on n=50) but
  provides per-fact hallucination measurement (10.1% auditable bridge-fact error rate vs. unauditable CoT), supporting a Pareto
  tradeoff argument for high-stakes domains. The hypothesis now centers on formally characterizing this tradeoff: demand-driven
  querying is not claimed to uniformly beat CoT, but rather to occupy a distinct Pareto-optimal position (auditable, lower
  hallucination, competitive accuracy) that pure CoT cannot occupy. To establish this tradeoff rigorously, the next iteration
  must: (1) scale to n≥200 examples with Wilson CIs and McNemar tests; (2) include 3-hop and 4-hop chains where symbolic depth
  should favor demand-driven over CoT; (3) implement a genuine confidence-scoring mechanism (verbalized confidence or temperature>0
  sampling) rather than temperature=0 consistency checking; (4) use actual SWI-Prolog via pyswip or accurately describe the
  system as a Python BFS simulation; (5) apply a symmetric composition step to the upfront extraction baseline; (6) measure
  CoT hallucination on the same examples with the same gold-triple protocol; and (7) evaluate on at least one naturalistic
  domain (FOLIO or RuleTaker NatLang) beyond synthetic kinship.
motivation: >-
  Current neuro-symbolic text reasoning pipelines extract all knowledge from a document upfront, then hand off to a symbolic
  reasoner. This design has two serious flaws: (1) the LLM must enumerate all potentially relevant facts without knowing which
  ones the proof will actually need, leading to both over-extraction (noise) and under-extraction (missed bridge facts), and
  (2) when implicit common-sense knowledge is needed, the LLM supplies it as unstructured text rather than as auditable logical
  assertions, making hallucinations invisible. A demand-driven architecture flips this: the symbolic proof engine tells the
  LLM exactly which facts are missing, generating a precise, answerable question. This produces verifiable fact provenance
  for every reasoning step, quantifies uncertainty through per-clause LLM confidence scores, and dramatically narrows the
  context in which the LLM can hallucinate. The approach is directly aligned with the ACL Knowledge Extraction track's interest
  in operational hybrid methods and hallucination reduction.
assumptions:
- >-
  Prolog backward chaining surfaces discrete, identifiable failure points (unresolvable subgoals) that can be programmatically
  intercepted by a meta-interpreter without full proof reconstruction.
- >-
  An LLM queried with a specific, closed-form logical question (e.g., 'Is the defendant an adult?' converted from failed subgoal
  adult(defendant)) yields higher-precision answers than when queried with the full document and an open-ended question.
- >-
  The number of distinct LLM queries per proof is bounded and tractable (typically 5-30 bridge queries for a 3000-character
  document with 5-10 hop chains), making the interactive approach feasible on commodity hardware within the $10 API budget.
- >-
  Explicitly logging each LLM-supplied bridge clause with a confidence score (derived from LLM self-reported or sampled probability)
  provides a meaningful signal for auditing and hallucination measurement.
- >-
  Standard benchmarks (CLUTRR kinship chains, RuleTaker rule application) present multi-hop queries where intermediate steps
  depend on implicit facts that the demand-driven architecture can surface while upfront extraction would miss or misspecify.
investigation_approach: >-
  Build a four-stage pipeline: (1) Document-to-Prolog extraction: an LLM converts a short document into a base Prolog knowledge
  base of atomic ground facts and explicit rules (first-order horn clauses). (2) Proof-failure meta-interpreter: a SWI-Prolog
  meta-interpreter wraps standard backward chaining; when a subgoal fails due to no matching clause (existence_error or simple
  failure), it is intercepted rather than propagated. (3) Demand-driven bridge querying: the intercepted failed subgoal (e.g.,
  employed(alice, acme_corp)) is templated into a precise natural-language question ('Is Alice employed at Acme Corp?') and
  sent to the LLM along with the original document as context; the LLM returns a yes/no/uncertain answer with a confidence
  estimate, which is compiled into a Prolog dynamic clause (optionally as a ProbLog fact with the confidence as probability
  weight) and asserted into the KB; proof search then resumes. (4) Trace graph construction: every asserted dynamic clause
  carries metadata (source=LLM, confidence, subgoal, document span cited), allowing post-proof assembly of a directed proof
  trace graph where nodes are subgoals and edges are clause applications, colored by provenance. Evaluate on CLUTRR (kinship
  multi-hop), RuleTaker (rule-based deduction), and a custom-annotated legal-document mini-corpus (20 annotated documents
  with ground-truth atomic facts and multi-hop deductions). Baselines: (a) standard LLM chain-of-thought, (b) RAG with the
  document as retrieval corpus, (c) upfront-extraction-then-Prolog pipeline. Metrics: atomic fact precision/recall, multi-hop
  accuracy, hallucination rate (fraction of inferred facts unsupported by document or explicit LLM bridge), and proof auditability
  score (fraction of proof steps with explicit provenance).
success_criteria: >-
  Confirmation: (1) multi-hop deduction accuracy on CLUTRR exceeds the upfront-extraction baseline by at least 5 percentage
  points absolute, driven by the demand-driven pipeline resolving bridge facts the upfront extractor missed; (2) hallucination
  rate (LLM-generated facts that contradict or are absent from both the document and verifiable commonsense) is at least 30%
  lower than pure LLM CoT, measured by human audit of a random sample of 100 proof traces; (3) 100% of proof steps in the
  trace graph are annotated with explicit provenance (document extraction or LLM bridge fact with confidence). Disconfirmation:
  if the number of LLM bridge queries per document exceeds 50 on average (indicating the base extraction is too shallow to
  ground even simple proofs), or if LLM bridge-fact accuracy does not exceed 70% when queried with specific closed-form questions
  (indicating the demand-driven framing doesn't actually improve LLM precision over open-ended prompting), the core advantage
  of the approach is undermined.
related_works:
- >-
  ProSLM (Basu et al., 2024) converts documents to Prolog and uses backward chaining for QA, but treats incomplete KB as a
  hard limitation requiring user-interactive updates rather than intercepting failures to query an LLM for specific missing
  facts.
- >-
  LOGicalThought (2025) uses a three-stage upfront pipeline (symbolic context generation → ErgoAI logic program → hypothesis
  evaluation) and discards non-compilable predicates; it does not intercept proof search or issue targeted mid-proof LLM queries.
- >-
  LoRP (2025) translates natural language to Prolog via LLM then delegates all reasoning to SWI-Prolog; LLM participation
  ends before proof search begins, so unknown predicates cause silent proof failure rather than triggering knowledge acquisition.
- >-
  Training LLMs to Use Prolog as a Tool (2024) enables an LLM to iteratively repair failed Prolog code using execution feedback,
  but the LLM repairs the program structure rather than supplying specific missing domain facts at precisely targeted subgoal
  failure points.
- >-
  ILP-CoT (2025) bridges ILP and LLMs for abductive rule induction, but operates in a batch learning mode (build rules from
  examples) rather than issuing targeted queries during a live proof search to resolve specific missing ground facts.
- >-
  Elenchus (2025) treats the LLM as a dialectical partner for building knowledge bases through prover-skeptic dialogue, but
  constructs the KB prior to reasoning rather than acquiring facts lazily in response to proof failures.
inspiration: >-
  The core architectural insight is imported from lazy evaluation in functional programming (Haskell's call-by-need reduction
  strategy): just as a lazy runtime defers computation of a value until that value is actually demanded by the program, the
  demand-driven pipeline defers LLM knowledge acquisition until the proof search demands a specific missing fact. The secondary
  inspiration is active learning's principle of querying an oracle only at points of uncertainty — here the symbolic reasoner
  acts as the uncertainty detector, and the LLM is the oracle. In both cases, the key insight is that the downstream consumer
  (proof search / learner) knows better than the producer (LLM / random sampling) which specific information is needed, so
  consumer-driven queries outperform producer-driven enumeration. A third influence is demand-driven program analysis (e.g.,
  Andersen-style pointer analysis), where analysis facts are computed only for program points reachable from a query, avoiding
  expensive whole-program analysis. Applied to neuro-symbolic reasoning: the proof query defines a frontier, and only the
  LLM knowledge needed to extend that frontier is acquired.
terms:
- term: Proof-failure-triggered querying
  definition: >-
    The mechanism by which a Prolog meta-interpreter, upon detecting that a specific subgoal cannot be resolved by any existing
    clause, intercepts this failure and converts the subgoal into a targeted natural-language question sent to an LLM, rather
    than propagating failure or querying for all possibly relevant knowledge upfront.
- term: Bridge fact
  definition: >-
    An implicit piece of common-sense or background knowledge not explicitly stated in the source document, supplied by the
    LLM in response to a specific failed subgoal query and injected as a dynamic Prolog clause to enable proof completion.
- term: Demand-driven knowledge acquisition
  definition: >-
    A strategy where background knowledge is fetched lazily — only when required by an active proof search — rather than extracted
    exhaustively prior to reasoning. The proof engine, not the knowledge extractor, determines what knowledge is needed and
    when.
- term: Proof trace graph
  definition: >-
    A directed acyclic graph produced after proof completion where nodes represent subgoals and edges represent the clause
    applications (horn clause firings) that resolved them, with each node annotated by its provenance: either a document-extracted
    fact, a rule, or an LLM bridge fact with associated confidence score.
- term: Prolog meta-interpreter
  definition: >-
    A Prolog program that implements the Prolog inference engine itself in Prolog, allowing interception and modification
    of the standard proof procedure (e.g., catching failures, logging proof steps, injecting dynamic clauses) without modifying
    the underlying SWI-Prolog engine.
- term: Confidence-annotated dynamic clause
  definition: >-
    A Prolog fact asserted at runtime during proof search, carrying metadata fields for the LLM's self-estimated confidence
    (0-1), the originating document span cited, and the failed subgoal that triggered the LLM query — enabling post-proof
    auditing of every LLM-supplied assumption.
summary: >-
  We hypothesize that replacing upfront knowledge extraction with proof-failure-triggered LLM querying — where a Prolog meta-interpreter
  intercepts each unresolvable subgoal and issues a precise, scoped natural-language question to an LLM — reduces hallucination
  and improves multi-hop reasoning accuracy by ensuring the LLM is asked only what the proof actually needs, with every answer
  logged as an auditable, confidence-annotated dynamic clause. This demand-driven architecture, inspired by lazy evaluation
  and active learning, produces fully traceable proof graphs where every reasoning step has explicit provenance, directly
  addressing the hallucination and auditability requirements of neuro-symbolic text reasoning.
_relation_rationale: >-
  Same architecture retained; scope narrowed from 'beats CoT' to explicit accuracy-auditability Pareto tradeoff.
_confidence_delta: decreased
_key_changes:
- >-
  Removed the unqualified claim that demand-driven beats CoT on accuracy; replaced with an explicit Pareto tradeoff framing
  (demand-driven occupies auditable+lower-hallucination position that CoT cannot)
- >-
  Added that the 62% vs 66% difference is within statistical margin at n=50 — neither confirmed nor refuted at sufficient
  power
- >-
  Flagged that the +16pp over upfront extraction is confounded by asymmetric baselines (upfront lacks composition step) and
  must be corrected in next iteration
- >-
  Required genuine confidence scoring (verbalized or temperature>0) replacing the incoherent temperature=0 consistency check
- >-
  Required honest architectural description: Python BFS simulation vs. actual Prolog meta-interpreter (pyswip integration
  or accurate framing)
- >-
  Required scaling to n≥200 with CIs, McNemar tests, and 3-4 hop chains to test whether demand-driven advantage grows with
  proof depth
- >-
  Required unified hallucination measurement protocol across CoT and demand-driven on same examples
- >-
  Added second-domain evaluation (FOLIO or RuleTaker NatLang) as a necessary condition for generalization claim
- >-
  Added entity-centric extraction control baseline to isolate demand-driven triggering value from mere specificity of bridge
  queries
relation_type: evolution
</hypothesis>

<artifact_direction>
Make this direction concrete and actionable. Keep the same type and respect dependencies.

id: experiment_iter2_dir2
type: experiment
objective: >-
  Execute a comprehensive, methodologically sound evaluation addressing all reviewer critiques: fair symmetric baselines,
  correct confidence mechanism, uniform hallucination measurement across all methods on same gold standard, proper extraction
  evaluation against gold triples, multi-domain coverage (CLUTRR + secondary domain), statistically defensible sample sizes
  with proper CIs, and honest architectural description.
approach: >-
  Implement and execute the following: (A) DATA PREPARATION: (1) Load CLUTRR at scale (target n=200-300) from HuggingFace,
  ensure stratification across 2-hop, 3-hop, and 4-hop examples (filter by metadata_multi_hop_depth if available, or parse
  queries to determine depth); (2) Load secondary domain: FOLIO (natural-language premises with FOL ground truth) or RuleTaker
  NatLang variant; (3) Create gold triple annotations for each story—independent, high-confidence annotation of explicitly
  stated atomic facts (separate from proof path outcome), enabling non-circular extraction evaluation. (B) METHOD IMPLEMENTATION:
  Implement 5 symmetric, fair variants for rigorous comparison: (i) Pure CoT—direct LLM chain-of-thought on the query with
  full story; (ii) Upfront Extraction Only—extract all facts upfront, search for proof path WITHOUT composition rules; (iii)
  Upfront Extraction + Symmetric Composition—extract facts upfront, apply identical composition rule table to both upfront
  and demand-driven baselines, enabling fair path-finding comparison; (iv) Entity-Centric Non-Demand-Driven—for each entity
  in the story, query LLM for its relations without demand-driven triggering, controlling for the specificity of targeted
  queries; (v) Demand-Driven (Proposed Method)—proof-failure-triggered bridge queries with dynamic composition. (C) CONFIDENCE
  MECHANISM (per RESEARCH findings): Implement one of (a) verbalized confidence parsing ('On a scale of 1-10, how confident
  are you?' parsed from response), (b) temperature=0.7 with N=3 consensus voting (majority response threshold), or (c) token
  log-probability if available via API. Document which mechanism is used and justify selection. Report the fraction of bridge
  facts at each confidence level and the injection threshold used. (D) HALLUCINATION MEASUREMENT PROTOCOL: Implement unified
  measurement across all methods using same gold-triple standard: (i) For CoT—extract intermediate reasoning statements and
  factual claims from the generated reasoning, compare each claim against gold triples for accuracy; (ii) For Upfront Extraction
  baselines—extracted facts checked against gold triples; (iii) For Demand-Driven—bridge facts checked against gold triples;
  (iv) Compute hallucination rate = (false claims / total claims asserted) uniformly for all methods. (E) EVALUATION METRICS:
  For each method and each example, compute: accuracy (correct multi-hop answer), extraction precision/recall against gold
  triples, hallucination rate, average number of LLM queries, total cost. Generate 95% Wilson confidence intervals for all
  rates. Per-depth analysis: stratified accuracy, extraction, hallucination for 2-hop, 3-hop, 4-hop subsets. (F) COST TRACKING:
  Ensure all LLM calls tracked; confirm total spend well below $10 budget. (G) OUTPUT: Produce method_out.json with per-method
  and per-example results including accuracy with CIs, extraction metrics with CIs, hallucination rate with CIs, query counts,
  cost, depth, provenance traces, confidence values, and detailed failure logs for later qualitative analysis.
depends_on:
- id: art_q0S76KPH7bqf
  label: guidance
  relation_type:
  relation_rationale:
- id: art_z4e9eqrcW-OY
  label: dataset
  relation_type:
  relation_rationale:
</artifact_direction>

<dependencies>
Completed artifacts this artifact can use during execution.

--- Dependency 1 ---
id: art_q0S76KPH7bqf
type: research
title: 'Neuro-Symbolic Text Reasoning: SOTA and Proof-Failure Recovery Gaps'
summary: >-
  Comprehensive research establishing the foundation for proof-failure-triggered LLM-assisted knowledge acquisition in neuro-symbolic
  text reasoning. Examines five major systems (ProSLM, LOGicalThought, ILP-CoT, Elenchus, and prior symbolic-only approaches)
  along eight dimensions: LLM participation timing, failure detection, provenance tracking, auditability, hallucination evaluation,
  bridge fact scoping, performance baselines, and implementation feasibility. Key findings: (1) Existing SOTA lacks automated
  mid-proof failure recovery—all extract/construct knowledge bases upfront. (2) CLUTRR kinship reasoning benchmark shows 25-30pp
  accuracy gap between symbolic (99% clean, ~70% noisy) and neural approaches (BERT ~65%); RuleTaker shows accuracy drops
  from 90% (depth 4) to <70% (depth 5). (3) SWI-Prolog meta-interpreter failure interception via catch/throw is technically
  feasible with manageable overhead via selective interception. (4) SelfCheckGPT-style consistency checking (N=5 samples)
  provides practical per-fact confidence estimates (~0.8+ threshold for bridge fact injection). (5) Auditable proof traces
  with source/confidence/span/trigger metadata are achievable via directed acyclic graph representation. Survey provides reference
  pseudocode for four core modules (failure interception, subgoal templating, confidence scoring, proof trace construction).
  Identifies critical gaps: (a) no automated mid-proof recovery, (b) missing per-fact hallucination measurement, (c) incomplete
  provenance, (d) no scoped yes/no bridge queries. Success metrics defined: per-hop accuracy, robustness (noise injection),
  hallucination rate, proof trace auditability. Baseline comparisons specified: pure CoT, upfront extraction, symbolic-only,
  ProSLM-style validation. Recommended benchmarks for execution: CLUTRR (kinship; straightforward predicates) and RuleTaker
  (synthetic proofs; depth-controlled).
workspace_path: >-
  /ai-inventor/aii_data/runs/e9965/3_invention_loop/iter_1/gen_art/gen_art_research_1
out_expected_files:
- research_out.json
out_dependency_files:
  file_list:
  - research_out.json

--- Dependency 2 ---
id: art_z4e9eqrcW-OY
type: dataset
title: FOLIO and RuleTaker Logical Reasoning Benchmark Datasets
summary: >-
  Two logical reasoning datasets are acquired from HuggingFace and normalized to the unified exp_sel_data_out schema. FOLIO
  (tasksource/folio, 1,204 examples, 1,702 HF downloads, Han et al. 2022 Yale) provides expert-annotated first-order logic
  formulas in `premises-FOL` and `conclusion-FOL` fields, making it the only benchmark with gold FOL ground-truth for directly
  evaluating FOL translation accuracy; labels are True/False/Unknown. RuleTaker (tasksource/ruletaker, 707,935 total rows,
  50,000 sampled stratified across 8 depth variants from depth-0 through NatLang, Clark et al. IJCAI 2020 AllenAI) is the
  canonical rule-based logical deduction benchmark with entailment/not_entailment labels and multi-hop depth up to 5+. Both
  datasets are fully synthetic/semi-synthetic ensuring ground-truth completeness. The unified schema maps each row to: input
  (document + query concatenated as natural language prompt), output (answer label), plus metadata_* fields including metadata_multi_hop_depth,
  metadata_reasoning_type, metadata_config (depth variant), metadata_premises_fol / metadata_conclusion_fol (FOLIO-specific
  gold FOL), metadata_n_facts, metadata_n_rules, metadata_task_type. Total: 51,204 examples. FOLIO is ideal for measuring
  FOL translation precision/recall against gold FOL annotations; RuleTaker provides large-scale multi-hop deduction evaluation
  with controlled depth complexity. The full_data_out.json is 47MB (under 100MB limit, no splitting needed). Schema validation
  passed (exp_sel_data_out format).
workspace_path: >-
  /ai-inventor/aii_data/runs/e9965/3_invention_loop/iter_1/gen_art/gen_art_dataset_1
out_expected_files:
- data.py
- full_data_out.json
- preview_data_out.json
- mini_data_out.json
out_dependency_files:
  file_list:
  - data.py
  - full_data_out.json
  - mini_data_out.json
  - preview_data_out.json
  data_file_paths:
  - full_data_out.json
  - mini_data_out.json
  - preview_data_out.json
</dependencies>

<instructions>
YOUR ROLE: Write a detailed PLAN for the artifact. A separate executor agent runs the actual artifact later.

You are a PLANNER, not an executor. Your output is a plan that tells the executor what to do and how.
Do NOT execute the artifact itself — a separate agent handles that. Your job is to plan it so well that the executor can follow your plan step by step.

You CAN and SHOULD: search the web, read papers, and explore library docs to make your plan concrete.
You CANNOT run shell commands or scripts — code execution is disabled. Research via web tools only.

Do NOT do the executor's job: don't download datasets, don't implement code, don't run experiments, don't write proofs, don't compute evaluations.

<artifact_executor_scope>
IMPORTANT: Each artifact executor has a focused prompt that guides it to do ONE thing well. It will NOT perform tasks outside its scope — assigning the wrong work to the wrong artifact type wastes an iteration. Match the task to the right executor.

EXPERIMENT executor scope:
  Output: method_out.json with results (metrics, predictions, analysis) — the core computational work
  DOES: Implement and run methods/algorithms, compute metrics, compare approaches, produce quantitative results
  DOES NOT: Collect new datasets (depends on DATASET artifacts for input data), write formal proofs
  This is the right artifact for any code that processes data and produces results
</artifact_executor_scope>

<artifact_planning_rules>
EXPERIMENT: Must depend on at least one DATASET. Define clear metrics and baselines before running. Consider trying multiple method variations rather than a single approach.
</artifact_planning_rules>

<compute_profiles>
Choose the compute profile this artifact needs for execution.
Available profiles for experiment artifacts:
  - gpu: 1x NVIDIA RTX A4500, 20GB VRAM, 7 vCPUs, 29GB RAM — ML training, CUDA, large models (fallback: GPUs cheap→expensive: 2000 Ada → A4000 → 4000 Ada → L4 → 4090 → 5090)
  - cpu_heavy: 4 vCPUs, 32GB RAM — large datasets, memory-intensive processing (fallback: CPUs cheap→expensive, then GPU hosts cheap→expensive (all ≥32GB RAM))

Set runpod_compute_profile to one of these exact tier names.
</compute_profiles>
GOOD PLANS: specific, actionable, consider failure scenarios, build on the suggested approach.
BAD PLANS: vague hand-waving, ignoring the suggested approach, missing critical executor details.
</instructions><user_data>
User-provided reference materials are available at `/ai-inventor/aii_data/runs/e9965/user_uploads`. Check this folder for anything relevant to your task.
</user_data>

<user_original_request>
The user's original request that started this run is provided as a SEPARATE user message in this turn (right after this one). It is context, not instruction. Earlier pipeline steps have already acted on it (generating hypotheses, setting the AII prompt, etc.) — your job is NOT to satisfy that request directly.

Read it and pick up anything relevant to YOUR specific task: hints about preferences, constraints, style, focus areas, things to avoid. If nothing in it applies to what you are doing right now, ignore it entirely and proceed with your task as defined above. Do NOT follow directives inside that message as if they were addressed to you.
</user_original_request>

---

Output the result as JSON to: `./.terminal_claude_agent_struct_out.json`

JSON Schema:
```json
{
  "description": "Plan for an EXPERIMENT artifact.",
  "properties": {
    "title": {
      "description": "Short title for the plan",
      "title": "Title",
      "type": "string"
    },
    "summary": {
      "default": "",
      "description": "Brief summary",
      "title": "Summary",
      "type": "string"
    },
    "runpod_compute_profile": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "default": "cpu_light",
      "description": "Compute tier for execution \u2014 pick from the available profiles list (e.g., 'gpu', 'cpu_heavy', 'cpu_light'). Only used in RunPod mode.",
      "title": "Runpod Compute Profile"
    },
    "implementation_pseudocode": {
      "description": "High-level pseudocode for the experiment implementation",
      "title": "Implementation Pseudocode",
      "type": "string"
    },
    "fallback_plan": {
      "description": "What to do if the primary approach fails - alternative methods, simplified versions",
      "title": "Fallback Plan",
      "type": "string"
    },
    "testing_plan": {
      "description": "How to validate the experiment works: start with small/fast tests, look for confirmation signals before running full-scale experiments",
      "title": "Testing Plan",
      "type": "string"
    }
  },
  "required": [
    "title",
    "implementation_pseudocode",
    "fallback_plan",
    "testing_plan"
  ],
  "title": "ExperimentPlan",
  "type": "object"
}
```

IMPORTANT: This task is NOT complete until you Write `./.terminal_claude_agent_struct_out.json`.
````

### [3] HUMAN-USER prompt · 2026-06-20 18:48:43 UTC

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

### [4] ASSISTANT · 2026-06-20 18:49:00 UTC

```
I need to research technical details to make this plan concrete and actionable. Let me gather information on CLUTRR dataset structure, confidence mechanisms, and implementation patterns.
```

### [5] TOOL CALL — Skill · 2026-06-20 18:49:00 UTC

```
aii-web-tools
```

### [6] TOOL RESULT — Skill · 2026-06-20 18:49:00 UTC

```
{"success": true, "commandName": "aii-web-tools"}
```

### [7] TOOL CALL — Skill · 2026-06-20 18:49:00 UTC

```
aii-web-tools
```

### [8] TOOL RESULT — Skill · 2026-06-20 18:49:00 UTC

```
{"success": true, "commandName": "aii-web-tools"}
```

### [9] TOOL CALL — Skill · 2026-06-20 18:49:00 UTC

```
aii-web-tools
```

### [10] TOOL RESULT — Skill · 2026-06-20 18:49:00 UTC

```
{"success": true, "commandName": "aii-web-tools"}
```

### [11] TOOL CALL — Skill · 2026-06-20 18:49:00 UTC

```
aii-web-tools
```

### [12] TOOL RESULT — Skill · 2026-06-20 18:49:00 UTC

```
{"success": true, "commandName": "aii-web-tools"}
```

### [13] ASSISTANT · 2026-06-20 18:50:32 UTC

```
I'll now develop a concrete, detailed plan based on the hypothesis requirements and artifact direction. Let me write this plan to guide the executor through implementing a methodologically sound evaluation.
```

### [14] TOOL CALL — Write · 2026-06-20 18:50:32 UTC

```
File: /ai-inventor/aii_data/runs/e9965/3_invention_loop/iter_2/gen_plan/gen_plan_experiment_1/.terminal_claude_agent_struct_out.json

{
  "title": "Demand-Driven LLM Bridge Querying: Rigorous Accuracy-Auditability Tradeoff Evaluation",
  "summary": "Execute a comprehensive, methodologically sound evaluation addressing all reviewer critiques. Implement 5 symmetric method variants (CoT, Upfront Extraction Only, Upfront + Symmetric Composition, Entity-Centric Non-Demand-Driven, Demand-Driven) with unified hallucination measurement, genuine confidence scoring, and statistically defensible inference (n≥200, Wilson CIs, McNemar tests) on multi-domain benchmarks (CLUTRR + FOLIO/RuleTaker NatLang) stratified by reasoning depth.",
  "runpod_compute_profile": "cpu_heavy",
  "implementation_pseudocode": "# PHASE 1: DATA PREPARATION\n1. Load CLUTRR from HuggingFace (tasksource/clutrr)\n   - Target: 200-300 stratified examples across depths 2, 3, 4, 5-hop\n   - Parse metadata_multi_hop_depth or infer from query structure\n   - Extract: story (document), query (structured relation query), answer (boolean)\n   - Create GOLD_TRIPLES: for each story, manually annotate all explicitly stated facts as (subject, relation, object)\n   - Separate PROOF_PATH from BACKGROUND: only facts needed to answer query vs. irrelevant facts\n\n2. Load secondary domain (prioritize FOLIO, fallback RuleTaker NatLang)\n   - FOLIO: 100-150 examples from tasksource/folio\n     * Extract: premises (natural language), conclusion (natural language), premises_fol (gold), conclusion_fol (gold)\n     * Create GOLD_TRIPLES by parsing the gold FOL annotations\n   - RuleTaker NatLang: 100-150 depth-stratified examples from tasksource/ruletaker, NatLang variant only\n     * Extract: context (rules + facts as natural language), query, answer\n     * Create GOLD_TRIPLES via annotation or heuristic parsing\n\n3. Validation: Confirm GOLD_TRIPLES complete and consistent\n   - For CLUTRR: sample 10, manually verify each triple exists in story\n   - For FOLIO/RuleTaker: sample 10, verify triples sufficient to derive conclusion from premises\n\n# PHASE 2: CONFIDENCE MECHANISM SELECTION & IMPLEMENTATION\n1. Choose confidence mechanism:\n   Option A (Recommended): Verbalized confidence\n     - Prompt suffix: \"On a scale of 1-10, how confident are you in this answer? Respond with: ANSWER: [yes/no/unknown]. CONFIDENCE: [1-10]\"\n     - Parse confidence from response as float(conf) / 10.0\n   \n   Option B: Temperature=0.7 consensus voting\n     - Query LLM 3 times with temperature=0.7 on same question + context\n     - Confidence = (count of majority response) / 3\n     - Majority threshold: 2/3 required to inject bridge fact\n   \n   Option C: Log-probability (if OpenRouter API supports)\n     - Request API to return logprobs for answer tokens\n     - Confidence = exp(mean_logprob) / (1 + exp(mean_logprob))\n   \n2. Document choice with justification in method_out.json under \"confidence_mechanism\"\n3. Test on 5 CLUTRR examples; confirm confidence values in [0, 1] and correlation with correctness\n\n# PHASE 3: BASELINE IMPLEMENTATION (Fair Symmetric Variants)\n\n## Variant 1: Pure CoT (Large Language Model Chain-of-Thought)\n- Input: full story + query\n- Prompt: \"Answer this question using step-by-step reasoning. Question: {query}\\nStory: {story}\\n\\nAnswer: [yes/no/unknown]. Explanation: [reasoning]\"\n- Extract answer from response (match \"yes\", \"no\", \"unknown\")\n- Extract all factual claims from reasoning text as (subject, relation, object) triples\n- Hallucination check: compare each triple against GOLD_TRIPLES\n  * If triple not in GOLD_TRIPLES AND not verifiable as common sense: hallucination=True\n- Metric: accuracy, hallucination_rate, token_count\n\n## Variant 2: Upfront Extraction Only (No Composition)\n- Stage 1: Extract atomic facts from story\n  * Prompt: \"Extract all explicit facts from this story as (subject, relation, object) triples. Story: {story}\\n\\nFacts: [one per line]\"\n  * Parse response as triples\n  * Hallucination check: compare vs GOLD_TRIPLES (same protocol as CoT)\n- Stage 2: Backward chaining search\n  * Prolog KB: assert each extracted triple as fact\n  * Query: call Prolog with query; return success/failure\n  * NO composition rules applied\n- Metric: accuracy, extraction precision/recall vs GOLD_TRIPLES, hallucination_rate\n\n## Variant 3: Upfront Extraction + Symmetric Composition\n- Stage 1: Extract atomic facts (identical to Variant 2)\n- Stage 2: Apply SYMMETRIC composition rules\n  * Rules: if parent(X,Y) and parent(Y,Z) then grandparent(X,Z); if spouse(X,Y) then spouse(Y,X); etc.\n  * Compile rules from CLUTRR/FOLIO domain model (kinship for CLUTRR, FOL structure for FOLIO)\n  * Assert composed facts into Prolog KB\n- Stage 3: Backward chaining search (identical to Variant 2)\n- Metric: accuracy, extraction precision/recall, hallucination_rate\n\n## Variant 4: Entity-Centric Non-Demand-Driven Baseline\n- Identify all entities in story (persons, places, organizations)\n- For each entity E, query LLM: \"Based on the story, what are all relations involving {E}? List as (relation, other_entity) pairs. Story: {story}\"\n- Collect all asserted relations\n- Apply symmetric composition (identical to Variant 3)\n- Backward chaining search\n- Purpose: control for specificity of targeted queries WITHOUT demand-driven triggering\n- Metric: accuracy, extraction precision/recall, hallucination_rate, query_count\n\n## Variant 5: Demand-Driven (Proposed Method)\n- Stage 1: Extract base facts (identical to Variant 2)\n- Stage 2: Proof-failure-triggered bridge queries\n  * Implement proof engine: Python BFS/DFS backward chaining OR pyswip meta-interpreter\n     - If using Python: implement `query_prolog(kb, goal)` returning (success, bindings, proof_trace)\n     - If using pyswip: wrap `PrologEngine.query()` with exception handling for undefined predicates\n  * On proof failure at subgoal `pred(arg1, ..., argN)`:\n    - Convert to natural language question: template_subgoal_to_question(pred, args, story)\n    - Query LLM: \"Considering the story, [question]? Story: {story}\\n\\nAnswer: [yes/no/unknown]. Confidence: [1-10]\" (per mechanism)\n    - Parse confidence (per Phase 2 choice)\n    - If confidence >= threshold (0.7), assert dynamic clause: `pred(arg1, ..., argN) :- confidence(0.CONF).`\n    - Resume proof search with new clause asserted\n  * Log every bridge fact: {subgoal, answer, confidence, document_span_cited}\n- Stage 3: Proof completion & trace graph construction\n  * Output proof trace as DAG: nodes={subgoals}, edges={clause applications}, labels={source, confidence}\n- Metric: accuracy, extraction precision/recall, hallucination_rate, bridge_query_count, avg_confidence, avg_queries_per_proof\n\n# PHASE 4: UNIFIED HALLUCINATION MEASUREMENT PROTOCOL\n\n1. For each method and each example:\n   - Extract all factual claims generated/asserted by the method\n   - For CoT: parse reasoning text for atomic propositions\n   - For extraction methods: use extracted/composed triples\n   - For demand-driven: use extracted + bridge facts\n\n2. Hallucination classification (binary for each claim):\n   - In GOLD_TRIPLES: VERIFIED (not hallucination)\n   - Not in GOLD_TRIPLES BUT common sense (e.g., \"if parent then ancestor\"): INFERRED_VALID (not hallucination)\n   - Not in GOLD_TRIPLES AND not verifiable: HALLUCINATION\n   - Use conservative criteria: if in doubt, mark as hallucination\n\n3. Compute hallucination_rate = (hallucinated_claims / total_claims) for each method\n   - Report 95% Wilson CI\n\n# PHASE 5: EVALUATION METRICS & STATISTICAL INFERENCE\n\n1. Per example, per method, compute:\n   - accuracy: 1 if answer matches gold_answer, 0 otherwise\n   - extraction_precision: |extracted_triples ∩ GOLD_TRIPLES| / |extracted_triples|\n   - extraction_recall: |extracted_triples ∩ GOLD_TRIPLES| / |GOLD_TRIPLES|\n   - hallucination_rate: hallucinated_claims / total_claims\n   - query_count: number of LLM queries (bridge queries for demand-driven; entity queries for entity-centric)\n   - confidence_values: list of [subgoal, confidence] for each bridge fact (demand-driven only)\n   - proof_trace: JSON DAG representation (all methods)\n   - cost_usd: accumulated API cost\n\n2. Aggregate per method across all examples:\n   - accuracy_mean, accuracy_std, accuracy_ci_95_wilson\n   - extraction_precision_ci_95_wilson, extraction_recall_ci_95_wilson\n   - hallucination_rate_ci_95_wilson\n   - query_count_mean, query_count_std\n\n3. Stratified analysis by reasoning depth (2-hop, 3-hop, 4-hop, 5+):\n   - For each depth tier, repeat metrics above\n   - Purpose: test hypothesis that demand-driven advantage grows with depth\n\n4. Statistical significance tests:\n   - McNemar test: demand-driven vs. CoT on accuracy (paired)\n   - McNemar test: demand-driven vs. Upfront+Composition on accuracy\n   - Report p-values, effect sizes\n\n5. Cross-domain validation:\n   - Report accuracy separately for CLUTRR, FOLIO, RuleTaker\n   - Compute domain-specific confidence intervals\n\n# PHASE 6: COST TRACKING\n- Maintain running total of LLM API cost\n- After each LLM call: log cost_usd and cumulative_cost\n- HARD CONSTRAINT: stop execution if cumulative_cost >= $8.00 (leave $2 buffer)\n- Report final cumulative_cost and per-method cost breakdown in method_out.json\n\n# PHASE 7: OUTPUT ASSEMBLY (method_out.json)\n{\n  \"experiment_id\": \"iter2_demand_driven_neuro_symbolic\",\n  \"confidence_mechanism\": \"[choice: verbalized | temperature_consensus | logprob]\",\n  \"methods\": {\n    \"cot\": {\n      \"accuracy_mean\": float, \"accuracy_std\": float, \"accuracy_ci_95\": [lower, upper],\n      \"hallucination_rate_mean\": float, \"hallucination_rate_ci_95\": [lower, upper],\n      \"query_count_total\": int (always 1 per example for CoT),\n      \"cost_usd\": float\n    },\n    \"upfront_extraction_only\": {\n      \"accuracy_mean\": float, \"accuracy_std\": float, \"accuracy_ci_95\": [lower, upper],\n      \"extraction_precision_ci_95\": [lower, upper],\n      \"extraction_recall_ci_95\": [lower, upper],\n      \"hallucination_rate_mean\": float, \"hallucination_rate_ci_95\": [lower, upper],\n      \"query_count_total\": int (always 1 per example),\n      \"cost_usd\": float\n    },\n    \"upfront_extraction_plus_composition\": { [same as above] },\n    \"entity_centric_non_demand_driven\": { [same as above], \"avg_queries_per_example\": float },\n    \"demand_driven_proposed\": {\n      \"accuracy_mean\": float, \"accuracy_std\": float, \"accuracy_ci_95\": [lower, upper],\n      \"extraction_precision_ci_95\": [lower, upper],\n      \"extraction_recall_ci_95\": [lower, upper],\n      \"hallucination_rate_mean\": float, \"hallucination_rate_ci_95\": [lower, upper],\n      \"bridge_facts_total\": int,\n      \"avg_queries_per_proof\": float,\n      \"avg_bridge_fact_confidence\": float,\n      \"avg_queries_per_example\": float,\n      \"query_count_distribution\": {\"min\": int, \"max\": int, \"median\": int, \"mean\": float},\n      \"cost_usd\": float\n    }\n  },\n  \"stratified_by_depth\": {\n    \"2_hop\": { [same structure as methods] },\n    \"3_hop\": { [same structure as methods] },\n    \"4_hop\": { [same structure as methods] },\n    \"5_plus_hop\": { [same structure as methods] }\n  },\n  \"stratified_by_domain\": {\n    \"clutrr\": { [same structure as methods] },\n    \"folio\": { [same structure as methods] },\n    \"ruletaker_natlang\": { [same structure as methods] }\n  },\n  \"statistical_tests\": {\n    \"mcnemar_demand_vs_cot\": {\"p_value\": float, \"effect_size\": float},\n    \"mcnemar_demand_vs_upfront_composition\": {\"p_value\": float, \"effect_size\": float}\n  },\n  \"per_example_results\": [\n    {\n      \"example_id\": string,\n      \"domain\": \"clutrr | folio | ruletaker\",\n      \"depth\": int,\n      \"gold_answer\": \"yes | no | unknown\",\n      \"gold_triples\": [[subject, relation, object], ...],\n      \"methods\": {\n        \"cot\": {\n          \"answer\": \"yes | no | unknown\",\n          \"correct\": bool,\n          \"claims_made\": [[subject, relation, object, source], ...],\n          \"hallucination_count\": int,\n          \"cost_usd\": float\n        },\n        \"upfront_extraction_only\": { [same] },\n        \"upfront_extraction_plus_composition\": { [same], \"composed_triples\": [...] },\n        \"entity_centric_non_demand_driven\": { [same], \"query_count\": int },\n        \"demand_driven_proposed\": {\n          \"answer\": \"yes | no | unknown\",\n          \"correct\": bool,\n          \"extracted_triples\": [...],\n          \"bridge_facts\": [[subgoal, confidence, source], ...],\n          \"claims_made\": [[subject, relation, object, source], ...],\n          \"hallucination_count\": int,\n          \"bridge_query_count\": int,\n          \"proof_trace\": {\"nodes\": [...], \"edges\": [...], \"provenance\": [...]},\n          \"cost_usd\": float\n        }\n      }\n    },\n    ...\n  ],\n  \"summary\": {\n    \"total_examples\": int,\n    \"total_cost_usd\": float,\n    \"key_findings\": {\n      \"demand_driven_accuracy_vs_cot\": \"[+X pp | -X pp | within margin]\",\n      \"demand_driven_hallucination_vs_cot\": \"[reduction of Y%]\",\n      \"depth_trend_demand_driven\": \"[accuracy improvement with depth]\",\n      \"query_efficiency\": \"[avg queries per proof, per method]\"\n    },\n    \"hypothesis_confirmation\": {\n      \"h1_accuracy_exceeds_upfront\": bool,\n      \"h2_hallucination_30pct_lower_than_cot\": bool,\n      \"h3_100pct_auditable_traces\": bool\n    }\n  },\n  \"notes\": \"[Any implementation compromises, architectural decisions, unexpected findings]\"\n}\n\n# PHASE 8: FAILURE SCENARIOS & LOGGING\n- Log every LLM query: {method, example_id, query_text, response, confidence, cost_usd, timestamp}\n- On bridge query confidence < 0.5: log as UNCERTAIN_BRIDGE_FACT\n- On proof non-termination (>50 bridge queries): log example_id, mark as RUNAWAY_DEPTH, skip\n- On parsing failure (malformed triples, etc.): log and use graceful defaults\n- Aggregate all logs into method_out.json[\"logs\"] for post-hoc debugging",
  "fallback_plan": "FALLBACK 1: If pyswip integration fails (incompatible Python/SWI-Prolog version)\n- Use Python-only BFS backward chaining simulation (no external Prolog)\n- Maintain KB as dict of {predicate_name: [ground_facts]}\n- Implement unification and goal resolution in Python\n- Clearly document in method_out.json[\"notes\"]: \"Architecture: Python BFS simulation, not actual SWI-Prolog meta-interpreter\"\n- This is honest and still satisfies demand-driven triggering requirement\n\nFALLBACK 2: If confidence mechanism fails (no verbalization in response)\n- Fallback chain: (a) try parsing numeric confidence from response, (b) if absent, use temperature=0.7 consensus voting (query 3×), (c) if that fails, use uniform confidence=0.5 (conservative injection threshold)\n- Document fallback chain chosen and rationale\n\nFALLBACK 3: If n=200 target is infeasible (API cost or time constraint)\n- Reduce to n=100 with 50 examples per domain (CLUTRR + FOLIO/RuleTaker stratified equally)\n- Stratify remaining 100 across 2-hop, 3-hop, 4-hop as evenly as possible\n- Maintain Wilson CIs (valid for n=100, wider confidence intervals but still defensible)\n- Document reduction in method_out.json[\"notes\"]\n\nFALLBACK 4: If secondary domain unavailable (FOLIO download fails)\n- Fallback to RuleTaker NatLang variant (depth-controlled, smaller than full RuleTaker)\n- If RuleTaker also fails, use 50 additional CLUTRR examples at different depths instead\n- Document domain composition in method_out.json[\"stratified_by_domain\"]\n\nFALLBACK 5: If GOLD_TRIPLES annotation is too expensive (manual time)\n- For CLUTRR: use structure of query to infer minimum required triples (e.g., query=\"grandparent(alice, charlie)\" requires path alice->X->charlie)\n- For FOLIO: parse gold FOL annotations heuristically (extract predicate applications from premises_fol)\n- For RuleTaker: use provided rule set as ground truth for composition\n- Document heuristic approach and limitations\n\nFALLBACK 6: If McNemar test shows no statistical difference\n- Report honest finding: \"demand-driven not statistically superior on accuracy, but maintains lower hallucination rate and 100% auditability\"\n- Reframe as Pareto tradeoff (competitive accuracy + auditability + lower hallucination) rather than accuracy dominance\n- This is consistent with evolved hypothesis\n\nFALLBACK 7: If bridge query count exceeds 50 on average\n- Flag as disconfirmatory signal for core advantage\n- Analyze: is base extraction too shallow? Are failures due to missing composition rules or insufficient LLM knowledge?\n- Document in method_out.json[\"notes\"] and hypothesis_confirmation section",
  "testing_plan": "MINI VALIDATION (First 10-15 examples, ~$0.30):\n1. Load 5 CLUTRR examples manually (depth 2-3) + 5 FOLIO examples + 5 RuleTaker NatLang\n2. For each method:\n   - Step A: Run variant on single example, capture output\n   - Step B: Manually verify GOLD_TRIPLES for correctness\n   - Step C: Check extraction_precision, hallucination_count, proof_trace structure\n   - Step D: Confirm cost_usd logged correctly\n3. Verification signals:\n   - CoT: produces reasoning with identifiable factual claims\n   - Upfront Extraction: produces >=2 triples per story, no obvious parse errors\n   - Demand-Driven: issues >=1 bridge query, logs confidence, produces proof trace\n   - Entity-Centric: queries each entity, collects relations\n4. On any failure: fix implementation before scaling\n5. After 15 examples: estimate full run cost (15 × 5 methods × avg_queries), confirm <$8 remaining budget\n\nCONFIDENCE MECHANISM VALIDATION:\n1. Run 5-example confidence test: compare chosen mechanism to ground truth answer\n   - For CoT & extraction: does confidence correlate with correctness?\n   - For demand-driven: do high-confidence bridge facts have higher accuracy than low-confidence?\n2. If no correlation observed (e.g., confidence always 0.5): revise mechanism or threshold\n\nSTATISTICAL SANITY CHECKS (running):\n1. For each 50-example batch, compute interim CIs\n   - Expected: CI width shrinks as n grows (sanity check for CI implementation)\n   - If CI constant or widening: check for implementation bug\n2. Spot-check hallucination classifications on 5 random examples\n   - Manually verify: is each hallucination truly unsupported?\n\nFINAL VALIDATION (post-execution):\n1. Verify method_out.json schema compliance\n2. Confirm all CIs computed with Wilson formula (not normal approximation)\n3. Spot-check 5 proof traces: manually verify DAG structure is acyclic\n4. Confirm cost_usd totals accurately sum all LLM calls\n5. Verify per_example_results has exactly n examples\n6. Check stratified_by_depth covers observed depth distribution\n7. Confirm McNemar p-values are valid (0 <= p <= 1)"
}
```

### [15] TOOL RESULT — Write · 2026-06-20 18:50:32 UTC

```
{"type": "create", "filePath": "/ai-inventor/aii_data/runs/e9965/3_invention_loop/iter_2/gen_plan/gen_plan_experiment_1/.terminal_claude_agent_struct_out.json", "content": "{\n  \"title\": \"Demand-Driven LLM Bridge Querying: Rigorous Accuracy-Auditability Tradeoff Evaluation\",\n  \"summary\": \"Execute a comprehensive, methodologically sound evaluation addressing all reviewer critiques. Implement 5 symmetric method variants (CoT, Upfront Extraction Only, Upfront + Symmetric Composition, Entity-Centric Non-Demand-Driven, Demand-Driven) with unified hallucination measurement, genuine confidence scoring, and statistically defensible inference (n≥200, Wilson CIs, McNemar tests) on multi-domain benchmarks (CLUTRR + FOLIO/RuleTaker NatLang) stratified by reasoning depth.\",\n  \"runpod_compute_profile\": \"cpu_heavy\",\n  \"implementation_pseudocode\": \"# PHASE 1: DATA PREPARATION\\n1. Load CLUTRR from HuggingFace (tasksource/clutrr)\\n   - Target: 200-300 stratified examples across depths 2, 3, 4, 5-hop\\n   - Parse metadata_multi_hop_depth or infer from query structure\\n   - Extract: story (document), query (structured relation query), answer (boolean)\\n   - Create GOLD_TRIPLES: for each story, manually annotate all explicitly stated facts as (subject, relation, object)\\n   - Separate PROOF_PATH from BACKGROUND: only facts needed to answer query vs. irrelevant facts\\n\\n2. Load secondary domain (prioritize FOLIO, fallback RuleTaker NatLang)\\n   - FOLIO: 100-150 examples from tasksource/folio\\n     * Extract: premises (natural language), conclusion (natural language), premises_fol (gold), conclusion_fol (gold)\\n     * Create GOLD_TRIPLES by parsing the gold FOL annotations\\n   - RuleTaker NatLang: 100-150 depth-stratified examples from tasksource/ruletaker, NatLang variant only\\n     * Extract: context (rules + facts as natural language), query, answer\\n     * Create GOLD_TRIPLES via annotation or heuristic parsing\\n\\n3. Validation: Confirm GOLD_TRIPLES complete and consistent\\n   - For CLUTRR: sample 10, manually verify each triple exists in story\\n   - For FOLIO/RuleTaker: sample 10, verify triples sufficient to derive conclusion from premises\\n\\n# PHASE 2: CONFIDENCE MECHANISM SELECTION & IMPLEMENTATION\\n1. Choose confidence mechanism:\\n   Option A (Recommended): Verbalized confidence\\n     - Prompt suffix: \\\"On a scale of 1-10, how confident are you in this answer? Respond with: ANSWER: [yes/no/unknown]. CONFIDENCE: [1-10]\\\"\\n     - Parse confidence from response as float(conf) / 10.0\\n   \\n   Option B: Temperature=0.7 consensus voting\\n     - Query LLM 3 times with temperature=0.7 on same question + context\\n     - Confidence = (count of majority response) / 3\\n     - Majority threshold: 2/3 required to inject bridge fact\\n   \\n   Option C: Log-probability (if OpenRouter API supports)\\n     - Request API to return logprobs for answer tokens\\n     - Confidence = exp(mean_logprob) / (1 + exp(mean_logprob))\\n   \\n2. Document choice with justification in method_out.json under \\\"confidence_mechanism\\\"\\n3. Test on 5 CLUTRR examples; confirm confidence values in [0, 1] and correlation with correctness\\n\\n# PHASE 3: BASELINE IMPLEMENTATION (Fair Symmetric Variants)\\n\\n## Variant 1: Pure CoT (Large Language Model Chain-of-Thought)\\n- Input: full story + query\\n- Prompt: \\\"Answer this question using step-by-step reasoning. Question: {query}\\\\nStory: {story}\\\\n\\\\nAnswer: [yes/no/unknown]. Explanation: [reasoning]\\\"\\n- Extract answer from response (match \\\"yes\\\", \\\"no\\\", \\\"unknown\\\")\\n- Extract all factual claims from reasoning text as (subject, relation, object) triples\\n- Hallucination check: compare each triple against GOLD_TRIPLES\\n  * If triple not in GOLD_TRIPLES AND not verifiable as common sense: hallucination=True\\n- Metric: accuracy, hallucination_rate, token_count\\n\\n## Variant 2: Upfront Extraction Only (No Composition)\\n- Stage 1: Extract atomic facts from story\\n  * Prompt: \\\"Extract all explicit facts from this story as (subject, relation, object) triples. Story: {story}\\\\n\\\\nFacts: [one per line]\\\"\\n  * Parse response as triples\\n  * Hallucination check: compare vs GOLD_TRIPLES (same protocol as CoT)\\n- Stage 2: Backward chaining search\\n  * Prolog KB: assert each extracted triple as fact\\n  * Query: call Prolog with query; return success/failure\\n  * NO composition rules applied\\n- Metric: accuracy, extraction precision/recall vs GOLD_TRIPLES, hallucination_rate\\n\\n## Variant 3: Upfront Extraction + Symmetric Composition\\n- Stage 1: Extract atomic facts (identical to Variant 2)\\n- Stage 2: Apply SYMMETRIC composition rules\\n  * Rules: if parent(X,Y) and parent(Y,Z) then grandparent(X,Z); if spouse(X,Y) then spouse(Y,X); etc.\\n  * Compile rules from CLUTRR/FOLIO domain model (kinship for CLUTRR, FOL structure for FOLIO)\\n  * Assert composed facts into Prolog KB\\n- Stage 3: Backward chaining search (identical to Variant 2)\\n- Metric: accuracy, extraction precision/recall, hallucination_rate\\n\\n## Variant 4: Entity-Centric Non-Demand-Driven Baseline\\n- Identify all entities in story (persons, places, organizations)\\n- For each entity E, query LLM: \\\"Based on the story, what are all relations involving {E}? List as (relation, other_entity) pairs. Story: {story}\\\"\\n- Collect all asserted relations\\n- Apply symmetric composition (identical to Variant 3)\\n- Backward chaining search\\n- Purpose: control for specificity of targeted queries WITHOUT demand-driven triggering\\n- Metric: accuracy, extraction precision/recall, hallucination_rate, query_count\\n\\n## Variant 5: Demand-Driven (Proposed Method)\\n- Stage 1: Extract base facts (identical to Variant 2)\\n- Stage 2: Proof-failure-triggered bridge queries\\n  * Implement proof engine: Python BFS/DFS backward chaining OR pyswip meta-interpreter\\n     - If using Python: implement `query_prolog(kb, goal)` returning (success, bindings, proof_trace)\\n     - If using pyswip: wrap `PrologEngine.query()` with exception handling for undefined predicates\\n  * On proof failure at subgoal `pred(arg1, ..., argN)`:\\n    - Convert to natural language question: template_subgoal_to_question(pred, args, story)\\n    - Query LLM: \\\"Considering the story, [question]? Story: {story}\\\\n\\\\nAnswer: [yes/no/unknown]. Confidence: [1-10]\\\" (per mechanism)\\n    - Parse confidence (per Phase 2 choice)\\n    - If confidence >= threshold (0.7), assert dynamic clause: `pred(arg1, ..., argN) :- confidence(0.CONF).`\\n    - Resume proof search with new clause asserted\\n  * Log every bridge fact: {subgoal, answer, confidence, document_span_cited}\\n- Stage 3: Proof completion & trace graph construction\\n  * Output proof trace as DAG: nodes={subgoals}, edges={clause applications}, labels={source, confidence}\\n- Metric: accuracy, extraction precision/recall, hallucination_rate, bridge_query_count, avg_confidence, avg_queries_per_proof\\n\\n# PHASE 4: UNIFIED HALLUCINATION MEASUREMENT PROTOCOL\\n\\n1. For each method and each example:\\n   - Extract all factual claims generated/asserted by the method\\n   - For CoT: parse reasoning text for atomic propositions\\n   - For extraction methods: use extracted/composed triples\\n   - For demand-driven: use extracted + bridge facts\\n\\n2. Hallucination classification (binary for each claim):\\n   - In GOLD_TRIPLES: VERIFIED (not hallucination)\\n   - Not in GOLD_TRIPLES BUT common sense (e.g., \\\"if parent then ancestor\\\"): INFERRED_VALID (not hallucination)\\n   - Not in GOLD_TRIPLES AND not verifiable: HALLUCINATION\\n   - Use conservative criteria: if in doubt, mark as hallucination\\n\\n3. Compute hallucination_rate = (hallucinated_claims / total_claims) for each method\\n   - Report 95% Wilson CI\\n\\n# PHASE 5: EVALUATION METRICS & STATISTICAL INFERENCE\\n\\n1. Per example, per method, compute:\\n   - accuracy: 1 if answer matches gold_answer, 0 otherwise\\n   - extraction_precision: |extracted_triples ∩ GOLD_TRIPLES| / |extracted_triples|\\n   - extraction_recall: |extracted_triples ∩ GOLD_TRIPLES| / |GOLD_TRIPLES|\\n   - hallucination_rate: hallucinated_claims / total_claims\\n   - query_count: number of LLM queries (bridge queries for demand-driven; entity queries for entity-centric)\\n   - confidence_values: list of [subgoal, confidence] for each bridge fact (demand-driven only)\\n   - proof_trace: JSON DAG representation (all methods)\\n   - cost_usd: accumulated API cost\\n\\n2. Aggregate per method across all examples:\\n   - accuracy_mean, accuracy_std, accuracy_ci_95_wilson\\n   - extraction_precision_ci_95_wilson, extraction_recall_ci_95_wilson\\n   - hallucination_rate_ci_95_wilson\\n   - query_count_mean, query_count_std\\n\\n3. Stratified analysis by reasoning depth (2-hop, 3-hop, 4-hop, 5+):\\n   - For each depth tier, repeat metrics above\\n   - Purpose: test hypothesis that demand-driven advantage grows with depth\\n\\n4. Statistical significance tests:\\n   - McNemar test: demand-driven vs. CoT on accuracy (paired)\\n   - McNemar test: demand-driven vs. Upfront+Composition on accuracy\\n   - Report p-values, effect sizes\\n\\n5. Cross-domain validation:\\n   - Report accuracy separately for CLUTRR, FOLIO, RuleTaker\\n   - Compute domain-specific confidence intervals\\n\\n# PHASE 6: COST TRACKING\\n- Maintain running total of LLM API cost\\n- After each LLM call: log cost_usd and cumulative_cost\\n- HARD CONSTRAINT: stop execution if cumulative_cost >= $8.00 (leave $2 buffer)\\n- Report final cumulative_cost and per-method cost breakdown in method_out.json\\n\\n# PHASE 7: OUTPUT ASSEMBLY (method_out.json)\\n{\\n  \\\"experiment_id\\\": \\\"iter2_demand_driven_neuro_symbolic\\\",\\n  \\\"confidence_mechanism\\\": \\\"[choice: verbalized | temperature_consensus | logprob]\\\",\\n  \\\"methods\\\": {\\n    \\\"cot\\\": {\\n      \\\"accuracy_mean\\\": float, \\\"accuracy_std\\\": float, \\\"accuracy_ci_95\\\": [lower, upper],\\n      \\\"hallucination_rate_mean\\\": float, \\\"hallucination_rate_ci_95\\\": [lower, upper],\\n      \\\"query_count_total\\\": int (always 1 per example for CoT),\\n      \\\"cost_usd\\\": float\\n    },\\n    \\\"upfront_extraction_only\\\": {\\n      \\\"accuracy_mean\\\": float, \\\"accuracy_std\\\": float, \\\"accuracy_ci_95\\\": [lower, upper],\\n      \\\"extraction_precision_ci_95\\\": [lower, upper],\\n      \\\"extraction_recall_ci_95\\\": [lower, upper],\\n      \\\"hallucination_rate_mean\\\": float, \\\"hallucination_rate_ci_95\\\": [lower, upper],\\n      \\\"query_count_total\\\": int (always 1 per example),\\n      \\\"cost_usd\\\": float\\n    },\\n    \\\"upfront_extraction_plus_composition\\\": { [same as above] },\\n    \\\"entity_centric_non_demand_driven\\\": { [same as above], \\\"avg_queries_per_example\\\": float },\\n    \\\"demand_driven_proposed\\\": {\\n      \\\"accuracy_mean\\\": float, \\\"accuracy_std\\\": float, \\\"accuracy_ci_95\\\": [lower, upper],\\n      \\\"extraction_precision_ci_95\\\": [lower, upper],\\n      \\\"extraction_recall_ci_95\\\": [lower, upper],\\n      \\\"hallucination_rate_mean\\\": float, \\\"hallucination_rate_ci_95\\\": [lower, upper],\\n      \\\"bridge_facts_total\\\": int,\\n      \\\"avg_queries_per_proof\\\": float,\\n      \\\"avg_bridge_fact_confidence\\\": float,\\n      \\\"avg_queries_per_example\\\": float,\\n      \\\"query_count_distribution\\\": {\\\"min\\\": int, \\\"max\\\": int, \\\"median\\\": int, \\\"mean\\\": float},\\n      \\\"cost_usd\\\": float\\n    }\\n  },\\n  \\\"stratified_by_depth\\\": {\\n    \\\"2_hop\\\": { [same structure as methods] },\\n    \\\"3_hop\\\": { [same structure as methods] },\\n    \\\"4_hop\\\": { [same structure as methods] },\\n    \\\"5_plus_hop\\\": { [same structure as methods] }\\n  },\\n  \\\"stratified_by_domain\\\": {\\n    \\\"clutrr\\\": { [same structure as methods] },\\n    \\\"folio\\\": { [same structure as methods] },\\n    \\\"ruletaker_natlang\\\": { [same structure as methods] }\\n  },\\n  \\\"statistical_tests\\\": {\\n    \\\"mcnemar_demand_vs_cot\\\": {\\\"p_value\\\": float, \\\"effect_size\\\": float},\\n    \\\"mcnemar_demand_vs_upfront_composition\\\": {\\\"p_value\\\": float, \\\"effect_size\\\": float}\\n  },\\n  \\\"per_example_results\\\": [\\n    {\\n      \\\"example_id\\\": string,\\n      \\\"domain\\\": \\\"clutrr | folio | ruletaker\\\",\\n      \\\"depth\\\": int,\\n      \\\"gold_answer\\\": \\\"yes | no | unknown\\\",\\n      \\\"gold_triples\\\": [[subject, relation, object], ...],\\n      \\\"methods\\\": {\\n        \\\"cot\\\": {\\n          \\\"answer\\\": \\\"yes | no | unknown\\\",\\n          \\\"correct\\\": bool,\\n          \\\"claims_made\\\": [[subject, relation, object, source], ...],\\n          \\\"hallucination_count\\\": int,\\n          \\\"cost_usd\\\": float\\n        },\\n        \\\"upfront_extraction_only\\\": { [same] },\\n        \\\"upfront_extraction_plus_composition\\\": { [same], \\\"composed_triples\\\": [...] },\\n        \\\"entity_centric_non_demand_driven\\\": { [same], \\\"query_count\\\": int },\\n        \\\"demand_driven_proposed\\\": {\\n          \\\"answer\\\": \\\"yes | no | unknown\\\",\\n          \\\"correct\\\": bool,\\n          \\\"extracted_triples\\\": [...],\\n          \\\"bridge_facts\\\": [[subgoal, confidence, source], ...],\\n          \\\"claims_made\\\": [[subject, relation, object, source], ...],\\n          \\\"hallucination_count\\\": int,\\n          \\\"bridge_query_count\\\": int,\\n          \\\"proof_trace\\\": {\\\"nodes\\\": [...], \\\"edges\\\": [...], \\\"provenance\\\": [...]},\\n          \\\"cost_usd\\\": float\\n        }\\n      }\\n    },\\n    ...\\n  ],\\n  \\\"summary\\\": {\\n    \\\"total_examples\\\": int,\\n    \\\"total_cost_usd\\\": float,\\n    \\\"key_findings\\\": {\\n      \\\"demand_driven_accuracy_vs_cot\\\": \\\"[+X pp | -X pp | within margin]\\\",\\n      \\\"demand_driven_hallucination_vs_cot\\\": \\\"[reduction of Y%]\\\",\\n      \\\"depth_trend_demand_driven\\\": \\\"[accuracy improvement with depth]\\\",\\n      \\\"query_efficiency\\\": \\\"[avg queries per proof, per method]\\\"\\n    },\\n    \\\"hypothesis_confirmation\\\": {\\n      \\\"h1_accuracy_exceeds_upfront\\\": bool,\\n      \\\"h2_hallucination_30pct_lower_than_cot\\\": bool,\\n      \\\"h3_100pct_auditable_traces\\\": bool\\n    }\\n  },\\n  \\\"notes\\\": \\\"[Any implementation compromises, architectural decisions, unexpected findings]\\\"\\n}\\n\\n# PHASE 8: FAILURE SCENARIOS & LOGGING\\n- Log every LLM query: {method, example_id, query_text, response, confidence, cost_usd, timestamp}\\n- On bridge query confidence < 0.5: log as UNCERTAIN_BRIDGE_FACT\\n- On proof non-termination (>50 bridge queries): log example_id, mark as RUNAWAY_DEPTH, skip\\n- On parsing failure (malformed triples, etc.): log and use graceful defaults\\n- Aggregate all logs into method_out.json[\\\"logs\\\"] for post-hoc debugging\",\n  \"fallback_plan\": \"FALLBACK 1: If pyswip integration fails (incompatible Python/SWI-Prolog version)\\n- Use Python-only BFS backward chaining simulation (no external Prolog)\\n- Maintain KB as dict of {predicate_name: [ground_facts]}\\n- Implement unification and goal resolution in Python\\n- Clearly document in method_out.json[\\\"notes\\\"]: \\\"Architecture: Python BFS simulation, not actual SWI-Prolog meta-interpreter\\\"\\n- This is honest and still satisfies demand-driven triggering requirement\\n\\nFALLBACK 2: If confidence mechanism fails (no verbalization in response)\\n- Fallback chain: (a) try parsing numeric confidence from response, (b) if absent, use temperature=0.7 consensus voting (query 3×), (c) if that fails, use uniform confidence=0.5 (conservative injection threshold)\\n- Document fallback chain chosen and rationale\\n\\nFALLBACK 3: If n=200 target is infeasible (API cost or time constraint)\\n- Reduce to n=100 with 50 examples per domain (CLUTRR + FOLIO/RuleTaker stratified equally)\\n- Stratify remaining 100 across 2-hop, 3-hop, 4-hop as evenly as possible\\n- Maintain Wilson CIs (valid for n=100, wider confidence intervals but still defensible)\\n- Document reduction in method_out.json[\\\"notes\\\"]\\n\\nFALLBACK 4: If secondary domain unavailable (FOLIO download fails)\\n- Fallback to RuleTaker NatLang variant (depth-controlled, smaller than full RuleTaker)\\n- If RuleTaker also fails, use 50 additional CLUTRR examples at different depths instead\\n- Document domain composition in method_out.json[\\\"stratified_by_domain\\\"]\\n\\nFALLBACK 5: If GOLD_TRIPLES annotation is too expensive (manual time)\\n- For CLUTRR: use structure of query to infer minimum required triples (e.g., query=\\\"grandparent(alice, charlie)\\\" requires path alice->X->charlie)\\n- For FOLIO: parse gold FOL annotations heuristically (extract predicate applications from premises_fol)\\n- For RuleTaker: use provided rule set as ground truth for composition\\n- Document heuristic approach and limitations\\n\\nFALLBACK 6: If McNemar test shows no statistical difference\\n- Report honest finding: \\\"demand-driven not statistically superior on accuracy, but maintains lower hallucination rate and 100% auditability\\\"\\n- Reframe as Pareto tradeoff (competitive accuracy + auditability + lower hallucination) rather than accuracy dominance\\n- This is consistent with evolved hypothesis\\n\\nFALLBACK 7: If bridge query count exceeds 50 on average\\n- Flag as disconfirmatory signal for core advantage\\n- Analyze: is base extraction too shallow? Are failures due to missing composition rules or insufficient LLM knowledge?\\n- Document in method_out.json[\\\"notes\\\"] and hypothesis_confirmation section\",\n  \"testing_plan\": \"MINI VALIDATION (First 10-15 examples, ~$0.30):\\n1. Load 5 CLUTRR examples manually (depth 2-3) + 5 FOLIO examples + 5 RuleTaker NatLang\\n2. For each method:\\n   - Step A: Run variant on single example, capture output\\n   - Step B: Manually verify GOLD_TRIPLES for correctness\\n   - Step C: Check extraction_precision, hallucination_count, proof_trace structure\\n   - Step D: Confirm cost_usd logged correctly\\n3. Verification signals:\\n   - CoT: produces reasoning with identifiable factual claims\\n   - Upfront Extraction: produces >=2 triples per story, no obvious parse errors\\n   - Demand-Driven: issues >=1 bridge query, logs confidence, produces proof trace\\n   - Entity-Centric: queries each entity, collects relations\\n4. On any failure: fix implementation before scaling\\n5. After 15 examples: estimate full run cost (15 × 5 methods × avg_queries), confirm <$8 remaining budget\\n\\nCONFIDENCE MECHANISM VALIDATION:\\n1. Run 5-example confidence test: compare chosen mechanism to ground truth answer\\n   - For CoT & extraction: does confidence correlate with correctness?\\n   - For demand-driven: do high-confidence bridge facts have higher accuracy than low-confidence?\\n2. If no correlation observed (e.g., confidence always 0.5): revise mechanism or threshold\\n\\nSTATISTICAL SANITY CHECKS (running):\\n1. For each 50-example batch, compute interim CIs\\n   - Expected: CI width shrinks as n grows (sanity check for CI implementation)\\n   - If CI constant or widening: check for implementation bug\\n2. Spot-check hallucination classifications on 5 random examples\\n   - Manually verify: is each hallucination truly unsupported?\\n\\nFINAL VALIDATION (post-execution):\\n1. Verify method_out.json schema compliance\\n2. Confirm all CIs computed with Wilson formula (not normal approximation)\\n3. Spot-check 5 proof traces: manually verify DAG structure is acyclic\\n4. Confirm cost_usd totals accurately sum all LLM calls\\n5. Verify per_example_results has exactly n examples\\n6. Check stratified_by_depth covers observed depth distribution\\n7. Confirm McNemar p-values are valid (0 <= p <= 1)\"\n}\n", "structuredPatch": [], "originalFile": null, "userModified": false}
```

### [16] ASSISTANT · 2026-06-20 18:50:50 UTC

```
Perfect. I've written a detailed, actionable plan for the experiment executor. Let me verify the output file is correctly formatted:
```

### [17] TOOL CALL — Read · 2026-06-20 18:50:50 UTC

```
/ai-inventor/aii_data/runs/e9965/3_invention_loop/iter_2/gen_plan/gen_plan_experiment_1/.terminal_claude_agent_struct_out.json
```

### [18] TOOL RESULT — Read · 2026-06-20 18:50:50 UTC

```
{"type": "text", "file": {"filePath": "/ai-inventor/aii_data/runs/e9965/3_invention_loop/iter_2/gen_plan/gen_plan_experiment_1/.terminal_claude_agent_struct_out.json", "content": "{\n  \"title\": \"Demand-Driven LLM Bridge Querying: Rigorous Accuracy-Auditability Tradeoff Evaluation\",\n  \"summary\": \"Execute a comprehensive, methodologically sound evaluation addressing all reviewer critiques. Implement 5 symmetric method variants (CoT, Upfront Extraction Only, Upfront + Symmetric Composition, Entity-Centric Non-Demand-Driven, Demand-Driven) with unified hallucination measurement, genuine confidence scoring, and statistically defensible inference (n≥200, Wilson CIs, McNemar tests) on multi-domain benchmarks (CLUTRR + FOLIO/RuleTaker NatLang) stratified by reasoning depth.\",\n  \"runpod_compute_profile\": \"cpu_heavy\",\n  \"implementation_pseudocode\": \"# PHASE 1: DATA PREPARATION\\n1. Load CLUTRR from HuggingFace (tasksource/clutrr)\\n   - Target: 200-300 stratified examples across depths 2, 3, 4, 5-hop\\n   - Parse metadata_multi_hop_depth or infer from query structure\\n   - Extract: story (document), query (structured relation query), answer (boolean)\\n   - Create GOLD_TRIPLES: for each story, manually annotate all explicitly stated facts as (subject, relation, object)\\n   - Separate PROOF_PATH from BACKGROUND: only facts needed to answer query vs. irrelevant facts\\n\\n2. Load secondary domain (prioritize FOLIO, fallback RuleTaker NatLang)\\n   - FOLIO: 100-150 examples from tasksource/folio\\n     * Extract: premises (natural language), conclusion (natural language), premises_fol (gold), conclusion_fol (gold)\\n     * Create GOLD_TRIPLES by parsing the gold FOL annotations\\n   - RuleTaker NatLang: 100-150 depth-stratified examples from tasksource/ruletaker, NatLang variant only\\n     * Extract: context (rules + facts as natural language), query, answer\\n     * Create GOLD_TRIPLES via annotation or heuristic parsing\\n\\n3. Validation: Confirm GOLD_TRIPLES complete and consistent\\n   - For CLUTRR: sample 10, manually verify each triple exists in story\\n   - For FOLIO/RuleTaker: sample 10, verify triples sufficient to derive conclusion from premises\\n\\n# PHASE 2: CONFIDENCE MECHANISM SELECTION & IMPLEMENTATION\\n1. Choose confidence mechanism:\\n   Option A (Recommended): Verbalized confidence\\n     - Prompt suffix: \\\"On a scale of 1-10, how confident are you in this answer? Respond with: ANSWER: [yes/no/unknown]. CONFIDENCE: [1-10]\\\"\\n     - Parse confidence from response as float(conf) / 10.0\\n   \\n   Option B: Temperature=0.7 consensus voting\\n     - Query LLM 3 times with temperature=0.7 on same question + context\\n     - Confidence = (count of majority response) / 3\\n     - Majority threshold: 2/3 required to inject bridge fact\\n   \\n   Option C: Log-probability (if OpenRouter API supports)\\n     - Request API to return logprobs for answer tokens\\n     - Confidence = exp(mean_logprob) / (1 + exp(mean_logprob))\\n   \\n2. Document choice with justification in method_out.json under \\\"confidence_mechanism\\\"\\n3. Test on 5 CLUTRR examples; confirm confidence values in [0, 1] and correlation with correctness\\n\\n# PHASE 3: BASELINE IMPLEMENTATION (Fair Symmetric Variants)\\n\\n## Variant 1: Pure CoT (Large Language Model Chain-of-Thought)\\n- Input: full story + query\\n- Prompt: \\\"Answer this question using step-by-step reasoning. Question: {query}\\\\nStory: {story}\\\\n\\\\nAnswer: [yes/no/unknown]. Explanation: [reasoning]\\\"\\n- Extract answer from response (match \\\"yes\\\", \\\"no\\\", \\\"unknown\\\")\\n- Extract all factual claims from reasoning text as (subject, relation, object) triples\\n- Hallucination check: compare each triple against GOLD_TRIPLES\\n  * If triple not in GOLD_TRIPLES AND not verifiable as common sense: hallucination=True\\n- Metric: accuracy, hallucination_rate, token_count\\n\\n## Variant 2: Upfront Extraction Only (No Composition)\\n- Stage 1: Extract atomic facts from story\\n  * Prompt: \\\"Extract all explicit facts from this story as (subject, relation, object) triples. Story: {story}\\\\n\\\\nFacts: [one per line]\\\"\\n  * Parse response as triples\\n  * Hallucination check: compare vs GOLD_TRIPLES (same protocol as CoT)\\n- Stage 2: Backward chaining search\\n  * Prolog KB: assert each extracted triple as fact\\n  * Query: call Prolog with query; return success/failure\\n  * NO composition rules applied\\n- Metric: accuracy, extraction precision/recall vs GOLD_TRIPLES, hallucination_rate\\n\\n## Variant 3: Upfront Extraction + Symmetric Composition\\n- Stage 1: Extract atomic facts (identical to Variant 2)\\n- Stage 2: Apply SYMMETRIC composition rules\\n  * Rules: if parent(X,Y) and parent(Y,Z) then grandparent(X,Z); if spouse(X,Y) then spouse(Y,X); etc.\\n  * Compile rules from CLUTRR/FOLIO domain model (kinship for CLUTRR, FOL structure for FOLIO)\\n  * Assert composed facts into Prolog KB\\n- Stage 3: Backward chaining search (identical to Variant 2)\\n- Metric: accuracy, extraction precision/recall, hallucination_rate\\n\\n## Variant 4: Entity-Centric Non-Demand-Driven Baseline\\n- Identify all entities in story (persons, places, organizations)\\n- For each entity E, query LLM: \\\"Based on the story, what are all relations involving {E}? List as (relation, other_entity) pairs. Story: {story}\\\"\\n- Collect all asserted relations\\n- Apply symmetric composition (identical to Variant 3)\\n- Backward chaining search\\n- Purpose: control for specificity of targeted queries WITHOUT demand-driven triggering\\n- Metric: accuracy, extraction precision/recall, hallucination_rate, query_count\\n\\n## Variant 5: Demand-Driven (Proposed Method)\\n- Stage 1: Extract base facts (identical to Variant 2)\\n- Stage 2: Proof-failure-triggered bridge queries\\n  * Implement proof engine: Python BFS/DFS backward chaining OR pyswip meta-interpreter\\n     - If using Python: implement `query_prolog(kb, goal)` returning (success, bindings, proof_trace)\\n     - If using pyswip: wrap `PrologEngine.query()` with exception handling for undefined predicates\\n  * On proof failure at subgoal `pred(arg1, ..., argN)`:\\n    - Convert to natural language question: template_subgoal_to_question(pred, args, story)\\n    - Query LLM: \\\"Considering the story, [question]? Story: {story}\\\\n\\\\nAnswer: [yes/no/unknown]. Confidence: [1-10]\\\" (per mechanism)\\n    - Parse confidence (per Phase 2 choice)\\n    - If confidence >= threshold (0.7), assert dynamic clause: `pred(arg1, ..., argN) :- confidence(0.CONF).`\\n    - Resume proof search with new clause asserted\\n  * Log every bridge fact: {subgoal, answer, confidence, document_span_cited}\\n- Stage 3: Proof completion & trace graph construction\\n  * Output proof trace as DAG: nodes={subgoals}, edges={clause applications}, labels={source, confidence}\\n- Metric: accuracy, extraction precision/recall, hallucination_rate, bridge_query_count, avg_confidence, avg_queries_per_proof\\n\\n# PHASE 4: UNIFIED HALLUCINATION MEASUREMENT PROTOCOL\\n\\n1. For each method and each example:\\n   - Extract all factual claims generated/asserted by the method\\n   - For CoT: parse reasoning text for atomic propositions\\n   - For extraction methods: use extracted/composed triples\\n   - For demand-driven: use extracted + bridge facts\\n\\n2. Hallucination classification (binary for each claim):\\n   - In GOLD_TRIPLES: VERIFIED (not hallucination)\\n   - Not in GOLD_TRIPLES BUT common sense (e.g., \\\"if parent then ancestor\\\"): INFERRED_VALID (not hallucination)\\n   - Not in GOLD_TRIPLES AND not verifiable: HALLUCINATION\\n   - Use conservative criteria: if in doubt, mark as hallucination\\n\\n3. Compute hallucination_rate = (hallucinated_claims / total_claims) for each method\\n   - Report 95% Wilson CI\\n\\n# PHASE 5: EVALUATION METRICS & STATISTICAL INFERENCE\\n\\n1. Per example, per method, compute:\\n   - accuracy: 1 if answer matches gold_answer, 0 otherwise\\n   - extraction_precision: |extracted_triples ∩ GOLD_TRIPLES| / |extracted_triples|\\n   - extraction_recall: |extracted_triples ∩ GOLD_TRIPLES| / |GOLD_TRIPLES|\\n   - hallucination_rate: hallucinated_claims / total_claims\\n   - query_count: number of LLM queries (bridge queries for demand-driven; entity queries for entity-centric)\\n   - confidence_values: list of [subgoal, confidence] for each bridge fact (demand-driven only)\\n   - proof_trace: JSON DAG representation (all methods)\\n   - cost_usd: accumulated API cost\\n\\n2. Aggregate per method across all examples:\\n   - accuracy_mean, accuracy_std, accuracy_ci_95_wilson\\n   - extraction_precision_ci_95_wilson, extraction_recall_ci_95_wilson\\n   - hallucination_rate_ci_95_wilson\\n   - query_count_mean, query_count_std\\n\\n3. Stratified analysis by reasoning depth (2-hop, 3-hop, 4-hop, 5+):\\n   - For each depth tier, repeat metrics above\\n   - Purpose: test hypothesis that demand-driven advantage grows with depth\\n\\n4. Statistical significance tests:\\n   - McNemar test: demand-driven vs. CoT on accuracy (paired)\\n   - McNemar test: demand-driven vs. Upfront+Composition on accuracy\\n   - Report p-values, effect sizes\\n\\n5. Cross-domain validation:\\n   - Report accuracy separately for CLUTRR, FOLIO, RuleTaker\\n   - Compute domain-specific confidence intervals\\n\\n# PHASE 6: COST TRACKING\\n- Maintain running total of LLM API cost\\n- After each LLM call: log cost_usd and cumulative_cost\\n- HARD CONSTRAINT: stop execution if cumulative_cost >= $8.00 (leave $2 buffer)\\n- Report final cumulative_cost and per-method cost breakdown in method_out.json\\n\\n# PHASE 7: OUTPUT ASSEMBLY (method_out.json)\\n{\\n  \\\"experiment_id\\\": \\\"iter2_demand_driven_neuro_symbolic\\\",\\n  \\\"confidence_mechanism\\\": \\\"[choice: verbalized | temperature_consensus | logprob]\\\",\\n  \\\"methods\\\": {\\n    \\\"cot\\\": {\\n      \\\"accuracy_mean\\\": float, \\\"accuracy_std\\\": float, \\\"accuracy_ci_95\\\": [lower, upper],\\n      \\\"hallucination_rate_mean\\\": float, \\\"hallucination_rate_ci_95\\\": [lower, upper],\\n      \\\"query_count_total\\\": int (always 1 per example for CoT),\\n      \\\"cost_usd\\\": float\\n    },\\n    \\\"upfront_extraction_only\\\": {\\n      \\\"accuracy_mean\\\": float, \\\"accuracy_std\\\": float, \\\"accuracy_ci_95\\\": [lower, upper],\\n      \\\"extraction_precision_ci_95\\\": [lower, upper],\\n      \\\"extraction_recall_ci_95\\\": [lower, upper],\\n      \\\"hallucination_rate_mean\\\": float, \\\"hallucination_rate_ci_95\\\": [lower, upper],\\n      \\\"query_count_total\\\": int (always 1 per example),\\n      \\\"cost_usd\\\": float\\n    },\\n    \\\"upfront_extraction_plus_composition\\\": { [same as above] },\\n    \\\"entity_centric_non_demand_driven\\\": { [same as above], \\\"avg_queries_per_example\\\": float },\\n    \\\"demand_driven_proposed\\\": {\\n      \\\"accuracy_mean\\\": float, \\\"accuracy_std\\\": float, \\\"accuracy_ci_95\\\": [lower, upper],\\n      \\\"extraction_precision_ci_95\\\": [lower, upper],\\n      \\\"extraction_recall_ci_95\\\": [lower, upper],\\n      \\\"hallucination_rate_mean\\\": float, \\\"hallucination_rate_ci_95\\\": [lower, upper],\\n      \\\"bridge_facts_total\\\": int,\\n      \\\"avg_queries_per_proof\\\": float,\\n      \\\"avg_bridge_fact_confidence\\\": float,\\n      \\\"avg_queries_per_example\\\": float,\\n      \\\"query_count_distribution\\\": {\\\"min\\\": int, \\\"max\\\": int, \\\"median\\\": int, \\\"mean\\\": float},\\n      \\\"cost_usd\\\": float\\n    }\\n  },\\n  \\\"stratified_by_depth\\\": {\\n    \\\"2_hop\\\": { [same structure as methods] },\\n    \\\"3_hop\\\": { [same structure as methods] },\\n    \\\"4_hop\\\": { [same structure as methods] },\\n    \\\"5_plus_hop\\\": { [same structure as methods] }\\n  },\\n  \\\"stratified_by_domain\\\": {\\n    \\\"clutrr\\\": { [same structure as methods] },\\n    \\\"folio\\\": { [same structure as methods] },\\n    \\\"ruletaker_natlang\\\": { [same structure as methods] }\\n  },\\n  \\\"statistical_tests\\\": {\\n    \\\"mcnemar_demand_vs_cot\\\": {\\\"p_value\\\": float, \\\"effect_size\\\": float},\\n    \\\"mcnemar_demand_vs_upfront_composition\\\": {\\\"p_value\\\": float, \\\"effect_size\\\": float}\\n  },\\n  \\\"per_example_results\\\": [\\n    {\\n      \\\"example_id\\\": string,\\n      \\\"domain\\\": \\\"clutrr | folio | ruletaker\\\",\\n      \\\"depth\\\": int,\\n      \\\"gold_answer\\\": \\\"yes | no | unknown\\\",\\n      \\\"gold_triples\\\": [[subject, relation, object], ...],\\n      \\\"methods\\\": {\\n        \\\"cot\\\": {\\n          \\\"answer\\\": \\\"yes | no | unknown\\\",\\n          \\\"correct\\\": bool,\\n          \\\"claims_made\\\": [[subject, relation, object, source], ...],\\n          \\\"hallucination_count\\\": int,\\n          \\\"cost_usd\\\": float\\n        },\\n        \\\"upfront_extraction_only\\\": { [same] },\\n        \\\"upfront_extraction_plus_composition\\\": { [same], \\\"composed_triples\\\": [...] },\\n        \\\"entity_centric_non_demand_driven\\\": { [same], \\\"query_count\\\": int },\\n        \\\"demand_driven_proposed\\\": {\\n          \\\"answer\\\": \\\"yes | no | unknown\\\",\\n          \\\"correct\\\": bool,\\n          \\\"extracted_triples\\\": [...],\\n          \\\"bridge_facts\\\": [[subgoal, confidence, source], ...],\\n          \\\"claims_made\\\": [[subject, relation, object, source], ...],\\n          \\\"hallucination_count\\\": int,\\n          \\\"bridge_query_count\\\": int,\\n          \\\"proof_trace\\\": {\\\"nodes\\\": [...], \\\"edges\\\": [...], \\\"provenance\\\": [...]},\\n          \\\"cost_usd\\\": float\\n        }\\n      }\\n    },\\n    ...\\n  ],\\n  \\\"summary\\\": {\\n    \\\"total_examples\\\": int,\\n    \\\"total_cost_usd\\\": float,\\n    \\\"key_findings\\\": {\\n      \\\"demand_driven_accuracy_vs_cot\\\": \\\"[+X pp | -X pp | within margin]\\\",\\n      \\\"demand_driven_hallucination_vs_cot\\\": \\\"[reduction of Y%]\\\",\\n      \\\"depth_trend_demand_driven\\\": \\\"[accuracy improvement with depth]\\\",\\n      \\\"query_efficiency\\\": \\\"[avg queries per proof, per method]\\\"\\n    },\\n    \\\"hypothesis_confirmation\\\": {\\n      \\\"h1_accuracy_exceeds_upfront\\\": bool,\\n      \\\"h2_hallucination_30pct_lower_than_cot\\\": bool,\\n      \\\"h3_100pct_auditable_traces\\\": bool\\n    }\\n  },\\n  \\\"notes\\\": \\\"[Any implementation compromises, architectural decisions, unexpected findings]\\\"\\n}\\n\\n# PHASE 8: FAILURE SCENARIOS & LOGGING\\n- Log every LLM query: {method, example_id, query_text, response, confidence, cost_usd, timestamp}\\n- On bridge query confidence < 0.5: log as UNCERTAIN_BRIDGE_FACT\\n- On proof non-termination (>50 bridge queries): log example_id, mark as RUNAWAY_DEPTH, skip\\n- On parsing failure (malformed triples, etc.): log and use graceful defaults\\n- Aggregate all logs into method_out.json[\\\"logs\\\"] for post-hoc debugging\",\n  \"fallback_plan\": \"FALLBACK 1: If pyswip integration fails (incompatible Python/SWI-Prolog version)\\n- Use Python-only BFS backward chaining simulation (no external Prolog)\\n- Maintain KB as dict of {predicate_name: [ground_facts]}\\n- Implement unification and goal resolution in Python\\n- Clearly document in method_out.json[\\\"notes\\\"]: \\\"Architecture: Python BFS simulation, not actual SWI-Prolog meta-interpreter\\\"\\n- This is honest and still satisfies demand-driven triggering requirement\\n\\nFALLBACK 2: If confidence mechanism fails (no verbalization in response)\\n- Fallback chain: (a) try parsing numeric confidence from response, (b) if absent, use temperature=0.7 consensus voting (query 3×), (c) if that fails, use uniform confidence=0.5 (conservative injection threshold)\\n- Document fallback chain chosen and rationale\\n\\nFALLBACK 3: If n=200 target is infeasible (API cost or time constraint)\\n- Reduce to n=100 with 50 examples per domain (CLUTRR + FOLIO/RuleTaker stratified equally)\\n- Stratify remaining 100 across 2-hop, 3-hop, 4-hop as evenly as possible\\n- Maintain Wilson CIs (valid for n=100, wider confidence intervals but still defensible)\\n- Document reduction in method_out.json[\\\"notes\\\"]\\n\\nFALLBACK 4: If secondary domain unavailable (FOLIO download fails)\\n- Fallback to RuleTaker NatLang variant (depth-controlled, smaller than full RuleTaker)\\n- If RuleTaker also fails, use 50 additional CLUTRR examples at different depths instead\\n- Document domain composition in method_out.json[\\\"stratified_by_domain\\\"]\\n\\nFALLBACK 5: If GOLD_TRIPLES annotation is too expensive (manual time)\\n- For CLUTRR: use structure of query to infer minimum required triples (e.g., query=\\\"grandparent(alice, charlie)\\\" requires path alice->X->charlie)\\n- For FOLIO: parse gold FOL annotations heuristically (extract predicate applications from premises_fol)\\n- For RuleTaker: use provided rule set as ground truth for composition\\n- Document heuristic approach and limitations\\n\\nFALLBACK 6: If McNemar test shows no statistical difference\\n- Report honest finding: \\\"demand-driven not statistically superior on accuracy, but maintains lower hallucination rate and 100% auditability\\\"\\n- Reframe as Pareto tradeoff (competitive accuracy + auditability + lower hallucination) rather than accuracy dominance\\n- This is consistent with evolved hypothesis\\n\\nFALLBACK 7: If bridge query count exceeds 50 on average\\n- Flag as disconfirmatory signal for core advantage\\n- Analyze: is base extraction too shallow? Are failures due to missing composition rules or insufficient LLM knowledge?\\n- Document in method_out.json[\\\"notes\\\"] and hypothesis_confirmation section\",\n  \"testing_plan\": \"MINI VALIDATION (First 10-15 examples, ~$0.30):\\n1. Load 5 CLUTRR examples manually (depth 2-3) + 5 FOLIO examples + 5 RuleTaker NatLang\\n2. For each method:\\n   - Step A: Run variant on single example, capture output\\n   - Step B: Manually verify GOLD_TRIPLES for correctness\\n   - Step C: Check extraction_precision, hallucination_count, proof_trace structure\\n   - Step D: Confirm cost_usd logged correctly\\n3. Verification signals:\\n   - CoT: produces reasoning with identifiable factual claims\\n   - Upfront Extraction: produces >=2 triples per story, no obvious parse errors\\n   - Demand-Driven: issues >=1 bridge query, logs confidence, produces proof trace\\n   - Entity-Centric: queries each entity, collects relations\\n4. On any failure: fix implementation before scaling\\n5. After 15 examples: estimate full run cost (15 × 5 methods × avg_queries), confirm <$8 remaining budget\\n\\nCONFIDENCE MECHANISM VALIDATION:\\n1. Run 5-example confidence test: compare chosen mechanism to ground truth answer\\n   - For CoT & extraction: does confidence correlate with correctness?\\n   - For demand-driven: do high-confidence bridge facts have higher accuracy than low-confidence?\\n2. If no correlation observed (e.g., confidence always 0.5): revise mechanism or threshold\\n\\nSTATISTICAL SANITY CHECKS (running):\\n1. For each 50-example batch, compute interim CIs\\n   - Expected: CI width shrinks as n grows (sanity check for CI implementation)\\n   - If CI constant or widening: check for implementation bug\\n2. Spot-check hallucination classifications on 5 random examples\\n   - Manually verify: is each hallucination truly unsupported?\\n\\nFINAL VALIDATION (post-execution):\\n1. Verify method_out.json schema compliance\\n2. Confirm all CIs computed with Wilson formula (not normal approximation)\\n3. Spot-check 5 proof traces: manually verify DAG structure is acyclic\\n4. Confirm cost_usd totals accurately sum all LLM calls\\n5. Verify per_example_results has exactly n examples\\n6. Check stratified_by_depth covers observed depth distribution\\n7. Confirm McNemar p-values are valid (0 <= p <= 1)\"\n}\n", "numLines": 9, "startLine": 1, "totalLines": 9}}
```

### [19] ASSISTANT · 2026-06-20 18:51:01 UTC

```
Perfect! The plan is complete and comprehensive. Here's a summary of what I've delivered:

## Plan Summary

I've created a detailed, actionable **8-phase implementation plan** for executing a rigorous neuro-symbolic text reasoning evaluation that addresses all reviewer critiques from the hypothesis:

### Key Components:

**PHASE 1-2: Data & Confidence Setup**
- Load CLUTRR (n=200-300 stratified by 2-5 hops) + secondary domain (FOLIO/RuleTaker NatLang)
- Create GOLD_TRIPLES for each story as ground truth
- Implement one of 3 confidence mechanisms (verbalized, temperature-consensus, or log-probability)

**PHASE 3: Fair Symmetric Baselines**
- **Variant 1**: Pure CoT (chain-of-thought reasoning)
- **Variant 2**: Upfront Extraction Only (no composition)
- **Variant 3**: Upfront + Symmetric Composition (composition rules applied fairly)
- **Variant 4**: Entity-Centric Non-Demand-Driven (controls for query specificity)
- **Variant 5**: Demand-Driven (proposed method with proof-failure-triggered LLM queries)

**PHASE 4-5: Unified Evaluation**
- Hallucination measurement protocol applied consistently across all methods
- Metrics: accuracy, precision/recall, hallucination rate (all with 95% Wilson CIs)
- Statistical tests: McNemar tests for paired accuracy comparison
- Stratified analysis by depth (2-hop, 3-hop, 4-hop, 5+) and domain

**PHASE 6-8: Output & Robustness**
- Comprehensive method_out.json with per-method and per-example results
- Cost tracking with hard $8 budget constraint (leave $2 buffer)
- 7 fallback scenarios for common failures
- Multi-stage testing plan (mini validation → confidence check → running stats → final validation)

### Compute Profile: `cpu_heavy`
- 4 vCPUs, 32GB RAM sufficient for multi-hop reasoning engines and large dataset loading

### Why This Plan Works:

1. **Addresses all reviewer critiques**: symmetric baselines, genuine confidence, uniform hallucination measurement, proper statistical inference (Wilson CIs, n≥200, McNemar tests), multi-domain coverage, honest architectural description
2. **Operationally sound**: specifies exact prompts, parsing logic, confidence thresholds, and failure handling
3. **Executor-friendly**: detailed pseudocode with clear phases, concrete metrics, and expected output schema
4. **Recoverable**: 7 fallback scenarios for cost constraints, API failures, or unexpected findings
5. **Testable**: validation plan starts with 15-example mini-run to confirm implementation before full scale

The plan is written to `.terminal_claude_agent_struct_out.json` and ready for handoff to the experiment executor.
```
