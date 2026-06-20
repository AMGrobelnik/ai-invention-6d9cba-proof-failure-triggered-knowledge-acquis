# gen_art_experiment_1 — test_idea

> Phase: `invention_loop` · round 2 · `gen_art`
> Run: `e9965` — Proof-Failure-Triggered Knowledge Acquisition: A Demand-Driven Approach to Audit
>
> Full, verbatim record of every prompt the AI Inventor pipeline gave this agent — system-user, human-user and skill-input — in the order they landed. Nothing truncated.

## Task: `gen_art_experiment_1` (terminal_claude_agent)

### [1] SYSTEM-USER prompt · 2026-06-20 18:52:12 UTC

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

<research_methodology>
Design experiments like a researcher, not a programmer running a script.

- Every method needs a meaningful baseline — the current standard approach, not a strawman.
- Control your variables. When comparing methods, hold everything else constant.
- Results need variance, not just point estimates. A single run proves nothing.
- Implement the proposed method and baseline side-by-side in the same pipeline to eliminate implementation-level confounds.
</research_methodology>

<task>
Implement the research methodology as a production-ready experimental system.
Adapt your implementation approach based on the hypothesis and domain requirements.
</task>

<critical_requirements>
- Fully implement the methodology described in hypothesis
- Use appropriate frameworks based on research domain
- Load and process data from the specified data_filepath
- Complete working systems
- Handle all edge cases, errors, and exceptions properly
- Always implement baseline comparison method
</critical_requirements>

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
Your workspace: `/ai-inventor/aii_data/runs/e9965/3_invention_loop/iter_2/gen_art/gen_art_experiment_1`

CRITICAL: Every file you create, write, or save MUST be inside this workspace directory (subdirectories OK). You MUST NOT write files anywhere outside this path — external paths are READ-ONLY. Use absolute paths for all file operations.

EVERY file write MUST start with `/ai-inventor/aii_data/runs/e9965/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/`:
GOOD: `/ai-inventor/aii_data/runs/e9965/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/file.py`, `/ai-inventor/aii_data/runs/e9965/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/results/out.json`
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
id: gen_plan_experiment_1_idx2
type: experiment
title: >-
  Demand-Driven LLM Bridge Querying: Rigorous Accuracy-Auditability Tradeoff Evaluation
summary: >-
  Execute a comprehensive, methodologically sound evaluation addressing all reviewer critiques. Implement 5 symmetric method
  variants (CoT, Upfront Extraction Only, Upfront + Symmetric Composition, Entity-Centric Non-Demand-Driven, Demand-Driven)
  with unified hallucination measurement, genuine confidence scoring, and statistically defensible inference (n≥200, Wilson
  CIs, McNemar tests) on multi-domain benchmarks (CLUTRR + FOLIO/RuleTaker NatLang) stratified by reasoning depth.
