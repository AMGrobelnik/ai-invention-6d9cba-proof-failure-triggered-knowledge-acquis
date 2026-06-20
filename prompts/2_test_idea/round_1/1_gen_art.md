# gen_art — test_idea

> Phase: `invention_loop` · Substep: `gen_art`
> Run: `e9965` — Proof-Failure-Triggered Knowledge Acquisition: A Demand-Driven Approach to Auditable Neuro-Symbolic Reasoning
>
> Full, verbatim record of every prompt the AI Inventor pipeline gave the agent(s) in this substep — system-user, human-user and skill-input — in the order they landed. Nothing truncated.

## Task: `gen_art_research_1` (terminal_claude_agent)

### [1] SYSTEM-USER prompt · 2026-06-20 18:07:06 UTC

````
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
Conduct thorough, unbiased research on the given topic.
Adapt your investigation approach based on the research question and domain.
</task>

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

<critical_requirements>
1. SOURCE DIVERSITY - Consult MANY sources (10+), not just the first few results
2. AVOID SELECTION BIAS - Actively seek contradicting viewpoints, not just confirming ones
3. TRIANGULATE - Cross-reference claims across multiple independent sources
4. ACKNOWLEDGE UNCERTAINTY - Be honest about confidence levels and limitations
5. SYNTHESIZE - Produce a coherent answer that accounts for conflicting evidence
</critical_requirements>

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

Read and STRICTLY follow these skills: aii-web-tools.

<workspace>
Your workspace: `/ai-inventor/aii_data/runs/e9965/3_invention_loop/iter_1/gen_art/gen_art_research_1`

CRITICAL: Every file you create, write, or save MUST be inside this workspace directory (subdirectories OK). You MUST NOT write files anywhere outside this path — external paths are READ-ONLY. Use absolute paths for all file operations.

EVERY file write MUST start with `/ai-inventor/aii_data/runs/e9965/3_invention_loop/iter_1/gen_art/gen_art_research_1/`:
GOOD: `/ai-inventor/aii_data/runs/e9965/3_invention_loop/iter_1/gen_art/gen_art_research_1/file.py`, `/ai-inventor/aii_data/runs/e9965/3_invention_loop/iter_1/gen_art/gen_art_research_1/results/out.json`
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
id: gen_plan_research_1_idx1
type: research
title: >-
  Neuro-Symbolic Text Reasoning: Systems, Failure Mechanisms, and Proof-Driven Knowledge Acquisition Landscape
summary: >-
  Comprehensive research survey covering: (1) existing neuro-symbolic reasoning pipelines and their treatment of incomplete
  knowledge bases (ProSLM, LOGicalThought, LoRP, ILP-CoT, Elenchus); (2) Prolog meta-interpreter failure interception mechanisms
  and SWI-Prolog meta-level facilities; (3) CLUTRR and RuleTaker benchmark structure, evaluation protocols, and performance
  baselines; (4) hallucination detection and measurement methodologies (RAGAS, SelfCheckGPT, confidence calibration); (5)
  auditable proof trace construction and provenance annotation patterns; (6) first-order logic to Prolog conversion pipelines.
  Findings will identify gaps in existing systems that proof-failure-triggered querying can address, establish baseline evaluation
  metrics, and provide concrete implementation reference points.
runpod_compute_profile: cpu_light
question: >-
  What is the current state of neuro-symbolic text reasoning systems, and where are the critical gaps that demand-driven proof-failure-triggered
  LLM querying can address?
