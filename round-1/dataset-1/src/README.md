# Dataset Artifact: Logical Reasoning Benchmarks

## Selected Datasets

### 1. FOLIO (First-Order Logic Inference & Others)
- **Source**: `tasksource/folio` on HuggingFace (1,702 downloads)
- **Paper**: Han et al. (2022), "FOLIO: Natural Language Reasoning with First-Order Logic", Yale
- **Size**: 1,204 examples (1,004 train, 200 validation)
- **Key feature**: Gold FOL annotations — `premises-FOL` and `conclusion-FOL` provide ground-truth first-order logic formulas paired with natural language premises
- **Label space**: True / False / Unknown
- **Why selected**: Only benchmark with expert-annotated FOL ground truth, enabling direct evaluation of FOL translation accuracy

### 2. RuleTaker
- **Source**: `tasksource/ruletaker` on HuggingFace (794 downloads)
- **Paper**: Clark et al. (2020), "Transformers as Soft Reasoners over Language", IJCAI 2020
- **Size**: 707,935 total; 50,000 sampled (stratified by depth)
- **Key feature**: 8 complexity levels (depth-0 through NatLang) with rule-based reasoning over small fact/rule sets
- **Label space**: entailment / not entailment
- **Why selected**: Canonical benchmark for neuro-symbolic rule deduction; supports multi-hop depth evaluation (0-5+)

## Also Included (in full_data_out.json)

### 3. ProofWriter
- **Source**: `tasksource/proofwriter` (2,144 downloads); 30,000 of 85,468 sampled
- **Key feature**: Explicit proof chains (`allProofs`), proof depth annotation
- **Reasoning type**: proof_chain_deduction

### 4. CLUTRR (via LogiGLUE)
- **Source**: `logicreasoning/logi_glue` config `cluttr` (1,245 downloads); all 10,244 rows
- **Key feature**: Kinship multi-hop reasoning (2-8 hops)
- **Reasoning type**: kinship_multi_hop

## Unified Schema

Each example follows `exp_sel_data_out.json` schema:

```json
{
  "input": "<document text + query concatenated>",
  "output": "<expected answer label>",
  "metadata_source_dataset": "folio|ruletaker|proofwriter|clutrr",
  "metadata_reasoning_type": "first_order_logic|rule_based_deduction|...",
  "metadata_split": "train|validation|test",
  "metadata_multi_hop_depth": 3,
  "metadata_task_type": "logical_entailment|three_way_entailment|relation_classification",
  "metadata_premises_fol": "<gold FOL formula, FOLIO only>",
  "metadata_conclusion_fol": "<gold FOL conclusion, FOLIO only>",
  "metadata_config": "<depth config, RuleTaker/ProofWriter>"
}
```

## Output Files

| File | Description |
|------|-------------|
| `full_data_out.json` | 91,448 examples, all 4 datasets, full schema |
| `mini_full_data_out.json` | 12 examples (3 per dataset), for testing |
| `preview_full_data_out.json` | 12 examples, strings truncated to 200 chars |
| `dataset_statistics.json` | Dataset metadata, selection rationale, schema docs |

## Known Limitations

- RuleTaker: 50k of 707k sampled (stratified by depth); full data available in `temp/datasets/full_ruletaker.json`
- ProofWriter: 30k of 85k sampled from validation split only
- CLUTRR (LogiGLUE): Uses robustness variant; original CLUTRR/v1 HuggingFace dataset was unavailable
- FOLIO validation split had download issues with the skill tool; data was loaded via `datasets` library directly
