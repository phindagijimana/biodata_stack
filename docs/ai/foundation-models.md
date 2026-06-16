# Foundation & language models

> Large pre-trained models for biomedical text, images, and sequences.
> The dominant paradigm since 2023; the engineering shape that matters
> most in 2026.

## What "foundation model" means here

A model pre-trained on a large corpus, intended to be adapted (fine-
tuned, prompted, or used zero-shot) for many downstream tasks. In
biomedicine:

- **Language.** Clinical notes, scientific literature.
- **Imaging.** Radiology, pathology.
- **Genomics.** DNA, RNA, protein sequences.
- **Multimodal.** Text + image, text + structured.

## Clinical / biomedical language models

| Model | Domain | Size | Notes |
|-------|--------|------|-------|
| BioBERT, ClinicalBERT, PubMedBERT | Biomedical text | 110M | Early. Still useful for classification / NER. |
| BioMegatron, GatorTron, Clinical-T5 | Clinical text | 345M-20B | Trained on de-identified clinical notes. |
| Med-PaLM, Med-PaLM 2 | Biomedical Q&A | hundreds of B | Google. Passed USMLE-style benchmarks. |
| MedGemini, MedGemma | Multimodal medical | up to multi-modal frontier | Google. |
| Meditron 70B | Biomedical / clinical | 70B | EPFL, open weights. |
| OpenBioLLM-70B, BioMistral | Open biomedical LLMs | 7B-70B | Open-weights ecosystem. |
| GPT-4 / Claude / Gemini frontier general models | General | frontier | Often competitive zero-shot on medical Q&A, but trust-and-safety story is different. |

The hot question: are general frontier models or biomedical fine-tunes
better? Recent reviews (Lee et al. 2024,
[10.1038/s41591-023-02448-8](https://doi.org/10.1038/s41591-023-02448-8))
find that *for general medical reasoning*, frontier general models are
competitive; for *clinical NLP on real records*, domain-specific
fine-tunes pull ahead.

## Imaging foundation models

- **Radiology.** RadFM, MedSAM, MAIRA, CXR-Foundation, RadImageNet.
- **Pathology.** CTransPath, UNI, CONCH, Virchow, GPFM.
- **Multi-modal medical.** BioMedCLIP, MedCLIP, BiomedGPT,
  LLaVA-Med, Med-Flamingo.

These are typically used as feature extractors: replace your custom
encoder with the foundation-model backbone; train a small task head on
top.

## Genomic foundation models

- **DNA.** Nucleotide Transformer (Dalla-Torre et al. 2024,
  [10.1038/s41592-024-02523-z](https://doi.org/10.1038/s41592-024-02523-z)),
  HyenaDNA, DNABERT-2, Caduceus.
- **RNA.** RNA-FM, RiNALMo.
- **Protein.** ESM-2 / ESM-3 (Lin et al. 2023,
  [10.1126/science.ade2574](https://doi.org/10.1126/science.ade2574)),
  ProtGPT2.
- **Single-cell.** scGPT, Geneformer, scFoundation, UCE.

## Engineering shape

A foundation-model-based clinical pipeline typically has:

```mermaid
flowchart LR
    A[Input] --> B[Foundation<br/>encoder]
    B --> C[Task head<br/>small, fine-tuned]
    C --> D[Output]
    E[Adapter / LoRA] -.-> B
```

The encoder is large and frozen (or LoRA-fine-tuned); the task head is
small and trained on your task data. This is the right pattern when:

- You have less than 10k labelled examples for the task.
- The task is similar to what the foundation model was trained on.
- You can afford inference compute for the encoder.

## Fine-tuning options

- **Full fine-tune.** Update every parameter. Expensive; risk of
  catastrophic forgetting; usually overkill.
- **LoRA / QLoRA.** Inject low-rank updates into a few layers. 100×
  cheaper; equivalently effective for most tasks.
  ([Hu et al. 2021](https://doi.org/10.48550/arXiv.2106.09685),
  [Dettmers et al. 2023](https://doi.org/10.48550/arXiv.2305.14314))
- **Prompt tuning / prefix tuning.** Even cheaper; can match LoRA in
  some regimes.
- **Adapter modules.** Insert small trainable modules between
  transformer layers.
- **In-context learning.** Just put examples in the prompt; no
  parameter update. Works for tasks the model already knows; struggles
  with novel ones.

For most biomedical fine-tuning in 2026, LoRA + a small task head is
the default starting point.

## Hallucination, calibration, safety

Frontier LLMs hallucinate medical facts plausibly. For clinical
deployment:

- Never use an LLM as the only source of clinical fact.
- Always cite sources; never invent.
- Tool-use / retrieval-augmented generation (RAG) against a curated
  knowledge base reduces hallucination but doesn't eliminate it.
- Confidence / abstention is the right output when the model isn't
  sure.

The
[FDA's 2024 guidance on AI-enabled medical devices](https://www.fda.gov/medical-devices/software-medical-device-samd/artificial-intelligence-and-machine-learning-aiml-enabled-medical-devices)
covers post-market change-management for AI; the EU AI Act (effective
2026-2027) classifies most medical AI as high-risk.

## PHI in LLM training and inference

A clinical LLM trained on de-identified notes is *not necessarily*
free of memorisation risk. Membership inference and training-data
extraction attacks have demonstrated leakage from generic LLMs;
clinical models are not immune.

Defenses:

- Train on certifiably de-identified data; document the
  de-identification.
- Differential-privacy fine-tuning (DP-SGD) for the highest-risk
  settings.
- Refuse-to-answer policies on identifying queries.
- Audit logs of inference inputs and outputs.

## Inference cost

Foundation-model inference is expensive. A 70B model serving 100k
queries / day costs thousands per month. Mitigations:

- Distillation to smaller models for routine queries.
- Cascade — small model first, large model fallback.
- KV cache reuse for shared prefixes.
- Quantisation (4-bit, 8-bit) with minimal quality loss.
- Batch inference instead of one-by-one.

The [vLLM](https://docs.vllm.ai/), [TGI](https://github.com/huggingface/text-generation-inference),
and [SGLang](https://docs.sglang.ai/) projects implement serving
optimisations for open-weight models.

## Where to next

[Evaluation pitfalls](evaluation.md) — the chapter that ties all of
this back to defensible clinical claims.
