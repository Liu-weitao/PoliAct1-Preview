# PoliAct1-Preview LADDER-Lite results

PoliAct1-Preview is a general-purpose framework. The call interface of PoliAct1 is fully public: by default it uses the configuration with qwen3.8-max as the base model, and users can also configure their own base-model API to try out different base models, with the framework delivering consistently top-tier performance under mainstream foundation-model base configurations.

Two base-model configurations have been evaluated on LADDER-Lite (10 tasks, 112 episodes) at LADDER commit `d645441a716595cce2ef9fb96abf2a324dc25b21`. Each directory below is a complete results package.

| Base model | Package | Successes | Task success | Subgoal success | Hosted model service |
|---|---|---:|---:|---:|---|
| Gemini4-Neon (newest) | [gemini4-neon/](gemini4-neon/README.md) | 89 / 112 | 76.0% | 84.0% | `gemini-4-neon-high` |
| Qwen3.8-Max (default) | [qwen3.8-max/](qwen3.8-max/README.md) | 86 / 112 | 75.7% | 76.9% | `qwen3.8-max` |

Scores use LADDER's official three-suite equal-weight aggregation. Each package contains its own `README.md`, `TASK_SCORES.md`, `EPISODE_INDEX.md`, `scores.json`, `episode_manifest.json`, `episodes.jsonl` and `submission.yaml`, one complete main-camera recording per episode in `videos/`, and the unmodified native logs in `native_results/`. All ordinary terminal failures are included.


## Base-model API

The default configuration needs no model-provider credentials. To use your own base model, send `model_override` in the `POST /v1/sessions` body; see [MODEL_ENDPOINT_EXAMPLE.md](gemini4-neon/MODEL_ENDPOINT_EXAMPLE.md) and [API_VERIFICATION.md](gemini4-neon/API_VERIFICATION.md).

## Checksums

Each package has a `SHA256SUMS.sha256` with paths relative to that package. The [SHA256SUMS.sha256](SHA256SUMS.sha256) in this directory covers both packages. Run each list from the directory that contains it:

```bash
(cd public/qwen3.8-max && sha256sum --quiet -c SHA256SUMS.sha256)
(cd public/gemini4-neon && sha256sum --quiet -c SHA256SUMS.sha256)
(cd public && sha256sum --quiet -c SHA256SUMS.sha256)
```
