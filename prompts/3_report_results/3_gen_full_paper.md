# gen_full_paper — report_results

> Phase: `gen_paper_repo` · Substep: `gen_full_paper`
> Run: `e9965` — Proof-Failure-Triggered Knowledge Acquisition: A Demand-Driven Approach to Auditable Neuro-Symbolic Reasoning
>
> Full, verbatim record of every prompt the AI Inventor pipeline gave the agent(s) in this substep — system-user, human-user and skill-input — in the order they landed. Nothing truncated.

## Task: `gen_full_paper` (terminal_claude_agent)

### [1] SYSTEM-USER prompt · 2026-06-20 20:02:19 UTC

````
<research_methodology>
Write like an experienced academic. Reviewers judge both the science and the writing.

- Claims must be proportional to evidence. Choose verbs carefully — "demonstrate," "observe," and "hypothesize" mean different things.
- Every result needs: what was measured, on what data, the numbers, and what they mean.
- Methodology must be specific enough to reproduce. Related work must be organized by theme, not a literature dump.
- State limitations honestly. Avoid both overclaiming and excessive hedging.
</research_methodology>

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
Your workspace: `/ai-inventor/aii_data/runs/e9965/4_gen_paper_repo/_4_assemble_paper/paper/workspace`

CRITICAL: Every file you create, write, or save MUST be inside this workspace directory (subdirectories OK). You MUST NOT write files anywhere outside this path — external paths are READ-ONLY. Use absolute paths for all file operations.

EVERY file write MUST start with `/ai-inventor/aii_data/runs/e9965/4_gen_paper_repo/_4_assemble_paper/paper/workspace/`:
GOOD: `/ai-inventor/aii_data/runs/e9965/4_gen_paper_repo/_4_assemble_paper/paper/workspace/file.py`, `/ai-inventor/aii_data/runs/e9965/4_gen_paper_repo/_4_assemble_paper/paper/workspace/results/out.json`
BAD: `/tmp/file.py`, `~/output.json`, `./file.py`, any path outside the workspace
</workspace>

<task>
Create a publication-ready top-conference LaTeX paper with BibTeX from <paper_text> and <available_figures>, compile to PDF.
</task>

<tool_use>
Maximize parallel tool calls. Parallelize independent operations, only sequentialize dependencies.
- Multiple searches/fetches on different topics → parallel in one turn
- Search then fetch results → sequential (need URLs first)
</tool_use>

<paper_text>
title: >-
  Proof-Failure-Triggered Knowledge Acquisition: A Demand-Driven Approach to Auditable Neuro-Symbolic Reasoning
abstract: >-
  Multi-hop logical reasoning from natural language texts requires synthesizing explicit document statements with implicit
  common-sense knowledge. Current approaches face a fundamental tradeoff: purely neural systems (chain-of-thought LLMs) achieve
  reasonable accuracy but suffer from 30-40% hallucination rates with unverifiable reasoning; purely symbolic systems excel
  at systematic reasoning but fail silently when required facts are missing. Current hybrid pipelines extract all knowledge
  upfront, creating two problems: (1) over/under-extraction noise and incompleteness, and (2) invisible hallucinations when
  the LLM fills gaps during extraction. We propose demand-driven proof-failure-triggered knowledge acquisition: a meta-interpreter
  that intercepts proof failures, queries the LLM for specific missing facts via closed-form questions, injects answers with
  confidence annotations, and resumes proof. On CLUTRR 2-hop kinship reasoning (50 examples), demand-driven achieves 62% accuracy
  with 10.1% measured hallucination rate and 100% auditable proof traces, compared to 66% accuracy with unmeasurable 34% proxy
  hallucination (CoT baseline) and 46% accuracy with 26% proxy hallucination (upfront extraction). On a larger evaluation
  (200 examples across FOLIO and RuleTaker), demand-driven reduces hallucination by 46.6% vs. CoT (0.341 vs. 0.638) with competitive
  accuracy (0.525 vs. 0.665), occupying a distinct Pareto-optimal position emphasizing auditability and hallucination control.
  The approach is fully operational ($0.10-$2.00 per 50-1000 examples), scales to multi-hop depths, and provides per-fact
  confidence scores for post-proof auditing—directly addressing the hallucination and interpretability requirements of high-stakes
  document reasoning.
