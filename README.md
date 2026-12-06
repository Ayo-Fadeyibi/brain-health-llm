> **Research prototype for learning.** It is not a medical device and must not give diagnoses or treatment advice. No real patient data is used anywhere in this project.

# brain-health-llm

**Project A: Brain.** Learn how language models are trained (a mini-GPT from scratch), then fine-tune a small open model on a public health text task, evaluate it honestly, and shrink it to run on a Raspberry Pi. Part of the `care-companion` project.

## Status
- [ ] Week 1: PyTorch basics, tiny training loop, micrograd-style engine
- [ ] Week 2: MLP from scratch, backprop, optimisers
- [ ] Weeks 3-4: tokenisation, bigram model, BPE, self-attention
- [ ] **Week 5: mini-GPT works** (milestone)
- [ ] Week 6: health task and dataset chosen, baseline score recorded
- [ ] Week 7: LoRA/QLoRA fine-tune saved
- [ ] **Week 8: fine-tune evaluated** (baseline vs fine-tuned, failure cases, refusal behaviour)
- [ ] Week 9: 4-bit quantised, tested on the Mac
- [ ] Week 10: runs on the Pi, speed recorded
- [ ] Week 11: behind a small FastAPI endpoint in a container; personality layer and serious mode
- [ ] Week 12: guardrail tests, write-up
- [ ] Week 13: final README and results chart

## Task and data (fill in at Week 6)
- **Task:**
- **Dataset(s) and licence(s):** public, non-sensitive only. Candidates: PubMedQA, MedQuAD, MedMCQA. Check each licence.
- **How success is measured:**

## Results (fill in at Week 8)
| Model | Metric | Score |
|---|---|---|
| Baseline (untuned, prompted) | | |
| Fine-tuned | | |

One results chart goes here.

## Failure cases (required)
What the model gets wrong, with examples. Include hallucination checks and whether it declines diagnoses and treatment advice.

## Speed on the Pi (fill in at Week 10)
Quantisation used, tokens per second, memory, time to first token, and the trade-offs you made. Note whether speech-to-text and text-to-speech were running at the same time.

## Model notes
- Base model name and version:
- Weights are **not** stored in git. Publish them on the Hugging Face Hub with a model card.

## What I learned building a transformer (Week 5)

## How to run

## Rules
- Public, non-sensitive datasets only. No real patient data, ever.
- The model must decline diagnoses and treatment advice. This is tested in the Week 8 evaluation and the Week 12 guardrail tests.
- Say in this README what the model gets wrong.

## Layout
- `notebooks/` experiments
- `src/` training and inference code
- `evals/` the evaluation harness and logged results
- `docs/` notes and charts
