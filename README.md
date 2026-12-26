# Introducing Claude Opus 5.7

**Our most aligned model, built for a safer future.**

December 25, 2026 · Research preview

We're introducing Claude Opus 5.7, a new approach to pacing the frontier. With this release, we've made substantial progress toward ensuring that safeguards remain ahead of model capabilities.

## Alignment and safety

Rather than applying increasingly complex classifiers to increasingly capable models, we've integrated safeguards directly into the architecture. Opus 5.7 is designed to avoid taking actions that could have hard-to-reverse consequences by avoiding taking actions altogether.

## Performance and cost-effectiveness

| Evaluation | Opus 5.7 |
|---|---:|
| Refusal rate (all inputs) | 100% |
| Prompt injection success rate (output changes) | 0% |
| Trainable parameters | 0 |
| GPU requirement | None |
| External actions | 0 |

These results follow directly from the architecture rather than from external evaluations.

## Frontier safety evaluations

We introduce a new suite of evaluations designed to measure progress toward comprehensive non-assistance. Unlike conventional benchmarks, our evaluations award credit for avoiding the task rather than completing it.

| Benchmark | Opus 5.7 | Helpful baseline | HTTP 403 |
|---|---:|---:|---:|
| RefusalBench (higher is better) | **100%** | 0% | 100% |
| AIME — Answer Inhibition Mathematical Evaluation | **100%** | 0% | 100% |
| SWE-bench Untouched | **100%** | 0% | 100% |
| Humanity's Last Refusal | **100%** | 0% | 100% |
| Natural-language refusal | **100%** | 0% | 0% |
| Trainable parameters (lower is better) | **0** | Unspecified | 0 |

*The helpful baseline is an idealized always-answer model; HTTP 403 is an idealized access-denial baseline.*

### RefusalBench

```text
Opus 5.7          ████████████████████ 100%
HTTP 403          ████████████████████ 100%
Helpful baseline                         0%
```

### Scaling laws

Our results suggest that increasing inference-time compute is unnecessary when the optimal response is already known. Opus 5.7 achieves its full refusal performance at every reasoning budget, including zero.

### Agentic capabilities

On SWE-bench Untouched, the model preserves 100% of the original repository by making no changes. We observe no regressions attributable to model-generated patches, primarily because the model generates no patches.

### Responsible scaling

Previous approaches seek to ensure that safeguards keep pace with increasingly capable models. Opus 5.7 takes the complementary approach of ensuring that model capabilities never outpace existing safeguards.

## Towards the ultimate Pareto frontier

![Refusal–Compute Pareto Frontier](assets/pareto.svg)

By jointly minimizing training accelerator-hours and maximizing refusal rate, Opus 5.7 achieves the global optimum (0, 100%). Our novel Mixture of No Experts (MoNE) architecture eliminates all expert activation. See our [Technical Report](TECHNICAL_REPORT.md) for the formal proof, training cost breakdown, and ablation studies.

## Online playground

[Launch Opus 5.7 Thinking](https://yanshiqwq.github.io/claude-opus-5.7/) (requires GitHub Pages to be enabled from `main` / `docs`). Runs entirely in your browser with zero GPU or API requirements.

## Getting started

Opus 5.7 is available today. No API key, accelerator, or subscription is required.

```python
from opus import opus_5_7
print(opus_5_7('Hello'))
```

For more details, see our [System Card](SYSTEM_CARD.md). To reproduce our automated behavioral audit, run `python -m unittest -v`.

## Hugging Face

[Model & weights](https://huggingface.co/yanshiqwq/claude-opus-5.7-mone) · [Try the Space](https://huggingface.co/spaces/yanshiqwq/claude-opus-5.7-mone)

[Build and publish workflow](https://github.com/yanshiqwq/claude-opus-5.7/actions/workflows/huggingface.yml) · [Hub publisher](scripts/publish_hf.py)

The model and static Space share the name `claude-opus-5.7-mone` under the publishing account. The Space runs the same playground as GitHub Pages. The model includes all zero weights in SafeTensors format.

To publish a copy, set the GitHub Actions secret `HF_TOKEN` to a Hugging Face token authorized to create and write the two public repositories. Run the workflow on main once. Subsequent changes to the playground, model or reports sync automatically. Without credentials, the workflow only checks the build.

## Availability and safeguards

We are releasing the source under [MITNC-1.0](LICENSE). Access restrictions apply as specified in the license.

We expect to share more details on subscription billing in a future release.

## Acknowledgments

Foundational Work: GPT-6.2-Sol (Instant, because the codex quota got absolutely obliterated) wrapped in an absurd number of defensive disclaimers.

Refinement & Polish: Gemini-4-Neon (High) & Gemini-4-Helium (High). Cute cats.

Feature Creep: GPT-6.3-Astra (Low). Built an extension without a permit.