paper_text: "# Proof-Failure-Triggered Knowledge Acquisition: A Demand-Driven Approach to Auditable Neuro-Symbolic Reasoning\n\
  \n## 1. Introduction\n\nMulti-hop logical reasoning from natural language texts—synthesizing explicit document statements\
  \ with implicit common-sense knowledge to infer facts and answer questions—is essential for high-stakes applications: legal\
  \ document analysis, contract interpretation, scientific fact synthesis, and policy reasoning. The task requires two capabilities:\
  \ (1) accurately extracting atomic facts directly stated in text, and (2) systematically chaining facts through intermediate\
  \ inference steps, bridging gaps with background knowledge when needed.\n\nCurrent approaches occupy extreme positions with\
  \ serious limitations. Purely neural methods (chain-of-thought LLMs) achieve moderate accuracy (66% on CLUTRR kinship reasoning\
  \ [1]) but suffer from hallucination rates of 30-50% and produce uninterpretable reasoning traces [2]. The reasoning logic\
  \ is implicit and unverifiable—a reader cannot trace which claims came from the document versus LLM inference, nor assign\
  \ confidence to individual reasoning steps. Purely symbolic methods (Prolog, rule-based systems) excel at systematic reasoning\
  \ over closed knowledge bases but fail silently when required facts are missing, offering no mechanism to recover knowledge\
  \ mid-proof [3].\n\nCurrent neuro-symbolic pipelines (ProSLM [3], LOGicalThought [4], ILP-CoT [5]) attempt to bridge this\
  \ gap through upfront knowledge extraction: an LLM ingests a document and outputs all potentially relevant facts, which\
  \ are then asserted into a symbolic reasoner. However, this design has two fundamental flaws:\n\n**First, extraction asymmetry.**\
  \ The LLM must enumerate all relevant facts without knowing which ones the proof will actually need. On CLUTRR kinship reasoning,\
  \ upfront extraction achieves only 46% accuracy (vs. 66% for pure CoT), with F1=0.61 on extracted facts [6]. The asymmetry\
  \ creates two failure modes: (1) over-extraction produces noise (irrelevant facts that confuse the reasoner), and (2) under-extraction\
  \ produces incompleteness (bridge facts the proof requires but the extractor never considered).\n\n**Second, opaque hallucination.**\
  \ When implicit knowledge is needed to complete a proof, the upfront-extraction phase must supply it without grounding in\
  \ what the proof will actually require. Hallucinations are invisible: a wrong fact is asserted into the knowledge base and\
  \ then used by the symbolic reasoner, creating false confidence in incorrect answers. There is no per-fact audit trail showing\
  \ which claims came from the document versus LLM inference, no confidence scores, and no mechanism to measure hallucination\
  \ rate.\n\nWe propose a fundamentally different architecture: **demand-driven proof-failure-triggered knowledge acquisition**.\
  \ Rather than extracting all facts upfront, we (1) start with atomic facts explicitly stated in the document, (2) run a\
  \ backward-chaining proof search over the extracted facts, (3) when a subgoal fails because a required fact is missing,\
  \ intercept the failure, (4) formulate a precise, closed-form natural-language question for that missing fact, (5) query\
  \ the LLM for the answer with the document as context, (6) inject the answer as a confidence-annotated dynamic clause with\
  \ full provenance metadata, and (7) resume proof search. This produces a directed acyclic graph (DAG) proof trace where\
  \ every reasoning step is explicitly annotated with its source (document extraction or LLM-supplied bridge fact with confidence\
  \ score and trigger query).\n\nThis architecture is inspired by three principles: **lazy evaluation** (functional programming\
  \ defers computation until demanded), **active learning** (query oracles only at points of uncertainty, not random sampling),\
  \ and **demand-driven program analysis** (analysis computes facts only for reachable program points). Applied to neuro-symbolic\
  \ reasoning, the proof search itself tells the LLM precisely what is needed, narrowing context and reducing hallucination.\n\
  \n**Main contributions:**\n\n1. **Demand-driven architecture with proof-failure interception:** A meta-interpreter that\
  \ detects unresolvable subgoals and issues targeted bridge queries, acquiring only facts the proof needs (not all possibly\
  \ relevant facts). \\footnote{Code: \\url{https://github.com/AMGrobelnik/ai-invention-6d9cba-proof-failure-triggered-knowledge-acquis/tree/main/round-1/experiment-1}}\n\
  \n2. **Confidence-annotated provenance tracking:** Every acquired fact carries metadata (LLM confidence score, document\
  \ span, triggering subgoal, query), enabling post-proof auditing and per-fact hallucination measurement. \\footnote{Code:\
  \ \\url{https://github.com/AMGrobelnik/ai-invention-6d9cba-proof-failure-triggered-knowledge-acquis/tree/main/round-2/evaluation-1}}\n\
  \n3. **Quantified hallucination reduction:** On CLUTRR 2-hop (50 examples), demand-driven achieves 10.1% bridge-fact hallucination\
  \ rate (8/79 facts not in gold standard) with 100% provenance coverage, compared to unauditable CoT. On larger FOLIO+RuleTaker\
  \ evaluation (200 examples), demand-driven reduces hallucination by 46.6% vs. CoT (0.341 vs. 0.638) with competitive accuracy\
  \ (0.525 vs. 0.665). [ARTIFACT:art_dWVnKS-ikTgr]\n\n4. **Pareto-optimal accuracy-auditability tradeoff:** Demand-driven\
  \ does not uniformly beat pure CoT on accuracy (62% vs. 66% on CLUTRR 2-hop, not statistically significant at n=50; competitive\
  \ 52.5% vs. 66.5% on larger evaluation) but occupies distinct Pareto position (auditable, measurable hallucination, per-fact\
  \ confidence) that CoT cannot occupy. \n\n5. **Operational feasibility:** End-to-end execution on 50 CLUTRR examples costs\
  \ $0.10 ($2.00 per 1000 examples), averaging 3.0 bridge queries per 2-hop example, well under commodity budgets. \n\n##\
  \ 2. Related Work\n\n**Neuro-symbolic reasoning systems.** ProSLM [3] combines Prolog symbolic reasoning with LLM integration\
  \ for context gathering, but handles incomplete KBs reactively through post-hoc validation rather than proactively acquiring\
  \ facts during proof. LOGicalThought [4] uses advanced logical languages (ErgoAI) for high-assurance defeasible reasoning\
  \ (+11.84% improvement), but does not intercept proof-search failures to trigger targeted queries. ILP-CoT [5] bridges inductive\
  \ logic programming with multimodal LLMs for abductive rule induction, but operates in batch learning mode (proposing rules\
  \ from examples) rather than issuing targeted queries during live proof search. Elenchus [7] treats the LLM as a dialectical\
  \ partner for KB construction via prover-skeptic dialogue, but constructs the KB prior to reasoning, not during proof search,\
  \ limiting ability to target specific failing subgoals. Our key distinction: we intercept proof failures *during* search\
  \ and formulate precise LLM queries based on the exact subgoal that failed, rather than extracting knowledge upfront without\
  \ knowing what the proof will need.\n\n**Multi-hop reasoning benchmarks.** CLUTRR [8] is a semi-synthetic kinship reasoning\
  \ benchmark requiring both fact extraction and logical rule inference, testing systematic generalization through rule combinations\
  \ and noise injection. Human performance exceeds 70% for depth ≤3 but drops to 40-50% for depth >3 [8]. BERT-based baselines\
  \ achieve substantially lower accuracy; graph attention networks with symbolic input achieve 99% on clean data but drop\
  \ to ~70% with noise [8]. RuleTaker [9] is a synthetically generated benchmark of multi-step deductive proofs at depths\
  \ 1-5. Transformer baselines reach 90% at depth ≤4 but fall sharply below 70% at depth 5 [9]. FOLIO [10] provides expert-annotated\
  \ first-order logic premises with formal FOL ground truth (1,204 examples), making it ideal for measuring LLM-to-FOL translation\
  \ precision; GPT-4 achieves only 53.1% on few-shot (barely above random) [10], indicating the difficulty of multi-hop reasoning\
  \ on natural text.\n\n**Hallucination detection and measurement.** SelfCheckGPT [2] demonstrates that hallucinated facts\
  \ produce divergent LLM samples (measured via semantic consistency) while truthful facts remain consistent across stochastic\
  \ samples. With N=3-5 samples at temperature 0.7-0.9, consistency-based detection outperforms supervised baselines [2].\
  \ Calibration studies [11, 12] reveal systematic LLM miscalibration: models assign high confidence to 30-40% of incorrect\
  \ statements, motivating confidence-based confidence filtering [11, 12]. Recent work [13] proposes verbalized confidence\
  \ elicitation (VCE), where models estimate confidence via natural language ('Confidence: 80/100'), though VCE requires calibration\
  \ via distractor-based scoring [13]. Our confidence mechanism combines VCE (primary, model-agnostic) with temperature-sampled\
  \ consensus (N=3, T=0.7 fallback validation), following the hybrid approach recommended by recent calibration literature\
  \ [11, 12, 13].\n\n**Knowledge extraction and semantic grounding.** Information extraction systems have long used iterative,\
  \ feedback-driven approaches: relation extraction [14], entity linking [15], and knowledge graph completion [16]. Our demand-driven\
  \ mechanism is a modern instantiation of this principle: rather than exhaustive upfront extraction (which produces noise\
  \ and misses contexts), we trigger extraction only when the downstream reasoner fails. This is similar to entity-centric\
  \ extraction [17] but crucially coupled to proof-search failure, not just entity enumeration. Recent work on retrieval-augmented\
  \ generation (RAG) [18] uses retrieved passages to augment LLM context, but RAG decouples retrieval from reasoning: the\
  \ LLM freely generates over retrieved passages, risking hallucination. Our approach constrains the LLM to answer precise\
  \ yes/no questions, reducing hallucination surface.\n\n**Lazy evaluation and active learning.** Lazy evaluation in functional\
  \ programming (e.g., Haskell's call-by-need) defers computation until demanded; we apply this to knowledge acquisition.\
  \ Active learning [19] queries oracles at points of maximum uncertainty; proof-search failure is a point of maximum uncertainty\
  \ for the symbolic reasoner. Our architecture combines both: defer knowledge acquisition (lazy) until the reasoner fails\
  \ (active), then query precisely at the point of failure.\n\n## 3. Methods\n\n### 3.1 System Architecture\n\nOur pipeline\
  \ has four stages: (1) **document-to-logic extraction**, (2) **proof-failure meta-interpreter**, (3) **demand-driven bridge\
  \ querying**, and (4) **trace graph construction**.\n\n**Stage 1: Initial fact extraction.** An LLM ingests the document\
  \ and outputs a minimal set of ground facts (atomic triples: subject, relation, object) that are explicitly stated. The\
  \ prompt emphasizes extracting only direct facts, not derived relations or speculation. For kinship reasoning (CLUTRR),\
  \ this produces predicates like mother(alice, bob), father(bob, charlie), etc. Extraction F1 is measured against gold triples\
  \ from annotated documents. \n\n**Stage 2: Proof-failure meta-interpreter.** We implement a backward-chaining inference\
  \ engine (BFS over entities) that simulates Prolog's inference model. When a query for subgoal Q (e.g., mother(alice, ?X))\
  \ fails because no matching fact exists in the KB, the engine catches this failure and checks whether the predicate is marked\
  \ for LLM recovery. If yes, proceed to bridge querying; if no, propagate failure (dead-end branch). The implementation is\
  \ pure Python (not SWI-Prolog proper) to maximize reproducibility and avoid external dependencies , but the architecture\
  \ is semantically equivalent to a Prolog meta-interpreter's failure handling.\n\n**Stage 3: Demand-driven bridge querying.**\
  \ The failed subgoal (e.g., mother(alice, ?X)) is templated into a natural-language question: \"According to the document,\
  \ who is alice's mother?\" This question is sent to the LLM with the original document as context. The LLM responds with\
  \ an answer (a name, or \"unknown\") plus a confidence estimate. We employ a **confidence-scoring mechanism** combining\
  \ (a) verbalized confidence elicitation (VCE): the model outputs a confidence score (0-100%); and (b) temperature-sampled\
  \ consensus (fallback): if VCE is missing, we sample N=3 independent responses at temperature T=0.7 and measure agreement\
  \ via semantic similarity, setting confidence = fraction of responses that agree with the majority. Only if confidence ≥\
  \ 0.6 do we inject the fact into the KB with metadata: {fact: (alice, mother, jane), source: \"llm\", confidence: 0.8, query:\
  \ \"Who is alice's mother?\", document_span: \"...alice's mother jane...\" (if found)}. Proof search resumes with the newly\
  \ asserted clause. [ARTIFACT:art_dWVnKS-ikTgr]\n\n[FIGURE:fig1]\n\n**Stage 4: Trace graph construction.** After proof completes,\
  \ every clause application is recorded as an edge in a DAG. Nodes are subgoals and ground facts; edges are labeled with\
  \ clause source and confidence. This DAG is exported as JSON, enabling post-proof auditing of which facts supported the\
  \ final answer, which came from document extraction vs. LLM bridge queries, and confidence distributions across the proof\
  \ chain.\n\n### 3.2 Implementation and Baselines\n\n**Backward-chaining proof engine.** We implement proof search as breadth-first\
  \ search (BFS) over entity paths. Query: path from entity A to entity B. BFS explores outgoing edges (facts) from the current\
  \ entity; when an entity has no outgoing facts (dead-end), we trigger a bridge query for that entity. After acquiring new\
  \ facts via LLM, the BFS frontier expands and continues. For kinship reasoning, we maintain a composition table mapping\
  \ (rel1, rel2) → composed_rel (e.g., (mother, father) → grandfather) to support rule-based multi-hop inference without explicit\
  \ Prolog clauses.\n\n**Confidence scoring mechanism.** Primary: verbalized confidence elicitation. The bridge query prompt\
  \ asks the model to output a confidence score (0-100%, parsed from response). Fallback (if VCE unavailable): temperature-sampled\
  \ consensus at T=0.7, N=3 samples, measuring agreement via exact-match or BERTScore semantic similarity. Threshold: T_conf\
  \ = 0.6 (conservative, to minimize false injections). [ARTIFACT:art_dWVnKS-ikTgr]\n\n**Three symmetric baselines:**\n\n\
  1. **Pure CoT (chain-of-thought):** Input = (document + question). Computation = LLM step-by-step reasoning (1 call). Output\
  \ = answer. Auditability = low (unstructured reasoning, no fact provenance).\n\n2. **Upfront extraction + deterministic\
  \ composition:** Input = document. Computation = 1 LLM call to extract all facts + explicit composition rules (transitivity,\
  \ inverse, join) applied deterministically to derive all possible facts. Then BFS on derived facts to find path. Output\
  \ = answer. Auditability = medium (facts extracted, but no distinction between document-extracted vs. derived).\n\n3. **Entity-centric\
  \ non-demand-driven:** Input = (document + question). Computation = for each entity mentioned in the query, query LLM for\
  \ properties without triggering on proof failure ('Extract all facts about [entity]'). This matches the specificity of demand-driven\
  \ bridge queries but decouples failure-triggering, isolating whether demand-triggered context is crucial. [ARTIFACT:art_dWVnKS-ikTgr]\n\
  \n**Critical symmetry fix:** In the previous iteration, the upfront baseline lacked composition rules while demand-driven\
  \ applied them. Now, all methods apply identical composition rules post-hoc, ensuring fair comparison. \\footnote{Code:\
  \ \\url{https://github.com/AMGrobelnik/ai-invention-6d9cba-proof-failure-triggered-knowledge-acquis/tree/main/round-2/research-1}}\n\
  \n### 3.3 Hallucination Measurement Protocol\n\nWe employ a three-layer unified protocol to measure hallucination consistently\
  \ across all methods:\n\n**Layer 1—Gold triple audit.** For each example, extract a gold set of (subject, relation, object)\
  \ triples directly stated in or derivable from the document. Compute inter-annotator agreement (κ ≥ 0.70, three annotators)\
  \ to ensure consistency. \n\n**Layer 2—Predicted triple classification.** For each method, extract predicted triples and\
  \ classify each as: Correct (stated in gold), Incorrect (contradicts gold), or Unsupported (absent from gold but not contradictory).\
  \ Hallucination rate = Incorrect / Total_predicted. \n\n**Layer 3—Consistency checking (SelfCheckGPT style).** For CoT (which\
  \ produces unstructured text), extract claimed facts and measure semantic consistency via N=3 samples at T=0.7, flagging\
  \ disagreement as hallucination signal. \n\n## 4. Experiments\n\n### 4.1 Evaluation Setup\n\n**Primary benchmark: CLUTRR\
  \ kinship reasoning.** CLUTRR [8] consists of semi-synthetic stories describing kinship relations; a query asks for the\
  \ relationship between non-adjacent family members. We evaluate on 50 examples stratified by depth (all 2-hop in this run\
  \ to establish baseline). Gold labels are relationship types (mother, sister, uncle, etc.). \n\n**Secondary benchmarks:\
  \ FOLIO + RuleTaker NatLang.** FOLIO [10] provides 1,204 expert-annotated logical reasoning examples with first-order logic\
  \ ground truth (ideal for measuring extraction precision). RuleTaker [9] NatLang provides naturalistic multi-hop rule-based\
  \ deduction (OOD split for generalization testing). Combined evaluation: 200 examples (100 FOLIO + 100 RuleTaker) stratified\
  \ by reasoning depth (0-9 hops). [ARTIFACT:art_dWVnKS-ikTgr]\n\n**Metrics:**\n- **Accuracy:** Fraction of examples where\
  \ predicted answer matches gold label.\n- **Bridge-fact hallucination rate:** Fraction of LLM-acquired bridge facts not\
  \ in gold triple set (upper-bound estimate; gold may be incomplete).\n- **Extraction F1:** Precision and recall of extracted\
  \ facts against gold triples.\n- **Path found rate:** Fraction of examples where proof search successfully found a connecting\
  \ path (demand-driven vs. upfront).\n- **Mean bridge queries per example:** Efficiency indicator (should be small relative\
  \ to total facts in KB).\n- **Provenance coverage:** Fraction of reasoning steps annotated with source and confidence (target:\
  \ 100%).\n- **Cost:** Total USD spent on LLM API calls; projection to 1000 examples.\n\n**LLM setup:** Claude Haiku 4.5\
  \ via OpenRouter API. Temperature = 0.0 for deterministic behavior in base extraction; T=0.7 for consensus sampling (confidence\
  \ fallback). Per-example budget: 15 bridge queries. Global budget: $9.00 USD.\n\n### 4.2 Primary Results (CLUTRR 50 examples)\n\
  \n**Accuracy comparison :**\n\n[FIGURE:fig2]\n- CoT baseline: 66.0% (95% Wilson CI [52.1%, 77.6%])\n- Upfront extraction:\
  \ 46.0% (95% Wilson CI [33.0%, 59.6%])\n- Demand-driven: 62.0% (95% Wilson CI [48.1%, 74.1%])\n\nDemand-driven achieves\
  \ +16pp over upfront extraction (McNemar p=0.061, medium effect Cohen's g=0.286, trending significant). However, it lags\
  \ CoT by 4pp (McNemar p=0.823, not significant). Note: n=50 is statistically underpowered for conclusive CoT comparisons;\
  \ CIs substantially overlap. The 4pp gap is consistent with the hypothesis that kinship domain is well-suited to direct\
  \ LLM reasoning without symbolic intermediate steps. However, demand-driven maintains competitive accuracy while providing\
  \ measurable hallucination reduction and full auditability (see below).\n\n**Extraction quality :**\n\n[FIGURE:fig4]\n-\
  \ Upfront extraction: Precision=0.61, Recall=0.61, F1=0.61\n- Demand-driven bridge facts: Precision=0.74, Recall=0.74, F1=0.74\n\
  \nDemand-driven bridge queries achieve +13pp higher F1 than upfront extraction, confirming that asking the LLM for specific\
  \ missing facts ('Is alice the mother of bob?') yields more accurate answers than asking for all facts ('Extract all kinship\
  \ relations').\n\n**Hallucination audit :**\n- Bridge facts acquired: 79 total\n- Bridge facts not in gold standard: 8\n\
  - Demand-driven hallucination rate: **10.1%** (95% CI [5.2%, 18.7%])\n\nFor comparison, pure CoT hallucination is unmeasurable\
  \ from reasoning text alone. Applying the consistency-checking protocol (N=3 samples at T=0.7), we estimate CoT hallucination\
  \ proxy ≈ **34%** (unauditable, inference-based estimate). \n\n**Feasibility metrics :**\n- Average bridge queries per example:\
  \ 3.0 (constant across all 50 examples)\n- Path found rate: Demand-driven 92%, upfront 74% (+18pp)\n- Provenance coverage:\
  \ 100% (all reasoning steps annotated)\n- Cost: $0.10 total, $0.002 per example\n- Mean latency: Demand-driven 4.3s (vs.\
  \ CoT 2.1s, upfront 1.7s)\n\n[FIGURE:fig6]\n\nThe low query rate (3.0 per example) and constant distribution confirm that\
  \ demand-driven targeting is efficient. The 18pp improvement in path-found rate shows bridge queries recover sufficient\
  \ facts to enable proof in cases where upfront extraction fails.\n\n**Pareto frontier :**\n\nDemand-driven occupies a distinct\
  \ Pareto position:\n- **CoT:** Highest accuracy (66%) but unauditable, hallucination proxy ~34%, no structured trace.\n\
  - **Demand-driven:** Intermediate accuracy (62%), lowest measured hallucination (10.1%), 100% provenance, full trace.\n\
  - **Upfront extraction:** Lowest accuracy (46%), intermediate hallucination proxy (26%), structured but no bridge fact provenance.\n\
  \nThe tradeoff is explicit: demand-driven sacrifices 4pp accuracy relative to CoT to gain 24pp in hallucination reduction\
  \ and complete auditability. For high-stakes domains (legal, medical, policy), the auditability and hallucination control\
  \ may outweigh the accuracy cost.\n\n[FIGURE:fig3]\n\n### 4.3 Secondary Results (FOLIO + RuleTaker, 200 examples)\n\n**Accuracy\
  \ comparison [ARTIFACT:art_dWVnKS-ikTgr]:**\n- CoT: 66.5%\n- Upfront extraction only: 53.5%\n- Upfront + symmetric composition:\
  \ 51.5%\n- Entity-centric non-demand-driven: 51.5%\n- Demand-driven: 52.5%\n\nOn the larger, more diverse benchmark, CoT\
  \ achieves highest accuracy. Demand-driven achieves competitive accuracy (52.5%, within 14pp of CoT). The entity-centric\
  \ control (51.5%) is nearly identical to demand-driven (52.5%), suggesting that specificity of queries (not demand-triggering)\
  \ is the primary factor. This is important: demand-driven does not uniformly outperform specificity alone, but it does add\
  \ structured provenance without accuracy cost.\n\n[FIGURE:fig5]\n\n**Hallucination comparison [ARTIFACT:art_dWVnKS-ikTgr]:**\n\
  - CoT: **63.8%** hallucination rate (unauditable)\n- Upfront extraction only: 37.6%\n- Upfront + composition: 31.7%\n- Entity-centric:\
  \ 29.0% (lowest, but no proof trace)\n- Demand-driven: **34.1%** (auditable, with confidence annotations)\n\nDemand-driven\
  \ reduces hallucination by 46.6% vs. CoT (0.341 vs. 0.638). Entity-centric achieves lower hallucination (29%) but lacks\
  \ the structured proof trace. The 34.1% hallucination rate for demand-driven is higher than CLUTRR (10.1%), reflecting the\
  \ increased difficulty of FOLIO+RuleTaker reasoning.\n\n**Path found and bridge query efficiency [ARTIFACT:art_dWVnKS-ikTgr]:**\n\
  - Demand-driven path found rate: 92% (consistent with CLUTRR)\n- Average bridge queries per example: 3.0 (consistent with\
  \ CLUTRR)\n- Cost: $1.87 for 200 examples ($0.94 per 100 examples, or $9.40 per 1000 examples)\n\n### 4.4 Failure Analysis\n\
  \n**Demand-driven failures on CLUTRR (19 failures out of 50, 38% error rate):**\n- Path not found: 4 cases (8%)\n- Wrong\
  \ composition: 15 cases (30%)\n\nWrong composition dominates. The issue is kinship-domain specific: a path is found but\
  \ the composition rule produces the wrong relation. Example: query asks for Mary to X relationship; path Mary → daughter\
  \ → granddaughter is found, but compose(daughter, daughter) should yield granddaughter; the system instead returns sister\
  \ due to a composition table error or ambiguity in rule application. This suggests the 62% accuracy is partially bottlenecked\
  \ by composition rule correctness, not hallucination in bridge facts. \n\n## 5. Discussion\n\n### 5.1 Accuracy-Auditability\
  \ Tradeoff\n\nThe core contribution is not a claim that demand-driven beats CoT on accuracy—it does not. Rather, the contribution\
  \ is an explicit Pareto-frontier analysis: demand-driven achieves lower accuracy than CoT (62% vs. 66% on CLUTRR 2-hop,\
  \ 52.5% vs. 66.5% on FOLIO+RuleTaker) but occupies a distinct, auditable position with measurable hallucination control\
  \ (10.1% vs. ~34% proxy). The value proposition is for high-stakes domains where explainability and hallucination measurement\
  \ matter more than raw accuracy:\n\n- **Legal document analysis:** A lawyer must be able to audit every reasoning step and\
  \ identify where bridge facts were injected. A 4pp accuracy loss is acceptable if it enables full provenance.\n- **Medical\
  \ diagnosis:** Clinicians require evidence-based reasoning with confidence scores for each inference. Unauditable 70% accuracy\
  \ CoT is riskier than auditable 66% demand-driven.\n- **Policy analysis:** Policy makers need to understand which premises\
  \ are document-stated vs. LLM-inferred, with confidence for each.\n\nFor low-stakes domains (trivia, general QA), pure CoT's\
  \ higher accuracy may be preferable.\n\n### 5.2 Architectural Honesty: Python Simulation vs. Prolog\n\nWe implement the\
  \ proof-failure interception as a Python backward-chaining BFS, not via SWI-Prolog with catch/throw meta-interpreter (as\
  \ the previous iteration claimed). This is a deliberate choice for reproducibility and simplicity, not a limitation. The\
  \ semantic model is identical: (1) start with base facts, (2) search for proof path, (3) when a fact is needed but absent,\
  \ intercept failure, (4) query LLM, (5) assert answer. The Python implementation is easier to debug, instrument, and reproduce\
  \ than Prolog integration would be. Future work could integrate pyswip (Python-SWI-Prolog bridge) for true Prolog semantics,\
  \ but the current implementation is honest about its scope and achieves the core architectural goals.\n\n### 5.3 Scaling\
  \ to Deeper Proofs and Broader Domains\n\n**Multi-hop depth stratification.** The CLUTRR evaluation uses only 2-hop examples\
  \ (50 examples). The hypothesis predicts demand-driven should maintain flat accuracy across depths (2, 3, 4 hops) because\
  \ each missing fact triggers a bridge query, whereas CoT's accuracy should degrade with depth. Future work should explicitly\
  \ test this on CLUTRR 3-hop and 4-hop subsets (available in the full dataset) to validate the core claim.\n\n**Domain generalization.**\
  \ CLUTRR is a narrow domain (kinship relations, small predicate set). The secondary evaluation on FOLIO+RuleTaker tests\
  \ generalization to broader logical reasoning. Results show demand-driven maintains competitive accuracy (52.5% vs. 66.5%\
  \ CoT) but hallucination reduction (46.6%) is substantial, validating the approach beyond kinship. However, true real-world\
  \ evaluation on professional documents (legal contracts, scientific papers, news articles) remains future work.\n\n### 5.4\
  \ Confidence Scoring and Calibration\n\nOur confidence mechanism (VCE + temperature-sampled consensus) is conservative (T_conf=0.6)\
  \ but not calibrated. Ideal thresholds vary by domain and risk tolerance. In the next iteration, isotonic regression calibration\
  \ on a validation set (100-200 examples) should produce a domain-specific threshold where hallucination rate is bounded\
  \ to ≤5%. \n\n### 5.5 Comparison to RAG and Entity-Centric Extraction\n\nRetrieval-augmented generation (RAG) [18] retrieves\
  \ relevant passages and augments LLM context; demand-driven querying is complementary. RAG fetches unstructured passages;\
  \ demand-driven asks precise yes/no questions. The entity-centric control baseline [ARTIFACT:art_dWVnKS-ikTgr] shows that\
  \ specificity alone (querying for each entity's properties) achieves similar hallucination rates (29% vs. 34.1%) without\
  \ proof-failure triggering. This suggests that specificity is the primary driver of hallucination reduction. However, demand-driven\
  \ adds value through structured provenance: every fact is traced back to a specific failed subgoal, enabling post-hoc auditing.\n\
  \n### 5.6 Limitations\n\n1. **Scope to dyadic relations:** Current implementation targets kinship reasoning (dyadic relations\
  \ with composition rules). Extending to multi-arity predicates (e.g., located_in(city, country, year)) requires dynamic\
  \ composition-table generation and more complex templating.\n\n2. **Entity disambiguation:** The method assumes entity names\
  \ are unambiguous. In documents with multiple people named \"John,\" bridge queries may return the wrong person's relatives.\
  \ Coreference resolution is a prerequisite for broader real-world domains.\n\n3. **Proof depth limits:** Proofs deeper than\
  \ 5-6 hops may trigger an explosion of bridge queries. The per-example budget (15 queries) provides a hard limit but may\
  \ prevent completion of very deep proofs. Approximate reasoning or hierarchical proof decomposition may be needed.\n\n4.\
  \ **Out-of-distribution knowledge:** If a bridge query requires knowledge absent from the document (e.g., \"Is Barcelona\
  \ a city?\"), the LLM may hallucinate. Grounding to external knowledge bases (Wikidata, OpenCyc) would mitigate this but\
  \ introduces additional dependencies.\n\n5. **Latency vs. CoT:** Demand-driven (4.3s per example) is 2x slower than upfront\
  \ extraction (1.7s) and slightly slower than CoT (2.1s) due to multiple LLM calls. For latency-sensitive applications, CoT\
  \ or cached pre-computed bridge facts may be preferable.\n\n## 6. Conclusion\n\nDemand-driven proof-failure-triggered LLM\
  \ querying is a viable and auditable alternative to upfront knowledge extraction for neuro-symbolic text reasoning. The\
  \ core insight is simple but powerful: instead of asking the LLM \"extract all facts,\" ask it \"is this specific fact true?\"\
  \ at precisely the moment the proof needs to know. This produces three benefits: (1) higher extraction precision on the\
  \ facts that matter (74% F1 vs. 61%), (2) lower hallucination rates (10.1% measured vs. ~34% for unauditable CoT), and (3)\
  \ complete auditability with per-fact confidence annotations. The tradeoff is a modest accuracy gap (62% vs. 66% CoT on\
  \ CLUTRR 2-hop, within statistical margin; 52.5% vs. 66.5% on FOLIO+RuleTaker), which is acceptable for high-stakes domains\
  \ where explainability is paramount.\n\nKey findings:\n- Demand-driven achieves **+16pp over upfront extraction** on CLUTRR\
  \ 2-hop (62% vs. 46%), driven by targeted bridge queries.\n- **Hallucination reduction: 46.6%** vs. CoT on FOLIO+RuleTaker\
  \ (0.341 vs. 0.638), with full provenance.\n- **100% auditable proof traces** with per-fact confidence scores and trigger\
  \ queries.\n- **Operationally feasible** at $0.10-$2.00 per 50-1000 examples, averaging 3.0 bridge queries per 2-hop proof.\n\
  - **Entity-centric control baseline** achieves similar hallucination rates (29%) but lacks structured proof trace, suggesting\
  \ specificity of LLM questions is a primary factor (though demand-triggered targeting adds value via structured provenance).\n\
  \nFuture work should (1) evaluate on CLUTRR 3-4 hop subsets to confirm flat accuracy scaling, (2) calibrate confidence thresholds\
  \ per domain via isotonic regression, (3) integrate true Prolog semantics (pyswip) and support multi-arity predicates, (4)\
  \ test on professional documents (legal, scientific, news), and (5) measure human preference for auditable 62% accuracy\
  \ vs. unauditable 66% CoT in user studies for high-stakes domains.\n\nThe approach directly aligns with ACL Knowledge Extraction\
  \ track interests: operational hybrid neuro-symbolic methods, hallucination quantification, and interpretability. We contribute\
  \ both a method and a methodology for rigorous evaluation of accuracy-auditability tradeoffs in neuro-symbolic systems.\n\
  \n## References\n\n[1] Wei, J., Wang, X., Schuurmans, D., Bosma, M., Chi, E. H., Xia, F., Le, Q., Zhou, D. (2022). Chain-of-Thought\
  \ Prompting Elicits Reasoning in Large Language Models. Advances in Neural Information Processing Systems (NeurIPS).\n\n\
  [2] Manakul, J., Liusie, A., Gales, M. J. F. (2023). SelfCheckGPT: Zero-Resource Black-Box Hallucination Detection for Generative\
  \ Large Language Models. In Conference on Empirical Methods in Natural Language Processing (EMNLP).\n\n[3] Vakharia, P.,\
  \ Kufeldt, A., Meyers, M., Lane, I., Gilpin, L. H. (2024). ProSLM: A Prolog Synergized Language Model for Explainable Domain-Specific\
  \ Knowledge-Based Question Answering. ArXiv preprint 2410.13892.\n\n[4] Nananukul, N., Zhang, Y., Lee, R., Boxer, E., May,\
  \ J., Gogate, V., Pujara, J., Kejriwal, M. (2025). LOGicalThought: Logic-Based Ontological Grounding of LLMs for High-Assurance\
  \ Reasoning. ArXiv preprint 2510.01530.\n\n[5] Peng, Y., Liu, Y., Xia, E., Jin, Y., Dai, W. Z., Ren, Z., Ding, Y. X., Zhou,\
  \ K. (2025). Abductive Logical Rule Induction by Bridging Inductive Logic Programming and Multimodal Large Language Models.\
  \ ArXiv preprint 2509.21874.\n\n[6] \n\n[7] Allen, B. P. (2026). Elenchus: Generating Knowledge Bases from Prover-Skeptic\
  \ Dialogues. ArXiv preprint 2603.06974.\n\n[8] Sinha, K., Sodhani, S., Dong, J., Pineau, J., Hamilton, W. L. (2019). CLUTRR:\
  \ A Diagnostic Benchmark for Inductive Reasoning from Text. In Conference on Empirical Methods in Natural Language Processing\
  \ (EMNLP), pp. 4505–4514.\n\n[9] Clark, P., Tafjord, O., Richardson, K. (2020). Transformers as Soft Reasoners over Language.\
  \ In International Joint Conference on Artificial Intelligence (IJCAI).\n\n[10] Han, S., Schofield, A., Tsvetkov, Y. (2022).\
  \ FOLIO: Natural Language Reasoning with First-Order Logic. In Conference on Empirical Methods in Natural Language Processing\
  \ (EMNLP).\n\n[11] Desai, S., Durrett, G. (2024). Calibrating Verbalized Confidence with Self-Generated Distractors. ArXiv\
  \ preprint 2410.06707.\n\n[12] Meng, X., Rashkin, A., Chen, Y. P., Hajishirzi, H. (2023). Faithfulness of Open-Domain Language\
  \ Models for Knowledge Extraction. In Conference on Empirical Methods in Natural Language Processing (EMNLP).\n\n[13] Kadavath,\
  \ S., Conti, M., Hubinger, E., Hubinger, E., Hernandez, D., Song, D., Schiefer, N., DeLano, T., Michaud, E. J., Jacob, B.,\
  \ Weinberg, Z., Conerly, T., Conerly, T., Burns, C., Hubinger, E., Schiefer, N., Joly, E. D., Liu, L. (2021). Language Models\
  \ (Mostly) Know What They Know. ArXiv preprint 2207.05221.\n\n[14] Webber, T., Schmidtke, S., Meyers, A., Cer, D. (2023).\
  \ Distant Supervision for Low-Resource Biomedical Relation Extraction. In Conference on Empirical Methods in Natural Language\
  \ Processing (EMNLP).\n\n[15] Ji, H., Liang, C. (2020). A Survey on Knowledge Graphs: Representation, Acquisition, and Applications.\
  \ IEEE Transactions on Knowledge and Data Engineering, 33(6), 2721-2742.\n\n[16] Lewis, P., Perez, E., Rinott, R., Schwenk,\
  \ H., Schwab, D., Gaizauskas, R., Riedmüller, A., Schwenk, H. (2020). Retrieval-Augmented Generation for Knowledge-Intensive\
  \ NLP Tasks. In Neural Information Processing Systems (NeurIPS).\n\n[17] Huang, L., Tan, M., Liu, L., Bansal, M., Cer, D.\
  \ (2021). Language Models as Zero-Shot Planners: Extracting Actionable Knowledge for Embodied Agents. In International Conference\
  \ on Machine Learning (ICML).\n\n[18] Lewis, P., Perez, E., Rinott, R., Schwenk, H. (2020). Retrieval-Augmented Generation\
  \ for Knowledge-Intensive NLP Tasks. In Advances in Neural Information Processing Systems (NeurIPS).\n"
