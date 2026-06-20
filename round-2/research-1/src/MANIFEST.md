# Research Artifact Manifest

## Deliverables

### 1. `.terminal_claude_agent_struct_out.json` (REQUIRED OUTPUT)
**Status:** ✓ Generated and validated  
**Size:** 25 KB  
**Purpose:** Structured research output for downstream pipeline

**Contents:**
- `title`: "Methodological Framework for Demand-Driven LLM Bridge Querying Evaluation"
- `layman_summary`: 1-sentence accessible summary
- `summary`: Comprehensive 3000+ char synthesis covering all 6 phases
- `answer`: Full narrative response with 28 numbered citations [1]-[28]
- `sources`: List of all sources with URL, title, and contribution summary
- `follow_up_questions`: 3 follow-up research questions
- `out_expected_files.output`: "research_out.json"

**Validation:** JSON schema validated ✓

---

### 2. `research_out.json` (ANALYSIS ARTIFACT)
**Status:** ✓ Generated  
**Size:** 30 KB  
**Purpose:** Structured answers to 18 methodological questions

**Contents by Phase:**

#### Phase 1: LLM Confidence Estimation
- Q1: VCE vs. temperature consensus recommendation
- Q2: Optimal N (3-5 samples) and temperature T (0.7-0.9)
- Q3: Token log-probability feasibility via OpenRouter

#### Phase 2: Hallucination Measurement
- Q4: RAGAS faithfulness protocol details
- Q5: Inter-annotator agreement protocol (κ ≥0.7)
- Q6: SelfCheckGPT adaptation for logical facts

#### Phase 3: Fair Baseline Construction
- Q7: Symmetric composition rules implementation
- Q8: Entity-centric control baseline design
- Q9: Three-baseline comparison framework table

#### Phase 4: Compositional Reasoning Benchmarks
- Q10: CLUTRR depth stratification strategy
- Q11: RuleTaker NatLang OOD evaluation
- Q12: FOLIO suitability decision (tertiary/optional)
- Q13: CoT depth degradation empirical evidence

#### Phase 5: Calibration and Thresholding
- Q14: Isotonic regression calibration protocol
- Q15: Pareto frontier visualization template

#### Phase 6: Statistical Testing
- Q16: Sample size calculation (n ≥ 200)
- Q17: McNemar test with Holm correction
- Q18: Cohen's d effect size reporting

**Key Section:** `implementation_decisions_summary` contains 7 concrete decisions ready for executor

---

### 3. `research_report.md` (DETAILED REPORT)
**Status:** ✓ Generated  
**Size:** 24 KB  
**Length:** 371 lines  
**Purpose:** Comprehensive 2500+ word research report

**Structure:**
- **Section 1:** Confidence Estimation Mechanisms (1.1-1.4)
  - VCE advantages and miscalibration risk
  - Temperature-based consensus empirical parameters
  - Token log-probability feasibility
  - Recommended dual-hybrid approach

- **Section 2:** Unified Hallucination Measurement (2.1-2.3)
  - Three-layer protocol (RAGAS + SelfCheckGPT + Gold-Truth Audit)
  - Inter-annotator agreement protocol with κ ≥0.7 target
  - Unified measurement across all four methods

- **Section 3:** Fair Baseline Construction (3.1-3.3)
  - Explicit composition rules with implementation strategy
  - Entity-centric retrieval as specificity control
  - Three-baseline comparison framework

- **Section 4:** Compositional Reasoning Benchmarks (4.1-4.4)
  - CLUTRR kinship (primary) with depth-based hypothesis
  - RuleTaker NatLang + OOD (secondary)
  - FOLIO (tertiary/optional)
  - CoT depth degradation evidence

- **Section 5:** Calibration and Visualization (5.1-5.2)
  - Isotonic regression calibration procedure
  - Pareto frontier visualization template

- **Section 6:** Statistical Testing (6.1-6.4)
  - Sample size justification (n ≥ 200)
  - Wilson confidence intervals
  - McNemar pairwise tests
  - Cohen's d effect size reporting

- **Summary:** Implementation checklist with 7 items
- **References:** 28 numbered citations

---

### 4. `RESEARCH_SUMMARY.md` (EXECUTIVE SUMMARY)
**Status:** ✓ Generated  
**Size:** 8.5 KB  
**Purpose:** Quick reference summary for iteration-2 executor

**Sections:**
- Status and artifacts overview
- Key findings from each phase
- Implementation checklist (7 items)
- Expected outcome for iteration-2
- Comparison to iteration-1 mistakes
- Research completeness metrics (6/6 phases, 28 sources)
- Follow-up research questions
- Artifact lineage and downstream use

---

## Research Coverage

### Phases Completed
✓ Phase 1: LLM Confidence Estimation Mechanisms (3 sub-questions)  
✓ Phase 2: Hallucination Measurement Protocols (4 sub-questions)  
✓ Phase 3: Fair Baseline Construction (3 sub-questions)  
✓ Phase 4: Compositional Reasoning Benchmarks (4 sub-questions)  
✓ Phase 5: Confidence Calibration & Threshold Selection (2 sub-questions)  
✓ Phase 6: Statistical Testing (2 sub-questions)  

**Total:** 18 research questions answered with citations