runpod_compute_profile: cpu_heavy
implementation_pseudocode: "# PHASE 1: DATA PREPARATION\n1. Load CLUTRR from HuggingFace (tasksource/clutrr)\n   - Target:\
  \ 200-300 stratified examples across depths 2, 3, 4, 5-hop\n   - Parse metadata_multi_hop_depth or infer from query structure\n\
  \   - Extract: story (document), query (structured relation query), answer (boolean)\n   - Create GOLD_TRIPLES: for each\
  \ story, manually annotate all explicitly stated facts as (subject, relation, object)\n   - Separate PROOF_PATH from BACKGROUND:\
  \ only facts needed to answer query vs. irrelevant facts\n\n2. Load secondary domain (prioritize FOLIO, fallback RuleTaker\
  \ NatLang)\n   - FOLIO: 100-150 examples from tasksource/folio\n     * Extract: premises (natural language), conclusion\
  \ (natural language), premises_fol (gold), conclusion_fol (gold)\n     * Create GOLD_TRIPLES by parsing the gold FOL annotations\n\
  \   - RuleTaker NatLang: 100-150 depth-stratified examples from tasksource/ruletaker, NatLang variant only\n     * Extract:\
  \ context (rules + facts as natural language), query, answer\n     * Create GOLD_TRIPLES via annotation or heuristic parsing\n\
  \n3. Validation: Confirm GOLD_TRIPLES complete and consistent\n   - For CLUTRR: sample 10, manually verify each triple exists\
  \ in story\n   - For FOLIO/RuleTaker: sample 10, verify triples sufficient to derive conclusion from premises\n\n# PHASE\
  \ 2: CONFIDENCE MECHANISM SELECTION & IMPLEMENTATION\n1. Choose confidence mechanism:\n   Option A (Recommended): Verbalized\
  \ confidence\n     - Prompt suffix: \"On a scale of 1-10, how confident are you in this answer? Respond with: ANSWER: [yes/no/unknown].\
  \ CONFIDENCE: [1-10]\"\n     - Parse confidence from response as float(conf) / 10.0\n   \n   Option B: Temperature=0.7 consensus\
  \ voting\n     - Query LLM 3 times with temperature=0.7 on same question + context\n     - Confidence = (count of majority\
  \ response) / 3\n     - Majority threshold: 2/3 required to inject bridge fact\n   \n   Option C: Log-probability (if OpenRouter\
  \ API supports)\n     - Request API to return logprobs for answer tokens\n     - Confidence = exp(mean_logprob) / (1 + exp(mean_logprob))\n\
  \   \n2. Document choice with justification in method_out.json under \"confidence_mechanism\"\n3. Test on 5 CLUTRR examples;\
  \ confirm confidence values in [0, 1] and correlation with correctness\n\n# PHASE 3: BASELINE IMPLEMENTATION (Fair Symmetric\
  \ Variants)\n\n## Variant 1: Pure CoT (Large Language Model Chain-of-Thought)\n- Input: full story + query\n- Prompt: \"\
  Answer this question using step-by-step reasoning. Question: {query}\\nStory: {story}\\n\\nAnswer: [yes/no/unknown]. Explanation:\
  \ [reasoning]\"\n- Extract answer from response (match \"yes\", \"no\", \"unknown\")\n- Extract all factual claims from\
  \ reasoning text as (subject, relation, object) triples\n- Hallucination check: compare each triple against GOLD_TRIPLES\n\
  \  * If triple not in GOLD_TRIPLES AND not verifiable as common sense: hallucination=True\n- Metric: accuracy, hallucination_rate,\
  \ token_count\n\n## Variant 2: Upfront Extraction Only (No Composition)\n- Stage 1: Extract atomic facts from story\n  *\
  \ Prompt: \"Extract all explicit facts from this story as (subject, relation, object) triples. Story: {story}\\n\\nFacts:\
  \ [one per line]\"\n  * Parse response as triples\n  * Hallucination check: compare vs GOLD_TRIPLES (same protocol as CoT)\n\
  - Stage 2: Backward chaining search\n  * Prolog KB: assert each extracted triple as fact\n  * Query: call Prolog with query;\
  \ return success/failure\n  * NO composition rules applied\n- Metric: accuracy, extraction precision/recall vs GOLD_TRIPLES,\
  \ hallucination_rate\n\n## Variant 3: Upfront Extraction + Symmetric Composition\n- Stage 1: Extract atomic facts (identical\
  \ to Variant 2)\n- Stage 2: Apply SYMMETRIC composition rules\n  * Rules: if parent(X,Y) and parent(Y,Z) then grandparent(X,Z);\
  \ if spouse(X,Y) then spouse(Y,X); etc.\n  * Compile rules from CLUTRR/FOLIO domain model (kinship for CLUTRR, FOL structure\
  \ for FOLIO)\n  * Assert composed facts into Prolog KB\n- Stage 3: Backward chaining search (identical to Variant 2)\n-\
  \ Metric: accuracy, extraction precision/recall, hallucination_rate\n\n## Variant 4: Entity-Centric Non-Demand-Driven Baseline\n\
  - Identify all entities in story (persons, places, organizations)\n- For each entity E, query LLM: \"Based on the story,\
  \ what are all relations involving {E}? List as (relation, other_entity) pairs. Story: {story}\"\n- Collect all asserted\
  \ relations\n- Apply symmetric composition (identical to Variant 3)\n- Backward chaining search\n- Purpose: control for\
  \ specificity of targeted queries WITHOUT demand-driven triggering\n- Metric: accuracy, extraction precision/recall, hallucination_rate,\
  \ query_count\n\n## Variant 5: Demand-Driven (Proposed Method)\n- Stage 1: Extract base facts (identical to Variant 2)\n\
  - Stage 2: Proof-failure-triggered bridge queries\n  * Implement proof engine: Python BFS/DFS backward chaining OR pyswip\
  \ meta-interpreter\n     - If using Python: implement `query_prolog(kb, goal)` returning (success, bindings, proof_trace)\n\
  \     - If using pyswip: wrap `PrologEngine.query()` with exception handling for undefined predicates\n  * On proof failure\
  \ at subgoal `pred(arg1, ..., argN)`:\n    - Convert to natural language question: template_subgoal_to_question(pred, args,\
  \ story)\n    - Query LLM: \"Considering the story, [question]? Story: {story}\\n\\nAnswer: [yes/no/unknown]. Confidence:\
  \ [1-10]\" (per mechanism)\n    - Parse confidence (per Phase 2 choice)\n    - If confidence >= threshold (0.7), assert\
  \ dynamic clause: `pred(arg1, ..., argN) :- confidence(0.CONF).`\n    - Resume proof search with new clause asserted\n \
  \ * Log every bridge fact: {subgoal, answer, confidence, document_span_cited}\n- Stage 3: Proof completion & trace graph\
  \ construction\n  * Output proof trace as DAG: nodes={subgoals}, edges={clause applications}, labels={source, confidence}\n\
  - Metric: accuracy, extraction precision/recall, hallucination_rate, bridge_query_count, avg_confidence, avg_queries_per_proof\n\
  \n# PHASE 4: UNIFIED HALLUCINATION MEASUREMENT PROTOCOL\n\n1. For each method and each example:\n   - Extract all factual\
  \ claims generated/asserted by the method\n   - For CoT: parse reasoning text for atomic propositions\n   - For extraction\
  \ methods: use extracted/composed triples\n   - For demand-driven: use extracted + bridge facts\n\n2. Hallucination classification\
  \ (binary for each claim):\n   - In GOLD_TRIPLES: VERIFIED (not hallucination)\n   - Not in GOLD_TRIPLES BUT common sense\
  \ (e.g., \"if parent then ancestor\"): INFERRED_VALID (not hallucination)\n   - Not in GOLD_TRIPLES AND not verifiable:\
  \ HALLUCINATION\n   - Use conservative criteria: if in doubt, mark as hallucination\n\n3. Compute hallucination_rate = (hallucinated_claims\
  \ / total_claims) for each method\n   - Report 95% Wilson CI\n\n# PHASE 5: EVALUATION METRICS & STATISTICAL INFERENCE\n\n\
  1. Per example, per method, compute:\n   - accuracy: 1 if answer matches gold_answer, 0 otherwise\n   - extraction_precision:\
  \ |extracted_triples ∩ GOLD_TRIPLES| / |extracted_triples|\n   - extraction_recall: |extracted_triples ∩ GOLD_TRIPLES| /\
  \ |GOLD_TRIPLES|\n   - hallucination_rate: hallucinated_claims / total_claims\n   - query_count: number of LLM queries (bridge\
  \ queries for demand-driven; entity queries for entity-centric)\n   - confidence_values: list of [subgoal, confidence] for\
  \ each bridge fact (demand-driven only)\n   - proof_trace: JSON DAG representation (all methods)\n   - cost_usd: accumulated\
  \ API cost\n\n2. Aggregate per method across all examples:\n   - accuracy_mean, accuracy_std, accuracy_ci_95_wilson\n  \
  \ - extraction_precision_ci_95_wilson, extraction_recall_ci_95_wilson\n   - hallucination_rate_ci_95_wilson\n   - query_count_mean,\
  \ query_count_std\n\n3. Stratified analysis by reasoning depth (2-hop, 3-hop, 4-hop, 5+):\n   - For each depth tier, repeat\
  \ metrics above\n   - Purpose: test hypothesis that demand-driven advantage grows with depth\n\n4. Statistical significance\
  \ tests:\n   - McNemar test: demand-driven vs. CoT on accuracy (paired)\n   - McNemar test: demand-driven vs. Upfront+Composition\
  \ on accuracy\n   - Report p-values, effect sizes\n\n5. Cross-domain validation:\n   - Report accuracy separately for CLUTRR,\
  \ FOLIO, RuleTaker\n   - Compute domain-specific confidence intervals\n\n# PHASE 6: COST TRACKING\n- Maintain running total\
  \ of LLM API cost\n- After each LLM call: log cost_usd and cumulative_cost\n- HARD CONSTRAINT: stop execution if cumulative_cost\
  \ >= $8.00 (leave $2 buffer)\n- Report final cumulative_cost and per-method cost breakdown in method_out.json\n\n# PHASE\
  \ 7: OUTPUT ASSEMBLY (method_out.json)\n{\n  \"experiment_id\": \"iter2_demand_driven_neuro_symbolic\",\n  \"confidence_mechanism\"\
  : \"[choice: verbalized | temperature_consensus | logprob]\",\n  \"methods\": {\n    \"cot\": {\n      \"accuracy_mean\"\
  : float, \"accuracy_std\": float, \"accuracy_ci_95\": [lower, upper],\n      \"hallucination_rate_mean\": float, \"hallucination_rate_ci_95\"\
  : [lower, upper],\n      \"query_count_total\": int (always 1 per example for CoT),\n      \"cost_usd\": float\n    },\n\
  \    \"upfront_extraction_only\": {\n      \"accuracy_mean\": float, \"accuracy_std\": float, \"accuracy_ci_95\": [lower,\
  \ upper],\n      \"extraction_precision_ci_95\": [lower, upper],\n      \"extraction_recall_ci_95\": [lower, upper],\n \
  \     \"hallucination_rate_mean\": float, \"hallucination_rate_ci_95\": [lower, upper],\n      \"query_count_total\": int\
  \ (always 1 per example),\n      \"cost_usd\": float\n    },\n    \"upfront_extraction_plus_composition\": { [same as above]\
  \ },\n    \"entity_centric_non_demand_driven\": { [same as above], \"avg_queries_per_example\": float },\n    \"demand_driven_proposed\"\
  : {\n      \"accuracy_mean\": float, \"accuracy_std\": float, \"accuracy_ci_95\": [lower, upper],\n      \"extraction_precision_ci_95\"\
  : [lower, upper],\n      \"extraction_recall_ci_95\": [lower, upper],\n      \"hallucination_rate_mean\": float, \"hallucination_rate_ci_95\"\
  : [lower, upper],\n      \"bridge_facts_total\": int,\n      \"avg_queries_per_proof\": float,\n      \"avg_bridge_fact_confidence\"\
  : float,\n      \"avg_queries_per_example\": float,\n      \"query_count_distribution\": {\"min\": int, \"max\": int, \"\
  median\": int, \"mean\": float},\n      \"cost_usd\": float\n    }\n  },\n  \"stratified_by_depth\": {\n    \"2_hop\": {\
  \ [same structure as methods] },\n    \"3_hop\": { [same structure as methods] },\n    \"4_hop\": { [same structure as methods]\
  \ },\n    \"5_plus_hop\": { [same structure as methods] }\n  },\n  \"stratified_by_domain\": {\n    \"clutrr\": { [same\
  \ structure as methods] },\n    \"folio\": { [same structure as methods] },\n    \"ruletaker_natlang\": { [same structure\
  \ as methods] }\n  },\n  \"statistical_tests\": {\n    \"mcnemar_demand_vs_cot\": {\"p_value\": float, \"effect_size\":\
  \ float},\n    \"mcnemar_demand_vs_upfront_composition\": {\"p_value\": float, \"effect_size\": float}\n  },\n  \"per_example_results\"\
  : [\n    {\n      \"example_id\": string,\n      \"domain\": \"clutrr | folio | ruletaker\",\n      \"depth\": int,\n  \
  \    \"gold_answer\": \"yes | no | unknown\",\n      \"gold_triples\": [[subject, relation, object], ...],\n      \"methods\"\
  : {\n        \"cot\": {\n          \"answer\": \"yes | no | unknown\",\n          \"correct\": bool,\n          \"claims_made\"\
  : [[subject, relation, object, source], ...],\n          \"hallucination_count\": int,\n          \"cost_usd\": float\n\
  \        },\n        \"upfront_extraction_only\": { [same] },\n        \"upfront_extraction_plus_composition\": { [same],\
  \ \"composed_triples\": [...] },\n        \"entity_centric_non_demand_driven\": { [same], \"query_count\": int },\n    \
  \    \"demand_driven_proposed\": {\n          \"answer\": \"yes | no | unknown\",\n          \"correct\": bool,\n      \
  \    \"extracted_triples\": [...],\n          \"bridge_facts\": [[subgoal, confidence, source], ...],\n          \"claims_made\"\
  : [[subject, relation, object, source], ...],\n          \"hallucination_count\": int,\n          \"bridge_query_count\"\
  : int,\n          \"proof_trace\": {\"nodes\": [...], \"edges\": [...], \"provenance\": [...]},\n          \"cost_usd\"\
  : float\n        }\n      }\n    },\n    ...\n  ],\n  \"summary\": {\n    \"total_examples\": int,\n    \"total_cost_usd\"\
  : float,\n    \"key_findings\": {\n      \"demand_driven_accuracy_vs_cot\": \"[+X pp | -X pp | within margin]\",\n     \
  \ \"demand_driven_hallucination_vs_cot\": \"[reduction of Y%]\",\n      \"depth_trend_demand_driven\": \"[accuracy improvement\
  \ with depth]\",\n      \"query_efficiency\": \"[avg queries per proof, per method]\"\n    },\n    \"hypothesis_confirmation\"\
  : {\n      \"h1_accuracy_exceeds_upfront\": bool,\n      \"h2_hallucination_30pct_lower_than_cot\": bool,\n      \"h3_100pct_auditable_traces\"\
  : bool\n    }\n  },\n  \"notes\": \"[Any implementation compromises, architectural decisions, unexpected findings]\"\n}\n\
  \n# PHASE 8: FAILURE SCENARIOS & LOGGING\n- Log every LLM query: {method, example_id, query_text, response, confidence,\
  \ cost_usd, timestamp}\n- On bridge query confidence < 0.5: log as UNCERTAIN_BRIDGE_FACT\n- On proof non-termination (>50\
  \ bridge queries): log example_id, mark as RUNAWAY_DEPTH, skip\n- On parsing failure (malformed triples, etc.): log and\
  \ use graceful defaults\n- Aggregate all logs into method_out.json[\"logs\"] for post-hoc debugging"