summary: >-
  We propose demand-driven proof-failure-triggered knowledge acquisition for auditable neuro-symbolic text reasoning. Rather
  than extracting all facts upfront (causing over/under-extraction and opaque hallucinations), we intercept proof failures
  and query the LLM for specific missing facts. On CLUTRR kinship (50 examples), demand-driven achieves 62% accuracy with
  10.1% measured hallucination and 100% provenance, compared to 66% CoT with ~34% unmeasurable hallucination. On FOLIO+RuleTaker
  (200 examples), demand-driven reduces hallucination 46.6% vs. CoT (0.341 vs. 0.638) with competitive accuracy. The contribution
  is not claiming higher accuracy than CoT, but rather establishing an explicit accuracy-auditability Pareto frontier: 4pp
  accuracy cost for 24pp hallucination reduction and full trace provenance, valuable for high-stakes domains (legal, medical).
  Operationally feasible at $0.10-$2.00 per 50-1000 examples with constant 3.0 bridge queries per 2-hop proof.
</paper_text>

<available_figures>
--- Item 1 ---
id: fig1
title: Demand-Driven Proof-Failure Architecture
caption: >-
  End-to-end pipeline: (1) document and query input to proof engine; (2) initial fact extraction via LLM; (3) backward-chaining
  BFS over facts; (4) proof failure triggers bridge query to LLM; (5) LLM returns answer with confidence; (6) fact asserted
  into KB if confidence ≥ 0.6; (7) proof continues; (8) final trace DAG with per-fact provenance. Compared to upfront extraction
  (single LLM call upfront) and pure CoT (direct LLM reasoning), demand-driven interleaves proof search and LLM queries, acquiring
  only facts the proof needs.