### Sources Consulted
28 peer-reviewed and industry sources covering:
- LLM confidence calibration (arxiv papers, OpenReview)
- Hallucination detection (RAGAS, SelfCheckGPT, consistency methods)
- Inter-annotator agreement (Cohen's Kappa, LLM-as-judge)
- Knowledge graph reasoning (composition rules, neuro-symbolic methods)
- Multi-hop reasoning benchmarks (CLUTRR, RuleTaker, FOLIO)
- Statistical testing (Wilson CIs, McNemar tests, effect sizes)

### Topic Coverage
- Verbalized Confidence Elicitation (VCE) + calibration
- Temperature-based consensus sampling (N, T parameters)
- Token log-probability signals
- RAGAS faithfulness metric
- SelfCheckGPT consistency-based detection
- Gold-truth triple audit protocol
- Inter-annotator agreement (Cohen's Kappa ≥0.7)
- Knowledge graph composition rules
- Entity-centric extraction control
- Fair baseline comparison framework
- CLUTRR kinship benchmark (2-3-4 hop stratification)
- RuleTaker NatLang OOD split
- FOLIO first-order logic reasoning
- CoT depth degradation patterns
- Isotonic regression calibration
- Expected Calibration Error (ECE)
- Pareto frontier visualization
- Wilson confidence intervals
- McNemar paired tests
- Holm correction for multiple comparisons
- Cohen's d effect size reporting

---

## Key Recommendations Summary

### Confidence Mechanism
**Primary:** Verbalized Confidence Elicitation (VCE)  
**Fallback:** Temperature T=0.7 consensus (N=3 samples)  
**Tertiary:** Token log-probs if available via OpenRouter  
**Cost:** ~$0.03-0.05 per bridge fact

### Hallucination Measurement
**Layer 1:** RAGAS faithfulness (document-grounded claims)  
**Layer 2:** SelfCheckGPT consistency (semantic agreement across N=3 samples)  
**Layer 3:** Gold-truth audit (100-200 triples + three-annotator consensus κ≥0.7 + LLM-as-judge)

### Fair Baselines
1. Pure CoT (1 LLM call, low auditability)
2. Upfront extraction + composition (1 LLM call, high auditability)
3. Entity-centric retrieval (1-3 LLM calls, specificity control)
4. Demand-driven (2-5+ LLM calls, highest auditability)

### Benchmarks
**Primary:** CLUTRR kinship 2-3-4 hop stratification  
**Secondary:** RuleTaker NatLang + OOD Birds-Electricity  
**Tertiary:** FOLIO (if time permits)

### Statistical Testing
**Sample Size:** n ≥ 200 per method  
**Confidence Intervals:** Wilson score (non-Wald)  
**Pairwise Tests:** McNemar with Holm correction  
**Effect Size:** Cohen's d for hallucination reduction

---

## Iteration-2 Expected Outcome

**Hypothesis:** Demand-driven querying occupies distinct Pareto-optimal position

**Expected Results:**
- Hallucination rate: ~5% (vs. ~15% for CoT)
- Multi-hop accuracy: >70% on CLUTRR 3-4 hop (vs. CoT <40%)
- Auditability: 100% (full proof traces visible)
- Statistical significance: Wilson CIs non-overlapping, McNemar p<0.01

---

## File Structure

```
/ai-inventor/aii_data/runs/e9965/3_invention_loop/iter_2/gen_art/gen_art_research_1/
├── .terminal_claude_agent_struct_out.json  (REQUIRED OUTPUT)
├── research_out.json                       (Analysis artifact)
├── research_report.md                      (Detailed report)
├── RESEARCH_SUMMARY.md                     (Executive summary)
├── MANIFEST.md                             (This file)
└── README.md                               (Auto-generated per-artifact)
```

---

## Validation Checklist

✓ All files created in workspace directory  
✓ JSON files validated (json.tool)  
✓ Structured output contains all required fields  
✓ Answer section includes 28 numbered citations  
✓ Sources list complete with URLs and summaries  
✓ Follow-up questions present (3 questions)  
✓ Phase coverage complete (6/6)  
✓ Implementation decisions documented (7 decisions)  
✓ Statistical procedures specified with parameters  
✓ Benchmark selection justified with baseline performance  
✓ Hallucination protocol includes inter-annotator agreement target  
✓ Fair baseline framework includes comparison table  
✓ Calibration procedure step-by-step documented  
✓ Pareto visualization template included  
✓ Markdown properly formatted (24 KB report)  

---

## Downstream Usage

**For iteration-2 GEN_ART executor:**
1. Read RESEARCH_SUMMARY.md for quick overview
2. Consult research_out.json for specific parameters (N, T, κ, n)
3. Reference research_report.md for detailed rationale
4. Use `.terminal_claude_agent_struct_out.json` for pipeline submission

**For GEN_PAPER_TEXT:**
- Use research_report.md Section 6 (Statistical Testing) for methodology section
- Cite papers [1]-[28] for background literature
- Reference expected outcomes (hallucination ~5%, accuracy >70%, auditability 100%)

---

**Artifact Generation:** June 20, 2026  
**Total Content:** 807 lines of structured output  
**Status:** ✓ COMPLETE and VALIDATED  
**Ready for:** Iteration-2 executor handoff