fallback_plan: |-
  FALLBACK 1: If pyswip integration fails (incompatible Python/SWI-Prolog version)
  - Use Python-only BFS backward chaining simulation (no external Prolog)
  - Maintain KB as dict of {predicate_name: [ground_facts]}
  - Implement unification and goal resolution in Python
  - Clearly document in method_out.json["notes"]: "Architecture: Python BFS simulation, not actual SWI-Prolog meta-interpreter"
  - This is honest and still satisfies demand-driven triggering requirement

  FALLBACK 2: If confidence mechanism fails (no verbalization in response)
  - Fallback chain: (a) try parsing numeric confidence from response, (b) if absent, use temperature=0.7 consensus voting (query 3×), (c) if that fails, use uniform confidence=0.5 (conservative injection threshold)
  - Document fallback chain chosen and rationale

  FALLBACK 3: If n=200 target is infeasible (API cost or time constraint)
  - Reduce to n=100 with 50 examples per domain (CLUTRR + FOLIO/RuleTaker stratified equally)
  - Stratify remaining 100 across 2-hop, 3-hop, 4-hop as evenly as possible
  - Maintain Wilson CIs (valid for n=100, wider confidence intervals but still defensible)
  - Document reduction in method_out.json["notes"]

  FALLBACK 4: If secondary domain unavailable (FOLIO download fails)
  - Fallback to RuleTaker NatLang variant (depth-controlled, smaller than full RuleTaker)
  - If RuleTaker also fails, use 50 additional CLUTRR examples at different depths instead
  - Document domain composition in method_out.json["stratified_by_domain"]

  FALLBACK 5: If GOLD_TRIPLES annotation is too expensive (manual time)
  - For CLUTRR: use structure of query to infer minimum required triples (e.g., query="grandparent(alice, charlie)" requires path alice->X->charlie)
  - For FOLIO: parse gold FOL annotations heuristically (extract predicate applications from premises_fol)
  - For RuleTaker: use provided rule set as ground truth for composition
  - Document heuristic approach and limitations

  FALLBACK 6: If McNemar test shows no statistical difference
  - Report honest finding: "demand-driven not statistically superior on accuracy, but maintains lower hallucination rate and 100% auditability"
  - Reframe as Pareto tradeoff (competitive accuracy + auditability + lower hallucination) rather than accuracy dominance
  - This is consistent with evolved hypothesis

  FALLBACK 7: If bridge query count exceeds 50 on average
  - Flag as disconfirmatory signal for core advantage
  - Analyze: is base extraction too shallow? Are failures due to missing composition rules or insufficient LLM knowledge?
  - Document in method_out.json["notes"] and hypothesis_confirmation section
testing_plan: |-
  MINI VALIDATION (First 10-15 examples, ~$0.30):
  1. Load 5 CLUTRR examples manually (depth 2-3) + 5 FOLIO examples + 5 RuleTaker NatLang
  2. For each method:
     - Step A: Run variant on single example, capture output
     - Step B: Manually verify GOLD_TRIPLES for correctness
     - Step C: Check extraction_precision, hallucination_count, proof_trace structure
     - Step D: Confirm cost_usd logged correctly
  3. Verification signals:
     - CoT: produces reasoning with identifiable factual claims
     - Upfront Extraction: produces >=2 triples per story, no obvious parse errors
     - Demand-Driven: issues >=1 bridge query, logs confidence, produces proof trace
     - Entity-Centric: queries each entity, collects relations
  4. On any failure: fix implementation before scaling
  5. After 15 examples: estimate full run cost (15 × 5 methods × avg_queries), confirm <$8 remaining budget

  CONFIDENCE MECHANISM VALIDATION:
  1. Run 5-example confidence test: compare chosen mechanism to ground truth answer
     - For CoT & extraction: does confidence correlate with correctness?
     - For demand-driven: do high-confidence bridge facts have higher accuracy than low-confidence?
  2. If no correlation observed (e.g., confidence always 0.5): revise mechanism or threshold

  STATISTICAL SANITY CHECKS (running):
  1. For each 50-example batch, compute interim CIs
     - Expected: CI width shrinks as n grows (sanity check for CI implementation)
     - If CI constant or widening: check for implementation bug
  2. Spot-check hallucination classifications on 5 random examples
     - Manually verify: is each hallucination truly unsupported?

  FINAL VALIDATION (post-execution):
  1. Verify method_out.json schema compliance
  2. Confirm all CIs computed with Wilson formula (not normal approximation)
  3. Spot-check 5 proof traces: manually verify DAG structure is acyclic
  4. Confirm cost_usd totals accurately sum all LLM calls
  5. Verify per_example_results has exactly n examples
  6. Check stratified_by_depth covers observed depth distribution
  7. Confirm McNemar p-values are valid (0 <= p <= 1)