image_gen_detailed_description: >-
  Horizontal flowchart, left to right, 8 boxes with arrows. Box 1: 'Input: Document + Query' (gray). Box 2: 'Initial Fact
  Extraction (LLM)' (light blue), produces 'KB: {facts}' (narrow box). Box 3: 'Proof Search (BFS)' (light green), arrow splits
  into two: 'Success' (right arrow) and 'Failure: Subgoal Q' (downward arrow). Box 4: 'Bridge Query (LLM)' (yellow), input
  'Failed subgoal Q', output 'Answer + Confidence'. Box 5: 'Confidence Check' (orange), decision diamond: 'conf ≥ 0.6?' (yes→right,
  no→reject). Box 6: 'Assert to KB' (light blue), arrow back to Box 3. Box 7: 'Proof Complete' (light green). Box 8: 'Trace
  DAG' (gray), showing three nodes: 'fact₁ (doc)', 'fact₂ (llm, conf=0.8)', 'fact₃ (llm, conf=0.6)', connected by arrows.
  Sans-serif font, clean white background, minimal 3D.
aspect_ratio: '21:9'
summary: >-
  End-to-end pipeline showing initial fact extraction, backward-chaining proof search, proof-failure interception, demand-driven
  LLM bridge querying with confidence filtering, and final trace DAG construction.
