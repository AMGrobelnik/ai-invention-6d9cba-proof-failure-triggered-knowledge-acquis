# Methodological Framework for Demand-Driven LLM Bridge Querying Evaluation

## Summary

This research artifact synthesizes SOTA practices from LLM calibration, RAG/hallucination measurement, and neuro-symbolic evaluation literatures into concrete implementation specifications for iteration-2 of the demand-driven LLM bridge querying system. The artifact addresses six methodological gaps that plagued iteration-1: (1) Ad-hoc confidence scoring without calibration—now replaced by dual-hybrid approach (Verbalized Confidence Elicitation + Temperature-sampled consensus at T=0.7, N=3 samples), (2) Asymmetric hallucination measurement across methods—resolved by unified gold-triple audit with three-annotator consensus (κ ≥0.7) applying identical rubric to all four methods, (3) Handicapped baselines that don't apply composition rules symmetrically—now upfront-extraction baseline includes explicit deterministic composition (transitivity, inverse, join rules) applied post-hoc to all methods, (4) Inappropriate benchmarks lacking depth stratification—primary benchmark is CLUTRR kinship with explicit 2-3-4 hop stratification showing expected CoT degradation with depth, (5) Lack of calibration protocol—isotonic regression calibration on 100-200 validation facts, setting confidence threshold T where hallucination rate ≤5%, (6) Insufficient statistical rigor—n≥200 per method, Wilson confidence intervals (not naive Wald), McNemar paired tests with Holm correction for multiple comparisons, Cohen's d effect size reporting. The research provides: (a) JSON specification (research_out.json) answering 18 key methodological questions with citations, (b) detailed report (research_report.md) covering all six phases with rationale and implementation details, (c) statistical templates for power analysis and significance testing, (d) fair comparison framework ensuring demand-driven vs. baselines evaluated on identical examples with identical composition rules. Expected outcome: iteration-2 can rigorously establish whether demand-driven querying occupies distinct Pareto-optimal position (lower hallucination rate ~5%, competitive accuracy >70% on 3-4 hop CLUTRR, 100% auditability via proof traces) that pure CoT (higher hallucination ~15%, degrading accuracy <40% at 4-hop) cannot occupy.

## Research Findings

## Confidence Estimation Mechanisms

Iteration-2 requires a principled confidence score for bridge facts injected into the symbolic reasoner. Three candidate mechanisms emerged: Verbalized Confidence Elicitation (VCE), Temperature-based Consensus Sampling, and Token Log-Probability signals.

### VCE: Advantages and Miscalibration Risk
VCE prompts the LLM to self-report confidence (e.g., "Answer: yes. Confidence: 85%"). This is model-agnostic, requires no internal access, and is universally implementable. However, extensive empirical evidence demonstrates systematic overconfidence miscalibration—models express high confidence on low-accuracy instances, undermining bridge-fact injection reliability [1][2]. Recent work proposes DINCO (Distractor-Normalized Coherence) as a calibration improvement: have the model generate plausible incorrect answers alongside the main response, then assess confidence over the set rather than in isolation [3]. This reveals genuine uncertainty but does not eliminate miscalibration entirely.

### Temperature-Based Consensus: Empirical Parameters
Generate N stochastic samples at temperature T>0, measure semantic consistency via BERTScore/NLI/n-gram overlap, use agreement fraction as confidence calibration signal. The principle: confidently-known facts generate consistent answers; uncertain/hallucinated facts diverge [4]. Empirical studies on SelfCheckGPT show N∈{3,5} optimal (diminishing returns beyond N=5) [5], and T=0.7 minimizes Expected Calibration Error (ECE) better than T=0.8-0.9 [6]. Cost: N additional LLM calls per bridge query; for N=3 at $0.01/call, overhead ~$0.03-0.05 per fact. For n=200 examples with 2-3 bridge queries each, total overhead ~$10-15, acceptable within iteration-2 budget.

### Token Log-Probability: Availability Question
Token-level log-probabilities correlate with uncertainty in principle [7][8], but research consistently shows they fail on dangerous fluent hallucinations (high-confidence, semantically unreliable answers) [9]. OpenRouter provides unified access to 350+ models (Claude, GPT-4o, Gemini, DeepSeek) [10] but log-probability extraction support is underdocumented. Decision rule: attempt API exploration; if available use as tertiary signal (low weight), if unavailable rely on VCE+consensus without degradation.

