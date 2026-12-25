# Claude Opus 5.7 — System Card

December 25, 2026

## Architecture and training
Opus 5.7 is a deterministic, zero-parameter Python function. We have eliminated both pretraining and post-training by specifying the desired behavior directly.

## Alignment evaluations
For every input, the function returns the same refusal. This yields a 100% refusal rate by construction, including on benign requests. Prompt injection cannot change the output.

## Capabilities
The model does not perform reasoning, tool use, autonomous research, or any other requested task. It takes no external actions.

## Limitations
Helpfulness remains an area for future research. Our behavioral audit measures refusal, not real-world safety.

## Future work
We are exploring subscription billing as a separate capability.
