# PoliAct1-Preview API verification

Recommended API: `https://uat-open.qj-robots.com/ladder`

```bash
python3 register_cli.py \
  --url https://uat-open.qj-robots.com/ladder \
  --access-file ../poliact1-access.json \
  --accept-terms
export POLIACT1_PREVIEW_ACCESS_FILE="$(realpath ../poliact1-access.json)"
python3 verify_cli.py
```

Use client commit [`47908c3`](https://github.com/Liu-weitao/PoliAct1-Preview/commit/47908c307b152e7e5c4d67794a0359a365d6d7b6).

LADDER entry point: `poliact1_preview_agent.py:PoliAct1PreviewAgent`

The default model is Qwen3.8-Max. To run one episode, use `POST /v1/sessions`, then send observations to `/v1/sessions/{id}/step` and finish with `/v1/sessions/{id}/end`.