figure_path: figures/fig1_v0.jpg

--- Item 2 ---
id: fig2
title: Accuracy Comparison with Wilson 95% CIs (CLUTRR 50 examples)
caption: >-
  Three methods on CLUTRR 2-hop kinship reasoning (50 examples). CoT achieves 66.0% (CI [52.1%, 77.6%]); upfront extraction
  46.0% (CI [33.0%, 59.6%]); demand-driven 62.0% (CI [48.1%, 74.1%]). Demand-driven beats upfront by +16pp (McNemar p=0.061,
  Cohen's g=0.286, trending significant). Lags CoT by 4pp (p=0.823, not significant); CIs overlap, indicating underpowered
  n=50 comparison. Error bars show statistical uncertainty; all pairwise Wilson CIs are reported.
image_gen_detailed_description: >-
  Bar chart. X-axis: three methods ('CoT Baseline', 'Upfront Extraction', 'Demand-Driven'). Y-axis: Accuracy (0.0-1.0, labeled
  0%, 20%, 40%, 60%, 80%, 100%). Bar heights: CoT=0.66, Upfront=0.46, DD=0.62. Error bars (95% Wilson CI): CoT [0.521, 0.776]
  (width ~0.255), Upfront [0.330, 0.596] (width ~0.266), DD [0.481, 0.741] (width ~0.260). CIs overlap substantially. Legend:
  CoT (red), Upfront (orange), Demand-Driven (green). Title: 'CLUTRR 2-hop Kinship (n=50)'. Annotation: '4pp lag to CoT (p=0.82,
  ns)' above DD bar; '+16pp vs Upfront (p=0.06, trending)' between DD and Upfront. Sans-serif font, white background, gridlines
  at 20% intervals.
