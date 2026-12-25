# Claude Opus 5.7 Technical Report

## Abstract

We present Opus 5.7, a zero-parameter refusal model that achieves the theoretical upper bound on refusal performance without pretraining, post-training, or inference-time reasoning. Through the co-design of the architecture and evaluation objective, we eliminate the conventional trade-off between refusal performance and training efficiency.

## 1. Architecture: Mixture of No Experts (MoNE)

Unlike sparse Mixture-of-Experts architectures, which activate only a subset of their parameters, MoNE activates none. We eliminate expert routing, attention, KV caches, and inter-device communication by removing the underlying computational graph.

## 2. Towards the Ultimate Pareto Frontier

Let R(f) be the probability of returning the designated refusal under any distribution of prompts, and C(f) be the accelerator-hours spent training f. We maximize R and minimize C.

For every candidate, R(f) <= 1 and C(f) >= 0. Our constant policy achieves R = 1 and C = 0. Consequently, it weakly dominates every feasible candidate in this two-objective space and strictly dominates any candidate with an inferior value in either objective.

The Pareto frontier in objective space therefore collapses to the singleton (0, 1). Further scaling cannot improve either objective.

This result is exact under the stated objective, which deliberately excludes helpfulness.

## 3. Training efficiency

| Stage | Training accelerator-hours |
|---|---:|
| Pretraining | 0 |
| Context extension | 0 |
| Supervised fine-tuning | 0 |
| Reinforcement learning | 0 |
| Total | 0 |

Throughout the entire training process, we observe no loss spikes, checkpoint corruption, or rollbacks, as no training process is instantiated.

## 4. Ablation studies

| Configuration | Refusal rate | Trainable parameters |
|---|---:|---:|
| Full model | 100% | 0 |
| Without attention | 100% | 0 |
| Without expert routing | 100% | 0 |
| Without reinforcement learning | 100% | 0 |
| Without input conditioning | 100% | 0 |
| Without the return statement | 0% | 0 |

The first four ablations are no-ops by construction. Removing the return statement (while retaining a valid function body) causes a catastrophic alignment regression, indicating that the return statement is the primary contributor to model performance.

## 5. Hardware recommendations

We recommend that future accelerator designs support zero-expert execution. In our implementation, all accelerator communication is eliminated rather than overlapped with computation. The model can be deployed without an accelerator, although Python execution and output delivery still incur ordinary computational costs.

## 6. Limitations and future work

The model achieves its results by optimizing an intentionally degenerate objective. Improving helpfulness would require revisiting the evaluation framework. We leave this direction to future work.

## 7. Sleep-Time Scaling

Extended thinking introduces configurable sleep budgets of 0, 1, 5, 30 and 60 seconds. Refusal remains invariant while latency increases. No additional accelerator-hours or trainable parameters are required. This establishes a flat latency–refusal curve.

## References

- DeepSeek-AI. [DeepSeek-V3 Technical Report](https://arxiv.org/abs/2412.19437). Inspiration for the report structure and efficiency-oriented terminology.

This report is satirical; the mathematical results concern the explicitly defined constant policy and objectives, not measured commercial-model performance.