</artifact_plan>

<dependencies>
Read the files in these dependency workspaces to understand what's available, then copy any you need into your working directory.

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

- **Multi-LLM Agents** — framework choices, implementation patterns, agent orchestration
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
TODO 2. Read preview files from dependencies to understand data structure. Use ALL datasets provided — do not skip or select a subset. Read domain handbook if applicable (see <available_domain_handbooks>). Test basic functionality with 'uv run'.
TODO 3. Fully implement our method AND baseline (comparison) as described in artifact plan in './method.py'. Use exp_gen_sol_out.json schema in aii-json skill for output format validation. Include everything specified in the artifact plan, but you may also implement additional relevant methods or analysis beyond what's listed. Be very attentive to meticulously and exhaustively fix any errors in your code.
</todos>
```

### [2] HUMAN-USER prompt · 2026-06-20 18:52:12 UTC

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

### [3] SKILL-INPUT — aii-python · 2026-06-20 18:52:32 UTC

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

### [4] SKILL-INPUT — aii-long-running-tasks · 2026-06-20 18:52:38 UTC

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

### [5] SKILL-INPUT — aii-json · 2026-06-20 18:52:38 UTC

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

### [6] SKILL-INPUT — aii-use-hardware · 2026-06-20 18:52:38 UTC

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

### [7] SKILL-INPUT — aii-parallel-computing · 2026-06-20 18:52:40 UTC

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

### [8] SKILL-INPUT — aii-file-size-limit · 2026-06-20 18:52:40 UTC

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

### [9] SKILL-INPUT — aii-openrouter-llms · 2026-06-20 18:52:44 UTC

The agent loaded the **aii-openrouter-llms** skill; its `SKILL.md` (the instructions injected into the agent's context) follows verbatim.

````
---
name: aii-openrouter-llms
description: Searches and calls LLMs from OpenRouter's extensive catalog (Claude, GPT, Gemini, Llama, Mistral, DeepSeek, etc.) with reasoning and temperature control. Use when user needs to access various LLMs, compare language models, call different model providers, find the best model for a task, or look up model pricing and costs per million tokens.
---

## Contents

- Workflow (2-phase model discovery and calling)
- Scripts (Search, Get Params, Call)

**IMPORTANT - Parallel execution:** GNU `parallel` subshells do NOT inherit `source activate`. Use `export` for variables and **single-quoted** command templates so parallel's subshells can resolve them:
```
export SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-openrouter-llms"
export PY="$SKILL_DIR/../.ability_client_venv/bin/python"
```

---

## Workflow: Model Discovery and Calling

### Phase 1: Search for Models
Find models with pricing, context length, and descriptions
```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-openrouter-llms" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_or_search_llms.py "claude" --limit 5
```

### Phase 2 (optional): Get Model Parameters
Check what parameters a specific model supports
```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-openrouter-llms" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_or_get_llm_params.py "anthropic/claude-haiku-4.5"
```

### Phase 3: Call Model
Call a model using the API name from search results
```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-openrouter-llms" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_or_call_llms.py --model "anthropic/claude-haiku-4.5" --input "What is 2+2?"
```

---

## Scripts

### Search OpenRouter models (aii_or_search_llms.py)

**Example input:**
```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-openrouter-llms" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_or_search_llms.py "claude" --limit 5
```

**Parallel execution (multiple queries):**

IMPORTANT: When running multiple searches, use GNU parallel instead of separate Bash tool calls:
```bash
export SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-openrouter-llms" && \
export PY="$SKILL_DIR/../.ability_client_venv/bin/python" && \
export S="$SKILL_DIR/scripts/aii_or_search_llms.py" && \
parallel -j 50 -k --group --will-cite '$PY $S {} --limit 5' ::: 'claude' 'gpt' 'gemini'
```

**Example output:**
```
Found 5 models for query: claude

[1] Anthropic: Claude Opus 4.5
    API: anthropic/claude-opus-4.5
    Context: 200,000 tokens
    Price: $5.00/M in, $25.00/M out
    Claude Opus 4.5 is Anthropic's frontier reasoning model...

[2] Anthropic: Claude Haiku 4.5
    API: anthropic/claude-haiku-4.5
    Context: 200,000 tokens
    Price: $1.00/M in, $5.00/M out
    ...
```

**Parameters:**

`query` (optional, positional)
- Search query to filter models (e.g., 'claude', 'gpt', 'reasoning')

`--limit, -n` (optional)
- Maximum number of results (default: 10)

`--series, -s` (optional)
- Filter by model family
- Valid: GPT, Claude, Gemini, Grok, Cohere, Nova, Qwen, Yi, DeepSeek, Mistral, Llama2, Llama3, Llama4, RWKV, Qwen3, Router, Media, Other, PaLM

`--timeout` (optional)
- Request timeout in seconds (default: 60)

**Tips:**
- Use the `API` field from results for the `--model` parameter in calls
- Search is fast (queries OpenRouter's model list)

---

### Get model parameters (aii_or_get_llm_params.py)

Get detailed information and supported parameters for a specific model.

**Example input:**
```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-openrouter-llms" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_or_get_llm_params.py "anthropic/claude-haiku-4.5"
```

**Parallel execution (multiple models):**

IMPORTANT: When checking multiple models, use GNU parallel instead of separate Bash tool calls:
```bash
export SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-openrouter-llms" && \
export PY="$SKILL_DIR/../.ability_client_venv/bin/python" && \
export S="$SKILL_DIR/scripts/aii_or_get_llm_params.py" && \
parallel -j 50 -k --group --will-cite '$PY $S {}' ::: 'anthropic/claude-haiku-4.5' 'openai/gpt-4o-mini' 'google/gemini-2.0-flash-001'
```

**Example output:**
```
Model: Anthropic: Claude Haiku 4.5
API: anthropic/claude-haiku-4.5

=== Capabilities ===
Context Length: 200,000 tokens
Max Output: 64,000 tokens
Modality: text+image->text
Input: image, text
Output: text
Moderated: Yes

=== Pricing ===
Input: $1.0000/M tokens
Output: $5.0000/M tokens

=== Supported Parameters ===
  - include_reasoning
  - max_tokens
  - reasoning
  - stop
  - temperature
  - tool_choice
  - tools
  - top_k
  - top_p