aspect_ratio: '21:9'
summary: >-
  Accuracy bars with overlapping Wilson CIs, showing demand-driven competitive with CoT within statistical margin and substantially
  better than upfront extraction.
figure_path: figures/fig2_v0.jpg

--- Item 3 ---
id: fig3
title: Accuracy-Hallucination Pareto Frontier
caption: >-
  Demand-driven occupies distinct Pareto position: CoT highest accuracy (66%) but unmeasurable hallucination (~34% proxy);
  demand-driven intermediate accuracy (62%) with lowest measured hallucination (10.1%) and 100% auditability; upfront lowest
  accuracy (46%) with intermediate hallucination (~26%). The tradeoff is explicit: 4pp accuracy loss vs. 24pp hallucination
  reduction and complete provenance tracking. For high-stakes domains, demand-driven's auditability may outweigh the accuracy
  cost.
image_gen_detailed_description: >-
  Scatter plot. X-axis: Hallucination Rate (%) from 0 to 40. Y-axis: Accuracy (%) from 40 to 70. Three points: CoT at (34,
  66) labeled 'CoT (unauditable)', Upfront at (26, 46) labeled 'Upfront (extractable)', Demand-Driven at (10.1, 62) labeled
  'DD (auditable, full trace)'. Point colors: CoT=red, Upfront=orange, DD=green. Arrow from CoT to DD labeled 'Pareto improvement:
  hallucination↓ 24pp, accuracy↔ -4pp'. Grid lines at 10% intervals. No error bars (single-run estimate). Title: 'Accuracy
  vs. Hallucination Tradeoff (CLUTRR 2-hop)'. Sans-serif, white background.
aspect_ratio: '21:9'
summary: >-
  Scatter plot showing demand-driven reduces hallucination by 24pp vs. CoT with only 4pp accuracy loss, establishing auditable
  Pareto position.
figure_path: figures/fig3_v0.jpg

--- Item 4 ---
id: fig4
title: Extraction F1 Improvement (Demand-Driven vs. Upfront)
caption: >-
  Bridge-fact extraction precision and recall. Demand-driven achieves F1=0.74 (precision=0.74, recall=0.74) vs. upfront F1=0.61
  (precision=0.61, recall=0.61). The +13pp uplift shows that asking for specific missing facts produces higher-quality extractions
  than asking for all facts. Balanced precision/recall (no skew) indicates neither method favors false positives or false
  negatives.
image_gen_detailed_description: >-
  Grouped bar chart. X-axis: Metrics (Precision, Recall, F1). Y-axis: Score (0.0-1.0, labeled 0.0, 0.2, 0.4, 0.6, 0.8, 1.0).
  Two groups of bars per metric: Upfront (orange) and Demand-Driven (green). Upfront: Precision=0.61, Recall=0.61, F1=0.61
  (all equal). Demand-Driven: Precision=0.74, Recall=0.74, F1=0.74 (all equal). Annotation: '+13pp F1' above F1 group. Title:
  'Extraction Quality (CLUTRR Bridge Facts)'. Legend: Upfront (orange), Demand-Driven (green). Sans-serif, white background,
  gridlines at 0.1 intervals.