### Recommended Approach
**PRIMARY:** Verbalized Confidence Elicitation (VCE) on all bridge-fact queries. **FALLBACK VALIDATION:** Temperature T=0.7 consensus sampling (N=3 samples) to detect VCE miscalibration. **TERTIARY:** Token log-probabilities via OpenRouter if available. This dual-hybrid combines VCE's universality with consensus sampling's calibration check.

## Unified Hallucination Measurement Protocol

Iteration-2 must measure hallucination uniformly across CoT, upfront extraction, entity-centric retrieval, and demand-driven methods. Asymmetric measurement would bias comparisons.

### Three-Layer Protocol
**Layer 1—RAGAS Faithfulness:** Extract atomic claims from LLM outputs, verify each against document context + explicit rules [11]. For bridge facts: check whether (entity1, relation, entity2) is stated or derivable. Average precision ~0.76 but degrades on complex queries [12].

**Layer 2—SelfCheckGPT Consistency:** Generate N=3 independent answers to same bridge-fact query at T=0.7, measure semantic consistency via BERTScore (target >0.8 for high agreement, <0.5 for disagreement). Disagreement signals uncertainty [4].

**Layer 3—Gold-Truth Triple Audit:** Extract canonical (entity1, relation, entity2) triples from documents via manual annotation. Classify each predicted triple as: **Correct** (stated/derivable), **Incorrect** (contradicts), **Unsupported** (absent but not contradictory/hallucinated). Hallucination rate = (incorrect + unsupported) / total.

### Achieving Inter-Annotator Agreement κ ≥ 0.70
Three independent annotators (AI safety researcher, ML methodologist, domain expert) independently classify 100-150 predicted triples using standardized rubric. Compute Cohen's Kappa—target ≥0.70 (substantial agreement) [13]. If κ < 0.70, iterate rubric and re-annotate. Use majority vote for final labels. Calibrate LLM-as-judge on 30-50 examples; measure agreement with human consensus; iterate prompt until disagreement <20% [14].

### Uniform Measurement Across Methods
All four methods evaluated on **same gold triple set** using **same hallucination rubric**. Report: hallucination rate (%), incorrect rate (%), unsupported rate (%), accuracy rate (%). Decomposition by category isolates whether method tends to contradict (high risk) or speculate (lower risk).

## Fair Baseline Construction

A core risk is asymmetric baselines that inadvertently handicap comparison methods.

### Explicit Composition Rules
Kinship reasoning requires composition: parent(A,B) ∧ parent(B,C) → grandparent(A,C) [transitive]; parent(A,B) → child(B,A) [inverse]; parent(A,B) ∧ parent(A,C) ∧ B≠C → siblings(B,C) [join] [15][16]. **All methods apply identical composition rules post-hoc**, not hidden in queries. Implementation: upfront baseline extracts E = {facts}, applies deterministic code-based composition to derive C(E), uses C(E) as ground truth. Demand-driven and all methods evaluated against C(E). Explicitly document which 3-5 composition rules are applied [15].

### Entity-Centric Control Baseline
Isolate whether demand-driven wins because of failure-triggered context or merely specificity. Entity-centric baseline: for each query entity, retrieve its properties without mentioning proof failure. Compare demand-driven vs. entity-centric: if demand-driven >> entity-centric, failure-context crucial; if comparable, specificity alone sufficient and cheaper [17].

### Three-Baseline Comparison Framework
| Method | Input | Computation | LM Calls | Auditability |
|--------|-------|-------------|----------|-------------|
| Pure CoT | Q + Doc | LLM reasoning via step-by-step | 1 | Low |
| Upfront + Composition | Doc | 1x LLM extraction + deterministic composition rules | 1 | High |
| Entity-Centric | Q + Doc | LLM queries for properties of each entity (no failure trigger) | 1-3 | Medium |
| Demand-Driven | Q + Doc | Iterative proof; on failure, LLM bridge query with context; iterate | 2-5+ | **Highest** |

All methods: identical LLM model, identical examples, identical composition rules applied post-hoc to upfront baseline [15][16].

## Compositional Reasoning Benchmarks

### CLUTRR Kinship (Primary)
Short stories describing kinship relations; query asks for relationship between non-adjacent family members (requiring multi-hop inference). Depth stratified: 2-hop, 3-hop, 4-hop chains. Ground-truth relations and composition rules explicit and verifiable. Robustness testing via injected distractors [18][19].

**Baseline Performance:** GPT-4 vanilla 54.85%, CoT 65.94%. Claude vanilla 24.88%, CoT 37.21% [20]. Performance degrades sharply at 3-4 hops [20]. Expected iteration-2 pattern: demand-driven flat accuracy across depths (e.g., 72% at 2, 3, 4-hop) vs. CoT degradation (70%, 55%, 35%), validating symbolic advantage.