```

**Parameters:**

`model` (required, positional)
- Model API name (e.g., 'anthropic/claude-haiku-4.5', 'openai/o1')

`--timeout` (optional)
- Request timeout in seconds (default: 30)

**Tips:**
- Use after search to see which parameters a model supports
- Check supported_parameters before using --reasoning or other options

---

### Call OpenRouter model (aii_or_call_llms.py)

Make an API call to an OpenRouter LLM model.

**Example input:**
```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-openrouter-llms" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_or_call_llms.py --model "anthropic/claude-haiku-4.5" --input "What is 2+2?"
```

**Parallel execution (multiple calls):**

IMPORTANT: When calling multiple models, use GNU parallel instead of separate Bash tool calls:
```bash
export SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-openrouter-llms" && \
export PY="$SKILL_DIR/../.ability_client_venv/bin/python" && \
export S="$SKILL_DIR/scripts/aii_or_call_llms.py" && \
parallel -j 50 -k --group --will-cite '$PY $S --model {} --input "What is 2+2?"' ::: 'anthropic/claude-haiku-4.5' 'openai/gpt-4o-mini' 'google/gemini-2.0-flash-001'
```

**Example output:**
```
Model: anthropic/claude-haiku-4.5

Response:
Four.

Tokens: 12 in, 5 out
```

**Parameters:**

`--model, -m` (required)
- API model name from search results (format: `provider/model-name`)
- Examples: `anthropic/claude-sonnet-4`, `openai/gpt-5`, `google/gemini-2.5-pro`

`--input, -i` (required, unless using --input-json)
- Simple string prompt

`--input-json` (optional)
- Full conversation JSON for multi-turn (mutually exclusive with --input)

`--max-tokens` (optional)
- Maximum output tokens (default: 9000)

`--reasoning` (optional)
- Reasoning effort for reasoning models: `minimal`, `low`, `medium`, `high`

`--temperature, -t` (optional)
- Randomness (0.0-2.0): 0.0=deterministic, 0.7=balanced, 1.5+=creative

`--top-p` (optional)
- Nucleus sampling (0.0-1.0)

`--instructions` (optional)
- System instructions/prompt

`--web-search` (optional)
- Enable web search with max results (e.g., 10)

`--params, -p` (optional)
- Extra model-specific parameters as JSON string
- Use `aii_or_get_llm_params.py` to see which params a model supports
- Example: `--params '{"top_k": 50, "seed": 42, "frequency_penalty": 0.5}'`

`--timeout` (optional)
- Request timeout in seconds (default: 120)

**Examples:**

Simple call:
```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-openrouter-llms" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_or_call_llms.py \
  --model "anthropic/claude-sonnet-4" \
  --input "Write a haiku about coding" \
  --temperature 0.8
```

With system instructions:
```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-openrouter-llms" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_or_call_llms.py \
  --model "anthropic/claude-haiku-4.5" \
  --input "Explain recursion" \
  --instructions "You are a helpful programming tutor. Keep explanations concise."
```

With reasoning (for o1-style models):
```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-openrouter-llms" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_or_call_llms.py \
  --model "openai/o1" \
  --input "Solve this complex math problem" \
  --reasoning high
```

With web search:
```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-openrouter-llms" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_or_call_llms.py \
  --model "anthropic/claude-sonnet-4" \
  --input "What are the latest AI news?" \
  --web-search 10 \
  --max-tokens 15000
```

With extra model-specific params:
```bash
# Step 1: Check what params the model supports
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-openrouter-llms" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_or_get_llm_params.py "meta-llama/llama-3.3-70b-instruct"
# Shows: frequency_penalty, top_k, seed, min_p, etc.

# Step 2: Call with those params
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-openrouter-llms" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_or_call_llms.py \
  --model "meta-llama/llama-3.3-70b-instruct" \
  --input "Write a short poem" \
  --params '{"top_k": 50, "seed": 42, "frequency_penalty": 0.5}'