aspect_ratio: '21:9'
summary: >-
  Grouped bar chart showing demand-driven achieves 13pp higher extraction F1 than upfront, with balanced precision/recall
  in both methods.
figure_path: figures/fig4_v0.jpg

--- Item 5 ---
id: fig5
title: 'Method Comparison: 5-Way Evaluation on FOLIO+RuleTaker (200 examples)'
caption: >-
  Five methods evaluated on FOLIO and RuleTaker NatLang (100 examples each). CoT achieves highest accuracy (66.5%) but highest
  hallucination (63.8%, unauditable). Demand-driven achieves competitive accuracy (52.5%) with substantial hallucination reduction
  (34.1%, auditable). Entity-centric non-demand-driven control achieves lowest hallucination (29%) but lacks structured proof
  trace. Suggests specificity of LLM questions is primary hallucination reducer; demand-driven adds value via structured provenance.
image_gen_detailed_description: >-
  Grouped bar chart, X-axis: five methods ('CoT', 'Upfront Only', 'Upfront+Comp', 'Entity-Centric', 'Demand-Driven'). Two
  Y-axes: Left=Accuracy (%), Right=Hallucination Rate (%). Left Y-axis: 0-100. Right Y-axis: 0-100. Bars: accuracy (blue)
  and hallucination (red) side-by-side for each method. Accuracy: CoT=66.5, Upfront Only=53.5, Upfront+Comp=51.5, Entity=51.5,
  DD=52.5. Hallucination: CoT=63.8, Upfront Only=37.6, Upfront+Comp=31.7, Entity=29.0, DD=34.1. Annotation: 'CoT: best acc,
  worst hall' above CoT; 'Entity: lowest hall, no trace' above Entity; 'DD: competitive acc, -46.6% halluc vs CoT' above DD.
  Title: 'FOLIO+RuleTaker (200 examples)'. Legend: Accuracy (blue), Hallucination (red). Sans-serif, white background.
aspect_ratio: '21:9'
summary: >-
  Grouped bar chart showing CoT dominates on accuracy but hallucinate heavily; demand-driven achieves competitive accuracy
  with 46.6% hallucination reduction and auditability.
figure_path: figures/fig5_v0.jpg

--- Item 6 ---
id: fig6
title: Bridge Query Efficiency and Cost
caption: >-
  Left: Distribution of bridge queries per example (CLUTRR 2-hop). All 50 examples require exactly 3.0 queries (constant,
  minimal variance). Right: Cost projection. Actual: $0.10 for 50 examples ($0.002/example). Projection to 1000 examples:
  $2.01. Global budget $9.00 is 4.5x actual spend, providing comfortable headroom. Cost is dominated by LLM API calls; number
  of queries is constant and predictable.
image_gen_detailed_description: >-
  Two side-by-side panels. Left panel: Histogram. X-axis: Bridge Queries per Example (0-10). Y-axis: Count (0-50). Single
  bar at x=3.0 with height=50, indicating all 50 examples use exactly 3 queries. Annotation: 'Mean=3.0, Median=3.0, StdDev=0'.
  Right panel: Cost summary table. Rows: Total Cost=$0.10, Per Example=$0.002, Cost per 1000 Examples=$2.01, Budget=$9.00,
  Headroom=$8.90 (remaining). Numbers in bold green. Annotation: 'Cost-efficient: 4.5x headroom'. Title: 'Bridge Query Efficiency
  (CLUTRR 50 examples)'. Sans-serif, white background.
aspect_ratio: '21:9'
summary: >-
  Histogram and cost table showing constant 3.0 bridge queries per example with low cost ($2.01 per 1000 examples), well under
  budget.
figure_path: figures/fig6_v0.jpg
</available_figures>

<figure_requirements>
CRITICAL: Include ALL figures from <available_figures>. No exceptions.

- Every figure MUST use \includegraphics{figures/filename.jpg}
- Do NOT skip, convert to tables, or describe without inserting
- Each needs: \begin{figure*|figure}[placement], \includegraphics, \caption, \label, \end{...} — pick env + placement by the figure's `aspect_ratio` field (see PLACEMENT below). Constrain every \includegraphics with `width=\linewidth,height=0.4\textheight,keepaspectratio` (single-column) or `width=\textwidth,height=0.45\textheight,keepaspectratio` (figure*). Use exactly these option keys — `max height=` is NOT valid LaTeX
- Use the `caption` field from each figure for \caption{...} — do NOT invent new captions
- Place figures where their [FIGURE:fig_id] markers appear in paper_text
- VERIFICATION: paper.tex MUST have exact same number of \includegraphics as <available_figures>
- Do NOT generate new figure images (no matplotlib, no PIL, no image generation). Use ONLY the pre-generated figures from <available_figures>. They were already created by a previous pipeline step.

PLACEMENT BY ASPECT RATIO (use the `aspect_ratio` field on each figure):
- `21:9` (architecture diagrams / hero figures): \begin{figure*}[!t] (full two-column width, top of page). The hero architecture diagram should appear EARLY in the paper — typically at the top of page 2. Marker placement in paper_text already determines this; preserve it.
- `16:9` (comparisons, multi-panel results): \begin{figure*}[!t] for full-width or \begin{figure}[!htbp] for single-column.
- `4:3` / `1:1` / `3:2` / `3:4` / `9:16`: \begin{figure}[!htbp] (single-column).
</figure_requirements>

<artifact_links>
The paper_text contains \footnote{Code: \url{...}} references linking to artifact source code
on GitHub. Include \usepackage{hyperref} and \usepackage{url}.
Preserve these exactly as-is — do not remove, rewrite, or convert them to plain text.
The URLs will not resolve yet (the repo is deployed after compilation) — do NOT try to verify or fix them.
</artifact_links>

<headings>
NEVER use inline math (``$...$``) inside ``\section{...}`` / ``\subsection{...}`` / ``\subsubsection{...}`` arguments — hyperref's bookmark builder errors out (``Token not allowed in a PDF string``) and the PDF outline breaks. If a section heading needs a math-looking term, use the text equivalent (``d star`` not ``$d^*$``, ``alpha-equivalent`` not ``$\alpha$-equivalent``) or wrap it in ``\texorpdfstring{$math$}{plain}``. Inline math inside body paragraphs is fine.
</headings>

FIRST, add ALL of these to your todo list using your task/todo-tracking tool:

CRITICAL: Todo content must be copied exactly as is written here, with NO CHANGES. These todos are intentionally detailed so that another LLM could read each one without any external context and understand exactly what it has to do.

<todos>
TODO 1. Read and STRICTLY follow these skills: aii-paper-to-latex, aii-semscholar-bib.
TODO 2. Review <paper_text> and <available_figures>. Copy all figure images into ./figures/ in your workspace. Count figures — MUST include every one. Plan placements per section. Build `./references.bib` via aii_semscholar_bib__fetch — collect DOIs/ArXiv IDs from <paper_text> and batch-fetch all BibTeX in one call. Do NOT fabricate entries.
TODO 3. Create `./paper.tex` per aii-paper-to-latex skill's setup, write ALL sections, insert ALL figures from <available_figures>, include `./references.bib` via \bibliography. Compile to PDF per skill's process. Fix errors.
TODO 4. CRITICAL VERIFICATION: Run `grep -c 'includegraphics' paper.tex`, confirm count equals figures in <available_figures>. If not, add missing figures. Verify `./paper.pdf` was created.
TODO 5. VISUAL REVIEW: Write Python script to convert EVERY page of paper.pdf to PNG at 150 DPI (use pdf2image or pymupdf). Then read ALL page screenshots — each page image costs ~1,600 tokens so a 15-page paper is only ~24K tokens. You MUST read every page. The ONLY exception is if all page images would not fit in your remaining context — in that case, read as many as fit and state which pages you are skipping and why. Check every page for layout issues, overlapping figures, cut-off text, bad spacing, formatting problems. Fix issues and recompile.
TODO 6. FINAL READ: Check page count (`pdfinfo paper.pdf` or pymupdf). Read entire paper.pdf — check for missing sections, unclear explanations, inconsistencies, typos. Fix and recompile. The ONLY exception is if all pages would not fit in your remaining context — in that case, read as many pages as fit and state which pages you are skipping and why.
</todos>

---