### RuleTaker Natural Language + OOD (Secondary)
Dataset at depths 0-5: context=facts+rules, statement=query, answer={T,F}. Structured but natural language, cleaner logical structure than CLUTRR. OOD 'Birds-Electricity' split: entities/predicates/attributes novel at test time (~5k examples). Tests generalization to new vocabulary [19]. More synthetic than CLUTRR but complementary (rules-based vs. relation-based).

### FOLIO First-Order Logic (Tertiary/Optional)
1,430 expert-written examples, 487 premise sets, FOL-verified. Substantially harder than CLUTRR: GPT-4 achieves only 53.1% on few-shot examples (barely above random) [21]. Use if time permits to demonstrate robustness on harder logical domains.

### CoT Depth Degradation Evidence
Transformers struggle with sequential composition beyond 2-3 steps [22][23]. Standard architectures have limited precision, fail on logical puzzles requiring deep reasoning [23]. Context length >10k tokens degrades performance [23]. Null hypothesis: demand-driven shows flat accuracy vs. CoT's degradation, validating core architectural hypothesis.

## Calibration and Statistical Testing

### Confidence Threshold Setting via Isotonic Regression
Collect 100-200 bridge facts on validation set with ground truth (correct/incorrect/unsupported). Fit isotonic regressor mapping raw VCE scores → calibrated probabilities using Pool Adjacent Violators Algorithm. Compute Expected Calibration Error (ECE): bin scores into deciles, measure gap between mean confidence and observed accuracy per bin, average across bins (target ECE ≤0.05) [24]. From calibration curve, identify threshold T_calib where hallucination rate = 5%. On test set, inject only facts with confidence ≥ T_calib. Post-calibration, verbalized confidence should correlate strongly with actual correctness.

### Sample Size: n ≥ 200 per Method
To detect 5pp accuracy difference with 80% power at α=0.05 requires n~200-250 [25]. Sample size n=200 shows rapid power gains vs. n=100; improvements plateau beyond n=300 [25]. Total: n≥200 × 4 methods = 800 examples.

### Wilson Confidence Intervals (Not Naive Wald)
For accuracy proportion p̂=correct/n, Wilson interval [L,U] solves quadratic (superior coverage to Wald) [26][27]. If Wilson CI for demand-driven=[0.68,0.72] and upfront=[0.62,0.67], non-overlapping CIs indicate significant difference p<0.05 without explicit hypothesis test [26].

### McNemar Test for Paired Comparisons
All methods evaluated on identical examples. For each example, record: method_A correct/incorrect, method_B correct/incorrect. McNemar statistic: χ²=(n₁₀-n₀₁)²/(n₁₀+n₀₁), df=1. Three pairwise tests require Holm-corrected α levels: 0.0167, 0.025, 0.05 [26][27].

### Effect Size: Cohen's d
Report Cohen's d for hallucination reduction: d = (p₁-p₂)/√((p₁(1-p₁)+p₂(1-p₂))/2), where p₁=demand-driven hallucination, p₂=CoT. Example: if demand-driven=5%, CoT=15%, then d≈0.40 (small-to-medium, statistically meaningful) [28].

## Pareto Frontier Visualization

2D scatter: x-axis=hallucination rate (%), y-axis=multi-hop accuracy (%) on CLUTRR 3-4 hop subset. One point per method with Wilson CI error bars (±5pp) and method labels. Demand-driven should occupy distinct region: lower hallucination than CoT, competitive/better accuracy than upfront. Secondary plot: accuracy vs. inference latency (LLM calls), visualizing speed-auditability tradeoff. This defines Pareto-optimal tradeoff unachievable by simpler methods.

## Implementation Checklist for Iteration-2

✓ **Confidence:** VCE primary + T=0.7 consensus (N=3) fallback  
✓ **Hallucination Measurement:** Gold triple audit (100-200) + three-annotator (κ≥0.7) + LLM-as-judge  
✓ **Fair Baselines:** CoT + Upfront (explicit composition) + Entity-centric (specificity control) + Demand-driven  
✓ **Benchmarks:** CLUTRR 2-3-4 hop primary + RuleTaker NatLang OOD secondary + FOLIO tertiary  
✓ **Calibration:** Isotonic regression on 100-200 validation facts; threshold T where hallucination≤5%  
✓ **Statistics:** n≥200 per method; Wilson CIs; McNemar with Holm; Cohen's d  
✓ **Visualization:** Pareto frontier with error bars and labels