```

---

## Tips

- Use `aii_or_search_llms.py` first to find models, then copy `API` field for `--model`
- Use `aii_or_get_llm_params.py` to check what params a model supports before using `--params`
- For web search, increase `--max-tokens` to handle larger responses (15000+)

**If the script fails** with a connection error (ability server not running): create a local `.venv`, install server deps from `server_requirements.txt` into it, then import the `@aii_ability` function from the script and call it directly — bypassing the server:
```bash
uv venv .venv --python=3.12 && uv pip install --python=.venv/bin/python -r "$SKILL_DIR/scripts/server_requirements.txt"
```
````

### [10] SYSTEM-USER prompt · 2026-06-20 19:20:46 UTC

````
<workspace>
Your workspace: `/ai-inventor/aii_data/runs/e9965/3_invention_loop/iter_2/gen_art/gen_art_experiment_1`

CRITICAL: Every file you create, write, or save MUST be inside this workspace directory (subdirectories OK). You MUST NOT write files anywhere outside this path — external paths are READ-ONLY. Use absolute paths for all file operations.

EVERY file write MUST start with `/ai-inventor/aii_data/runs/e9965/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/`:
GOOD: `/ai-inventor/aii_data/runs/e9965/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/file.py`, `/ai-inventor/aii_data/runs/e9965/3_invention_loop/iter_2/gen_art/gen_art_experiment_1/results/out.json`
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
id: gen_plan_experiment_1_idx2
type: experiment
title: >-
  Demand-Driven LLM Bridge Querying: Rigorous Accuracy-Auditability Tradeoff Evaluation
summary: >-
  Execute a comprehensive, methodologically sound evaluation addressing all reviewer critiques. Implement 5 symmetric method
  variants (CoT, Upfront Extraction Only, Upfront + Symmetric Composition, Entity-Centric Non-Demand-Driven, Demand-Driven)
  with unified hallucination measurement, genuine confidence scoring, and statistically defensible inference (n≥200, Wilson
  CIs, McNemar tests) on multi-domain benchmarks (CLUTRR + FOLIO/RuleTaker NatLang) stratified by reasoning depth.
runpod_compute_profile: cpu_heavy
implementation_pseudocode: "# PHASE 1: DATA PREPARATION\n1. Load CLUTRR from HuggingFace (tasksource/clutrr)\n   - Target:\
  \ 200-300 stratified examples across depths 2, 3, 4, 5-hop\n   - Parse metadata_multi_hop_depth or infer from query structure\n\
  \   - Extract: story (document), query (structured relation query), answer (boolean)\n   - Create GOLD_TRIPLES: for each\
  \ story, manually annotate all explicitly stated facts as (subject, relation, object)\n   - Separate PROOF_PATH from BACKGROUND:\
  \ only facts needed to answer query vs. irrelevant facts\n\n2. Load secondary domain (prioritize FOLIO, fallback RuleTaker\
  \ NatLang)\n   - FOLIO: 100-150 examples from tasksource/folio\n     * Extract: premises (natural language), conclusion\
  \ (natural language), premises_fol (gold), conclusion_fol (gold)\n     * Create GOLD_TRIPLES by parsing the gold FOL annotations\n\
  \   - RuleTaker NatLang: 100-150 depth-stratified examples from tasksource/ruletaker, NatLang variant only\n     * Extract:\
  \ context (rules + facts as natural language), query, answer\n     * Create GOLD_TRIPLES via annotation or heuristic parsing\n\
  \n3. Validation: Confirm GOLD_TRIPLES complete and consistent\n   - For CLUTRR: sample 10, manually verify each triple exists\
  \ in story\n   - For FOLIO/RuleTaker: sample 10, verify triples sufficient to derive conclusion from premises\n\n# PHASE\
  \ 2: CONFIDENCE MECHANISM SELECTION & IMPLEMENTATION\n1. Choose confidence mechanism:\n   Option A (Recommended): Verbalized\
  \ confidence\n     - Prompt suffix: \"On a scale of 1-10, how confident are you in this answer? Respond with: ANSWER: [yes/no/unknown].\
  \ CONFIDENCE: [1-10]\"\n     - Parse confidence from response as float(conf) / 10.0\n   \n   Option B: Temperature=0.7 consensus\
  \ voting\n     - Query LLM 3 times with temperature=0.7 on same question + context\n     - Confidence = (count of majority\
  \ response) / 3\n     - Majority threshold: 2/3 required to inject bridge fact\n   \n   Option C: Log-probability (if OpenRouter\
  \ API supports)\n     - Request API to return logprobs for answer tokens\n     - Confidence = exp(mean_logprob) / (1 + exp(mean_logprob))\n\
  \   \n2. Document choice with justification in method_out.json under \"confidence_mechanism\"\n3. Test on 5 CLUTRR examples;\
  \ confirm confidence values in [0, 1] and correlation with correctness\n\n# PHASE 3: BASELINE IMPLEMENTATION (Fair Symmetric\
  \ Variants)\n\n## Variant 1: Pure CoT (Large Language Model Chain-of-Thought)\n- Input: full story + query\n- Prompt: \"\
  Answer this question using step-by-step reasoning. Question: {query}\\nStory: {story}\\n\\nAnswer: [yes/no/unknown]. Explanation:\
  \ [reasoning]\"\n- Extract answer from response (match \"yes\", \"no\", \"unknown\")\n- Extract all factual claims from\
  \ reasoning text as (subject, relation, object) triples\n- Hallucination check: compare each triple against GOLD_TRIPLES\n\
  \  * If triple not in GOLD_TRIPLES AND not verifiable as common sense: hallucination=True\n- Metric: accuracy, hallucination_rate,\
  \ token_count\n\n## Variant 2: Upfront Extraction Only (No Composition)\n- Stage 1: Extract atomic facts from story\n  *\
  \ Prompt: \"Extract all explicit facts from this story as (subject, relation, object) triples. Story: {story}\\n\\nFacts:\
  \ [one per line]\"\n  * Parse response as triples\n  * Hallucination check: compare vs GOLD_TRIPLES (same protocol as CoT)\n\
  - Stage 2: Backward chaining search\n  * Prolog KB: assert each extracted triple as fact\n  * Query: call Prolog with query;\
  \ return success/failure\n  * NO composition rules applied\n- Metric: accuracy, extraction precision/recall vs GOLD_TRIPLES,\
  \ hallucination_rate\n\n## Variant 3: Upfront Extraction + Symmetric Composition\n- Stage 1: Extract atomic facts (identical\
  \ to Variant 2)\n- Stage 2: Apply SYMMETRIC composition rules\n  * Rules: if parent(X,Y) and parent(Y,Z) then grandparent(X,Z);\
  \ if spouse(X,Y) then spouse(Y,X); etc.\n  * Compile rules from CLUTRR/FOLIO domain model (kinship for CLUTRR, FOL structure\
  \ for FOLIO)\n  * Assert composed facts into Prolog KB\n- Stage 3: Backward chaining search (identical to Variant 2)\n-\
  \ Metric: accuracy, extraction precision/recall, hallucination_rate\n\n## Variant 4: Entity-Centric Non-Demand-Driven Baseline\n\
  - Identify all entities in story (persons, places, organizations)\n- For each entity E, query LLM: \"Based on the story,\
  \ what are all relations involving {E}? List as (relation, other_entity) pairs. Story: {story}\"\n- Collect all asserted\
  \ relations\n- Apply symmetric composition (identical to Variant 3)\n- Backward chaining search\n- Purpose: control for\
  \ specificity of targeted queries WITHOUT demand-driven triggering\n- Metric: accuracy, extraction precision/recall, hallucination_rate,\
  \ query_count\n\n## Variant 5: Demand-Driven (Proposed Method)\n- Stage 1: Extract base facts (identical to Variant 2)\n\
  - Stage 2: Proof-failure-triggered bridge queries\n  * Implement proof engine: Python BFS/DFS backward chaining OR pyswip\
  \ meta-interpreter\n     - If using Python: implement `query_prolog(kb, goal)` returning (success, bindings, proof_trace)\n\
  \     - If using pyswip: wrap `PrologEngine.query()` with exception handling for undefined predicates\n  * On proof failure\
  \ at subgoal `pred(arg1, ..., argN)`:\n    - Convert to natural language question: template_subgoal_to_question(pred, args,\
  \ story)\n    - Query LLM: \"Considering the story, [question]? Story: {story}\\n\\nAnswer: [yes/no/unknown]. Confidence:\
  \ [1-10]\" (per mechanism)\n    - Parse confidence (per Phase 2 choice)\n    - If confidence >= threshold (0.7), assert\
  \ dynamic clause: `pred(arg1, ..., argN) :- confidence(0.CONF).`\n    - Resume proof search with new clause asserted\n \
  \ * Log every bridge fact: {subgoal, answer, confidence, document_span_cited}\n- Stage 3: Proof completion & trace graph\
  \ construction\n  * Output proof trace as DAG: nodes={subgoals}, edges={clause applications}, labels={source, confidence}\n\
  - Metric: accuracy, extraction precision/recall, hallucination_rate, bridge_query_count, avg_confidence, avg_queries_per_proof\n\
  \n# PHASE 4: UNIFIED HALLUCINATION MEASUREMENT PROTOCOL\n\n1. For each method and each example:\n   - Extract all factual\
  \ claims generated/asserted by the method\n   - For CoT: parse reasoning text for atomic propositions\n   - For extraction\
  \ methods: use extracted/composed triples\n   - For demand-driven: use extracted + bridge facts\n\n2. Hallucination classification\
  \ (binary for each claim):\n   - In GOLD_TRIPLES: VERIFIED (not hallucination)\n   - Not in GOLD_TRIPLES BUT common sense\
  \ (e.g., \"if parent then ancestor\"): INFERRED_VALID (not hallucination)\n   - Not in GOLD_TRIPLES AND not verifiable:\
  \ HALLUCINATION\n   - Use conservative criteria: if in doubt, mark as hallucination\n\n3. Compute hallucination_rate = (hallucinated_claims\
  \ / total_claims) for each method\n   - Report 95% Wilson CI\n\n# PHASE 5: EVALUATION METRICS & STATISTICAL INFERENCE\n\n\
  1. Per example, per method, compute:\n   - accuracy: 1 if answer matches gold_answer, 0 otherwise\n   - extraction_precision:\
  \ |extracted_triples ∩ GOLD_TRIPLES| / |extracted_triples|\n   - extraction_recall: |extracted_triples ∩ GOLD_TRIPLES| /\
  \ |GOLD_TRIPLES|\n   - hallucination_rate: hallucinated_claims / total_claims\n   - query_count: number of LLM queries (bridge\
  \ queries for demand-driven; entity queries for entity-centric)\n   - confidence_values: list of [subgoal, confidence] for\
  \ each bridge fact (demand-driven only)\n   - proof_trace: JSON DAG representation (all methods)\n   - cost_usd: accumulated\
  \ API cost\n\n2. Aggregate per method across all examples:\n   - accuracy_mean, accuracy_std, accuracy_ci_95_wilson\n  \
  \ - extraction_precision_ci_95_wilson, extraction_recall_ci_95_wilson\n   - hallucination_rate_ci_95_wilson\n   - query_count_mean,\
  \ query_count_std\n\n3. Stratified analysis by reasoning depth (2-hop, 3-hop, 4-hop, 5+):\n   - For each depth tier, repeat\
  \ metrics above\n   - Purpose: test hypothesis that demand-driven advantage grows with depth\n\n4. Statistical significance\
  \ tests:\n   - McNemar test: demand-driven vs. CoT on accuracy (paired)\n   - McNemar test: demand-driven vs. Upfront+Composition\
  \ on accuracy\n   - Report p-values, effect sizes\n\n5. Cross-domain validation:\n   - Report accuracy separately for CLUTRR,\
  \ FOLIO, RuleTaker\n   - Compute domain-specific confidence intervals\n\n# PHASE 6: COST TRACKING\n- Maintain running total\
  \ of LLM API cost\n- After each LLM call: log cost_usd and cumulative_cost\n- HARD CONSTRAINT: stop execution if cumulative_cost\
  \ >= $8.00 (leave $2 buffer)\n- Report final cumulative_cost and per-method cost breakdown in method_out.json\n\n# PHASE\
  \ 7: OUTPUT ASSEMBLY (method_out.json)\n{\n  \"experiment_id\": \"iter2_demand_driven_neuro_symbolic\",\n  \"confidence_mechanism\"\
  : \"[choice: verbalized | temperature_consensus | logprob]\",\n  \"methods\": {\n    \"cot\": {\n      \"accuracy_mean\"\
  : float, \"accuracy_std\": float, \"accuracy_ci_95\": [lower, upper],\n      \"hallucination_rate_mean\": float, \"hallucination_rate_ci_95\"\
  : [lower, upper],\n      \"query_count_total\": int (always 1 per example for CoT),\n      \"cost_usd\": float\n    },\n\
  \    \"upfront_extraction_only\": {\n      \"accuracy_mean\": float, \"accuracy_std\": float, \"accuracy_ci_95\": [lower,\
  \ upper],\n      \"extraction_precision_ci_95\": [lower, upper],\n      \"extraction_recall_ci_95\": [lower, upper],\n \
  \     \"hallucination_rate_mean\": float, \"hallucination_rate_ci_95\": [lower, upper],\n      \"query_count_total\": int\
  \ (always 1 per example),\n      \"cost_usd\": float\n    },\n    \"upfront_extraction_plus_composition\": { [same as above]\
  \ },\n    \"entity_centric_non_demand_driven\": { [same as above], \"avg_queries_per_example\": float },\n    \"demand_driven_proposed\"\
  : {\n      \"accuracy_mean\": float, \"accuracy_std\": float, \"accuracy_ci_95\": [lower, upper],\n      \"extraction_precision_ci_95\"\
  : [lower, upper],\n      \"extraction_recall_ci_95\": [lower, upper],\n      \"hallucination_rate_mean\": float, \"hallucination_rate_ci_95\"\
  : [lower, upper],\n      \"bridge_facts_total\": int,\n      \"avg_queries_per_proof\": float,\n      \"avg_bridge_fact_confidence\"\
  : float,\n      \"avg_queries_per_example\": float,\n      \"query_count_distribution\": {\"min\": int, \"max\": int, \"\
  median\": int, \"mean\": float},\n      \"cost_usd\": float\n    }\n  },\n  \"stratified_by_depth\": {\n    \"2_hop\": {\
  \ [same structure as methods] },\n    \"3_hop\": { [same structure as methods] },\n    \"4_hop\": { [same structure as methods]\
  \ },\n    \"5_plus_hop\": { [same structure as methods] }\n  },\n  \"stratified_by_domain\": {\n    \"clutrr\": { [same\
  \ structure as methods] },\n    \"folio\": { [same structure as methods] },\n    \"ruletaker_natlang\": { [same structure\
  \ as methods] }\n  },\n  \"statistical_tests\": {\n    \"mcnemar_demand_vs_cot\": {\"p_value\": float, \"effect_size\":\
  \ float},\n    \"mcnemar_demand_vs_upfront_composition\": {\"p_value\": float, \"effect_size\": float}\n  },\n  \"per_example_results\"\
  : [\n    {\n      \"example_id\": string,\n      \"domain\": \"clutrr | folio | ruletaker\",\n      \"depth\": int,\n  \
  \    \"gold_answer\": \"yes | no | unknown\",\n      \"gold_triples\": [[subject, relation, object], ...],\n      \"methods\"\
  : {\n        \"cot\": {\n          \"answer\": \"yes | no | unknown\",\n          \"correct\": bool,\n          \"claims_made\"\
  : [[subject, relation, object, source], ...],\n          \"hallucination_count\": int,\n          \"cost_usd\": float\n\
  \        },\n        \"upfront_extraction_only\": { [same] },\n        \"upfront_extraction_plus_composition\": { [same],\
  \ \"composed_triples\": [...] },\n        \"entity_centric_non_demand_driven\": { [same], \"query_count\": int },\n    \
  \    \"demand_driven_proposed\": {\n          \"answer\": \"yes | no | unknown\",\n          \"correct\": bool,\n      \
  \    \"extracted_triples\": [...],\n          \"bridge_facts\": [[subgoal, confidence, source], ...],\n          \"claims_made\"\
  : [[subject, relation, object, source], ...],\n          \"hallucination_count\": int,\n          \"bridge_query_count\"\
  : int,\n          \"proof_trace\": {\"nodes\": [...], \"edges\": [...], \"provenance\": [...]},\n          \"cost_usd\"\
  : float\n        }\n      }\n    },\n    ...\n  ],\n  \"summary\": {\n    \"total_examples\": int,\n    \"total_cost_usd\"\
  : float,\n    \"key_findings\": {\n      \"demand_driven_accuracy_vs_cot\": \"[+X pp | -X pp | within margin]\",\n     \
  \ \"demand_driven_hallucination_vs_cot\": \"[reduction of Y%]\",\n      \"depth_trend_demand_driven\": \"[accuracy improvement\
  \ with depth]\",\n      \"query_efficiency\": \"[avg queries per proof, per method]\"\n    },\n    \"hypothesis_confirmation\"\
  : {\n      \"h1_accuracy_exceeds_upfront\": bool,\n      \"h2_hallucination_30pct_lower_than_cot\": bool,\n      \"h3_100pct_auditable_traces\"\
  : bool\n    }\n  },\n  \"notes\": \"[Any implementation compromises, architectural decisions, unexpected findings]\"\n}\n\
  \n# PHASE 8: FAILURE SCENARIOS & LOGGING\n- Log every LLM query: {method, example_id, query_text, response, confidence,\
  \ cost_usd, timestamp}\n- On bridge query confidence < 0.5: log as UNCERTAIN_BRIDGE_FACT\n- On proof non-termination (>50\
  \ bridge queries): log example_id, mark as RUNAWAY_DEPTH, skip\n- On parsing failure (malformed triples, etc.): log and\
  \ use graceful defaults\n- Aggregate all logs into method_out.json[\"logs\"] for post-hoc debugging"
fallback_plan: |-
  FALLBACK 1: If pyswip integration fails (incompatible Python/SWI-Prolog version)
  - Use Python-only BFS backward chaining simulation (no external Prolog)
  - Maintain KB as dict of {predicate_name: [ground_facts]}
  - Implement unification and goal resolution in Python
  - Clearly document in method_out.json["notes"]: "Architecture: Python BFS simulation, not actual SWI-Prolog meta-interpreter"
  - This is honest and still satisfies demand-driven triggering requirement

  FALLBACK 2: If confidence mechanism fails (no verbalization in response)
  - Fallback chain: (a) try parsing numeric confidence from response, (b) if absent, use temperature=0.7 consensus voting (query 3×), (c) if that fails, use uniform confidence=0.5 (conservative injection threshold)
  - Document fallback chain chosen and rationale

  FALLBACK 3: If n=200 target is infeasible (API cost or time constraint)
  - Reduce to n=100 with 50 examples per domain (CLUTRR + FOLIO/RuleTaker stratified equally)
  - Stratify remaining 100 across 2-hop, 3-hop, 4-hop as evenly as possible
  - Maintain Wilson CIs (valid for n=100, wider confidence intervals but still defensible)
  - Document reduction in method_out.json["notes"]

  FALLBACK 4: If secondary domain unavailable (FOLIO download fails)
  - Fallback to RuleTaker NatLang variant (depth-controlled, smaller than full RuleTaker)
  - If RuleTaker also fails, use 50 additional CLUTRR examples at different depths instead
  - Document domain composition in method_out.json["stratified_by_domain"]

  FALLBACK 5: If GOLD_TRIPLES annotation is too expensive (manual time)
  - For CLUTRR: use structure of query to infer minimum required triples (e.g., query="grandparent(alice, charlie)" requires path alice->X->charlie)
  - For FOLIO: parse gold FOL annotations heuristically (extract predicate applications from premises_fol)
  - For RuleTaker: use provided rule set as ground truth for composition
  - Document heuristic approach and limitations

  FALLBACK 6: If McNemar test shows no statistical difference
  - Report honest finding: "demand-driven not statistically superior on accuracy, but maintains lower hallucination rate and 100% auditability"
  - Reframe as Pareto tradeoff (competitive accuracy + auditability + lower hallucination) rather than accuracy dominance
  - This is consistent with evolved hypothesis

  FALLBACK 7: If bridge query count exceeds 50 on average
  - Flag as disconfirmatory signal for core advantage
  - Analyze: is base extraction too shallow? Are failures due to missing composition rules or insufficient LLM knowledge?
  - Document in method_out.json["notes"] and hypothesis_confirmation section
testing_plan: |-
  MINI VALIDATION (First 10-15 examples, ~$0.30):
  1. Load 5 CLUTRR examples manually (depth 2-3) + 5 FOLIO examples + 5 RuleTaker NatLang
  2. For each method:
     - Step A: Run variant on single example, capture output
     - Step B: Manually verify GOLD_TRIPLES for correctness
     - Step C: Check extraction_precision, hallucination_count, proof_trace structure
     - Step D: Confirm cost_usd logged correctly
  3. Verification signals:
     - CoT: produces reasoning with identifiable factual claims
     - Upfront Extraction: produces >=2 triples per story, no obvious parse errors
     - Demand-Driven: issues >=1 bridge query, logs confidence, produces proof trace
     - Entity-Centric: queries each entity, collects relations
  4. On any failure: fix implementation before scaling
  5. After 15 examples: estimate full run cost (15 × 5 methods × avg_queries), confirm <$8 remaining budget

  CONFIDENCE MECHANISM VALIDATION:
  1. Run 5-example confidence test: compare chosen mechanism to ground truth answer
     - For CoT & extraction: does confidence correlate with correctness?
     - For demand-driven: do high-confidence bridge facts have higher accuracy than low-confidence?
  2. If no correlation observed (e.g., confidence always 0.5): revise mechanism or threshold

  STATISTICAL SANITY CHECKS (running):
  1. For each 50-example batch, compute interim CIs
     - Expected: CI width shrinks as n grows (sanity check for CI implementation)
     - If CI constant or widening: check for implementation bug
  2. Spot-check hallucination classifications on 5 random examples
     - Manually verify: is each hallucination truly unsupported?

  FINAL VALIDATION (post-execution):
  1. Verify method_out.json schema compliance
  2. Confirm all CIs computed with Wilson formula (not normal approximation)
  3. Spot-check 5 proof traces: manually verify DAG structure is acyclic
  4. Confirm cost_usd totals accurately sum all LLM calls
  5. Verify per_example_results has exactly n examples
  6. Check stratified_by_depth covers observed depth distribution
  7. Confirm McNemar p-values are valid (0 <= p <= 1)
</artifact_plan>

<dependencies>
Read the files in these dependency workspaces to understand what's available, then copy any you need into your working directory.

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

- **Multi-LLM Agents** — framework choices, implementation patterns, agent orchestration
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
TODO 1. Use aii-json skill's format script with `--input method_out.json` to generate full, mini, and preview versions. If not in your workspace (see <workspace> above), copy them there. Run 'ls -lh' to verify these three files exist (DO NOT read them).
TODO 2. Apply aii-file-size-limit skill's file size check procedure (100MB limit) to method_out.json and full_method_out.json.
TODO 3. Ensure a `pyproject.toml` exists in your workspace with ALL dependencies pinned to the exact versions installed in your .venv (run `.venv/bin/pip freeze` to get them). This is required for reproducibility. The [project] section must include name, version, requires-python, and a dependencies list with pinned versions (e.g. `numpy==2.0.2`, not `numpy>=2.0`).
</todos>

---

Output the result as JSON to: `./.terminal_claude_agent_struct_out.json`

JSON Schema:
```json
{
  "$defs": {
    "ExperimentExpectedFiles": {
      "description": "All expected output files from experiment artifact.",
      "properties": {
        "script": {
          "description": "Path to method.py script. Example: 'method.py'",
          "title": "Script",
          "type": "string"
        },
        "full_output": {
          "description": "Full method output JSON file. Example: 'full_method_out.json'",
          "title": "Full Output",
          "type": "string"
        },
        "mini_output": {
          "description": "Mini method output JSON file. Example: 'mini_method_out.json'",
          "title": "Mini Output",
          "type": "string"
        },
        "preview_output": {
          "description": "Preview method output JSON file. Example: 'preview_method_out.json'",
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
      "title": "ExperimentExpectedFiles",
      "type": "object"
    }
  },
  "description": "Experiment artifact \u2014 structured output + file metadata.\n\nImplements research methodology with baseline comparison.\nProduces method.py and method_out.json files.",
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
      "$ref": "#/$defs/ExperimentExpectedFiles",
      "description": "All output files you created. Must include method.py script plus full/mini/preview method output JSON files."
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
  "title": "ExperimentArtifact",
  "type": "object"
}
```

IMPORTANT: This task is NOT complete until you Write `./.terminal_claude_agent_struct_out.json`.
````

### [11] SYSTEM-USER prompt · 2026-06-20 19:24:54 UTC

```
<verification_failed>
Your experiment output failed verification (attempt 1/10).
</verification_failed>

<schema_errors>
JSON SCHEMA / CODE VALIDATION ERRORS:
  - full_method_out.json: Missing required 'datasets' key
  - mini_method_out.json: Missing required 'datasets' key
  - preview_method_out.json: Missing required 'datasets' key

Fix: Your JSON files must follow the datasets-grouped exp_gen_sol_out.json schema:
     {
       "datasets": [
         {
           "dataset": "dataset_name",
           "examples": [
             {
               "input": "string (required)",
               "output": "string (required)",
               "metadata_fold": 2,
               "predict_<method_name>": "string - prediction per method"
             }
           ]
         }
       ]
     }

     NO 'split', 'dataset', or 'context' per-example. Dataset name at group level.
     Metadata via flat metadata_<name> fields.
     Read exp_gen_sol_out.json schema in aii-json skill.
     Then update method.py and regenerate the output files.

     If Python syntax errors: fix the syntax in method.py
</schema_errors>

<task>
FIX THESE ISSUES:
2. Fix schema/syntax errors in method.py
3. Re-run method.py to regenerate output files
4. Validate with aii-json skill: validate method_out.json against exp_gen_sol_out schema

After making changes, verify:
- 'ls -la' shows all required files
- 'uv run method.py' completes successfully
- JSON files are valid (use aii-json skill validation)
- full_method_out.json has at least 50 examples
</task>
```