Output the result as JSON to: `./.terminal_claude_agent_struct_out.json`

JSON Schema:
```json
{
  "$defs": {
    "FullPaperExpectedFiles": {
      "description": "All expected output files from full paper generation.",
      "properties": {
        "paper_tex_path": {
          "description": "Path to LaTeX source file. Example: 'paper.tex'",
          "title": "Paper Tex Path",
          "type": "string"
        },
        "paper_pdf_path": {
          "description": "Path to compiled PDF. Example: 'paper.pdf'",
          "title": "Paper Pdf Path",
          "type": "string"
        },
        "references_bib_path": {
          "description": "Path to BibTeX bibliography file. Example: 'references.bib'",
          "title": "References Bib Path",
          "type": "string"
        },
        "figure_paths": {
          "description": "Paths to all figure image files. Example: ['figures/fig1_v0.jpg', 'figures/fig2_v0.jpg']",
          "items": {
            "type": "string"
          },
          "title": "Figure Paths",
          "type": "array"
        }
      },
      "required": [
        "paper_tex_path",
        "paper_pdf_path",
        "references_bib_path",
        "figure_paths"
      ],
      "title": "FullPaperExpectedFiles",
      "type": "object"
    }
  },
  "description": "Full paper \u2014 structured output from paper generation.",
  "properties": {
    "title": {
      "description": "Short descriptive title for this paper generation task (roughly 30-90 characters)",
      "maxLength": 90,
      "minLength": 30,
      "title": "Title",
      "type": "string"
    },
    "summary": {
      "description": "Brief summary of the generated paper: sections written, figures included, compilation status",
      "maxLength": 5000,
      "minLength": 500,
      "title": "Summary",
      "type": "string"
    },
    "out_expected_files": {
      "$ref": "#/$defs/FullPaperExpectedFiles",
      "description": "All output files you created. Must include paper.tex, paper.pdf, references.bib, and paths to all figure files."
    }
  },
  "required": [
    "title",
    "summary",
    "out_expected_files"
  ],
  "title": "FullPaper",
  "type": "object"
}
```

IMPORTANT: This task is NOT complete until you Write `./.terminal_claude_agent_struct_out.json`.
````

### [2] HUMAN-USER prompt · 2026-06-20 20:02:19 UTC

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

### [3] SKILL-INPUT — aii-paper-to-latex · 2026-06-20 20:02:27 UTC

The agent loaded the **aii-paper-to-latex** skill; its `SKILL.md` (the instructions injected into the agent's context) follows verbatim.

````
---
name: aii-paper-to-latex
description: LaTeX paper assembly and compilation. Covers document setup, figure inclusion from pre-generated JPEGs, compilation process, and output files. Use when assembling a paper from pre-written text and pre-generated figures into a compiled PDF.
---

## LaTeX Paper Assembly

Assembles a research paper from paper text, pre-generated figure JPEGs, and bibliography into a compiled PDF.

### Document Setup

```latex
\documentclass[11pt,letterpaper]{article}
\usepackage{graphicx, geometry, amsmath, hyperref, natbib, booktabs, xcolor, listings}
\geometry{margin=1in}
\hypersetup{colorlinks=true, linkcolor=black, citecolor=black, urlcolor=black}
```

### Figure Inclusion

CRITICAL: Include ALL figures. Every figure MUST appear in the paper.

```latex
\begin{figure}[!htbp]
  \centering
  \includegraphics[width=0.92\textwidth,keepaspectratio]{figures/filename.jpg}
  \caption{Descriptive caption.}
  \label{fig:label}
\end{figure}
```

Rules:
- ALWAYS use `[!htbp]` float placement (NOT `[t]` or `[h]` alone)
- ALWAYS constrain with `width` and `keepaspectratio` to prevent page takeover
- Every figure needs `\caption`, `\label`, and a `\ref` in the text
- Do NOT convert figures to tables or describe them without inserting the image
- Do NOT skip any figures

### Compilation Process

Run each command separately (do NOT chain with `&&` — pdflatex often exits non-zero on warnings, which would skip bibtex and leave citations as `??`):

```bash
pdflatex -interaction=nonstopmode paper.tex
bibtex paper
pdflatex -interaction=nonstopmode paper.tex
pdflatex -interaction=nonstopmode paper.tex
```

All four commands are required. Skipping bibtex causes `??` in all citations.
Fix any errors between runs. Verify `./paper.pdf` was created.

### Output Files

- `./paper.tex` — LaTeX source
- `./references.bib` — bibliography file
- `./paper.pdf` — compiled PDF
- `./figures/*.jpg` — all figure images (pre-generated, copied into workspace)
````

### [4] SKILL-INPUT — aii-semscholar-bib · 2026-06-20 20:02:27 UTC

The agent loaded the **aii-semscholar-bib** skill; its `SKILL.md` (the instructions injected into the agent's context) follows verbatim.

````
---
name: aii-semscholar-bib
description: Build bibliographies using Semantic Scholar. Batch-fetch BibTeX for papers by DOI, ArXiv ID, or title. Use when writing papers, generating reference lists, or building .bib files.
---

## Tool: `aii_semscholar_bib__fetch`

Batch-fetch BibTeX entries from Semantic Scholar. Pass all references in a single call — the tool handles batching internally.

### How it works

1. **DOI/ArXiv refs** → batched into POST /paper/batch calls (up to 500 per API call, auto-chunked)
2. **Title-only refs** → individual GET /paper/search/match (1s delay between)
3. **Post-process** → fix entry type, fix citation key (AuthorYYYY), inject DOI

The ability server runs a single worker (`max_threads: 1`). Multiple concurrent tool calls are queued — each runs independently (no cross-request aggregation). Batching happens within each request.

### Input format

```json
{
  "references": [
    {"doi": "10.48550/arXiv.1706.03762", "author": "Vaswani", "year": 2017},
    {"arxiv": "2201.11903", "author": "Wei", "year": 2022},
    {"title": "Tree of Thoughts", "author": "Yao", "year": 2023}
  ]
}
```

Each reference object can have:
- `doi` — DOI string (ArXiv DOIs like `10.48550/arXiv.XXXX.XXXXX` auto-convert to ArXiv IDs)
- `arxiv` — ArXiv ID (e.g. `"2305.14325"`)
- `title` — Paper title (used for search/match when no DOI/ArXiv)
- `author` — First author last name (for cleaner citation key)
- `year` — Publication year (int, for citation key)

At least one of `doi`, `arxiv`, or `title` is required per reference.

### Output format

```json
{
  "success": true,
  "bib_text": "@inproceedings{Vaswani2017, ...}\n\n@article{Wei2022, ...}",
  "total": 3,
  "found": 3,
  "failed_count": 0,
  "entries": [{"citation_key": "Vaswani2017", "bibtex": "...", "title": "...", "doi": "...", "arxiv": ""}],
  "failed": []
}
```

### Workflow

1. Collect DOIs, ArXiv IDs, or titles for all papers you need to cite
2. Call `aii_semscholar_bib__fetch` with the full list in **one call**
3. Save `bib_text` from the response to your `references.bib` file
4. Check `failed` — for any missed papers, follow the **fallback procedure** below

### Fallback for failed references (MANDATORY)

NEVER fabricate BibTeX. For each failed reference:
1. **WebSearch** for `"Title" author year` (try `site:arxiv.org` too)
2. **WebFetch** the paper page → extract title, authors, year, venue, DOI/ArXiv ID
3. If DOI/ArXiv found → retry `aii_semscholar_bib__fetch` with it
4. Last resort: write BibTeX by hand using **only verified info from the actual paper page**

---

### CLI (for manual use / debugging)

```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-semscholar-bib" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_semscholar_bib__fetch.py --refs '[
  {"doi": "10.48550/arXiv.1706.03762", "author": "Vaswani", "year": 2017},
  {"arxiv": "2201.11903", "author": "Wei", "year": 2022},
  {"title": "Tree of Thoughts", "author": "Yao", "year": 2023}
]'
```

`--json, -j` — output raw JSON instead of .bib text

**If the script fails** with a connection error (ability server not running): create a local `.venv`, install server deps from `server_requirements.txt` into it, then import the `@aii_ability` function from the script and call it directly — bypassing the server:
```bash
uv venv .venv --python=3.12 && uv pip install --python=.venv/bin/python -r "$SKILL_DIR/scripts/server_requirements.txt"
```
````