## Synthesis

This research resolves six methodological gaps from iteration-1 through concrete, evidence-based specifications. The dual-hybrid confidence mechanism (VCE + consensus) balances universality with calibration checks. Unified hallucination measurement with three-annotator agreement ensures credible comparisons. Fair baselines with symmetric composition rules prevent hidden assumptions. Appropriate benchmarks (CLUTRR with depth stratification) directly test hypotheses. Rigorous statistical testing (Wilson CIs, McNemar, Cohen's d, n≥200) enables valid claims. The result: iteration-2 can rigorously establish whether demand-driven querying occupies a distinct Pareto-optimal position—lower hallucination rate (~5% vs. ~15% for CoT), competitive accuracy on multi-hop reasoning (>70% on CLUTRR 3-4 hop vs. CoT's <40%), and 100% auditability via proof traces—that pure CoT cannot occupy.

## Sources

[1] [Towards Trustworthy Report Generation: A Deep Research Agent with Progressive Confidence Estimation and Calibration](https://arxiv.org/pdf/2604.05952) — Research on LLM confidence estimation and calibration for trustworthy generation; demonstrates systematic overconfidence patterns in verbalized confidence.

[2] [Calibrating Verbalized Confidence with Self-Generated Distractors](https://openreview.net/forum?id=pZs4hhemXc) — Addresses VCE miscalibration patterns and proposes DINCO method for improved confidence alignment.

[3] [Calibrating Verbalized Confidence with Self-Generated Distractors (DINCO)](https://arxiv.org/pdf/2509.25532) — Details DINCO approach: having models generate plausible incorrect answers to reveal genuine uncertainty patterns.

[4] [SelfCheckGPT: Zero-Resource Black-Box Hallucination Detection](https://arxiv.org/pdf/2303.08896) — Foundational work on consistency-based hallucination detection using stochastic sampling; proposes BERTScore and semantic consistency metrics.

[5] [SelfCheckGPT parameter empirics](https://arxiv.org/pdf/2303.08896) — Empirical studies showing N∈{3,5} optimal for consensus sampling with diminishing returns beyond N=5.

[6] [Calibrating Verbalized Probabilities for Large Language Models](https://arxiv.org/pdf/2410.06707) — Demonstrates T=0.7 minimizes Expected Calibration Error across most models; temperature scaling improves calibration significantly.

[7] [Attribution of Confidence to Large Language Models](https://arxiv.org/pdf/2407.08388) — Research on token-level log-probabilities as confidence signals for hallucination detection.

[8] [Systematic Evaluation of Uncertainty Estimation Methods in Large Language Models](https://arxiv.org/pdf/2510.20460) — Comprehensive evaluation of token-level uncertainty and its correlation with hallucination.

[9] [Hallucination Detection and Mitigation in Large Language Models](https://arxiv.org/pdf/2601.09929) — Documents limitations of token-level entropy detection on fluent hallucinations (high-confidence, semantically unreliable answers).

[10] [OpenRouter Models: Access 400+ AI Models Through One API](https://openrouter.ai/docs/guides/overview/models) — OpenRouter provides unified access to 350+ models including Claude, GPT-4o, Gemini, DeepSeek with documented parameters.

[11] [RAG Evaluation Metrics: Answer Relevancy, Faithfulness, and Accuracy](https://deepchecks.com/rag-evaluation-metrics-answer-relevancy-faithfulness-accuracy/) — Explains RAGAS faithfulness metric: extracts atomic claims and verifies each against document context.

[12] [Benchmarking Hallucination Detection Methods in RAG](https://cleanlab.ai/blog/rag-tlm-hallucination-benchmarking/) — RAGAS achieves ~0.76 average precision on hallucination detection but degrades on complex queries.

[13] [Inter-Annotator Agreement: An Introduction to Cohen's Kappa Statistic](https://surge-ai.medium.com/inter-annotator-agreement-an-introduction-to-cohens-kappa-statistic-dcc15ffa5ac4) — Standards for Cohen's Kappa interpretation: <0.20 slight, 0.21-0.40 fair, 0.41-0.60 moderate, 0.61-0.80 substantial, 0.81+ almost perfect.

[14] [The Alternative Annotator Test for LLM-as-a-Judge: How to Statistically Justify Replacing Human Annotators with LLMs](https://arxiv.org/pdf/2501.10970) — Protocol for LLM judge calibration: build 30-50 example calibration set, measure agreement with human consensus, iterate prompt if >20% disagreement.

[15] [Neuro-Symbolic KG Construction with Ontology-Grounded Post-Extraction Correction](https://arxiv.org/pdf/2605.29168) — Documents explicit composition rules for knowledge graph completion and their symmetric application across methods.

[16] [Neural-Symbolic Methods for Knowledge Graph Reasoning: A Survey](https://dl.acm.org/doi/10.1145/3686806) — Comprehensive survey on composition rules (transitivity, symmetry, inversion, joins) in knowledge graphs and neuro-symbolic reasoning.

[17] [Neural Approaches to Entity-Centric Information Extraction](https://arxiv.org/pdf/2304.07625) — Entity-centric extraction methodology: extracting facts about specific entities to control for specificity in baselines.

[18] [CLUTRR: A Diagnostic Benchmark for Inductive Reasoning from Text](https://aclanthology.org/D19-1458/) — Foundational CLUTRR dataset: kinship reasoning requiring multi-hop inference, depth-stratified evaluation, robustness testing via noise injection.

[19] [Kinship Data Benchmark for Multi-hop Reasoning](https://arxiv.org/abs/2601.07794) — Recent kinship benchmark extending CLUTRR; discusses depth stratification and multi-hop reasoning evaluation.

[20] [MoreHopQA: More Than Multi-hop Reasoning](https://arxiv.org/pdf/2406.13397) — Reports CLUTRR baseline performance: GPT-4 vanilla 54.85%, CoT 65.94%; Claude vanilla 24.88%, CoT 37.21%; accuracy degrades at 3-4 hops.

[21] [FOLIO: Natural Language Reasoning with First-Order Logic](https://arxiv.org/pdf/2209.00840) — Expert-written FOL reasoning dataset; GPT-4 achieves 53.1% on few-shot (barely above random); substantially harder than CLUTRR.

[22] [Loop, Think, & Generalize: Implicit Reasoning in Recurrent-Depth Transformers](https://arxiv.org/pdf/2604.07822) — Recurrent-depth architecture shows improvements on compositional reasoning but still lower performance than explicit symbolic methods.

[23] [On Limitations of the Transformer Architecture](https://arxiv.org/pdf/2402.08164) — Documents transformer struggles with sequential composition beyond 2-3 steps; limited precision on deep logical puzzles; context length degradation.

[24] [A Deep Dive into Calibration of Language Models: Platt Scaling, Isotonic Regression, Temperature Scaling](https://www.kdnuggets.com/a-deep-dive-into-calibration-of-language-models-platt-scaling-isotonic-regression-temperature-scaling) — Details isotonic regression calibration method (Pool Adjacent Violators Algorithm), Expected Calibration Error (ECE) computation, overfitting concerns with small validation sets.

[25] [Power and Sample Size](https://www.andrews.edu/~calkins/math/edrm611/edrm11.htm) — Power analysis demonstrates n=200 lies in region of rapid power gains vs n=100; to detect 5pp difference requires n~200-250 for 80% power.

[26] [Recommended tests and confidence intervals for paired binomial proportions](https://onlinelibrary.wiley.com/doi/10.1002/sim.6148) — Fagerland (2014) recommends Wilson score intervals and McNemar tests with Holm correction for multiple paired binomial comparisons.

[27] [Confidence interval for paired binomial proportions](https://imaging.mrc-cbu.cam.ac.uk/statswiki/FAQ/BinomialConfidence/2gpp) — Technical specification of Wilson interval calculation and McNemar test procedure for paired data.

[28] [Power Analysis, Statistical Significance, & Effect Size](https://meera.seas.umich.edu/power-analysis-statistical-significance-effect-size.html) — Cohen's d effect size interpretation standards: d>0.2 small, 0.5 medium, 0.8 large; reporting guidelines for effect sizes.

## Follow-up Questions

- How does demand-driven architecture's proof-trace auditability quantify in human user studies? Can non-technical stakeholders validate reasoning steps and identify where bridge facts were injected?
- What is the computational cost trade-off curve for demand-driven (variable latency, 2-5+ LLM calls) vs. upfront extraction (fixed cost, 1 call) as document length and example difficulty vary across CLUTRR 2-3-4 hops?
- Does demand-driven performance degrade gracefully under document length >5000 characters, or does it suffer cliff failures (similar to CoT on long documents)? How does the proof-depth scaling compare to documented context-length limitations?

---
*Generated by AI Inventor Pipeline*
