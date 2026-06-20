# Prompts

Complete, auto-generated record of **every prompt the AI Inventor system gave each agent** across this run — generated at repository-upload time so it captures all steps.

- Run: `e9965` — Proof-Failure-Triggered Knowledge Acquisition: A Demand-Driven Approach to Auditable Neuro-Symbolic Reasoning

Each prompt is labelled by type and timestamped, with its full untruncated body:

- **SYSTEM-USER** — the pipeline-generated role/instruction prompt placed in the user slot.
- **HUMAN-USER** — the task / human-typed message into the agent stream.
- **SKILL-INPUT** — a skill the agent loaded; its `SKILL.md` instructions, verbatim.

Layout: one folder per high-level phase, a `round_N/` per iteration where the phase iterates, and one `.md` per substep.

## Index

- **1. create_idea** — `hypo_loop`
  - round_1
    - `prompts/1_create_idea/round_1/1_gen_hypo.md` — 3 prompt(s)
    - `prompts/1_create_idea/round_1/2_review_hypo.md` — 3 prompt(s)
- **2. test_idea** — `invention_loop`
  - round_1
    - `prompts/2_test_idea/round_1/1_gen_strat.md` — 2 prompt(s)
    - `prompts/2_test_idea/round_1/2_gen_plan.md` — 9 prompt(s)
    - `prompts/2_test_idea/round_1/3_gen_paper_text.md` — 6 prompt(s)
    - `prompts/2_test_idea/round_1/4_review_paper.md` — 2 prompt(s)
    - `prompts/2_test_idea/round_1/5_upd_hypo.md` — 3 prompt(s)
  - round_2
    - `prompts/2_test_idea/round_2/1_gen_strat.md` — 2 prompt(s)
    - `prompts/2_test_idea/round_2/2_gen_plan.md` — 9 prompt(s)
    - `prompts/2_test_idea/round_2/3_gen_paper_text.md` — 5 prompt(s)
    - `prompts/2_test_idea/round_2/4_review_paper.md` — 2 prompt(s)
    - `prompts/2_test_idea/round_2/5_upd_hypo.md` — 5 prompt(s)
  - round_1
    - `prompts/2_test_idea/round_1/1_gen_art.md` — 56 prompt(s)
- **3. report_results** — `gen_paper_repo`
  - `prompts/3_report_results/1_gen_viz.md` — 22 prompt(s)
  - `prompts/3_report_results/2_gen_demo_art.md` — 16 prompt(s)
  - `prompts/3_report_results/3_gen_full_paper.md` — 4 prompt(s)