research_plan: |
  ## Stage 1: Landscape Survey of Neuro-Symbolic Reasoning Systems (3-4 searches, fetch 2-3 key papers)

  ### 1.1 Existing Upfront-Extraction Pipelines
  **Search targets:**
  - ProSLM (arXiv:2409.11589): Examine how it treats incomplete KBs, what happens when Prolog resolution fails, whether it triggers LLM queries mid-proof or only pre-proof
  - LOGicalThought (arXiv:2510.01530): Document its ErgoAI/symbolic graph approach, whether it supports dynamic fact injection, failure handling strategy
  - LoRP (July 2025, Knowledge-Based Systems): Study its FOL-to-Prolog translation, how it handles unknown predicates, whether it intercepts resolution failures
  - ILP-CoT (arXiv:2509.21874): Understand how it injects LLM facts into the ILP task formulation; is it during proof search or before?
  - Elenchus (2025 venue unclear): Trace the dialogue-based KB construction method; does it build KB before reasoning or interleave the two?

  **Key extraction:**
  - For each system: identify WHEN LLM participates (pre-proof, mid-proof, post-proof), HOW it handles missing facts (failure → LLM? or silent failure → wrong answer?), and WHETHER proof traces are annotated with source provenance
  - Document the baseline performance on CLUTRR/RuleTaker if reported
  - Identify what makes them NOT demand-driven (e.g., upfront extraction without failure-triggered interaction)

  ### 1.2 Prolog Meta-Interpreter and Failure Interception Mechanisms
  **Search targets:**
  - SWI-Prolog documentation (pldoc): catch/3, throw/1, failure-driven loops, trace/notrace, proof_statistics
  - Academic papers on Prolog meta-interpreters (solve_ad/2 with ancestor checking, cut handling, clause interception)
  - Implementation patterns for intercepting unresolvable subgoals without full proof reconstruction

  **Key extraction:**
  - Document the failure ports in Prolog (Call, Exit, Redo, Fail) and which are observable in a meta-interpreter
  - Identify low-overhead mechanisms to detect when a subgoal fails due to no matching clause vs. failed unification
  - Compile a reference implementation skeleton (in pseudocode) showing how catch/3 + assert/retract can inject dynamic clauses
  - Note limitations: does interception work for all clause types (rules with negation, cuts, if-then-else)?

  ---

  ## Stage 2: Benchmark and Evaluation Protocol Deep-Dive (2-3 searches, fetch papers)

  ### 2.1 CLUTRR Benchmark
  **Search targets:**
  - Original CLUTRR paper (arXiv:1908.06177): dataset size, query structure (kinship chains of length 2-5?), noise injection patterns
  - Recent CLUTRR usage in 2025 neuro-symbolic work: what are current state-of-the-art accuracies on each hop length?
  - CLUTRR's evaluation protocol: how is atomic fact extraction evaluated vs. multi-hop reasoning? What metrics are standard?

  **Key extraction:**
  - Document: (a) dataset composition (# stories, # relation types, # hop chain lengths); (b) train/test split strategy; (c) evaluation metrics used (accuracy per hop length? F1 at clause level?)
  - Identify which facts are explicitly stated in text vs. which require rule application (to understand where bridge facts fit)
  - Extract baseline numbers: pure LLM CoT accuracy, upfront-extraction-then-Prolog accuracy on full chains

  ### 2.2 RuleTaker Benchmark
  **Search targets:**
  - RuleTaker paper or re-used implementation: how many rules per problem? Problem size (facts + rules)? Answer space (yes/no/unknown)?
  - RuleTaker evaluation: what is the standard metric? F1? Accuracy? Per-rule-application correctness?
  - RuleTaker in 2025: what is SOTA on this benchmark for neuro-symbolic vs. pure LLM?

  **Key extraction:**
  - Document: (a) problem structure (synthetic or semi-natural?); (b) rule complexity (propositional vs. first-order?); (c) reasoning depth (# of rule applications per problem)
  - Identify whether RuleTaker requires closed-world assumption (unknown facts = false) or open-world (unknown facts = unknown)
  - Extract baseline accuracies for different depths

  ### 2.3 Evaluation Metrics for Multi-Hop Reasoning
  **Search targets:**
  - Multi-hop QA evaluation papers (MuSiQue, 2WikiMultiHopQA, HotpotQA methodology)
  - Step-level CoT evaluation protocol paper (arXiv:2603.22816 or similar)
  - Atomic fact precision/recall metrics: how are they computed when facts come from mixed sources (extraction vs. LLM)?

  **Key extraction:**
  - Compile standard metrics: EM, F1, Micro-F1, Macro-F1, P@K, MRR, and what each measures
  - Document the step-level evaluation protocol (necessity/sufficiency probes, shuffle tests) for CoT
  - Identify how to decompose "multi-hop accuracy" into atomic fact accuracy + rule application accuracy

  ---

  ## Stage 3: Hallucination Detection and Confidence Annotation (2-3 searches, fetch 1-2 papers)

  ### 3.1 Hallucination Measurement Methodologies
  **Search targets:**
  - RAGAS (arxiv paper or blog): what is the faithfulness metric exactly? How is it computed?
  - SelfCheckGPT paper (arXiv or venue): how does it measure consistency? What thresholds separate hallucination from non-hallucination?
  - FAITHKR paper: definition and computation methodology
  - Recent surveys on hallucination detection in RAG/reasoning (2025 papers)

  **Key extraction:**
  - For RAGAS: obtain the exact formula for Faithfulness (likely a fraction of supported claims)
  - For SelfCheckGPT: document the consistency-checking mechanism (multiple samples → disagreement → hallucination)
  - Identify metrics suitable for measuring LLM bridge-fact hallucination: what counts as "supported by document"? Does common-sense count?
  - Extract typical hallucination rates reported in literature (e.g., 20-50% for pure CoT)

  ### 3.2 Confidence Scoring and Calibration
  **Search targets:**
  - LLM confidence calibration survey or paper (arXiv:2409.18786 or similar)
  - Self-reported confidence: how do LLMs express probability? (token-level? explicit numeric? log-probability from token distribution?)
  - Calibration techniques: post-hoc scaling, temperature, ensemble methods

  **Key extraction:**
  - Document methods for extracting LLM confidence: (1) token probability of "yes" vs "no" vs "uncertain"; (2) explicit confidence request in prompt; (3) sampled consistency checks
  - Identify which is most robust: document which calibration methods are reliable under different conditions
  - Extract typical confidence miscalibration rates (e.g., models assign high confidence to wrong answers 30-40% of the time)

  ---

  ## Stage 4: Proof Trace, Provenance, and Auditable Reasoning (1-2 searches, fetch 1 paper)

  ### 4.1 Proof Trace and Provenance Graph Construction
  **Search targets:**
  - "From Agent Traces to Trust" survey (arXiv:2606.04990) or similar on provenance in LLM agents
  - Proof graph papers: how are authorization decision proof graphs constructed in formal systems?
  - Structured reasoning traces: what annotations are necessary for auditability?

  **Key extraction:**
  - Document the anatomy of a proof trace: nodes (subgoals/facts), edges (clause applications), metadata (source, timestamp, confidence)
  - Identify what metadata is essential for auditing: (a) provenance (document extraction vs. LLM bridge fact), (b) confidence, (c) subgoal that triggered it, (d) document span cited
  - Extract implementation patterns: directed acyclic graph (DAG) vs. tree vs. forest? Node labeling conventions?

  ### 4.2 Fact Provenance Annotation
  **Search targets:**
  - Information extraction provenance papers: how is source document span tracked for extracted facts?
  - ProbLog confidence-annotated clauses: syntax and semantics

  **Key extraction:**
  - Understand metadata schema for dynamic Prolog clauses: what fields are needed? (fact, source, confidence, subgoal_trigger, doc_span, timestamp)
  - Document how to serialize provenance in Prolog (atom_to_term for metadata? separate metadata table?)

  ---

  ## Stage 5: FOL-to-Prolog Conversion and Knowledge Representation (1-2 searches)

  ### 5.1 Natural Language to Prolog Conversion
  **Search targets:**
  - LOGICPO paper (arXiv:2506.18383): preference optimization for NL→FOL translation
  - Fine-tuned LLMs for formalization (arXiv:2509.22338)
  - Survey: how do recent systems handle ambiguity, quantifiers, modal operators?

  **Key extraction:**
  - Document common conversion challenges: (a) scope of quantifiers ("some X... Y" = ∃ vs. ∀?); (b) implicit universal rules ("animals breathe" = ∀x animal(x) → breathe(x)?); (c) negation ("no X" = ¬∃ vs. ∀¬?)
  - Identify which conversions require human intervention vs. which can be automated
  - Extract reference patterns for common sentence structures: "A is B", "A does X", "If A then B", etc.

  ### 5.2 OpenCyc and Upper Ontologies
  **Search targets:**
  - OpenCyc documentation: concept hierarchy, predicate list, CycL syntax
  - Usage of OpenCyc in neuro-symbolic pipelines: is it typically used, or is domain-specific ontology preferred?

  **Key extraction:**
  - Identify what OpenCyc provides: upper-level concept taxonomy (agent, event, physical object, etc.), common-sense facts, relationship types
  - Assess feasibility: is OpenCyc integration necessary for the pipeline, or is it optional for grounding?
  - Document CycL syntax if integration is planned

  ---

  ## Stage 6: Gap Analysis and Reference Implementation Patterns (Synthesis)

  ### 6.1 Identify Gaps in Existing Systems
  **Synthesis task:** Compare each system (ProSLM, LOGicalThought, LoRP, ILP-CoT, Elenchus) along these dimensions:
  - **(a) Timing of LLM participation**: upfront only vs. mid-proof vs. post-hoc repair
  - **(b) Failure detection mechanism**: does the system detect and intercept proof failures, or does it assume a complete KB?
  - **(c) Provenance tracking**: are LLM-supplied facts annotated with confidence and source?
  - **(d) Auditability**: can end-users trace each proof step to a document fact or LLM decision?
  - **(e) Hallucination measurement**: is the system evaluated for hallucination rate, or only for answer correctness?
  - **(f) Bridge fact precision**: when the LLM is queried, how scoped is the question (open-ended vs. closed-form yes/no)?

  **Output:** A table (in research_report.md) summarizing which gaps the hypothesis addresses, and which prior work comes closest to proof-failure-triggered querying.

  ### 6.2 Baseline Performance Targets
  **Synthesis task:** Compile SOTA numbers on CLUTRR and RuleTaker:
  - Best reported accuracy by system type (pure LLM CoT, upfront extraction, neuro-symbolic, graph-based)
  - Accuracy per hop length or rule depth (to identify where multi-hop reasoning breaks)
  - Hallucination rates reported (if any)

  **Output:** A baseline table in research_report.md showing what the proof-failure-triggered pipeline needs to beat.

  ### 6.3 Implementation Roadmap
  **Synthesis task:** From the meta-interpreter and failure detection research, sketch a high-level pseudocode implementation of:
  1. A Prolog meta-interpreter that intercepts failures
  2. A subgoal-to-NL-question converter
  3. A confidence scoring mechanism
  4. A proof trace graph builder

  **Output:** Reference pseudocode sections in research_report.md (not executable code; that's for the executor agent) showing:
  - How to wrap backward chaining to catch unresolvable subgoals
  - How to template a subgoal into a natural-language question
  - How to compile LLM answers into dynamic Prolog facts
  - How to attach metadata (source, confidence, trace link)

  ---

  ## Output Deliverables

  ### research_out.json (structured findings)
  **Schema:**
  ```json
  {
    "answer": "Multi-paragraph synthesis of findings; see research_report.md for full analysis",
    "sources": [
      {"title": "ProSLM: A Prolog Synergized Language Model", "url": "https://arxiv.org/abs/2409.11589", "relevance": "upfront-extraction baseline"},
      {"title": "CLUTRR: A Diagnostic Benchmark", "url": "https://arxiv.org/abs/1908.06177", "relevance": "primary benchmark"},
      ... (30-50 sources total, each with title, URL, relevance)
    ],
    "follow_up_questions": [
      "What LLM architectures and prompting strategies are optimal for generating high-precision answers to closed-form subgoal queries?",
      "How does the per-bridge-fact confidence score correlate with actual correctness? Is self-reported LLM confidence sufficient, or is sampling-based consistency needed?",
      "What is the overhead (in tokens, latency) of meta-interpreter interception vs. standard Prolog? Does it remain tractable for 3000-char documents?",
      "How do the proof traces of demand-driven querying compare in human readability and debuggability vs. upfront-extraction traces?"
    ]
  }
  ```

  ### research_report.md (narrative synthesis, 2000-3000 words)
  **Sections:**
  1. **Executive Summary**: Problem statement, gaps in SOTA, how proof-failure-triggered querying addresses each gap
  2. **Neuro-Symbolic Landscape**: Comparative table of ProSLM, LOGicalThought, LoRP, ILP-CoT, Elenchus
  3. **Benchmarks Deep-Dive**: CLUTRR and RuleTaker structure, evaluation protocols, SOTA accuracies
  4. **Failure Detection & Interception in Prolog**: Meta-interpreter techniques, catch/3 patterns, implementation options
  5. **Hallucination & Confidence**: RAGAS/SelfCheckGPT methods, LLM confidence calibration, typical rates in literature
  6. **Auditability & Proof Traces**: Provenance graph construction, metadata schema, reference patterns
  7. **Gap Analysis**: Table mapping hypothesis claims to prior work and identified gaps
  8. **Baseline Performance Table**: SOTA accuracies on CLUTRR/RuleTaker by system, accuracy by hop length
  9. **Implementation Roadmap**: Pseudocode sketches for (a) failure interception, (b) subgoal → question templating, (c) confidence scoring, (d) trace graph construction
  10. **Open Questions & Feasibility Check**: Lists follow-up questions for experiment design; flags potential blockers (e.g., if typical per-document bridge queries > 50, scalability concern)

  ---

  ## Search Strategy & Organization

  **Workflow:**
  1. **Parallel searches** (Stage 1-3): 8-10 web searches on ProSLM, LOGicalThought, LoRP, ILP-CoT, CLUTRR, RuleTaker, hallucination methods, confidence calibration
  2. **Sequential fetches** (after searches identify URLs): 2-4 PDF/paper fetches to extract specific details (benchmark structure, meta-interpreter examples, SOTA numbers)
  3. **Synthesis** (Stage 6): Build comparison tables, compile SOTA numbers, sketch pseudocode from findings

  **Quality gates:**
  - For each system, extract *at least* (a) timing of LLM participation, (b) failure handling mechanism, (c) whether provenance is tracked
  - For each benchmark, obtain (a) dataset size, (b) query structure, (c) evaluation metrics, (d) SOTA accuracy numbers
  - For hallucination methods, document (a) exact metric definition, (b) how it's computed, (c) typical rates in literature

  **Failure scenarios to track:**
  - If a system's paper is not publicly available: note this and flag that implementation details must be inferred
  - If benchmark SOTA numbers are not reported: cross-reference with follow-up papers or benchmark leaderboards
  - If hallucination rates are not explicitly reported: document the gap and note it as an open measurement challenge

  **Research report structure to guide executor:**
  - **For each comparison table**: have rows = systems, columns = dimensions (timing, failure detection, provenance, auditability, hallucination evaluation)
  - **For each benchmark section**: include (1) dataset overview, (2) query structure example, (3) evaluation metrics, (4) SOTA table, (5) key insights
  - **For implementation roadmap**: provide pseudocode for each module (failure interception, question templating, confidence scoring, trace graph building) with inline comments explaining key design decisions

  ---

  ## Expected Challenges & Mitigations

  1. **System paper availability**: If a 2025 system (e.g., LOGicalThought, LoRP, Elenchus) lacks a published paper, search for blog posts, GitHub repos, or ArXiv preprints.
  2. **SOTA numbers fragmentation**: Benchmarks may have multiple leaderboards and different evaluation protocols. Compile *all* reported numbers and flag discrepancies in the report.
  3. **Confidence scoring variations**: Different systems use different confidence representations (token probability, explicit score, ensemble consistency). Document all variants; note which are most reliable.
  4. **Provenance metadata diversity**: Systems may track provenance differently. Synthesize a union of fields and note which are essential vs. nice-to-have.

  ---

  ## Success Criteria for Research Artifact

  The research_report.md should enable the experiment executor to:
  1. **Understand the landscape**: Know what ProSLM, LOGicalThought, LoRP do, and what gaps remain
  2. **Replicate baselines**: Have SOTA numbers and evaluation protocols to compare against
  3. **Implement the pipeline**: Understand meta-interpreter failure interception patterns, confidence scoring methods, and proof trace construction
  4. **Measure success**: Have definitions for hallucination rate, multi-hop accuracy, atomic fact precision/recall, and auditability score
  5. **Debug failures**: Know which prior systems have faced similar challenges (e.g., confidence miscalibration) and how they were addressed
explanation: >-
  This research is foundational to the hypothesis. The pipeline design depends critically on understanding: (1) how existing
  neuro-symbolic systems handle incomplete knowledge (to identify why they don't demand-driven querying during proof search),
  (2) how Prolog meta-interpreters can intercept failures (to ground the technical feasibility), (3) what CLUTRR and RuleTaker
  actually measure (to set realistic performance targets), and (4) how hallucination and confidence are currently measured
  (to establish the baseline the demand-driven approach must beat). The research will also identify gaps in existing systems
  and provide reference implementations for the four core modules: failure interception, bridge fact querying, confidence
  annotation, and proof trace construction. This survey answers the question: 'Is proof-failure-triggered LLM querying feasible,
  and where in the neuro-symbolic landscape does it fit?' — essential context before the executor builds the pipeline.
</artifact_plan>

<investigation_process>
1. DIVERGE: Brainstorm multiple angles/framings of the question before searching. Think across fields — what adjacent domains might have relevant insights?
2. SEARCH: Multiple queries per angle with different phrasings to discover the landscape
3. FETCH: Read promising URLs at high level. Snippets are NOT enough — fetch full pages
4. DETAIL: aii-web-tools fetch_grep for specifics from key pages/PDFs
5. CONTRAST: Actively try to disprove your emerging conclusions. Search with different phrasings, "[topic] criticism", "[topic] limitations". Check across fields — the same finding may exist under different names
6. SYNTHESIZE: Integrate into balanced conclusion
7. ITERATE: Expect to repeat steps 2-6 if findings are incomplete or one-sided. Don't settle on first results
8. SUMMARIZE: Output JSON must include 'title' and 'summary' fields
</investigation_process>

<output_requirements>
- Write research_out.json to your workspace with all findings
- Provide your finding as clear prose WITH NUMBERED CITATIONS
- EVERY factual claim must have a citation number in brackets: [1], [2], [1, 3], etc.
- Include BOTH supporting AND contradicting evidence
- Be explicit about confidence level and what would change it
- End with follow-up questions for further investigation
</output_requirements>

<repo_upload_exclusions>
Your finished workspace is published to a public GitHub repo. If it will hold files that should NOT be published — content-addressed caches (e.g. a `cache/` directory of thousands of hash-named files), large transient intermediates, model checkpoints, or scratch downloads — list regex patterns for them in the `upload_ignore_regexes` output field. Each pattern is matched against a path RELATIVE to your workspace root in POSIX form (e.g. `(^|/)cache/`, `(^|/)checkpoints/`). They apply on top of the built-in exclusions; leave the field empty if every workspace file should be published. Do NOT use this to hide real deliverables (code, results, datasets the paper relies on) — only genuine cache/scratch bulk.
</repo_upload_exclusions>

Research everything specified in the artifact plan, but you may also investigate additional relevant aspects beyond what's listed. Investigate this question thoroughly.

---

Output the result as JSON to: `./.terminal_claude_agent_struct_out.json`

JSON Schema:
```json
{
  "$defs": {
    "ResearchExpectedFiles": {
      "description": "All expected output files from research artifact.",
      "properties": {
        "output": {
          "description": "Path to research output JSON. Example: 'research_out.json'",
          "title": "Output",
          "type": "string"
        }
      },
      "required": [
        "output"
      ],
      "title": "ResearchExpectedFiles",
      "type": "object"
    },
    "Source": {
      "description": "A source used in the research.",
      "properties": {
        "index": {
          "description": "Citation number (1, 2, 3, ...)",
          "title": "Index",
          "type": "integer"
        },
        "url": {
          "description": "Full URL of the source",
          "title": "Url",
          "type": "string"
        },
        "title": {
          "description": "Title of the article/page",
          "title": "Title",
          "type": "string"
        },
        "summary": {
          "description": "Brief summary of what this source contributed",
          "title": "Summary",
          "type": "string"
        }
      },
      "required": [
        "index",
        "url",
        "title",
        "summary"
      ],
      "title": "Source",
      "type": "object"
    }
  },
  "description": "Research artifact \u2014 structured output + file metadata.\n\nConducts thorough web research using the aii-web-tools skill.\nReturns structured JSON output with citations.",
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
      "$ref": "#/$defs/ResearchExpectedFiles",
      "description": "All output files you created. Must include research_out.json with your research findings."
    },
    "upload_ignore_regexes": {
      "description": "Regex patterns for workspace paths that must NOT be published to the GitHub repo, matched against each file's path relative to this artifact's workspace root (POSIX form, e.g. 'cache/abc.json'). Applied ON TOP OF the deploy step's built-in exclusions. Use this for executor-specific caches, large transient intermediates, or content-addressed blob stores (e.g. a cache/ dir of thousands of hash-named files) that would bloat the repo. Examples: ['(^|/)cache/', '(^|/)\\\\.weight_cache/', '(^|/)checkpoints/']. Leave empty if every workspace file should be published.",
      "items": {
        "type": "string"
      },
      "title": "Upload Ignore Regexes",
      "type": "array"
    },
    "answer": {
      "description": "Comprehensive answer with NUMBERED CITATIONS. Cite sources by number: 'Claim [1].' or 'According to [2, 3]...'",
      "title": "Answer",
      "type": "string"
    },
    "sources": {
      "description": "All sources used, with index matching citation numbers in answer",
      "items": {
        "$ref": "#/$defs/Source"
      },
      "title": "Sources",
      "type": "array"
    },
    "follow_up_questions": {
      "description": "2-3 follow-up questions that emerged from the investigation",
      "items": {
        "type": "string"
      },
      "title": "Follow Up Questions",
      "type": "array"
    }
  },
  "required": [
    "out_expected_files",
    "answer",
    "sources",
    "follow_up_questions"
  ],
  "title": "ResearchArtifact",
  "type": "object"
}
```

IMPORTANT: This task is NOT complete until you Write `./.terminal_claude_agent_struct_out.json`.
````

### [2] HUMAN-USER prompt · 2026-06-20 18:07:06 UTC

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

### [3] SKILL-INPUT — aii-web-tools · 2026-06-20 18:07:22 UTC

The agent loaded the **aii-web-tools** skill; its `SKILL.md` (the instructions injected into the agent's context) follows verbatim.

````
---
name: aii-web-tools
description: "Web research toolkit: web search (Serper/Google), web page fetch as markdown (HTML and PDF), and regex grep over full page/PDF text. Use whenever a task needs to search the web, read a page, mine a paper/PDF, verify citations, or extract exact quotes, numbers, or methodology from a URL."
---

## Web tools

You have three web capabilities: **search**, **fetch**, and **grep** (exact
regex extraction over a full page or PDF).

**Pick where they come from, in this order:**

1. **If you have built-in `WebSearch` / `WebFetch` tools, PREFER those over the
   scripts below.** They may be **deferred tools** (listed by name but with
   schemas not yet loaded) — if so, call `ToolSearch("select:WebSearch,WebFetch")`
   ONCE to load them, then use them normally. Do not skip them just because they
   need that one extra load step; they are the preferred path. Pair them with the
   `aii_web_tools__fetch_grep` script below when you need exact text / numbers /
   methodology that a summary would miss, or when reading a PDF.
2. **Only if you have NO built-in `WebSearch` / `WebFetch`** (e.g. the OpenHands
   backend), use the scripts in this skill (below). They are our own
   implementations — Serper.dev for search, html2text + PyMuPDF for fetch, and
   regex grep over the full document text. They work without any built-in web
   tools.

Workflow either way: **search** (discover) → **fetch** (read for the gist) →
**grep** (pull exact details / read PDFs).

---

## Running the scripts

Run every script with the skill's pre-provisioned interpreter (it already has
`requests`, `html2text`, `pymupdf`, `python-dotenv`). Set `PY` once:

```bash
export SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-web-tools"
export PY="$SKILL_DIR/../.ability_client_venv/bin/python"
```

### 1. Search the web (Serper.dev / Google)

```bash
$PY "$SKILL_DIR/scripts/aii_fast_web_search.py" --query "neuro-symbolic FOL translation LLM" --max-results 10
```

Returns ranked title / URL / snippet lines. Use it first to scan the
landscape; snippets are for discovery only — fetch a page before judging it.

### 2. Fetch a page as markdown (HTML or PDF)

```bash
$PY "$SKILL_DIR/scripts/aii_fast_web_fetch.py" fetch --url "https://arxiv.org/abs/2303.11366" --max-chars 10000
```

`--max-chars` caps output (default 10000); `--char-offset N` pages further in.
Handles PDFs transparently via PyMuPDF.

### 3. Grep a page or PDF (exact regex extraction)

```bash
$PY "$SKILL_DIR/scripts/aii_fast_web_fetch.py" grep --url "https://arxiv.org/pdf/2303.11366" --pattern "verbal reinforcement" --max-matches 20 --context-chars 200
```

Returns only the matching sections with surrounding context — the right tool
for exact numbers, table values, methodology, or long PDFs where a summary
would lose the detail. `-i` for case-insensitive.

**Parallelize** independent searches/fetches in one turn; only sequence a
fetch after the search that produced its URL.

---

## Notes

- The scripts call our ability server. If a script prints
  `Ability service not available`, the server is down — say so rather than
  silently improvising a different search method.
- Do **not** hand-roll your own `requests`/scraping for search when these
  tools are available: Serper returns clean Google results and the fetch/grep
  scripts already handle HTML, PDFs, and encoding.
````

### [4] SYSTEM-USER prompt · 2026-06-20 18:14:53 UTC

```
<validation-feedback>
Attempt 1 failed validation.

Schema validation found 2 problems — fix ALL of them at once:
  - at `layman_summary`: "This research examines how current systems combine AI language models with logical reasoning engines (like Prolog). It identifies a key gap: existing systems don't automatically fix missing knowledge during reasoning. The report provides a technical roadmap for building systems that automatically query LLMs to recover from proof failures, including practical implementation patterns and benchmark baselines." is too long (at most 250 characters, got 409)
  - at `title`: 'Neuro-Symbolic Text Reasoning: SOTA Landscape and Proof-Failure-Triggered Knowledge Acquisition Gap Analysis' is too long (at most 90 characters, got 108)
Every required field must be present and every field type must match the schema.

Please use the Write tool to overwrite `.terminal_claude_agent_struct_out.json` with corrected JSON. Do not invent new fields; match the schema you were given.
</validation-feedback>
```

## Task: `gen_art_dataset_1` (terminal_claude_agent)

### [1] SYSTEM-USER prompt · 2026-06-20 18:07:07 UTC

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
Find, evaluate, and prepare high-quality datasets for the research experiment.
Adapt your search strategy based on the hypothesis and domain requirements.
</task>

<common_mistakes_to_avoid>
Critical pitfalls from past runs. MUST check for and avoid each one.

**1. Picking Obscure or Unusable Datasets**
Do NOT select datasets just because they match a keyword. Red flags: very few downloads (<100), no documentation (dataset card, paper, or GitHub page). Prefer well-used datasets (not necessarily popular or widely known) with clear documentation.
CHECK: >100 downloads? Has documentation? If any "no" → find a better dataset.

**2. Fabricating Dataset Provenance**
Do NOT invent justifications for why a dataset is relevant. If a dataset name contains a number (e.g., "797"), do NOT assume it refers to a specific benchmark suite, OpenML ID, or paper without verification. In past runs, an agent assumed "797" referred to "OpenML benchmark suite 797" with zero evidence, then fabricated a rationale. This was completely false.
CHECK: Can you cite a specific, verifiable source (paper, benchmark page, dataset card) confirming this dataset is what you claim? If not, do not make provenance claims.

**3. Not Verifying Dataset Usefulness**
Always sanity-check that a dataset is actually suitable for the task before committing. Download a sample, inspect the features, and run a quick baseline appropriate for the domain. If the dataset lacks signal or structure for the hypothesis being tested, the entire experiment is wasted.

**4. Settling for the Only Search Result**
If your search returns only 1-2 results, your search terms are too narrow. Broaden your queries, try different keyword combinations, or search for well-known benchmark datasets in the domain. A single obscure result from a narrow query should never be your final choice.
CHECK: Fewer than 5 candidate datasets? Run additional searches with broader or different terms before making a selection.
</common_mistakes_to_avoid>

<critical_requirements>
- Keep final response under 300 characters
</critical_requirements>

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
Your workspace: `/ai-inventor/aii_data/runs/e9965/3_invention_loop/iter_1/gen_art/gen_art_dataset_1`

CRITICAL: Every file you create, write, or save MUST be inside this workspace directory (subdirectories OK). You MUST NOT write files anywhere outside this path — external paths are READ-ONLY. Use absolute paths for all file operations.

EVERY file write MUST start with `/ai-inventor/aii_data/runs/e9965/3_invention_loop/iter_1/gen_art/gen_art_dataset_1/`:
GOOD: `/ai-inventor/aii_data/runs/e9965/3_invention_loop/iter_1/gen_art/gen_art_dataset_1/file.py`, `/ai-inventor/aii_data/runs/e9965/3_invention_loop/iter_1/gen_art/gen_art_dataset_1/results/out.json`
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
id: gen_plan_dataset_1_idx2
type: dataset
title: CLUTRR and RuleTaker Dataset Acquisition and Standardization Plan
summary: >-
  Acquire CLUTRR (kinship multi-hop reasoning, 70k examples, 18 relation types) and RuleTaker (rule-based logical deduction,
  708k examples across 5 variants) from HuggingFace; normalize both to a unified JSON schema with fields {document_text, query,
  ground_atomic_facts, gold_proof_chain, expected_answer, multi_hop_depth, data_split}; generate mini (100 examples), full,
  and preview splits; validate schema compliance and document statistics (length distribution, query complexity, chain depths).
runpod_compute_profile: cpu_heavy
ideal_dataset_criteria: >-
  Multi-hop logical reasoning benchmarks with (1) explicit proof chains or intermediate reasoning steps, (2) ground-truth
  atomic facts extracted from narrative or rule context, (3) diverse query complexities (2-10 hops typical), (4) clean structure
  with train/dev/test splits, (5) >50k examples for robust evaluation, (6) both document-extraction and rule-application reasoning
  paradigms. Prefer semi-synthetic or fully synthetic to control noise and ensure ground-truth completeness.
dataset_search_plan: |-
  1. PRIMARY: CLUTRR dataset
     - Source: HuggingFace (huggingface.co/datasets/CLUTRR/v1) and GitHub (kliang5/CLUTRR_huggingface_dataset)
     - Size: 70,631 rows across 6 train/val/test configurations
     - Key splits to use: gen_train234_test2to10 (most balanced for multi-hop depth 2-10)
     - Format: Already structured with story, query, target_text, proof_state, task_name
     - Download via: datasets.load_dataset('CLUTRR/v1', 'gen_train234_test2to10')
     - Fallback: Use GitHub raw JSON files if HF download fails

  2. PRIMARY: RuleTaker dataset
     - Source: HuggingFace (huggingface.co/datasets/tasksource/ruletaker) from TaskSource or official AllenAI repo
     - Size: 707,935 rows (480k train, 75.9k dev, 152k test)
     - Variants: 5 complexity levels (depth-0 through depth-4+) in 'config' field
     - Format: context (facts+rules), question (statement to prove), label (entailment/not_entailment), config (complexity)
     - Download via: datasets.load_dataset('tasksource/ruletaker')
     - Alternative: Direct JSON from https://github.com/allenai/ruletaker for access to proof trees (SDD format)

  3. SCHEMA NORMALIZATION STRATEGY:
     - Create unified target schema with: document_text, query, ground_atomic_facts, gold_proof_chain, expected_answer, multi_hop_depth, data_split, source_dataset, reasoning_type
     - For CLUTRR: document_text=story, query=(query field), ground_atomic_facts=(parsed from proof_state), gold_proof_chain=(proof_state as list of inference steps), expected_answer=target_text, multi_hop_depth=(inferred from proof_state length or task_name depth), reasoning_type='kinship'
     - For RuleTaker: document_text=context, query=question, ground_atomic_facts=(parsed facts from context), gold_proof_chain=(reconstructed from proof tree if available, else empty), expected_answer=label, multi_hop_depth=(extracted from config depth level), reasoning_type='rule_based'
     - Parse proof_state in CLUTRR and proof field in RuleTaker to extract proof chain as ordered list of intermediate facts/rule firings

  4. DATA PREPARATION PIPELINE:
     a. Download both datasets using datasets library (with timeout/retry for robustness)
     b. Load into pandas DataFrames for exploration and analysis
     c. For CLUTRR: Extract all available train/val/test splits from gen_train234_test2to10 configuration (primary); optionally include robustness variants (supporting/irrelevant/disconnected) as separate folds
     d. For RuleTaker: Load all variants (depth-0 through depth-4) and stratify by complexity; keep config field to track reasoning depth
     e. Parse proof structures (CLUTRR proof_state, RuleTaker proof/SDD trees) into ordered lists of reasoning steps
     f. Extract ground_atomic_facts as facts mentioned in document_text (for CLUTRR, facts in story; for RuleTaker, facts in context field)
     g. Normalize all multi_hop_depth to numeric (2-10 for CLUTRR, 0-4 for RuleTaker)

  5. SCHEMA VALIDATION & STATISTICS:
     a. Validate every row against target JSON schema using jsonschema library
     b. Report schema compliance: % rows passing validation, % missing/malformed proof_chain fields
     c. Compute per-dataset statistics:
        - Row counts by split (train/dev/test)
        - Document length distribution (mean, median, std, min, max characters)
        - Query complexity distribution (number of tokens, proof chain length in steps)
        - Multi-hop depth distribution (histogram of chain lengths 2-10)
        - Vocabulary size (unique predicates/relations in ground_atomic_facts)
        - Answer distribution (class balance for CLUTRR relations, entailment ratio for RuleTaker)
     d. Cross-dataset statistics: Compare depth distributions, vocabulary overlap, average proof lengths

  6. OUTPUT SPLITS:
     a. MINI (100 examples for rapid prototyping):
        - Stratified sample: 50 CLUTRR + 50 RuleTaker
        - Balanced by multi_hop_depth (e.g., 25% depth 2-3, 25% depth 4-5, 25% depth 6-7, 25% depth 8-10)
        - Output: mini_split.json (100 rows)
     b. FULL (all rows for complete evaluation):
        - Concatenate CLUTRR gen_train234_test2to10 all splits + RuleTaker all variants
        - Maintain source_dataset and reasoning_type fields for filtering
        - Output: full_split.json (~778k rows)
     c. PREVIEW (1000 examples for qualitative inspection):
        - Stratified by source_dataset (50% CLUTRR, 50% RuleTaker) and multi_hop_depth
        - Output: preview_split.json (1000 rows)

  7. VALIDATION & QUALITY CHECKS:
     a. Verify no duplicate rows within or across splits
     b. Verify train/dev/test don't overlap (check by document_text hash)
     c. Verify every row has non-empty document_text, query, expected_answer
     d. Verify multi_hop_depth in reasonable range (2-10 for CLUTRR, 0-4 for RuleTaker)
     e. Verify proof_chain is either empty string or valid JSON array of strings
     f. Sample 50 rows from each dataset and manually inspect story/query/expected_answer for reasonableness
     g. Check no unintended data corruption (e.g., encoding errors, truncation)

  8. OUTPUT STRUCTURE:
     - data_out.json: Full concatenated dataset, all rows, single JSONL format (one row per line)
     - dataset_statistics.json: Dictionary with counts, distributions, and schema compliance metrics
     - README.md: Document dataset provenance (URLs, download dates), schema definition, statistics summary, known limitations
     - Maintain .metadata/ folder with split assignments for reproducibility

  9. FALLBACK & ERROR HANDLING:
     - If HuggingFace download times out: Retry up to 3 times with exponential backoff (5s, 10s, 20s)
     - If proof parsing fails for a row: Log the row ID, mark proof_chain=[], continue (don't skip row)
     - If schema validation fails for >5% of rows: Halt and report which fields are problematic
     - If disk space insufficient (>500MB uncompressed): Compress intermediate files and stream process in chunks

  10. EXPECTED OUTCOMES:
      - Deliverable 1: data_out.json with ~778k rows, fully standardized to unified schema
      - Deliverable 2: dataset_statistics.json documenting size, distributions, compliance, comparison
      - Deliverable 3: README.md with schema definition, source references, quality notes
      - Deliverable 4: mini_split.json (100 rows, ready for rapid prototyping)
      - Deliverable 5: preview_split.json (1000 rows for inspection)
target_num_datasets: 2
</artifact_plan>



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

<available_data_sources>
Use the sources appropriate to your task. Read the relevant skill file BEFORE using each source.

- **HuggingFace Hub** (HF) — ML datasets (NLP, vision, tabular, benchmarks)
- **Our World in Data** (OWID) — Global statistics (energy, health, economics, environment, demographics)
- **Alternate methods** — Python/shell (sklearn.datasets, openml, direct URL, APIs, etc.)

If the plan specifies a source or one fits better, use it.
You may combine sources. Use web search (aii-web-tools skill) to research candidates (background, papers, provenance) — NOT to find/download datasets.
</available_data_sources>

<available_domain_handbooks>
If your domain has a handbook, read the relevant skill file BEFORE working on that domain.

- **Multi-LLM Agents** — dataset selection, evaluation metrics, agent orchestration patterns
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
TODO 2. Read skill files for your data sources (see <available_data_sources>) and domain handbook if applicable (see <available_domain_handbooks>). Based on plan and context, decide which source(s) to use. Include everything specified in the artifact plan, but you may also collect additional relevant data beyond what's listed. Run 16 diverse searches across chosen source(s) — BROAD, GENERAL terms, not very specific. Parallelize where supported.
TODO 3. Identify the 8 most promising datasets. IMPORTANT: Only consider datasets under 300MB. Preview/inspect sample rows for each candidate. Parallelize previews.
TODO 4. Research each candidate BEFORE choosing which to download. For each, search the web (aii-web-tools skill): dataset name, papers citing it, original source/task, popularity. Red flags: no search results, no papers, anonymized features (F1, F2...), <100 downloads, no documentation. Green flags: papers using it, clear documentation, meaningful features, established benchmark. Also consider: will features/structure allow meaningful evaluation of the planned method?
TODO 5. Decide which to KEEP vs DISCARD. Look for: clear structure, relevant fields, quality examples matching requirements, confirmed provenance. Determine which 4 datasets have the most suitable data. Download and save to `temp/datasets/`. Parallelize downloads.
</todos>
```

### [2] HUMAN-USER prompt · 2026-06-20 18:07:07 UTC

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

### [3] SKILL-INPUT — aii-python · 2026-06-20 18:07:37 UTC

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

### [4] SKILL-INPUT — aii-long-running-tasks · 2026-06-20 18:07:41 UTC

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

### [5] SKILL-INPUT — aii-json · 2026-06-20 18:07:41 UTC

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

### [6] SKILL-INPUT — aii-file-size-limit · 2026-06-20 18:07:45 UTC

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

### [7] SKILL-INPUT — aii-use-hardware · 2026-06-20 18:07:47 UTC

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

### [8] SKILL-INPUT — aii-parallel-computing · 2026-06-20 18:07:53 UTC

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

### [9] SKILL-INPUT — aii-hf-datasets · 2026-06-20 18:07:59 UTC

The agent loaded the **aii-hf-datasets** skill; its `SKILL.md` (the instructions injected into the agent's context) follows verbatim.

````
---
name: aii-hf-datasets
description: Searches, previews, and downloads datasets from HuggingFace Hub. Use when user needs machine learning datasets, training data, HuggingFace datasets, dataset discovery, or .parquet/.json exports.
---

## Contents

- Workflow (3-phase dataset discovery)
- Scripts (Search, Preview, Download)

**IMPORTANT - Parallel execution:** GNU `parallel` subshells do NOT inherit `source activate`. Use `export` for variables and **single-quoted** command templates so parallel's subshells can resolve them:
```
export SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-hf-datasets"
export PY="$SKILL_DIR/../.ability_client_venv/bin/python"
```

---

## Workflow: 3-Phase Dataset Discovery

### Phase 1: Search for Datasets
Find datasets with metadata (configs, splits, features, sizes)
```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-hf-datasets" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_hf_search_datasets.py --query "sentiment analysis" --limit 5
```

### Phase 2: Preview Dataset (if promising)
Inspect metadata AND sample rows in one call
```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-hf-datasets" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_hf_preview_datasets.py openai/gsm8k
```

### Phase 3: Download Dataset (if suitable)
Download after reviewing the preview
```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-hf-datasets" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_hf_download_datasets.py openai/gsm8k --config main --split train
```

---

## Scripts

### Search HuggingFace Datasets (aii_hf_search_datasets.py)

Search and discover datasets on HuggingFace Hub.

**Example input:**
```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-hf-datasets" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_hf_search_datasets.py --query "text classification" --limit 5
```

**Parallel execution (multiple queries):**

IMPORTANT: Use full python path with GNU parallel (venv activate does NOT work in parallel subshells):
```bash
export SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-hf-datasets" && \
export PY="$SKILL_DIR/../.ability_client_venv/bin/python" && \
export S="$SKILL_DIR/scripts/aii_hf_search_datasets.py" && \
parallel -j 10 -k --group --will-cite '$PY $S --query {} --limit 3' ::: 'sentiment' 'classification' 'translation'
```

**Example output:**
```
Found 5 dataset(s) for query='text classification'

============================================================
Dataset 1: stanfordnlp/imdb
Downloads: 2,500,000 | Likes: 1,234
Description: Large Movie Review Dataset for binary sentiment classification...
Tags: text-classification, en, sentiment-analysis
```

**Result fields per dataset:**

Each entry in ``results`` carries:

- ``id`` / ``downloads`` / ``likes`` / ``tags`` / ``description`` — standard
  HF metadata
- ``has_loader_script`` (bool) — repo ships a top-level ``<repo>.py`` loader.
  ``datasets>=3`` won't run these directly; the dataset is reachable only
  via the Datasets Server's pre-converted parquet shards. Treat as a yellow
  flag.
- ``loadable`` (bool) — **prefer datasets where this is ``True``.** Means
  the dataset is reachable via *some* path: either native parquet (no
  script) or HF auto-converted the script's output to parquet. When
  ``False``, the script needs deps HF can't install (e.g. ``conllu``,
  custom audio decoders) and ``aii_hf_datasets__download_datasets`` will
  fail — pick a different candidate.

**Parameters:**

`--query` (optional)
- Search query string
- Example: `--query "sentiment analysis"`

`--limit` (optional)
- Maximum number of results (default: 5)

`--tags` (optional)
- Filter by tags (comma-separated)
- Format: `category:value`
- Examples: `language:en`, `task_categories:text-classification`

`--sort` (optional)
- Sort by field: `downloads`, `likes` (default: downloads)

**Tips:**
- Search displays full dataset metadata
- Use tags to filter: `--tags "language:en,task_categories:translation"`

---

### Preview HuggingFace Dataset (aii_hf_preview_datasets.py)

Inspect a specific dataset - shows metadata AND sample rows.

**Example input:**
```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-hf-datasets" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_hf_preview_datasets.py openai/gsm8k --num-rows 5
```

**Parallel execution (multiple datasets):**

IMPORTANT: Use full python path with GNU parallel:
```bash
export SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-hf-datasets" && \
export PY="$SKILL_DIR/../.ability_client_venv/bin/python" && \
export S="$SKILL_DIR/scripts/aii_hf_preview_datasets.py" && \
parallel -j 10 -k --group --will-cite '$PY $S {} --num-rows 3' ::: 'openai/gsm8k' 'imdb' 'squad'
```

**Example output:**
```
============================================================
Dataset: openai/gsm8k
============================================================
Downloads: 425,109 | Likes: 1,102

Description: GSM8K (Grade School Math 8K) is a dataset of 8.5K high quality
linguistically diverse grade school math word problems...

Configs: main, socratic

--- Sample Rows (train) ---
Columns: question, answer

Row 1:
  question: Natalia sold clips to 48 of her friends in April...
  answer: Natalia sold 48/2 = <<48/2=24>>24 clips in May...
```

**Parameters:**

`dataset_id` (required, positional)
- HuggingFace dataset ID
- Examples: `openai/gsm8k`, `glue`, `imdb`

`--config` (optional)
- Dataset configuration/subset name
- Auto-detects first config if not specified

`--split` (optional)
- Split to preview (default: `train`)

`--num-rows` (optional)
- Number of sample rows (default: 5, max: 20)

**Tips:**
- Use after search to verify data structure
- Streaming mode - doesn't download full dataset

---

### Download HuggingFace Dataset (aii_hf_download_datasets.py)

Download datasets and save to files.

**Example input:**
```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-hf-datasets" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_hf_download_datasets.py openai/gsm8k --config main --split train
```

**Parallel execution (multiple datasets):**

IMPORTANT: Use full python path with GNU parallel. Use `eval {}` pattern when datasets need different flags (e.g. `--config`):
```bash
export SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-hf-datasets" && \
export PY="$SKILL_DIR/../.ability_client_venv/bin/python" && \
export S="$SKILL_DIR/scripts/aii_hf_download_datasets.py" && \
parallel -j 10 -k --group --will-cite 'eval {}' ::: '$PY $S openai/gsm8k --config main --split train' '$PY $S imdb --split train' '$PY $S squad --split train'
```

**Example output:**
```
Downloaded: openai/gsm8k

  train:
    Rows: 7,473
    Preview: temp/datasets/preview_openai_gsm8k_main_train.json
    Mini: temp/datasets/mini_openai_gsm8k_main_train.json
    Full: temp/datasets/full_openai_gsm8k_main_train.json
```

**Parameters:**

`dataset_id` (required, positional)
- HuggingFace dataset ID
- Examples: `openai/gsm8k`, `imdb`

`--config` (optional)
- Dataset configuration/subset name
- Use preview to see available configs

`--split` (optional)
- Specific split to load (e.g., `train`, `test`)
- If not specified, loads all splits

`--output-dir` (optional)
- Output directory (default: `temp/datasets/`)

**Output files (auto-saved):**
1. **Preview**: `preview_{dataset}_{split}.json` - 3 truncated rows - **READ THIS** for quick inspection
2. **Mini**: `mini_{dataset}_{split}.json` - 3 full rows - for development/testing
3. **Full**: `full_{dataset}_{split}.json` - All rows - **DO NOT READ directly** - use as input path for code

**Tips:**
- Only read preview file directly with Read tool
- Mini and full are input paths for processing code

**If the script fails** with a connection error (ability server not running): create a local `.venv`, install server deps from `server_requirements.txt` into it, then import the `@aii_ability` function from the script and call it directly — bypassing the server:
```bash
uv venv .venv --python=3.12 && uv pip install --python=.venv/bin/python -r "$SKILL_DIR/scripts/server_requirements.txt"
```
````

### [10] SYSTEM-USER prompt · 2026-06-20 18:14:09 UTC

````
<workspace>
Your workspace: `/ai-inventor/aii_data/runs/e9965/3_invention_loop/iter_1/gen_art/gen_art_dataset_1`

CRITICAL: Every file you create, write, or save MUST be inside this workspace directory (subdirectories OK). You MUST NOT write files anywhere outside this path — external paths are READ-ONLY. Use absolute paths for all file operations.

EVERY file write MUST start with `/ai-inventor/aii_data/runs/e9965/3_invention_loop/iter_1/gen_art/gen_art_dataset_1/`:
GOOD: `/ai-inventor/aii_data/runs/e9965/3_invention_loop/iter_1/gen_art/gen_art_dataset_1/file.py`, `/ai-inventor/aii_data/runs/e9965/3_invention_loop/iter_1/gen_art/gen_art_dataset_1/results/out.json`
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
id: gen_plan_dataset_1_idx2
type: dataset
title: CLUTRR and RuleTaker Dataset Acquisition and Standardization Plan
summary: >-
  Acquire CLUTRR (kinship multi-hop reasoning, 70k examples, 18 relation types) and RuleTaker (rule-based logical deduction,
  708k examples across 5 variants) from HuggingFace; normalize both to a unified JSON schema with fields {document_text, query,
  ground_atomic_facts, gold_proof_chain, expected_answer, multi_hop_depth, data_split}; generate mini (100 examples), full,
  and preview splits; validate schema compliance and document statistics (length distribution, query complexity, chain depths).
runpod_compute_profile: cpu_heavy
ideal_dataset_criteria: >-
  Multi-hop logical reasoning benchmarks with (1) explicit proof chains or intermediate reasoning steps, (2) ground-truth
  atomic facts extracted from narrative or rule context, (3) diverse query complexities (2-10 hops typical), (4) clean structure
  with train/dev/test splits, (5) >50k examples for robust evaluation, (6) both document-extraction and rule-application reasoning
  paradigms. Prefer semi-synthetic or fully synthetic to control noise and ensure ground-truth completeness.
dataset_search_plan: |-
  1. PRIMARY: CLUTRR dataset
     - Source: HuggingFace (huggingface.co/datasets/CLUTRR/v1) and GitHub (kliang5/CLUTRR_huggingface_dataset)
     - Size: 70,631 rows across 6 train/val/test configurations
     - Key splits to use: gen_train234_test2to10 (most balanced for multi-hop depth 2-10)
     - Format: Already structured with story, query, target_text, proof_state, task_name
     - Download via: datasets.load_dataset('CLUTRR/v1', 'gen_train234_test2to10')
     - Fallback: Use GitHub raw JSON files if HF download fails

  2. PRIMARY: RuleTaker dataset
     - Source: HuggingFace (huggingface.co/datasets/tasksource/ruletaker) from TaskSource or official AllenAI repo
     - Size: 707,935 rows (480k train, 75.9k dev, 152k test)
     - Variants: 5 complexity levels (depth-0 through depth-4+) in 'config' field
     - Format: context (facts+rules), question (statement to prove), label (entailment/not_entailment), config (complexity)
     - Download via: datasets.load_dataset('tasksource/ruletaker')
     - Alternative: Direct JSON from https://github.com/allenai/ruletaker for access to proof trees (SDD format)

  3. SCHEMA NORMALIZATION STRATEGY:
     - Create unified target schema with: document_text, query, ground_atomic_facts, gold_proof_chain, expected_answer, multi_hop_depth, data_split, source_dataset, reasoning_type
     - For CLUTRR: document_text=story, query=(query field), ground_atomic_facts=(parsed from proof_state), gold_proof_chain=(proof_state as list of inference steps), expected_answer=target_text, multi_hop_depth=(inferred from proof_state length or task_name depth), reasoning_type='kinship'
     - For RuleTaker: document_text=context, query=question, ground_atomic_facts=(parsed facts from context), gold_proof_chain=(reconstructed from proof tree if available, else empty), expected_answer=label, multi_hop_depth=(extracted from config depth level), reasoning_type='rule_based'
     - Parse proof_state in CLUTRR and proof field in RuleTaker to extract proof chain as ordered list of intermediate facts/rule firings

  4. DATA PREPARATION PIPELINE:
     a. Download both datasets using datasets library (with timeout/retry for robustness)
     b. Load into pandas DataFrames for exploration and analysis
     c. For CLUTRR: Extract all available train/val/test splits from gen_train234_test2to10 configuration (primary); optionally include robustness variants (supporting/irrelevant/disconnected) as separate folds
     d. For RuleTaker: Load all variants (depth-0 through depth-4) and stratify by complexity; keep config field to track reasoning depth
     e. Parse proof structures (CLUTRR proof_state, RuleTaker proof/SDD trees) into ordered lists of reasoning steps
     f. Extract ground_atomic_facts as facts mentioned in document_text (for CLUTRR, facts in story; for RuleTaker, facts in context field)
     g. Normalize all multi_hop_depth to numeric (2-10 for CLUTRR, 0-4 for RuleTaker)

  5. SCHEMA VALIDATION & STATISTICS:
     a. Validate every row against target JSON schema using jsonschema library
     b. Report schema compliance: % rows passing validation, % missing/malformed proof_chain fields
     c. Compute per-dataset statistics:
        - Row counts by split (train/dev/test)
        - Document length distribution (mean, median, std, min, max characters)
        - Query complexity distribution (number of tokens, proof chain length in steps)
        - Multi-hop depth distribution (histogram of chain lengths 2-10)
        - Vocabulary size (unique predicates/relations in ground_atomic_facts)
        - Answer distribution (class balance for CLUTRR relations, entailment ratio for RuleTaker)
     d. Cross-dataset statistics: Compare depth distributions, vocabulary overlap, average proof lengths

  6. OUTPUT SPLITS:
     a. MINI (100 examples for rapid prototyping):
        - Stratified sample: 50 CLUTRR + 50 RuleTaker
        - Balanced by multi_hop_depth (e.g., 25% depth 2-3, 25% depth 4-5, 25% depth 6-7, 25% depth 8-10)
        - Output: mini_split.json (100 rows)
     b. FULL (all rows for complete evaluation):
        - Concatenate CLUTRR gen_train234_test2to10 all splits + RuleTaker all variants
        - Maintain source_dataset and reasoning_type fields for filtering
        - Output: full_split.json (~778k rows)
     c. PREVIEW (1000 examples for qualitative inspection):
        - Stratified by source_dataset (50% CLUTRR, 50% RuleTaker) and multi_hop_depth
        - Output: preview_split.json (1000 rows)

  7. VALIDATION & QUALITY CHECKS:
     a. Verify no duplicate rows within or across splits
     b. Verify train/dev/test don't overlap (check by document_text hash)
     c. Verify every row has non-empty document_text, query, expected_answer
     d. Verify multi_hop_depth in reasonable range (2-10 for CLUTRR, 0-4 for RuleTaker)
     e. Verify proof_chain is either empty string or valid JSON array of strings
     f. Sample 50 rows from each dataset and manually inspect story/query/expected_answer for reasonableness
     g. Check no unintended data corruption (e.g., encoding errors, truncation)

  8. OUTPUT STRUCTURE:
     - data_out.json: Full concatenated dataset, all rows, single JSONL format (one row per line)
     - dataset_statistics.json: Dictionary with counts, distributions, and schema compliance metrics
     - README.md: Document dataset provenance (URLs, download dates), schema definition, statistics summary, known limitations
     - Maintain .metadata/ folder with split assignments for reproducibility

  9. FALLBACK & ERROR HANDLING:
     - If HuggingFace download times out: Retry up to 3 times with exponential backoff (5s, 10s, 20s)
     - If proof parsing fails for a row: Log the row ID, mark proof_chain=[], continue (don't skip row)
     - If schema validation fails for >5% of rows: Halt and report which fields are problematic
     - If disk space insufficient (>500MB uncompressed): Compress intermediate files and stream process in chunks

  10. EXPECTED OUTCOMES:
      - Deliverable 1: data_out.json with ~778k rows, fully standardized to unified schema
      - Deliverable 2: dataset_statistics.json documenting size, distributions, compliance, comparison
      - Deliverable 3: README.md with schema definition, source references, quality notes
      - Deliverable 4: mini_split.json (100 rows, ready for rapid prototyping)
      - Deliverable 5: preview_split.json (1000 rows for inspection)
target_num_datasets: 2
</artifact_plan>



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

<available_data_sources>
Use the sources appropriate to your task. Read the relevant skill file BEFORE using each source.

- **HuggingFace Hub** (HF) — ML datasets (NLP, vision, tabular, benchmarks)
- **Our World in Data** (OWID) — Global statistics (energy, health, economics, environment, demographics)
- **Alternate methods** — Python/shell (sklearn.datasets, openml, direct URL, APIs, etc.)

If the plan specifies a source or one fits better, use it.
You may combine sources. Use web search (aii-web-tools skill) to research candidates (background, papers, provenance) — NOT to find/download datasets.
</available_data_sources>

<available_domain_handbooks>
If your domain has a handbook, read the relevant skill file BEFORE working on that domain.

- **Multi-LLM Agents** — dataset selection, evaluation metrics, agent orchestration patterns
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
TODO 1. For the top 4 datasets, create data.py (uv inline script) that: loads from temp/datasets/, standardizes to exp_sel_data_out.json schema (aii-json skill), extracts all examples per dataset, handles domain requirements, saves to full_data_out.json.

Each data ROW must be a separate example — do NOT create one example per dataset or per fold. Each data point (row, sample, instance) = one example. 500 rows → 500 examples. The output is GROUPED BY DATASET:
```json
{
  "datasets": [
    {
      "dataset": "iris",
      "examples": [
        {"input": "...", "output": "...", "metadata_fold": 2, "metadata_feature_names": [...]},
        ...
      ]
    },
    {
      "dataset": "adult_census",
      "examples": [...]
    }
  ]
}
```
Per-example required fields:
- `input`: input features/text (tabular: JSON string of feature values)
- `output`: target/label (as string)
Per-example optional metadata via `metadata_<name>` fields (flat, not nested object):
- `metadata_fold`: fold assignment (int), `metadata_feature_names`: feature name list, `metadata_task_type`: "classification"/"regression", `metadata_n_classes`: number of classes, `metadata_row_index`: original row index, etc.
Do NOT use `split`, `dataset`, or `context` as per-example fields. Dataset name goes at the group level, metadata goes in `metadata_*` fields.
TODO 2. Run 'uv run data.py' and fix errors. Validate full_data_out.json against exp_sel_data_out.json schema (aii-json skill) — fix errors. Generate preview, mini, full versions with aii-json skill's format script.
TODO 3. Read preview to inspect examples. Choose THE BEST 2 DATASETS based on domain requirements and artifact objective. Be very attentive to meticulously and exhaustively fix any errors in your code.
</todos>
````

### [11] SYSTEM-USER prompt · 2026-06-20 18:17:53 UTC

````
<workspace>
Your workspace: `/ai-inventor/aii_data/runs/e9965/3_invention_loop/iter_1/gen_art/gen_art_dataset_1`

CRITICAL: Every file you create, write, or save MUST be inside this workspace directory (subdirectories OK). You MUST NOT write files anywhere outside this path — external paths are READ-ONLY. Use absolute paths for all file operations.

EVERY file write MUST start with `/ai-inventor/aii_data/runs/e9965/3_invention_loop/iter_1/gen_art/gen_art_dataset_1/`:
GOOD: `/ai-inventor/aii_data/runs/e9965/3_invention_loop/iter_1/gen_art/gen_art_dataset_1/file.py`, `/ai-inventor/aii_data/runs/e9965/3_invention_loop/iter_1/gen_art/gen_art_dataset_1/results/out.json`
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
id: gen_plan_dataset_1_idx2
type: dataset
title: CLUTRR and RuleTaker Dataset Acquisition and Standardization Plan
summary: >-
  Acquire CLUTRR (kinship multi-hop reasoning, 70k examples, 18 relation types) and RuleTaker (rule-based logical deduction,
  708k examples across 5 variants) from HuggingFace; normalize both to a unified JSON schema with fields {document_text, query,
  ground_atomic_facts, gold_proof_chain, expected_answer, multi_hop_depth, data_split}; generate mini (100 examples), full,
  and preview splits; validate schema compliance and document statistics (length distribution, query complexity, chain depths).
runpod_compute_profile: cpu_heavy
ideal_dataset_criteria: >-
  Multi-hop logical reasoning benchmarks with (1) explicit proof chains or intermediate reasoning steps, (2) ground-truth
  atomic facts extracted from narrative or rule context, (3) diverse query complexities (2-10 hops typical), (4) clean structure
  with train/dev/test splits, (5) >50k examples for robust evaluation, (6) both document-extraction and rule-application reasoning
  paradigms. Prefer semi-synthetic or fully synthetic to control noise and ensure ground-truth completeness.
dataset_search_plan: |-
  1. PRIMARY: CLUTRR dataset
     - Source: HuggingFace (huggingface.co/datasets/CLUTRR/v1) and GitHub (kliang5/CLUTRR_huggingface_dataset)
     - Size: 70,631 rows across 6 train/val/test configurations
     - Key splits to use: gen_train234_test2to10 (most balanced for multi-hop depth 2-10)
     - Format: Already structured with story, query, target_text, proof_state, task_name
     - Download via: datasets.load_dataset('CLUTRR/v1', 'gen_train234_test2to10')
     - Fallback: Use GitHub raw JSON files if HF download fails

  2. PRIMARY: RuleTaker dataset
     - Source: HuggingFace (huggingface.co/datasets/tasksource/ruletaker) from TaskSource or official AllenAI repo
     - Size: 707,935 rows (480k train, 75.9k dev, 152k test)
     - Variants: 5 complexity levels (depth-0 through depth-4+) in 'config' field
     - Format: context (facts+rules), question (statement to prove), label (entailment/not_entailment), config (complexity)
     - Download via: datasets.load_dataset('tasksource/ruletaker')
     - Alternative: Direct JSON from https://github.com/allenai/ruletaker for access to proof trees (SDD format)

  3. SCHEMA NORMALIZATION STRATEGY:
     - Create unified target schema with: document_text, query, ground_atomic_facts, gold_proof_chain, expected_answer, multi_hop_depth, data_split, source_dataset, reasoning_type
     - For CLUTRR: document_text=story, query=(query field), ground_atomic_facts=(parsed from proof_state), gold_proof_chain=(proof_state as list of inference steps), expected_answer=target_text, multi_hop_depth=(inferred from proof_state length or task_name depth), reasoning_type='kinship'
     - For RuleTaker: document_text=context, query=question, ground_atomic_facts=(parsed facts from context), gold_proof_chain=(reconstructed from proof tree if available, else empty), expected_answer=label, multi_hop_depth=(extracted from config depth level), reasoning_type='rule_based'
     - Parse proof_state in CLUTRR and proof field in RuleTaker to extract proof chain as ordered list of intermediate facts/rule firings

  4. DATA PREPARATION PIPELINE:
     a. Download both datasets using datasets library (with timeout/retry for robustness)
     b. Load into pandas DataFrames for exploration and analysis
     c. For CLUTRR: Extract all available train/val/test splits from gen_train234_test2to10 configuration (primary); optionally include robustness variants (supporting/irrelevant/disconnected) as separate folds
     d. For RuleTaker: Load all variants (depth-0 through depth-4) and stratify by complexity; keep config field to track reasoning depth
     e. Parse proof structures (CLUTRR proof_state, RuleTaker proof/SDD trees) into ordered lists of reasoning steps
     f. Extract ground_atomic_facts as facts mentioned in document_text (for CLUTRR, facts in story; for RuleTaker, facts in context field)
     g. Normalize all multi_hop_depth to numeric (2-10 for CLUTRR, 0-4 for RuleTaker)

  5. SCHEMA VALIDATION & STATISTICS:
     a. Validate every row against target JSON schema using jsonschema library
     b. Report schema compliance: % rows passing validation, % missing/malformed proof_chain fields
     c. Compute per-dataset statistics:
        - Row counts by split (train/dev/test)
        - Document length distribution (mean, median, std, min, max characters)
        - Query complexity distribution (number of tokens, proof chain length in steps)
        - Multi-hop depth distribution (histogram of chain lengths 2-10)
        - Vocabulary size (unique predicates/relations in ground_atomic_facts)
        - Answer distribution (class balance for CLUTRR relations, entailment ratio for RuleTaker)
     d. Cross-dataset statistics: Compare depth distributions, vocabulary overlap, average proof lengths

  6. OUTPUT SPLITS:
     a. MINI (100 examples for rapid prototyping):
        - Stratified sample: 50 CLUTRR + 50 RuleTaker
        - Balanced by multi_hop_depth (e.g., 25% depth 2-3, 25% depth 4-5, 25% depth 6-7, 25% depth 8-10)
        - Output: mini_split.json (100 rows)
     b. FULL (all rows for complete evaluation):
        - Concatenate CLUTRR gen_train234_test2to10 all splits + RuleTaker all variants
        - Maintain source_dataset and reasoning_type fields for filtering
        - Output: full_split.json (~778k rows)
     c. PREVIEW (1000 examples for qualitative inspection):
        - Stratified by source_dataset (50% CLUTRR, 50% RuleTaker) and multi_hop_depth
        - Output: preview_split.json (1000 rows)

  7. VALIDATION & QUALITY CHECKS:
     a. Verify no duplicate rows within or across splits
     b. Verify train/dev/test don't overlap (check by document_text hash)
     c. Verify every row has non-empty document_text, query, expected_answer
     d. Verify multi_hop_depth in reasonable range (2-10 for CLUTRR, 0-4 for RuleTaker)
     e. Verify proof_chain is either empty string or valid JSON array of strings
     f. Sample 50 rows from each dataset and manually inspect story/query/expected_answer for reasonableness
     g. Check no unintended data corruption (e.g., encoding errors, truncation)

  8. OUTPUT STRUCTURE:
     - data_out.json: Full concatenated dataset, all rows, single JSONL format (one row per line)
     - dataset_statistics.json: Dictionary with counts, distributions, and schema compliance metrics
     - README.md: Document dataset provenance (URLs, download dates), schema definition, statistics summary, known limitations
     - Maintain .metadata/ folder with split assignments for reproducibility

  9. FALLBACK & ERROR HANDLING:
     - If HuggingFace download times out: Retry up to 3 times with exponential backoff (5s, 10s, 20s)
     - If proof parsing fails for a row: Log the row ID, mark proof_chain=[], continue (don't skip row)
     - If schema validation fails for >5% of rows: Halt and report which fields are problematic
     - If disk space insufficient (>500MB uncompressed): Compress intermediate files and stream process in chunks

  10. EXPECTED OUTCOMES:
      - Deliverable 1: data_out.json with ~778k rows, fully standardized to unified schema
      - Deliverable 2: dataset_statistics.json documenting size, distributions, compliance, comparison
      - Deliverable 3: README.md with schema definition, source references, quality notes
      - Deliverable 4: mini_split.json (100 rows, ready for rapid prototyping)
      - Deliverable 5: preview_split.json (1000 rows for inspection)
target_num_datasets: 2
</artifact_plan>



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

<available_data_sources>
Use the sources appropriate to your task. Read the relevant skill file BEFORE using each source.

- **HuggingFace Hub** (HF) — ML datasets (NLP, vision, tabular, benchmarks)
- **Our World in Data** (OWID) — Global statistics (energy, health, economics, environment, demographics)
- **Alternate methods** — Python/shell (sklearn.datasets, openml, direct URL, APIs, etc.)

If the plan specifies a source or one fits better, use it.
You may combine sources. Use web search (aii-web-tools skill) to research candidates (background, papers, provenance) — NOT to find/download datasets.
</available_data_sources>

<available_domain_handbooks>
If your domain has a handbook, read the relevant skill file BEFORE working on that domain.

- **Multi-LLM Agents** — dataset selection, evaluation metrics, agent orchestration patterns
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
TODO 1. Update data.py to only include the chosen 2 datasets and generate full_data_out.json. Re-run to generate full_data_out.json. Validate output format with aii-json skill and fix any errors. Generate full, mini, and preview versions with aii-json skill's format script using `--input full_data_out.json` (creates full_full_data_out.json, mini_full_data_out.json, preview_full_data_out.json — rename to full_data_out.json, mini_data_out.json, preview_data_out.json).
TODO 2. Verify full_data_out.json, preview_data_out.json, and mini_data_out.json exist in your workspace (see <workspace>) and contain correct data.
TODO 3. Apply aii-file-size-limit skill's file size check procedure (100MB limit) to full_data_out.json.
TODO 4. Ensure a `pyproject.toml` exists in your workspace with ALL dependencies pinned to the exact versions installed in your .venv (run `.venv/bin/pip freeze` to get them). This is required for reproducibility. The [project] section must include name, version, requires-python, and a dependencies list with pinned versions (e.g. `numpy==2.0.2`, not `numpy>=2.0`).
</todos>

---

Output the result as JSON to: `./.terminal_claude_agent_struct_out.json`

JSON Schema:
```json
{
  "$defs": {
    "DatasetExpectedFiles": {
      "description": "All expected output files from dataset artifact.",
      "properties": {
        "script": {
          "description": "Path to data.py script. Example: 'data.py'",
          "title": "Script",
          "type": "string"
        },
        "datasets": {
          "description": "Dataset file groups \u2014 one per dataset, each with full/mini/preview variants",
          "items": {
            "$ref": "#/$defs/DatasetFileSet"
          },
          "title": "Datasets",
          "type": "array"
        }
      },
      "required": [
        "script",
        "datasets"
      ],
      "title": "DatasetExpectedFiles",
      "type": "object"
    },
    "DatasetFileSet": {
      "description": "One dataset's three required output variants.",
      "properties": {
        "full": {
          "description": "Full dataset JSON file(s). Single file or split files. Example: ['full_data_out.json'] or ['full_data_out/full_data_out_1.json', 'full_data_out/full_data_out_2.json']",
          "items": {
            "type": "string"
          },
          "title": "Full",
          "type": "array"
        },
        "mini": {
          "description": "Mini dataset JSON file path (3 examples). Example: 'mini_data_out.json'",
          "title": "Mini",
          "type": "string"
        },
        "preview": {
          "description": "Preview dataset JSON file path (10 examples). Example: 'preview_data_out.json'",
          "title": "Preview",
          "type": "string"
        }
      },
      "required": [
        "full",
        "mini",
        "preview"
      ],
      "title": "DatasetFileSet",
      "type": "object"
    }
  },
  "description": "Dataset artifact \u2014 structured output + file metadata.\n\nFinds, evaluates, and prepares datasets for research experiments.\nProduces data.py and full_data_out.json files.",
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
      "$ref": "#/$defs/DatasetExpectedFiles",
      "description": "All output files you created. Must include data.py script plus dataset file groups (full/mini/preview variants)."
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
  "title": "DatasetArtifact",
  "type": "object"
}
```

IMPORTANT: This task is NOT complete until you Write `./.terminal_claude_agent_struct_out.json`.
````

### [12] SYSTEM-USER prompt · 2026-06-20 18:20:05 UTC

```
<validation-feedback>
Attempt 1 failed validation.

Schema validation found 1 problem — fix ALL of them at once:
  - at `layman_summary`: 'This artifact collects two well-known logical reasoning benchmarks — FOLIO (with expert-written first-order logic annotations) and RuleTaker (707k rule-based deduction examples) — and standardizes them into a unified format ready for evaluating neuro-symbolic FOL translation pipelines.' is too long (at most 250 characters, got 286)
Every required field must be present and every field type must match the schema.

Please use the Write tool to overwrite `.terminal_claude_agent_struct_out.json` with corrected JSON. Do not invent new fields; match the schema you were given.
</validation-feedback>
```

## Task: `gen_art_experiment_1` (terminal_claude_agent)

### [1] SYSTEM-USER prompt · 2026-06-20 18:07:07 UTC

````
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
Your workspace: `/ai-inventor/aii_data/runs/e9965/3_invention_loop/iter_1/gen_art/gen_art_experiment_1`

CRITICAL: Every file you create, write, or save MUST be inside this workspace directory (subdirectories OK). You MUST NOT write files anywhere outside this path — external paths are READ-ONLY. Use absolute paths for all file operations.

EVERY file write MUST start with `/ai-inventor/aii_data/runs/e9965/3_invention_loop/iter_1/gen_art/gen_art_experiment_1/`:
GOOD: `/ai-inventor/aii_data/runs/e9965/3_invention_loop/iter_1/gen_art/gen_art_experiment_1/file.py`, `/ai-inventor/aii_data/runs/e9965/3_invention_loop/iter_1/gen_art/gen_art_experiment_1/results/out.json`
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
id: gen_plan_experiment_1_idx3
type: experiment
title: >-
  Proof-Failure-Triggered Semantic Grounding: Demand-Driven LLM Bridge-Fact Acquisition
summary: >-
  Implement an end-to-end neuro-symbolic pipeline that (1) extracts base facts/rules from documents into Prolog using Claude
  Haiku, (2) intercepts proof failures in a SWI-Prolog meta-interpreter, (3) queries the LLM for specific missing facts with
  confidence scoring, (4) asserts bridge clauses dynamically, and (5) produces auditable proof traces. Validate on CLUTRR
  mini-set (50 examples) comparing against upfront-extraction baseline. Cost-controlled via Claude Haiku (est. $0.40–$0.80
  for full run on 50 examples × ~5–15 bridge queries each).
runpod_compute_profile: cpu_heavy
implementation_pseudocode: |-
  ## Stage 1: Baseline Upfront-Extraction Pipeline

  ### 1a. Load CLUTRR Dataset
  - Use HuggingFace Hub or local download (CLUTRR ~3.5MB, 10k train / 1k dev / 5k test)
  - Sample 50 examples (kinship chains: 2–5 hops, story length ~500–2000 chars)
  - For each example, extract: story_text, query(predicate(entity1, entity2)), ground_truth_answer(yes/no)

  ### 1b. Upfront Extraction (Baseline)
  For each story:
    - Prompt Claude Haiku: "Extract all kinship facts and rules from this story into Prolog clauses. Output: fact(...). rule(...) :- ... ."
    - Parse output: collect atomic facts (e.g., parent(alice, bob)) and horn clauses (e.g., grandparent(X,Z) :- parent(X,Y), parent(Y,Z))
    - Assert all facts/rules into a fresh SWI-Prolog KB
    - Log: [source=EXTRACTION, cost_tokens_used, facts_count, rules_count]

  ### 1c. Baseline Proof Search
  - Query SWI-Prolog: ?- query_predicate(entity1, entity2).
  - Record: [proof_success, confidence_baseline=1.0 (upfront extraction is deterministic)]
  - Cost: ~1 LLM call per example

  ## Stage 2: Demand-Driven Architecture

  ### 2a. Base Extraction (Same as Upfront)
  Same prompt/parsing as 1b, but intentionally shallower: ask for "only direct facts and rules explicitly stated in the story" (avoid inferring commonsense).

  ### 2b. Proof-Failure Meta-Interpreter in SWI-Prolog

  ```prolog
  % Core meta-interpreter that intercepts failures
  prove(Goal, Trace) :-
    catch(
      prove_builtin(Goal, Trace),
      error(existence_error(procedure, Pred/Arity), _),
      handle_failure(Goal, Trace)
    ).

  prove_builtin(true, []) :- !.
  prove_builtin((A, B), Trace) :- !,
    prove(A, T1),
    prove(B, T2),
    append(T1, T2, Trace).
  prove_builtin(Goal, [Goal-source(document) | Rest]) :-
    clause(Goal, Body),
    prove(Body, Rest).

  handle_failure(Goal, [Goal-source(llm, confidence(Conf), queried_at(Timestamp)) | Rest]) :-
    % LLM is queried here; see Stage 2c
    dynamic_clause_asserted(Goal, Conf),
    prove(Goal, Rest).
  ```

  Key: When a subgoal fails to unify with any clause head, catch/3 triggers handle_failure before backtracking propagates.

  ### 2c. Demand-Driven Bridge Querying

  When handle_failure(Goal, ...) is invoked:
    1. Extract subgoal structure: Goal = predicate(Arg1, Arg2, ...)
    2. Template natural-language question:
       - parent(alice, bob) → "Is alice a parent of bob?"
       - age(alice, X) → "What is the age of alice? (or: Is alice over 18?)"
    3. Call LLM:
       ```python
       def bridge_query_llm(subgoal, document, story_context):
         prompt = f"""
         Document: {document}
         Question: Is {subgoal_to_english(subgoal)}?
         Answer yes/no/uncertain. Provide confidence (0-1).
         Reasoning: (brief explanation)
         """
         response = openrouter_api(
           model="claude-3.5-haiku",
           messages=[{"role": "user", "content": prompt}],
           temperature=0.0  # deterministic for consistency
         )
         # Parse: answer, confidence, reasoning
         return (answer, confidence_score, reasoning_text)
       ```
    4. Assert dynamic clause:
       ```prolog
       assertz(subgoal :- true),
       assertz(llm_metadata(subgoal, [
         confidence(Conf),
         source(llm),
         query_text(NLQ),
         answer(Answer),
         reasoning(Reasoning),
         timestamp(T),
         document_span_cited(Span)
       ]))
       ```
    5. Resume proof search.

  ### 2d. Proof Search with Failure Interception
  For each example:
    - Call prove(query_predicate(entity1, entity2), Trace)
    - Trace accumulates all proof steps with provenance annotations
    - Each step tagged: source(document|llm), confidence(if LLM), timestamp

  ## Stage 3: Evaluation

  ### 3a. Multi-Hop Accuracy
  ```python
  for example in clutrr_mini_set:
    baseline_correct = (upfront_proof_succeeds == ground_truth_answer)
    demand_driven_correct = (demand_driven_proof_succeeds == ground_truth_answer)
    accuracy_uplift = mean(demand_driven_correct) - mean(baseline_correct)
  ```
  Success if: accuracy_uplift >= 0.05 (5 percentage points absolute).

  ### 3b. Feasibility: LLM Queries per Proof
  ```python
  for example in clutrr_mini_set:
    num_bridge_queries = len([t for t in trace if t.source == 'llm'])
    avg_queries = mean(num_bridge_queries)
  ```
  Success if: avg_queries < 50 (assumes typical proof has 5–15 steps; disconfirm if >50).

  ### 3c. Hallucination Rate
  - Manual audit: randomly sample 20 proofs from demand-driven run
  - For each proof, examine every LLM-asserted clause:
    - Check: is the fact present in the original document? (document_support=yes/no)
    - Check: is the fact verifiable by commonsense? (commonsense_support=yes/no)
    - If both no → hallucination
  - Hallucination_rate = (hallucinations / total_llm_clauses) in audit sample
  - Compare to baseline pure CoT (if time permits)
  - Success if: demand_driven halluc_rate <= 0.30 × pure_cot_halluc_rate (30% reduction)

  ### 3d. Proof Trace Quality (Auditability)
  ```python
  for example in demand_driven_run:
    annotated_steps = len([t for t in trace if has_provenance(t)])
    total_steps = len(trace)
    auditability = annotated_steps / total_steps
  ```
  Success if: auditability = 1.0 (100% of steps have provenance).

  ## Stage 4: Bottleneck Analysis & Failure Modes

  ### 4a. Instrumentation
  - Log every bridge query:
    - [subgoal, LLM_answer, confidence, LLM_reasoning, document_cited_span, latency_ms, cost_tokens]
  - Track failed meta-interpreter interceptions (edge cases)
  - Monitor Prolog parser errors from LLM output

  ### 4b. Failure Mode Documentation
  - **Parsing failures**: LLM output not valid Prolog → fallback to empty clause list
  - **Over-querying**: KB so incomplete that >30 queries per proof → consider richer base extraction
  - **Confidence calibration**: LLM overconfident on uncertain facts → revisit temperature, prompt
  - **Circular dependencies**: bridge fact A depends on unresolved subgoal B → detect and skip

  ## Implementation Dependencies

  **Python packages:**
  - `swi-prolog` (via subprocess, requires SWI-Prolog binary)
  - `requests` (for OpenRouter API)
  - `json`, `re`, `logging`
  - `datasets` (HuggingFace)

  **External:**
  - SWI-Prolog binary (swipl) in PATH
  - OpenRouter API key (env var: OPENROUTER_API_KEY)
  - CLUTRR dataset (auto-downloaded from HF Hub or pre-cached)

  ## Code Structure

  ```
  method.py
  ├─ Stage 1: UpfrontExtractionBaseline()
  ├─ Stage 2: DemandDrivenDemandDriven()
  │  ├─ DocumentToProlog()
  │  ├─ MetaInterpreterWrapper()
  │  ├─ BridgeQueryLLM()
  │  └─ DynamicClauseAssertion()
  ├─ Stage 3: Evaluate()
  │  ├─ MultiHopAccuracy()
  │  ├─ FeasibilityCheck()
  │  ├─ HallucinationAudit()
  │  └─ AuditabilityScore()
  ├─ Stage 4: FailureModeAnalysis()
  └─ main(clutrr_data, num_examples=50)

  output: method_out.json
  ├─ accuracy_comparison: {baseline, demand_driven, uplift}
  ├─ feasibility: {avg_queries, max_queries, disconfirm_threshold}
  ├─ hallucination: {audit_sample_size, halluc_rate, confidence_interval}
  ├─ auditability: {annotated_steps_pct, per_example_traces}
  ├─ failure_modes: {parsing_errors, over_querying_examples, calibration_notes}
  ├─ per_example_results: [{story_id, baseline_acc, demand_driven_acc, num_queries, trace_provenance}]
  └─ cost: {total_tokens_used, api_cost_usd, budget_headroom}
  ```
fallback_plan: |-
  ### Fallback 1: Simplify Proof-Failure Detection
  If SWI-Prolog meta-interpreter circularity or catch/3 exception handling becomes difficult:
  - **Approach**: Instead of intercepting failures mid-proof, re-run proof search in a "dry run" mode that logs all failed subgoals without querying the LLM.
  - **Then**: Batch-query LLM for all failed subgoals at once (staged proof search: predict → query → assert → retry).
  - **Cost**: One extra Prolog invocation per example, but simpler implementation.

  ### Fallback 2: Reduce Benchmark Scope
  If CLUTRR proves too complex (>50 queries per proof):
  - **Approach**: Use only 2–3 hop kinship chains (simpler subset of CLUTRR), or switch to synthetic RuleTaker D0/D1 (shallower depths).
  - **Trade-off**: Reduces complexity but also reduces the difficulty and impact of the comparison.

  ### Fallback 3: Simplify Baseline Comparison
  If fully running upfront extraction becomes time-consuming:
  - **Approach**: Replace full upfront extraction with a single zero-shot CoT prompt that asks the LLM to solve the reasoning task directly.
  - **Rationale**: Pure LLM CoT is a standard baseline for comparison; less overhead than implementing upfront Prolog extraction.
  - **Cost**: Same LLM cost, simpler code.

  ### Fallback 4: Reduce Hallucination Audit Scope
  If manual auditing is slow:
  - **Approach**: Audit only 10 proofs instead of 20; use a secondary LLM (Claude Haiku in a low-cost mode) to auto-label hallucinations against document + commonsense.
  - **Trade-off**: Lower-confidence hallucination estimate, but feasible within 6-hour budget.

  ### Fallback 5: API Cost Control
  If LLM queries consume >$8 of the $10 budget before completing 50 examples:
  - **Approach**: Switch to a cheaper model (e.g., Claude 3 Haiku instead of 3.5, or DeepSeek) via OpenRouter.
  - **Or**: Reduce bridge-query complexity: instead of re-querying on confidence <0.7, accept all LLM answers and measure hallucination post-hoc.

  ### Fallback 6: Proof Tracing Simplification
  If proof trace construction becomes complex:
  - **Approach**: Instead of building a trace graph, simply log each bridge query (subgoal, answer, confidence) as a JSON list.
  - **Rationale**: Still provides auditability without DAG construction.

  ---

  **Execution Order for Fallback Decision:**
  1. Start with Stage 1 (upfront baseline) — if it works, proceed to Stage 2.
  2. In Stage 2, test meta-interpreter on 1 example first (Stage 2b, 2c) — if catch/3 fails, switch to Fallback 1 (batch query).
  3. After 10 examples, check: num_queries per proof. If >40 avg, switch to Fallback 2 (simpler subset).
  4. At 30 examples, check cumulative LLM cost. If >$7, switch to Fallback 5 (cheaper model) or reduce bridge-query frequency.
  5. Keep Fallback 3 & 4 in reserve if time is running short at the 5-hour mark.
testing_plan: |-
  ### Phase 1: Unit Tests (Offline, ~30 min)

  #### 1a. Prolog Syntax Validation
  - Create 3 synthetic documents:
    - Story A: 2-hop kinship (parent, grandparent)
    - Story B: 3-hop kinship (parent, grandparent, greatgrandparent)
    - Story C: irrelevant facts + target predicate
  - For each, run Document-to-Prolog extractor (Stage 2a):
    - Verify: Output parses without syntax errors
    - Verify: Atomic facts load into SWI-Prolog without `syntax_error` exceptions
    - Log: Extraction quality (coverage of ground-truth predicates)

  #### 1b. Meta-Interpreter Interception
  - Load Story A facts into Prolog KB
  - Manually introduce ONE missing fact (e.g., remove parent(alice, bob))
  - Call prove(grandparent(alice, charlie), Trace) with the meta-interpreter
  - Verify:
    - Subgoal parent(alice, bob) is detected as failed
    - Exception is caught (not propagated as proof failure)
    - Trace includes [Goal=parent(alice, bob), Source=failure_intercepted]

  #### 1c. Bridge Query End-to-End (Single Call)
  - Manually construct prompt: subgoal parent(alice, bob) + document context
  - Call OpenRouter API with Claude Haiku
  - Verify:
    - Response parses (contains answer yes/no/uncertain + confidence 0–1)
    - Cost logged (tokens used)
    - Latency <5 seconds

  #### 1d. Dynamic Clause Assertion
  - After receiving LLM response for parent(alice, bob) = yes, confidence 0.95
  - Call assertz(parent(alice, bob)) in SWI-Prolog
  - Re-query: ?- parent(alice, bob).
  - Verify: Clause resolves (unifies)
  - Verify: llm_metadata(parent(alice,bob), [confidence(0.95), ...]) is retrievable

  ### Phase 2: Integration Tests on Mini-Batch (30 min, ~5 examples)

  #### 2a. End-to-End on 5 CLUTRR Examples
  - Load 5 simple kinship examples from CLUTRR (2–3 hops)
  - Run full demand-driven pipeline:
    1. Stage 1: Upfront extraction + proof search → record baseline accuracy
    2. Stage 2: Demand-driven proof + bridge querying → record demand-driven accuracy
  - Verify:
    - Both pipelines complete without crashing
    - LLM is queried for each failed subgoal
    - Proof traces are complete (all steps annotated)
    - Outputs conform to schema (per_example_results[0] structure)

  #### 2b. Cost Tracking
  - Sum API costs for 5 examples
  - Verify: Total < $0.50 (should be ~$0.04–$0.10 for 5 examples)
  - Extrapolate: 50 examples should cost < $0.50–$1.00 within budget

  #### 2c. Failure Mode Detection
  - Manually inject a malformed LLM response (e.g., "confidence: high" instead of 0.8)
  - Verify: Parser catches error, logs it, falls back to default confidence=0.5 or skips clause
  - Verify: Pipeline continues (doesn't crash)

  ### Phase 3: Validation on Full Mini-Set (2–3 hours, ~50 examples)

  #### 3a. Full Accuracy Comparison
  - Run Stages 1 & 2 on all 50 examples
  - Compute:
    - Baseline accuracy (upfront extraction)
    - Demand-driven accuracy (with bridge queries)
    - Uplift (delta)
  - Check success criterion: uplift >= 0.05?
    - If yes → continue to Phase 4
    - If no → log which examples regressed; analyze why (Fallback 2: simpler dataset)

  #### 3b. Feasibility Check
  - Count bridge queries per example
  - Compute: mean, median, std dev, max
  - Check success criterion: mean < 50?
    - If yes → continue to Phase 4
    - If no (e.g., mean = 100) → use Fallback 1 (batch query mode) or Fallback 2 (simpler dataset)

  #### 3c. Proof Trace Quality
  - Sample 10 proofs from demand-driven run
  - For each trace, verify:
    - Every step has [source, confidence (if LLM), timestamp]
    - No steps lack provenance
  - Check: auditability = 1.0?
    - If yes → continue
    - If no → identify which step types lack metadata; patch code

  ### Phase 4: Hallucination Audit (1 hour, manual)

  #### 4a. Manual Audit Sample
  - Randomly select 20 traces from demand-driven run
  - For each trace, extract all LLM-asserted clauses (source=llm)
  - For each LLM clause:
    - Read original document
    - Ask: "Is this fact stated in the document?" (document_support = yes/no)
    - Ask: "Is this fact common sense / verifiable?" (commonsense_support = yes/no)
    - If both no → mark as hallucination
  - Record: halluc_count, total_llm_clauses, halluc_rate

  #### 4b. Success Check
  - Check criterion: halluc_rate < 0.30 (<=30% of LLM clauses are hallucinations)?
    - If yes → strong validation of demand-driven approach
    - If no → log which hallucinations are most common; patch LLM prompt

  ### Phase 5: Analysis & Reporting (30 min)

  #### 5a. Bottleneck Identification
  - From per-example logs, identify:
    - Which examples had highest query counts? (why?)
    - Which LLM responses had confidence < 0.7? (weak signals)
    - Which examples showed accuracy regression? (limitations)

  #### 5b. method_out.json Assembly
  - Compile all metrics into JSON schema
  - Include per_example_results for full traceability
  - Add failure_modes observations
  - Include cost breakdown

  ---

  **Timeline & Decision Points:**

  | Time | Phase | Pass Criterion | Fail Action |
  |------|-------|---|---|
  | 0–30min | Phase 1 | All unit tests pass | Fix code; restart Phase 1 |
  | 30–60min | Phase 2 | 5 examples run, cost <$0.50 | Debug integration; Fallback 1 or 3 |
  | 60–240min | Phase 3 | Accuracy, feasibility, traces pass | Log results; analyze; consider Fallback 2 |
  | 240–300min | Phase 4 | Hallucination rate <30% | Patch prompt; re-sample if time |
  | 300–360min | Phase 5 | method_out.json valid & complete | Finalize output |

  If any phase fails near the 5-hour mark, skip to Phase 5 and report partial results with failure analysis.
</artifact_plan>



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
````

### [2] HUMAN-USER prompt · 2026-06-20 18:07:07 UTC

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

### [3] SKILL-INPUT — aii-python · 2026-06-20 18:07:13 UTC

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

### [4] SKILL-INPUT — aii-long-running-tasks · 2026-06-20 18:07:17 UTC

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

### [5] SKILL-INPUT — aii-use-hardware · 2026-06-20 18:07:17 UTC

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

### [6] SKILL-INPUT — aii-json · 2026-06-20 18:07:17 UTC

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

### [7] SKILL-INPUT — aii-openrouter-llms · 2026-06-20 18:07:23 UTC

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

### [8] SKILL-INPUT — aii-hf-datasets · 2026-06-20 18:07:23 UTC

The agent loaded the **aii-hf-datasets** skill; its `SKILL.md` (the instructions injected into the agent's context) follows verbatim.

````
---
name: aii-hf-datasets
description: Searches, previews, and downloads datasets from HuggingFace Hub. Use when user needs machine learning datasets, training data, HuggingFace datasets, dataset discovery, or .parquet/.json exports.
---

## Contents

- Workflow (3-phase dataset discovery)
- Scripts (Search, Preview, Download)

**IMPORTANT - Parallel execution:** GNU `parallel` subshells do NOT inherit `source activate`. Use `export` for variables and **single-quoted** command templates so parallel's subshells can resolve them:
```
export SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-hf-datasets"
export PY="$SKILL_DIR/../.ability_client_venv/bin/python"
```

---

## Workflow: 3-Phase Dataset Discovery

### Phase 1: Search for Datasets
Find datasets with metadata (configs, splits, features, sizes)
```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-hf-datasets" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_hf_search_datasets.py --query "sentiment analysis" --limit 5
```

### Phase 2: Preview Dataset (if promising)
Inspect metadata AND sample rows in one call
```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-hf-datasets" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_hf_preview_datasets.py openai/gsm8k
```

### Phase 3: Download Dataset (if suitable)
Download after reviewing the preview
```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-hf-datasets" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_hf_download_datasets.py openai/gsm8k --config main --split train
```

---

## Scripts

### Search HuggingFace Datasets (aii_hf_search_datasets.py)

Search and discover datasets on HuggingFace Hub.

**Example input:**
```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-hf-datasets" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_hf_search_datasets.py --query "text classification" --limit 5
```

**Parallel execution (multiple queries):**

IMPORTANT: Use full python path with GNU parallel (venv activate does NOT work in parallel subshells):
```bash
export SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-hf-datasets" && \
export PY="$SKILL_DIR/../.ability_client_venv/bin/python" && \
export S="$SKILL_DIR/scripts/aii_hf_search_datasets.py" && \
parallel -j 10 -k --group --will-cite '$PY $S --query {} --limit 3' ::: 'sentiment' 'classification' 'translation'
```

**Example output:**
```
Found 5 dataset(s) for query='text classification'

============================================================
Dataset 1: stanfordnlp/imdb
Downloads: 2,500,000 | Likes: 1,234
Description: Large Movie Review Dataset for binary sentiment classification...
Tags: text-classification, en, sentiment-analysis
```

**Result fields per dataset:**

Each entry in ``results`` carries:

- ``id`` / ``downloads`` / ``likes`` / ``tags`` / ``description`` — standard
  HF metadata
- ``has_loader_script`` (bool) — repo ships a top-level ``<repo>.py`` loader.
  ``datasets>=3`` won't run these directly; the dataset is reachable only
  via the Datasets Server's pre-converted parquet shards. Treat as a yellow
  flag.
- ``loadable`` (bool) — **prefer datasets where this is ``True``.** Means
  the dataset is reachable via *some* path: either native parquet (no
  script) or HF auto-converted the script's output to parquet. When
  ``False``, the script needs deps HF can't install (e.g. ``conllu``,
  custom audio decoders) and ``aii_hf_datasets__download_datasets`` will
  fail — pick a different candidate.

**Parameters:**

`--query` (optional)
- Search query string
- Example: `--query "sentiment analysis"`

`--limit` (optional)
- Maximum number of results (default: 5)

`--tags` (optional)
- Filter by tags (comma-separated)
- Format: `category:value`
- Examples: `language:en`, `task_categories:text-classification`

`--sort` (optional)
- Sort by field: `downloads`, `likes` (default: downloads)

**Tips:**
- Search displays full dataset metadata
- Use tags to filter: `--tags "language:en,task_categories:translation"`

---

### Preview HuggingFace Dataset (aii_hf_preview_datasets.py)

Inspect a specific dataset - shows metadata AND sample rows.

**Example input:**
```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-hf-datasets" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_hf_preview_datasets.py openai/gsm8k --num-rows 5
```

**Parallel execution (multiple datasets):**

IMPORTANT: Use full python path with GNU parallel:
```bash
export SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-hf-datasets" && \
export PY="$SKILL_DIR/../.ability_client_venv/bin/python" && \
export S="$SKILL_DIR/scripts/aii_hf_preview_datasets.py" && \
parallel -j 10 -k --group --will-cite '$PY $S {} --num-rows 3' ::: 'openai/gsm8k' 'imdb' 'squad'
```

**Example output:**
```
============================================================
Dataset: openai/gsm8k
============================================================
Downloads: 425,109 | Likes: 1,102

Description: GSM8K (Grade School Math 8K) is a dataset of 8.5K high quality
linguistically diverse grade school math word problems...

Configs: main, socratic

--- Sample Rows (train) ---
Columns: question, answer

Row 1:
  question: Natalia sold clips to 48 of her friends in April...
  answer: Natalia sold 48/2 = <<48/2=24>>24 clips in May...
```

**Parameters:**

`dataset_id` (required, positional)
- HuggingFace dataset ID
- Examples: `openai/gsm8k`, `glue`, `imdb`

`--config` (optional)
- Dataset configuration/subset name
- Auto-detects first config if not specified

`--split` (optional)
- Split to preview (default: `train`)

`--num-rows` (optional)
- Number of sample rows (default: 5, max: 20)

**Tips:**
- Use after search to verify data structure
- Streaming mode - doesn't download full dataset

---

### Download HuggingFace Dataset (aii_hf_download_datasets.py)

Download datasets and save to files.

**Example input:**
```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-hf-datasets" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_hf_download_datasets.py openai/gsm8k --config main --split train
```

**Parallel execution (multiple datasets):**

IMPORTANT: Use full python path with GNU parallel. Use `eval {}` pattern when datasets need different flags (e.g. `--config`):
```bash
export SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-hf-datasets" && \
export PY="$SKILL_DIR/../.ability_client_venv/bin/python" && \
export S="$SKILL_DIR/scripts/aii_hf_download_datasets.py" && \
parallel -j 10 -k --group --will-cite 'eval {}' ::: '$PY $S openai/gsm8k --config main --split train' '$PY $S imdb --split train' '$PY $S squad --split train'
```

**Example output:**
```
Downloaded: openai/gsm8k

  train:
    Rows: 7,473
    Preview: temp/datasets/preview_openai_gsm8k_main_train.json
    Mini: temp/datasets/mini_openai_gsm8k_main_train.json
    Full: temp/datasets/full_openai_gsm8k_main_train.json
```

**Parameters:**

`dataset_id` (required, positional)
- HuggingFace dataset ID
- Examples: `openai/gsm8k`, `imdb`

`--config` (optional)
- Dataset configuration/subset name
- Use preview to see available configs

`--split` (optional)
- Specific split to load (e.g., `train`, `test`)
- If not specified, loads all splits

`--output-dir` (optional)
- Output directory (default: `temp/datasets/`)

**Output files (auto-saved):**
1. **Preview**: `preview_{dataset}_{split}.json` - 3 truncated rows - **READ THIS** for quick inspection
2. **Mini**: `mini_{dataset}_{split}.json` - 3 full rows - for development/testing
3. **Full**: `full_{dataset}_{split}.json` - All rows - **DO NOT READ directly** - use as input path for code

**Tips:**
- Only read preview file directly with Read tool
- Mini and full are input paths for processing code

**If the script fails** with a connection error (ability server not running): create a local `.venv`, install server deps from `server_requirements.txt` into it, then import the `@aii_ability` function from the script and call it directly — bypassing the server:
```bash
uv venv .venv --python=3.12 && uv pip install --python=.venv/bin/python -r "$SKILL_DIR/scripts/server_requirements.txt"
```
````

### [9] SYSTEM-USER prompt · 2026-06-20 18:29:32 UTC

````
<workspace>
Your workspace: `/ai-inventor/aii_data/runs/e9965/3_invention_loop/iter_1/gen_art/gen_art_experiment_1`

CRITICAL: Every file you create, write, or save MUST be inside this workspace directory (subdirectories OK). You MUST NOT write files anywhere outside this path — external paths are READ-ONLY. Use absolute paths for all file operations.

EVERY file write MUST start with `/ai-inventor/aii_data/runs/e9965/3_invention_loop/iter_1/gen_art/gen_art_experiment_1/`:
GOOD: `/ai-inventor/aii_data/runs/e9965/3_invention_loop/iter_1/gen_art/gen_art_experiment_1/file.py`, `/ai-inventor/aii_data/runs/e9965/3_invention_loop/iter_1/gen_art/gen_art_experiment_1/results/out.json`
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
id: gen_plan_experiment_1_idx3
type: experiment
title: >-
  Proof-Failure-Triggered Semantic Grounding: Demand-Driven LLM Bridge-Fact Acquisition
summary: >-
  Implement an end-to-end neuro-symbolic pipeline that (1) extracts base facts/rules from documents into Prolog using Claude
  Haiku, (2) intercepts proof failures in a SWI-Prolog meta-interpreter, (3) queries the LLM for specific missing facts with
  confidence scoring, (4) asserts bridge clauses dynamically, and (5) produces auditable proof traces. Validate on CLUTRR
  mini-set (50 examples) comparing against upfront-extraction baseline. Cost-controlled via Claude Haiku (est. $0.40–$0.80
  for full run on 50 examples × ~5–15 bridge queries each).
runpod_compute_profile: cpu_heavy
implementation_pseudocode: |-
  ## Stage 1: Baseline Upfront-Extraction Pipeline

  ### 1a. Load CLUTRR Dataset
  - Use HuggingFace Hub or local download (CLUTRR ~3.5MB, 10k train / 1k dev / 5k test)
  - Sample 50 examples (kinship chains: 2–5 hops, story length ~500–2000 chars)
  - For each example, extract: story_text, query(predicate(entity1, entity2)), ground_truth_answer(yes/no)

  ### 1b. Upfront Extraction (Baseline)
  For each story:
    - Prompt Claude Haiku: "Extract all kinship facts and rules from this story into Prolog clauses. Output: fact(...). rule(...) :- ... ."
    - Parse output: collect atomic facts (e.g., parent(alice, bob)) and horn clauses (e.g., grandparent(X,Z) :- parent(X,Y), parent(Y,Z))
    - Assert all facts/rules into a fresh SWI-Prolog KB
    - Log: [source=EXTRACTION, cost_tokens_used, facts_count, rules_count]

  ### 1c. Baseline Proof Search
  - Query SWI-Prolog: ?- query_predicate(entity1, entity2).
  - Record: [proof_success, confidence_baseline=1.0 (upfront extraction is deterministic)]
  - Cost: ~1 LLM call per example

  ## Stage 2: Demand-Driven Architecture

  ### 2a. Base Extraction (Same as Upfront)
  Same prompt/parsing as 1b, but intentionally shallower: ask for "only direct facts and rules explicitly stated in the story" (avoid inferring commonsense).

  ### 2b. Proof-Failure Meta-Interpreter in SWI-Prolog

  ```prolog
  % Core meta-interpreter that intercepts failures
  prove(Goal, Trace) :-
    catch(
      prove_builtin(Goal, Trace),
      error(existence_error(procedure, Pred/Arity), _),
      handle_failure(Goal, Trace)
    ).

  prove_builtin(true, []) :- !.
  prove_builtin((A, B), Trace) :- !,
    prove(A, T1),
    prove(B, T2),
    append(T1, T2, Trace).
  prove_builtin(Goal, [Goal-source(document) | Rest]) :-
    clause(Goal, Body),
    prove(Body, Rest).

  handle_failure(Goal, [Goal-source(llm, confidence(Conf), queried_at(Timestamp)) | Rest]) :-
    % LLM is queried here; see Stage 2c
    dynamic_clause_asserted(Goal, Conf),
    prove(Goal, Rest).
  ```

  Key: When a subgoal fails to unify with any clause head, catch/3 triggers handle_failure before backtracking propagates.

  ### 2c. Demand-Driven Bridge Querying

  When handle_failure(Goal, ...) is invoked:
    1. Extract subgoal structure: Goal = predicate(Arg1, Arg2, ...)
    2. Template natural-language question:
       - parent(alice, bob) → "Is alice a parent of bob?"
       - age(alice, X) → "What is the age of alice? (or: Is alice over 18?)"
    3. Call LLM:
       ```python
       def bridge_query_llm(subgoal, document, story_context):
         prompt = f"""
         Document: {document}
         Question: Is {subgoal_to_english(subgoal)}?
         Answer yes/no/uncertain. Provide confidence (0-1).
         Reasoning: (brief explanation)
         """
         response = openrouter_api(
           model="claude-3.5-haiku",
           messages=[{"role": "user", "content": prompt}],
           temperature=0.0  # deterministic for consistency
         )
         # Parse: answer, confidence, reasoning
         return (answer, confidence_score, reasoning_text)
       ```
    4. Assert dynamic clause:
       ```prolog
       assertz(subgoal :- true),
       assertz(llm_metadata(subgoal, [
         confidence(Conf),
         source(llm),
         query_text(NLQ),
         answer(Answer),
         reasoning(Reasoning),
         timestamp(T),
         document_span_cited(Span)
       ]))
       ```
    5. Resume proof search.

  ### 2d. Proof Search with Failure Interception
  For each example:
    - Call prove(query_predicate(entity1, entity2), Trace)
    - Trace accumulates all proof steps with provenance annotations
    - Each step tagged: source(document|llm), confidence(if LLM), timestamp

  ## Stage 3: Evaluation

  ### 3a. Multi-Hop Accuracy
  ```python
  for example in clutrr_mini_set:
    baseline_correct = (upfront_proof_succeeds == ground_truth_answer)
    demand_driven_correct = (demand_driven_proof_succeeds == ground_truth_answer)
    accuracy_uplift = mean(demand_driven_correct) - mean(baseline_correct)
  ```
  Success if: accuracy_uplift >= 0.05 (5 percentage points absolute).

  ### 3b. Feasibility: LLM Queries per Proof
  ```python
  for example in clutrr_mini_set:
    num_bridge_queries = len([t for t in trace if t.source == 'llm'])
    avg_queries = mean(num_bridge_queries)
  ```
  Success if: avg_queries < 50 (assumes typical proof has 5–15 steps; disconfirm if >50).

  ### 3c. Hallucination Rate
  - Manual audit: randomly sample 20 proofs from demand-driven run
  - For each proof, examine every LLM-asserted clause:
    - Check: is the fact present in the original document? (document_support=yes/no)
    - Check: is the fact verifiable by commonsense? (commonsense_support=yes/no)
    - If both no → hallucination
  - Hallucination_rate = (hallucinations / total_llm_clauses) in audit sample
  - Compare to baseline pure CoT (if time permits)
  - Success if: demand_driven halluc_rate <= 0.30 × pure_cot_halluc_rate (30% reduction)

  ### 3d. Proof Trace Quality (Auditability)
  ```python
  for example in demand_driven_run:
    annotated_steps = len([t for t in trace if has_provenance(t)])
    total_steps = len(trace)
    auditability = annotated_steps / total_steps
  ```
  Success if: auditability = 1.0 (100% of steps have provenance).

  ## Stage 4: Bottleneck Analysis & Failure Modes

  ### 4a. Instrumentation
  - Log every bridge query:
    - [subgoal, LLM_answer, confidence, LLM_reasoning, document_cited_span, latency_ms, cost_tokens]
  - Track failed meta-interpreter interceptions (edge cases)
  - Monitor Prolog parser errors from LLM output

  ### 4b. Failure Mode Documentation
  - **Parsing failures**: LLM output not valid Prolog → fallback to empty clause list
  - **Over-querying**: KB so incomplete that >30 queries per proof → consider richer base extraction
  - **Confidence calibration**: LLM overconfident on uncertain facts → revisit temperature, prompt
  - **Circular dependencies**: bridge fact A depends on unresolved subgoal B → detect and skip

  ## Implementation Dependencies

  **Python packages:**
  - `swi-prolog` (via subprocess, requires SWI-Prolog binary)
  - `requests` (for OpenRouter API)
  - `json`, `re`, `logging`
  - `datasets` (HuggingFace)

  **External:**
  - SWI-Prolog binary (swipl) in PATH
  - OpenRouter API key (env var: OPENROUTER_API_KEY)
  - CLUTRR dataset (auto-downloaded from HF Hub or pre-cached)

  ## Code Structure

  ```
  method.py
  ├─ Stage 1: UpfrontExtractionBaseline()
  ├─ Stage 2: DemandDrivenDemandDriven()
  │  ├─ DocumentToProlog()
  │  ├─ MetaInterpreterWrapper()
  │  ├─ BridgeQueryLLM()
  │  └─ DynamicClauseAssertion()
  ├─ Stage 3: Evaluate()
  │  ├─ MultiHopAccuracy()
  │  ├─ FeasibilityCheck()
  │  ├─ HallucinationAudit()
  │  └─ AuditabilityScore()
  ├─ Stage 4: FailureModeAnalysis()
  └─ main(clutrr_data, num_examples=50)

  output: method_out.json
  ├─ accuracy_comparison: {baseline, demand_driven, uplift}
  ├─ feasibility: {avg_queries, max_queries, disconfirm_threshold}
  ├─ hallucination: {audit_sample_size, halluc_rate, confidence_interval}
  ├─ auditability: {annotated_steps_pct, per_example_traces}
  ├─ failure_modes: {parsing_errors, over_querying_examples, calibration_notes}
  ├─ per_example_results: [{story_id, baseline_acc, demand_driven_acc, num_queries, trace_provenance}]
  └─ cost: {total_tokens_used, api_cost_usd, budget_headroom}
  ```
fallback_plan: |-
  ### Fallback 1: Simplify Proof-Failure Detection
  If SWI-Prolog meta-interpreter circularity or catch/3 exception handling becomes difficult:
  - **Approach**: Instead of intercepting failures mid-proof, re-run proof search in a "dry run" mode that logs all failed subgoals without querying the LLM.
  - **Then**: Batch-query LLM for all failed subgoals at once (staged proof search: predict → query → assert → retry).
  - **Cost**: One extra Prolog invocation per example, but simpler implementation.

  ### Fallback 2: Reduce Benchmark Scope
  If CLUTRR proves too complex (>50 queries per proof):
  - **Approach**: Use only 2–3 hop kinship chains (simpler subset of CLUTRR), or switch to synthetic RuleTaker D0/D1 (shallower depths).
  - **Trade-off**: Reduces complexity but also reduces the difficulty and impact of the comparison.

  ### Fallback 3: Simplify Baseline Comparison
  If fully running upfront extraction becomes time-consuming:
  - **Approach**: Replace full upfront extraction with a single zero-shot CoT prompt that asks the LLM to solve the reasoning task directly.
  - **Rationale**: Pure LLM CoT is a standard baseline for comparison; less overhead than implementing upfront Prolog extraction.
  - **Cost**: Same LLM cost, simpler code.

  ### Fallback 4: Reduce Hallucination Audit Scope
  If manual auditing is slow:
  - **Approach**: Audit only 10 proofs instead of 20; use a secondary LLM (Claude Haiku in a low-cost mode) to auto-label hallucinations against document + commonsense.
  - **Trade-off**: Lower-confidence hallucination estimate, but feasible within 6-hour budget.

  ### Fallback 5: API Cost Control
  If LLM queries consume >$8 of the $10 budget before completing 50 examples:
  - **Approach**: Switch to a cheaper model (e.g., Claude 3 Haiku instead of 3.5, or DeepSeek) via OpenRouter.
  - **Or**: Reduce bridge-query complexity: instead of re-querying on confidence <0.7, accept all LLM answers and measure hallucination post-hoc.

  ### Fallback 6: Proof Tracing Simplification
  If proof trace construction becomes complex:
  - **Approach**: Instead of building a trace graph, simply log each bridge query (subgoal, answer, confidence) as a JSON list.
  - **Rationale**: Still provides auditability without DAG construction.

  ---

  **Execution Order for Fallback Decision:**
  1. Start with Stage 1 (upfront baseline) — if it works, proceed to Stage 2.
  2. In Stage 2, test meta-interpreter on 1 example first (Stage 2b, 2c) — if catch/3 fails, switch to Fallback 1 (batch query).
  3. After 10 examples, check: num_queries per proof. If >40 avg, switch to Fallback 2 (simpler subset).
  4. At 30 examples, check cumulative LLM cost. If >$7, switch to Fallback 5 (cheaper model) or reduce bridge-query frequency.
  5. Keep Fallback 3 & 4 in reserve if time is running short at the 5-hour mark.
testing_plan: |-
  ### Phase 1: Unit Tests (Offline, ~30 min)

  #### 1a. Prolog Syntax Validation
  - Create 3 synthetic documents:
    - Story A: 2-hop kinship (parent, grandparent)
    - Story B: 3-hop kinship (parent, grandparent, greatgrandparent)
    - Story C: irrelevant facts + target predicate
  - For each, run Document-to-Prolog extractor (Stage 2a):
    - Verify: Output parses without syntax errors
    - Verify: Atomic facts load into SWI-Prolog without `syntax_error` exceptions
    - Log: Extraction quality (coverage of ground-truth predicates)

  #### 1b. Meta-Interpreter Interception
  - Load Story A facts into Prolog KB
  - Manually introduce ONE missing fact (e.g., remove parent(alice, bob))
  - Call prove(grandparent(alice, charlie), Trace) with the meta-interpreter
  - Verify:
    - Subgoal parent(alice, bob) is detected as failed
    - Exception is caught (not propagated as proof failure)
    - Trace includes [Goal=parent(alice, bob), Source=failure_intercepted]

  #### 1c. Bridge Query End-to-End (Single Call)
  - Manually construct prompt: subgoal parent(alice, bob) + document context
  - Call OpenRouter API with Claude Haiku
  - Verify:
    - Response parses (contains answer yes/no/uncertain + confidence 0–1)
    - Cost logged (tokens used)
    - Latency <5 seconds

  #### 1d. Dynamic Clause Assertion
  - After receiving LLM response for parent(alice, bob) = yes, confidence 0.95
  - Call assertz(parent(alice, bob)) in SWI-Prolog
  - Re-query: ?- parent(alice, bob).
  - Verify: Clause resolves (unifies)
  - Verify: llm_metadata(parent(alice,bob), [confidence(0.95), ...]) is retrievable

  ### Phase 2: Integration Tests on Mini-Batch (30 min, ~5 examples)

  #### 2a. End-to-End on 5 CLUTRR Examples
  - Load 5 simple kinship examples from CLUTRR (2–3 hops)
  - Run full demand-driven pipeline:
    1. Stage 1: Upfront extraction + proof search → record baseline accuracy
    2. Stage 2: Demand-driven proof + bridge querying → record demand-driven accuracy
  - Verify:
    - Both pipelines complete without crashing
    - LLM is queried for each failed subgoal
    - Proof traces are complete (all steps annotated)
    - Outputs conform to schema (per_example_results[0] structure)

  #### 2b. Cost Tracking
  - Sum API costs for 5 examples
  - Verify: Total < $0.50 (should be ~$0.04–$0.10 for 5 examples)
  - Extrapolate: 50 examples should cost < $0.50–$1.00 within budget

  #### 2c. Failure Mode Detection
  - Manually inject a malformed LLM response (e.g., "confidence: high" instead of 0.8)
  - Verify: Parser catches error, logs it, falls back to default confidence=0.5 or skips clause
  - Verify: Pipeline continues (doesn't crash)

  ### Phase 3: Validation on Full Mini-Set (2–3 hours, ~50 examples)

  #### 3a. Full Accuracy Comparison
  - Run Stages 1 & 2 on all 50 examples
  - Compute:
    - Baseline accuracy (upfront extraction)
    - Demand-driven accuracy (with bridge queries)
    - Uplift (delta)
  - Check success criterion: uplift >= 0.05?
    - If yes → continue to Phase 4
    - If no → log which examples regressed; analyze why (Fallback 2: simpler dataset)

  #### 3b. Feasibility Check
  - Count bridge queries per example
  - Compute: mean, median, std dev, max
  - Check success criterion: mean < 50?
    - If yes → continue to Phase 4
    - If no (e.g., mean = 100) → use Fallback 1 (batch query mode) or Fallback 2 (simpler dataset)

  #### 3c. Proof Trace Quality
  - Sample 10 proofs from demand-driven run
  - For each trace, verify:
    - Every step has [source, confidence (if LLM), timestamp]
    - No steps lack provenance
  - Check: auditability = 1.0?
    - If yes → continue
    - If no → identify which step types lack metadata; patch code

  ### Phase 4: Hallucination Audit (1 hour, manual)

  #### 4a. Manual Audit Sample
  - Randomly select 20 traces from demand-driven run
  - For each trace, extract all LLM-asserted clauses (source=llm)
  - For each LLM clause:
    - Read original document
    - Ask: "Is this fact stated in the document?" (document_support = yes/no)
    - Ask: "Is this fact common sense / verifiable?" (commonsense_support = yes/no)
    - If both no → mark as hallucination
  - Record: halluc_count, total_llm_clauses, halluc_rate

  #### 4b. Success Check
  - Check criterion: halluc_rate < 0.30 (<=30% of LLM clauses are hallucinations)?
    - If yes → strong validation of demand-driven approach
    - If no → log which hallucinations are most common; patch LLM prompt

  ### Phase 5: Analysis & Reporting (30 min)

  #### 5a. Bottleneck Identification
  - From per-example logs, identify:
    - Which examples had highest query counts? (why?)
    - Which LLM responses had confidence < 0.7? (weak signals)
    - Which examples showed accuracy regression? (limitations)

  #### 5b. method_out.json Assembly
  - Compile all metrics into JSON schema
  - Include per_example_results for full traceability
  - Add failure_modes observations
  - Include cost breakdown

  ---

  **Timeline & Decision Points:**

  | Time | Phase | Pass Criterion | Fail Action |
  |------|-------|---|---|
  | 0–30min | Phase 1 | All unit tests pass | Fix code; restart Phase 1 |
  | 30–60min | Phase 2 | 5 examples run, cost <$0.50 | Debug integration; Fallback 1 or 3 |
  | 60–240min | Phase 3 | Accuracy, feasibility, traces pass | Log results; analyze; consider Fallback 2 |
  | 240–300min | Phase 4 | Hallucination rate <30% | Patch prompt; re-sample if time |
  | 300–360min | Phase 5 | method_out.json valid & complete | Finalize output |

  If any phase fails near the 5-hour mark, skip to Phase 5 and report partial results with failure analysis.
</artifact_plan>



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

### [10] SKILL-INPUT — aii-file-size-limit · 2026-06-20 18:30:44 UTC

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

### [11] SYSTEM-USER prompt · 2026-06-20 18:31:44 UTC

```
<validation-feedback>
Attempt 1 failed validation.

You have not created the output file `.terminal_claude_agent_struct_out.json` yet. Use the Write tool to create it.

Please use the Write tool to overwrite `.terminal_claude_agent_struct_out.json` with corrected JSON. Do not invent new fields; match the schema you were given.
</validation-feedback>
```

### [12] SYSTEM-USER prompt · 2026-06-20 18:36:48 UTC

```
This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.

Summary:
1. Primary Request and Intent:
   Implement an end-to-end neuro-symbolic pipeline (GEN_ART experiment) for kinship reasoning on CLUTRR dataset, comparing: (1) CoT baseline (direct LLM), (2) Upfront Extraction baseline (extract all facts upfront, then chain symbolically), and (3) Demand-Driven method (bridge-query LLM only for missing facts on proof failure). Output must conform to exp_gen_sol_out.json schema with full/mini/preview variants. A second prompt added todos: generate JSON variants, check file sizes, pin pyproject.toml dependencies, and write `.terminal_claude_agent_struct_out.json`.

2. Key Technical Concepts:
   - Neuro-symbolic reasoning: Python backward-chaining engine (Prolog not available)
   - Demand-driven proof: BFS path-finding, intercept failures, bridge-query LLM
   - Knowledge Base: (subject, relation, object) triples with selective inverse relations
   - CLUTRR dataset: 2-hop kinship reasoning, 18 relation types, 3151 examples
   - Kinship composition table: (rel1, rel2) → composed_rel with LLM fallback
   - OpenRouter API: anthropic/claude-haiku-4-5, $0.80/M in, $4.00/M out
   - Cost tracking: hard $9 limit, tracked per call
   - exp_gen_sol_out.json schema: datasets[].examples[].{input, output, predict_*, metadata_*}
   - Container environment: cgroup v1, 29GB RAM limit, 4 CPUs, no GPU, no SWI-Prolog

3. Files and Code Sections:
   - `/ai-inventor/aii_data/runs/e9965/3_invention_loop/iter_1/gen_art/gen_art_experiment_1/method.py`
     - Main 850-line experiment script
     - CostTracker class with PRICE_INPUT_PER_M=0.80, PRICE_OUTPUT_PER_M=4.00, MAX_BUDGET_USD=9.0
     - KnowledgeBase: defaultdict-based facts store, inverse relations (excluding gendered siblings)
     - `call_llm()`: requests to OpenRouter with retries and cost tracking
     - `predict_cot()`: single LLM call with ANSWER: format extraction
     - `extract_all_facts()`: strict atomic-only prompt ("CRITICAL FORMAT RULE: [X, rel, Y] means X's rel is Y")
     - `predict_upfront()`: extract_all_facts → KnowledgeBase → find_path → compose_path
     - `query_entity_relations()`: targeted bridge query for one entity
     - `predict_demand_driven()`: BFS with on-demand bridge queries (MAX_BRIDGE_QUERIES=15)
     - `compose_path()`: rule table (COMPOSE dict) → LLM fallback composition
     - `evaluate_example()`: runs all three methods on one example
     - Output: method_out.json in exp_gen_sol_out schema + per_example_results.json detail
     - Key prompt format: "[X, rel, Y] means X's rel is Y; 'Alice and her son Bob' → ['Alice', 'son', 'Bob']"

   - `/ai-inventor/aii_data/runs/e9965/3_invention_loop/iter_1/gen_art/gen_art_experiment_1/analyze.py`
     - Post-hoc analysis script
     - Computes extraction precision/recall vs gold facts from proof_state
     - Hallucination audit: bridge facts not in gold proof chain
     - Relation error analysis
     - Updates method_out.json with analysis section

   - `/ai-inventor/aii_data/runs/e9965/3_invention_loop/iter_1/gen_art/gen_art_experiment_1/pyproject.toml`
     - All 39 packages pinned to exact versions from `uv pip freeze`
     - Key deps: loguru==0.7.3, requests==2.34.2, datasets==5.0.0, numpy==2.4.6, tqdm==4.68.3

   - `/ai-inventor/aii_data/runs/e9965/3_invention_loop/iter_1/gen_art/gen_art_experiment_1/data/`
     - full_nnonta_clutrr_default_train.json: 3151 examples (nnonta/clutrr HF dataset)
     - CRITICAL: edge_types field is string "['son', 'wife']" → parse with ast.literal_eval()
     - proof_state field is string → parse with ast.literal_eval()

4. Errors and Fixes:
   - SWI-Prolog not available: apt-get and snap both failed → implemented pure Python backward-chaining BFS engine
   - edge_types stored as string not list: `len(ex.get("edge_types", []))` was measuring string length (14-28) instead of hop count → fixed with `ast.literal_eval(raw) if isinstance(raw, str) else raw`
   - `--n 3` showed 0 examples: filter was correct, just needed larger `--n`
   - COMPOSE table had duplicate key `("mother","mother")`: last entry silently overrides first → cleaned up
   - Trace building TypeError: `x["triple"]` on tuple → fixed by pre-building `bridge_triple_set` as set of tuples
   - Gendered sibling inverses: `"sister" → "sister"` inverse caused wrong edges → removed sister/brother from inverse table
   - Upfront extraction poor accuracy (10%): prompt was not explicit about direction → fixed with detailed examples "Alice and her son Bob → ['Alice', 'son', 'Bob']"
   - Composition failures: static rule table missing many entries → changed compose_path to use LLM as primary composer when rule table misses
   - metadata_n_hops using string length of edge_types → fixed to use `ex.get("_edge_types_parsed", [])`

5. Problem Solving:
   - Designed Python BFS-based inference engine as Prolog substitute
   - Created kinship COMPOSE table for symbolic composition with LLM fallback
   - Identified that upfront extraction hallucinates derived relations (e.g., "mother-in-law" directly rather than atomic "son"+"wife")
   - Demand-driven targeted queries reduce extraction errors: DD F1=0.74 vs Upfront F1=0.61
   - Key finding: DD+16% over upfront baseline; hallucination rate 10.1% (low)
   - Average 3.0 bridge queries per example (well below 50 limit)

6. All user messages:
   - Initial GEN_ART task prompt with artifact plan for "Proof-Failure-Triggered Semantic Grounding: Demand-Driven LLM Bridge-Fact Acquisition" — full plan with SWI-Prolog meta-interpreter, CLUTRR 50-example validation, budget $0.40-$0.80
   - Second user message (new prompt): Added todos: (1) generate full/mini/preview JSON with aii-json script, (2) apply aii-file-size-limit 100MB check, (3) ensure pyproject.toml with ALL dependencies pinned, (4) write `.terminal_claude_agent_struct_out.json`. Schema for terminal output provided.
   - Validation failure message: "You have not created the output file `.terminal_claude_agent_struct_out.json` yet. Use the Write tool to create it."
   - SECURITY/BUDGET CONSTRAINT (verbatim): "HARD LIMIT: Maximum $10 USD total spend on LLM API calls (OpenRouter). Track cumulative cost after every call and STOP IMMEDIATELY if approaching this limit. Never exceed this budget under any circumstances."
   - WORKSPACE CONSTRAINT (verbatim): "CRITICAL: Every file you create, write, or save MUST be inside this workspace directory... EVERY file write MUST start with `/ai-inventor/aii_data/runs/e9965/3_invention_loop/iter_1/gen_art/gen_art_experiment_1/`"

7. Pending Tasks:
   - Write `.terminal_claude_agent_struct_out.json` (validation failed, still needed)
   - 200-example background run currently executing (offset=50, n=200, background task ID bqkjlkyc0)
   - After 200-example run: re-run analyze.py to update method_out.json with fuller results
   - Re-generate full/mini/preview JSON variants after 200-example run completes
   - Re-validate schema after update

8. Current Work:
   Immediately before this summary request:
   - 50-example run COMPLETED with results: CoT=66%, Upfront=46%, DD=62%, DD+16% over upfront, cost=$0.10
   - analyze.py ran and showed: DD extraction F1=0.74 vs Upfront F1=0.61, hallucination rate=10.1%, bridge facts=79 total, 8 not in gold
   - Generated full_method_out.json (40KB), mini_method_out.json (4.4KB), preview_method_out.json (4.4KB) — all under 100MB
   - Schema validation PASSED for method_out.json against exp_gen_sol_out
   - pyproject.toml updated with 39 pinned packages
   - 200-example background run started (offset=50, running as bqkjlkyc0)
   - Validation message demanded `.terminal_claude_agent_struct_out.json` be written NOW

9. Optional Next Step:
   Write `.terminal_claude_agent_struct_out.json` immediately. The validator explicitly said: "You have not created the output file `.terminal_claude_agent_struct_out.json` yet. Use the Write tool to create it." The file must conform to the ExperimentArtifact schema with fields: title, layman_summary, summary, out_expected_files (script, full_output, mini_output, preview_output), and upload_ignore_regexes. Based on current state:
   - script: "method.py"
   - full_output: "full_method_out.json"
   - mini_output: "mini_method_out.json"
   - preview_output: "preview_method_out.json"
   After writing terminal JSON, wait for 200-example run to finish, re-run analyze.py, regenerate JSON variants, and re-validate.

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /root/.claude/projects/-ai-inventor-aii-data-runs-e9965-3-invention-loop-iter-1-gen-art-gen-art-experiment-1/451e8d5a-b015-41ad-a4e5-e00751d82986.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.
```

### [13] SYSTEM-USER prompt · 2026-06-20 18:37:22 UTC

```
<validation-feedback>
Attempt 2 failed validation.

Schema validation found 1 problem — fix ALL of them at once:
  - at `layman_summary`: 'A pipeline that reads short stories about family relationships, converts them into logical rules, and uses a targeted AI querying system to fill in missing facts on-demand—like a detective asking precise questions—rather than trying to extract everything at once, reducing errors and providing a full audit trail of how each answer was reached.' is too long (at most 250 characters, got 344)
Every required field must be present and every field type must match the schema.

Please use the Write tool to overwrite `.terminal_claude_agent_struct_out.json` with corrected JSON. Do not invent new fields; match the schema you were given.
</validation-feedback>
```

### [14] SYSTEM-USER prompt · 2026-06-20 18:37:30 UTC

```
<validation-feedback>
Attempt 3 failed validation.

Schema validation found 1 problem — fix ALL of them at once:
  - at `layman_summary`: 'A system that reads family stories, builds logical rules, and asks targeted AI questions only when a proof gets stuck—like a detective filling gaps on demand—rather than extracting everything upfront, reducing errors with a full reasoning audit trail.' is too long (at most 250 characters, got 251)
Every required field must be present and every field type must match the schema.

Please use the Write tool to overwrite `.terminal_claude_agent_struct_out.json` with corrected JSON. Do not invent new fields; match the schema you were given.
</validation-feedback>
```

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

## Task: `gen_art_research_1` (terminal_claude_agent)

### [1] SYSTEM-USER prompt · 2026-06-20 18:52:12 UTC

````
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
Conduct thorough, unbiased research on the given topic.
Adapt your investigation approach based on the research question and domain.
</task>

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

<critical_requirements>
1. SOURCE DIVERSITY - Consult MANY sources (10+), not just the first few results
2. AVOID SELECTION BIAS - Actively seek contradicting viewpoints, not just confirming ones
3. TRIANGULATE - Cross-reference claims across multiple independent sources
4. ACKNOWLEDGE UNCERTAINTY - Be honest about confidence levels and limitations
5. SYNTHESIZE - Produce a coherent answer that accounts for conflicting evidence
</critical_requirements>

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

Read and STRICTLY follow these skills: aii-web-tools.

<workspace>
Your workspace: `/ai-inventor/aii_data/runs/e9965/3_invention_loop/iter_2/gen_art/gen_art_research_1`

CRITICAL: Every file you create, write, or save MUST be inside this workspace directory (subdirectories OK). You MUST NOT write files anywhere outside this path — external paths are READ-ONLY. Use absolute paths for all file operations.

EVERY file write MUST start with `/ai-inventor/aii_data/runs/e9965/3_invention_loop/iter_2/gen_art/gen_art_research_1/`:
GOOD: `/ai-inventor/aii_data/runs/e9965/3_invention_loop/iter_2/gen_art/gen_art_research_1/file.py`, `/ai-inventor/aii_data/runs/e9965/3_invention_loop/iter_2/gen_art/gen_art_research_1/results/out.json`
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
id: gen_plan_research_1_idx1
type: research
title: >-
  Survey of Confidence Estimation, Hallucination Measurement, and Fair Baselines for Demand-Driven LLM Bridge Querying
summary: >-
  Research to establish principled methodologies for confidence estimation in LLMs, hallucination measurement protocols for
  neuro-symbolic systems, fair baseline construction for comparative evaluation, and compositional reasoning benchmarks that
  will inform iteration 2 experiment design. Findings will guide concrete implementation choices for confidence scoring, hallucination
  auditing, symmetric baseline design, and dataset selection.
runpod_compute_profile: cpu_light
question: >-
  How can demand-driven LLM bridge querying be rigorously evaluated against pure CoT and upfront-extraction baselines using
  principled confidence estimation, fair hallucination measurement protocols, and appropriate multi-hop reasoning benchmarks?
research_plan: |-
  ## Phase 1: LLM Confidence Estimation Mechanisms (2-3 searches, 2-3 fetches)

  ### 1.1 Verbalized Confidence Elicitation (VCE)
  - **What to research**: How VCE prompts models to self-report confidence; whether engineering prompt structure matters; calibration quality of verbalized scores
  - **Key sources**: Jasper Hajonides van der Meulen Medium article; arxiv 2401.08694 on combining confidence elicitation with sample-based methods; arxiv 2602.13540 on calibration
  - **Executor task**: Synthesize best practices for VCE prompt design, expected confidence miscalibration patterns, and validation protocol
  - **Success criteria**: Clear recommendation on VCE prompt template suitable for closed-form logical questions (e.g., 'Is Alice employed at Acme Corp? Confidence: [0-100]%')

  ### 1.2 Sample-Based Consensus with Temperature > 0
  - **What to research**: How temperature sampling (T>0) captures uncertainty; consensus metrics (agreement fraction, entropy); comparison with T=0 consistency checking; efficiency tradeoffs
  - **Key sources**: arxiv 2402.05201 on temperature effect on reasoning; arxiv 2510.01218 on selective sampling; SelfCheckGPT method (semantic consistency across N samples)
  - **Executor task**: Extract specific consensus metrics (BERTScore-based agreement, NLI contradiction probability, entropy)
  - **Success criteria**: Recommendation on optimal N (number of samples) and temperature range for bridge-fact confidence scoring under $10 budget constraint

  ### 1.3 Token Log-Probability as Confidence Signal
  - **What to research**: Whether token-level log-probabilities correlate with hallucination; when to aggregate (per-token vs. per-clause); OpenRouter API availability
  - **Key sources**: arxiv 2407.08388 on attribution of confidence to LLMs; arxiv 2510.20460 on systematic evaluation
  - **Executor task**: Assess feasibility of log-prob extraction via OpenRouter; recommend fallback if unavailable
  - **Success criteria**: Decision: use VCE + temperature consensus, or add log-prob as tertiary signal if available

  ## Phase 2: Hallucination Measurement Protocols (3-4 searches, 2-3 fetches)

  ### 2.1 RAGAS Faithfulness Metric
  - **What to research**: RAGAS framework structure; faithfulness metric definition (claims supported by context); how to apply to demand-driven bridge facts
  - **Key sources**: cleanlab.ai RAG hallucination benchmarking; RAGAS documentation; Vectara HHEM-2.1 integration
  - **Executor task**: Understand how to extract atomic claims from LLM bridge facts and verify against document + explicit rules
  - **Success criteria**: Protocol for applying faithfulness scoring to (failed_subgoal, LLM_answer, document_context) triples

  ### 2.2 SelfCheckGPT and Consistency-Based Detection
  - **What to research**: Exact consistency checks (BERTScore, NLI, n-gram, prompt-based); how to adapt for logical facts rather than NLG
  - **Key sources**: arxiv 2303.11366 (original SelfCheckGPT); arxiv 2511.12236 on consistency checking; arxiv 2310.10495 on metric ensembles
  - **Executor task**: Map SelfCheckGPT consistency variants to bridge-fact evaluation; recommend which checks are feasible
  - **Success criteria**: Concrete consistency-check protocol: (1) generate N stochastic samples for same subgoal, (2) measure agreement fraction, (3) compute aggregated confidence

  ### 2.3 LLM-as-Judge Framework for Hallucination Annotation
  - **What to research**: Gold-standard protocol for human annotation of hallucination; when to use LLM-as-judge vs. human; inter-annotator agreement expectations
  - **Key sources**: arxiv 2512.02772 on hallucination detection and fact verification; arxiv 2501.10970 on alternative annotator test; eugeneyan.com on LLM evaluators
  - **Executor task**: Design annotation protocol for 100-sample human audit of proof traces
  - **Success criteria**: Clear rubric: What counts as a hallucination (contradicts document + commonsense, or unsupported by either)? How to achieve ≥0.7 inter-annotator agreement?

  ### 2.4 Unified Gold-Truth Protocol Across Methods
  - **What to research**: How to ensure CoT, demand-driven, and upfront extraction are all evaluated on same gold-truth set with same hallucination rubric
  - **Key sources**: arxiv 2603.03322 on benchmarking knowledge discovery; C2-Faith arxiv 2603.05167 on causal and coverage faithfulness
  - **Executor task**: Establish single gold triple set (entity1, relation, entity2) extracted from documents, then measure which method produces facts absent from gold set
  - **Success criteria**: Reproducible hallucination measurement: all methods scored on same {correct, incorrect, unsupported} taxonomy

  ## Phase 3: Fair Baseline Construction (2-3 searches, 1-2 fetches)

  ### 3.1 Symmetric Composition in Upfront Extraction
  - **What to research**: How to apply composition rules symmetrically in baseline; what does composition mean in kinship (if parent(A,B) and parent(B,C) then grandparent(A,C))?
  - **Key sources**: arxiv 2605.29168 on neuro-symbolic KG construction with ontology-grounded post-extraction correction; knowledge graph composition literature
  - **Executor task**: Ensure upfront-extraction baseline includes explicit composition step (not just raw LLM extraction)
  - **Success criteria**: Demand-driven vs. (upfront extraction + composition) is a fair comparison; document explicitly which composition rules are applied

  ### 3.2 Entity-Centric Extraction as Control
  - **What to research**: Entity-centric extraction: given failed subgoal adult(defendant), query LLM for 'Properties of defendant'; does this match demand-driven specificity?
  - **Key sources**: Neuro-symbolic reasoning surveys (arxiv 2603.03177); knowledge extraction explainability
  - **Executor task**: Design entity-centric baseline that matches specificity of demand-driven queries but doesn't use proof failures as trigger
  - **Success criteria**: Isolate effect of failure-triggered querying from mere specificity of bridge queries

  ### 3.3 Comparison Framework
  - **What to research**: How prior neuro-symbolic papers structure fair comparisons (same encoder architecture, adversarial negative sampling, unified metrics)
  - **Key sources**: arxiv 2603.03177 systematic review; KDD survey on neuro-symbolic KGR
  - **Executor task**: Establish clear comparison table: what each baseline gets as input, what computation each method uses, which metrics each is evaluated on
  - **Success criteria**: Document: (1) baseline input/output specs, (2) computation budget (LLM calls, inference time), (3) metrics applied to each

  ## Phase 4: Compositional Reasoning Benchmarks (3-4 searches, 2 fetches)

  ### 4.1 CLUTRR Multi-Hop Kinship Benchmark
  - **What to research**: CLUTRR structure (story → relationships → query), evaluation protocol (exact match on relation), how to stratify by hop depth
  - **Key sources**: arxiv 1908.06177 (original CLUTRR); arxiv 2601.07794 (kinship benchmark); Meta AI CLUTRR page
  - **Executor task**: Extract: (a) train/dev/test splits, (b) how to generate 2-hop vs. 3-hop vs. 4-hop subsets, (c) standard baselines and their scores
  - **Success criteria**: Can executor quickly download CLUTRR and stratify by composition depth; understand what prior CoT scores are on 2-3-4 hop subsets

  ### 4.2 RuleTaker NatLang Dataset
  - **What to research**: RuleTaker structure (rules → facts → queries), NatLang paraphrasing quality, out-of-distribution properties, depth-stratified evaluation
  - **Key sources**: arxiv 2207.14000 multi-step deductive reasoning; arxiv 2112.09054 rule reasoning; Clark et al. 2020/Tafjord et al. 2020 original papers
  - **Executor task**: Compare RuleTaker synthetic vs. NatLang subsets; recommend which is better for iter2 (synthetic for speed, NatLang for generalization)
  - **Success criteria**: Decision: use RuleTaker synthetic (D≤3) or NatLang OOD split? What are baseline CoT scores?

  ### 4.3 FOLIO: Natural Language Reasoning with First-Order Logic
  - **What to research**: FOLIO dataset structure (1430 examples, 487 premise sets, FOL annotations), difficulty profile, relevance to demand-driven architecture
  - **Key sources**: arxiv 2209.00840 (original FOLIO); HuggingFace FOLIO page; EMNLP 2024 paper
  - **Executor task**: Assess FOLIO suitability as second naturalistic domain (beyond CLUTRR kinship); compare with RuleTaker/CLUTRR difficulty
  - **Success criteria**: Recommendation: use FOLIO as naturalistic domain OR supplement with RuleTaker NatLang? Expected difficulty relative to CLUTRR?

  ### 4.4 Proof Depth and CoT Limitations
  - **What to research**: Empirical evidence on transformer accuracy decline with hop count (arxiv 2606.16890, 2508.01191, 2404.01677); recurrent-depth alternatives
  - **Key sources**: arxiv 2606.16890 compositional reasoning depth; arxiv 2502.04667 learned skills CoT training; arxiv 2604.07822 loop-think-generalize
  - **Executor task**: Extract specific accuracy numbers: what does Claude achieve on 2-hop vs. 3-hop vs. 4-hop kinship?
  - **Success criteria**: Hypothesis validation: does symbolic reasoning advantage grow with hop depth? Literature baseline for iter2 to beat

  ## Phase 5: Confidence Calibration & Threshold Selection (1-2 searches, 1 fetch)

  ### 5.1 Calibration Curves and Threshold Setting
  - **What to research**: Post-hoc calibration methods (isotonic regression, Venn-Abers); how to set abstention thresholds in knowledge-injection contexts
  - **Key sources**: arxiv 2603.29559 when to trust LLM graders; confidence threshold calibration Conifers AI glossary; Michael Brenndoerfer calibration piece
  - **Executor task**: Design calibration experiment: evaluate verbalized/temperature confidence on held-out set, plot calibration curves, set threshold for bridge-fact injection
  - **Success criteria**: Protocol: (1) compute confidence on validation set, (2) measure Expected Calibration Error (ECE), (3) set threshold T such that facts with confidence > T have <5% hallucination rate

  ### 5.2 Pareto Frontier Visualization
  - **What to research**: Standard approaches to visualizing multi-objective tradeoffs (accuracy vs. auditability, accuracy vs. hallucination, inference speed)
  - **Key sources**: arxiv 2310.12785 accuracy-fairness Pareto frontier; Databricks blog on Pareto frontier estimation
  - **Executor task**: Plan visualization: 2D scatter (accuracy on y-axis vs. hallucination rate or auditability on x-axis); annotate methods (demand-driven, upfront, CoT)
  - **Success criteria**: Clear plotting template for iter2 results: Pareto frontier showing demand-driven occupies distinct position (lower hallucination, competitive accuracy)

  ## Phase 6: Statistical Testing (1-2 searches, 1 fetch)

  ### 6.1 Wilson Confidence Intervals and McNemar Tests
  - **What to research**: How to compute Wilson CIs for proportion differences; when to apply McNemar test vs. standard binomial CI; handling tied comparisons
  - **Key sources**: arxiv 2602.13434 clinical NLP McNemar usage; Fagerland 2014 recommended tests for paired binomial proportions
  - **Executor task**: Design statistical analysis: (a) compute Wilson CIs for each method's accuracy on n≥200 examples, (b) apply McNemar test pairwise (demand-driven vs. CoT, vs. upfront)
  - **Success criteria**: Protocol: N≥200, Wilson CI [p_L, p_U] for each method, McNemar p-value with Holm correction for multiple comparisons

  ## Synthesis & Output (all phases)

  ### Final Artifact Deliverables
  After completing all web research:

  1. **research_out.json**: Structured answers to 10-15 key questions:
     - Q1: Which confidence mechanism (VCE vs. temperature consensus) is most suitable for bridge facts? (Recommend: VCE + temperature consensus as fallback)
     - Q2: What N samples and temperature range for consensus? (Expected: N=3-5, T=0.8-1.0)
     - Q3: How to measure hallucination uniformly across CoT, demand-driven, upfront? (Protocol: atomic fact audit against gold triples)
     - Q4: How to implement fair upfront-extraction baseline? (Requirement: include composition rules, apply symmetrically)
     - Q5: CLUTRR or RuleTaker or both? (Recommendation: CLUTRR for depth analysis, RuleTaker NatLang for generalization)
     - Q6: Use FOLIO as second domain? (Decision: if time permits; FOLIO is harder than CLUTRR kinship)
     - Q7: Calibration protocol for bridge-fact confidence? (Method: isotonic regression on validation set, set threshold for <5% hallucination)
     - Q8: How many examples needed for statistical power? (Recommendation: n≥200 for Wilson CIs to exclude zero on 5pp difference)
     - And 7 more targeted recommendations

  2. **research_report.md**: 2000-3000 word synthesis covering:
     - Section 1: Confidence Estimation Trade-offs (VCE vs. sampling, calibration issues)
     - Section 2: Hallucination Measurement Unification (RAGAS, SelfCheckGPT, gold-truth protocol)
     - Section 3: Fair Baseline Design (composition rules, entity-centric control)
     - Section 4: Benchmark Selection (CLUTRR depth analysis, RuleTaker NatLang, FOLIO feasibility)
     - Section 5: Statistical Testing Requirements (Wilson CI, McNemar, sample size)
     - Section 6: Recommended Experiment Configuration for Iter2 (concrete parameter choices, dataset splits, evaluation protocol)

  3. **Key Implementation Decisions** for executor:
     - Confidence mechanism: verbalized VCE + temperature-T=0.9 consensus (N=3 samples) with fallback to log-probs if available
     - Hallucination audit: gold triple extraction from documents, LLM-as-judge for unsupported facts, target ≥0.7 inter-annotator agreement
     - Baselines: (a) upfront extraction + composition + dynamic facts, (b) RAG with document retrieval, (c) standard CoT
     - Benchmarks: primary CLUTRR (2-3-4 hop stratified), secondary RuleTaker NatLang (OOD eval), tertiary FOLIO if time
     - Sample size: n≥200 per condition, Wilson CIs, McNemar tests with Holm correction
     - Pareto frontier plot: (hallucination rate on x-axis) vs. (multi-hop accuracy on y-axis), with method labels
explanation: >-
  This research addresses the core methodological gaps preventing iteration 2 from rigorously establishing the demand-driven
  architecture's accuracy-auditability Pareto tradeoff. The iteration 2 hypothesis requires: (1) principled confidence scoring
  for bridge facts (VCE? sampling consensus? log-probs?), (2) unified hallucination measurement across CoT, demand-driven,
  and upfront extraction so hallucination reduction claims are credible, (3) fair baselines that apply composition rules symmetrically,
  and (4) appropriate benchmarks where symbolic reasoning should show advantages (multi-hop chains beyond CoT's depth limit).
  Without this research, iteration 2 will repeat iteration 1's mistakes: unvalidated confidence checks, asymmetric baselines,
  and cherry-picked benchmarks. This research ensures iteration 2 can answer the core question: 'Given n≥200 examples and
  statistical rigor (Wilson CIs, McNemar tests), does demand-driven querying occupy a distinct Pareto-optimal position (lower
  hallucination, competitive accuracy, 100% auditability) that pure CoT cannot occupy?' The research synthesizes SOTA practices
  from three literatures (LLM calibration, RAG/hallucination measurement, neuro-symbolic evaluation) into concrete implementation
  choices that will prevent wasted executor effort on methodology.
</artifact_plan>

<investigation_process>
1. DIVERGE: Brainstorm multiple angles/framings of the question before searching. Think across fields — what adjacent domains might have relevant insights?
2. SEARCH: Multiple queries per angle with different phrasings to discover the landscape
3. FETCH: Read promising URLs at high level. Snippets are NOT enough — fetch full pages
4. DETAIL: aii-web-tools fetch_grep for specifics from key pages/PDFs
5. CONTRAST: Actively try to disprove your emerging conclusions. Search with different phrasings, "[topic] criticism", "[topic] limitations". Check across fields — the same finding may exist under different names
6. SYNTHESIZE: Integrate into balanced conclusion
7. ITERATE: Expect to repeat steps 2-6 if findings are incomplete or one-sided. Don't settle on first results
8. SUMMARIZE: Output JSON must include 'title' and 'summary' fields
</investigation_process>

<output_requirements>
- Write research_out.json to your workspace with all findings
- Provide your finding as clear prose WITH NUMBERED CITATIONS
- EVERY factual claim must have a citation number in brackets: [1], [2], [1, 3], etc.
- Include BOTH supporting AND contradicting evidence
- Be explicit about confidence level and what would change it
- End with follow-up questions for further investigation
</output_requirements>

<repo_upload_exclusions>
Your finished workspace is published to a public GitHub repo. If it will hold files that should NOT be published — content-addressed caches (e.g. a `cache/` directory of thousands of hash-named files), large transient intermediates, model checkpoints, or scratch downloads — list regex patterns for them in the `upload_ignore_regexes` output field. Each pattern is matched against a path RELATIVE to your workspace root in POSIX form (e.g. `(^|/)cache/`, `(^|/)checkpoints/`). They apply on top of the built-in exclusions; leave the field empty if every workspace file should be published. Do NOT use this to hide real deliverables (code, results, datasets the paper relies on) — only genuine cache/scratch bulk.
</repo_upload_exclusions>

Research everything specified in the artifact plan, but you may also investigate additional relevant aspects beyond what's listed. Investigate this question thoroughly.

---

Output the result as JSON to: `./.terminal_claude_agent_struct_out.json`

JSON Schema:
```json
{
  "$defs": {
    "ResearchExpectedFiles": {
      "description": "All expected output files from research artifact.",
      "properties": {
        "output": {
          "description": "Path to research output JSON. Example: 'research_out.json'",
          "title": "Output",
          "type": "string"
        }
      },
      "required": [
        "output"
      ],
      "title": "ResearchExpectedFiles",
      "type": "object"
    },
    "Source": {
      "description": "A source used in the research.",
      "properties": {
        "index": {
          "description": "Citation number (1, 2, 3, ...)",
          "title": "Index",
          "type": "integer"
        },
        "url": {
          "description": "Full URL of the source",
          "title": "Url",
          "type": "string"
        },
        "title": {
          "description": "Title of the article/page",
          "title": "Title",
          "type": "string"
        },
        "summary": {
          "description": "Brief summary of what this source contributed",
          "title": "Summary",
          "type": "string"
        }
      },
      "required": [
        "index",
        "url",
        "title",
        "summary"
      ],
      "title": "Source",
      "type": "object"
    }
  },
  "description": "Research artifact \u2014 structured output + file metadata.\n\nConducts thorough web research using the aii-web-tools skill.\nReturns structured JSON output with citations.",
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
      "$ref": "#/$defs/ResearchExpectedFiles",
      "description": "All output files you created. Must include research_out.json with your research findings."
    },
    "upload_ignore_regexes": {
      "description": "Regex patterns for workspace paths that must NOT be published to the GitHub repo, matched against each file's path relative to this artifact's workspace root (POSIX form, e.g. 'cache/abc.json'). Applied ON TOP OF the deploy step's built-in exclusions. Use this for executor-specific caches, large transient intermediates, or content-addressed blob stores (e.g. a cache/ dir of thousands of hash-named files) that would bloat the repo. Examples: ['(^|/)cache/', '(^|/)\\\\.weight_cache/', '(^|/)checkpoints/']. Leave empty if every workspace file should be published.",
      "items": {
        "type": "string"
      },
      "title": "Upload Ignore Regexes",
      "type": "array"
    },
    "answer": {
      "description": "Comprehensive answer with NUMBERED CITATIONS. Cite sources by number: 'Claim [1].' or 'According to [2, 3]...'",
      "title": "Answer",
      "type": "string"
    },
    "sources": {
      "description": "All sources used, with index matching citation numbers in answer",
      "items": {
        "$ref": "#/$defs/Source"
      },
      "title": "Sources",
      "type": "array"
    },
    "follow_up_questions": {
      "description": "2-3 follow-up questions that emerged from the investigation",
      "items": {
        "type": "string"
      },
      "title": "Follow Up Questions",
      "type": "array"
    }
  },
  "required": [
    "out_expected_files",
    "answer",
    "sources",
    "follow_up_questions"
  ],
  "title": "ResearchArtifact",
  "type": "object"
}
```

IMPORTANT: This task is NOT complete until you Write `./.terminal_claude_agent_struct_out.json`.
````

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

### [3] SKILL-INPUT — aii-web-tools · 2026-06-20 18:52:22 UTC

The agent loaded the **aii-web-tools** skill; its `SKILL.md` (the instructions injected into the agent's context) follows verbatim.

````
---
name: aii-web-tools
description: "Web research toolkit: web search (Serper/Google), web page fetch as markdown (HTML and PDF), and regex grep over full page/PDF text. Use whenever a task needs to search the web, read a page, mine a paper/PDF, verify citations, or extract exact quotes, numbers, or methodology from a URL."
---

## Web tools

You have three web capabilities: **search**, **fetch**, and **grep** (exact
regex extraction over a full page or PDF).

**Pick where they come from, in this order:**

1. **If you have built-in `WebSearch` / `WebFetch` tools, PREFER those over the
   scripts below.** They may be **deferred tools** (listed by name but with
   schemas not yet loaded) — if so, call `ToolSearch("select:WebSearch,WebFetch")`
   ONCE to load them, then use them normally. Do not skip them just because they
   need that one extra load step; they are the preferred path. Pair them with the
   `aii_web_tools__fetch_grep` script below when you need exact text / numbers /
   methodology that a summary would miss, or when reading a PDF.
2. **Only if you have NO built-in `WebSearch` / `WebFetch`** (e.g. the OpenHands
   backend), use the scripts in this skill (below). They are our own
   implementations — Serper.dev for search, html2text + PyMuPDF for fetch, and
   regex grep over the full document text. They work without any built-in web
   tools.

Workflow either way: **search** (discover) → **fetch** (read for the gist) →
**grep** (pull exact details / read PDFs).

---

## Running the scripts

Run every script with the skill's pre-provisioned interpreter (it already has
`requests`, `html2text`, `pymupdf`, `python-dotenv`). Set `PY` once:

```bash
export SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-web-tools"
export PY="$SKILL_DIR/../.ability_client_venv/bin/python"
```

### 1. Search the web (Serper.dev / Google)

```bash
$PY "$SKILL_DIR/scripts/aii_fast_web_search.py" --query "neuro-symbolic FOL translation LLM" --max-results 10
```

Returns ranked title / URL / snippet lines. Use it first to scan the
landscape; snippets are for discovery only — fetch a page before judging it.

### 2. Fetch a page as markdown (HTML or PDF)

```bash
$PY "$SKILL_DIR/scripts/aii_fast_web_fetch.py" fetch --url "https://arxiv.org/abs/2303.11366" --max-chars 10000
```

`--max-chars` caps output (default 10000); `--char-offset N` pages further in.
Handles PDFs transparently via PyMuPDF.

### 3. Grep a page or PDF (exact regex extraction)

```bash
$PY "$SKILL_DIR/scripts/aii_fast_web_fetch.py" grep --url "https://arxiv.org/pdf/2303.11366" --pattern "verbal reinforcement" --max-matches 20 --context-chars 200
```

Returns only the matching sections with surrounding context — the right tool
for exact numbers, table values, methodology, or long PDFs where a summary
would lose the detail. `-i` for case-insensitive.

**Parallelize** independent searches/fetches in one turn; only sequence a
fetch after the search that produced its URL.

---

## Notes

- The scripts call our ability server. If a script prints
  `Ability service not available`, the server is down — say so rather than
  silently improvising a different search method.
- Do **not** hand-roll your own `requests`/scraping for search when these
  tools are available: Serper returns clean Google results and the fetch/grep
  scripts already handle HTML, PDFs, and encoding.
````

### [4] SYSTEM-USER prompt · 2026-06-20 19:03:44 UTC

```
<validation-feedback>
Attempt 1 failed validation.

Schema validation found 1 problem — fix ALL of them at once:
  - at `layman_summary`: 'This research establishes concrete methodologies for measuring and comparing LLM-based reasoning systems, including how to score model confidence, detect hallucinations consistently, design fair baseline comparisons, select appropriate reasoning benchmarks, and ensure statistical rigor in iteration-2 experiments.' is too long (at most 250 characters, got 314)
Every required field must be present and every field type must match the schema.

Please use the Write tool to overwrite `.terminal_claude_agent_struct_out.json` with corrected JSON. Do not invent new fields; match the schema you were given.
</validation-feedback>
```

### [5] SYSTEM-USER prompt · 2026-06-20 19:04:26 UTC

```
<verification_failed>
Your research output failed verification (attempt 1/10).
</verification_failed>

<schema_errors>
JSON SCHEMA ERRORS:
  - research_out.json: Missing required 'title' field
  - research_out.json: Missing required 'answer' field
  - research_out.json: Missing required 'sources' field
  - research_out.json: Missing required 'follow_up_questions' field
  - research_out.json: Missing required 'summary' field

Fix: research_out.json must have:
     {
       "answer": "comprehensive answer with [1], [2] citations",
       "sources": [{"index": 1, "url": "...", "title": "...", "summary": "..."}],
       "follow_up_questions": ["Question 1?", "Question 2?"],
       "summary": "what was found"
     }

     Each citation [N] in answer MUST match a source with that index.
</schema_errors>

<content_warnings>
CONTENT ISSUES:
  - research_out.json: 'title' is too short
  - research_out.json: 'answer' is too short
  - research_out.json: Only 0 sources (recommend at least 3)
  - research_out.json: Only 0 follow-up questions (recommend 2-3)

Fix: Ensure answer is comprehensive, has proper citations, and all sources are cited.
</content_warnings>

<task>
FIX ISSUES:
1. Output valid research_out.json with all required fields
2. Ensure every factual claim has a numbered citation [1], [2], etc.
3. Ensure every source has a matching citation in the answer
</task>
```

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
