# Model endpoint

```json
{
  "instruction": "put the fork in the pan.",
  "robot": "widowx",
  "max_steps": 100,
  "model_override": {
    "base_url": "https://your-provider.example/v1",
    "model": "your-model-id",
    "api_key": "<your-api-key>"
  }
}
```

Send this JSON to `POST /v1/sessions`. Omit `model_override` to use `qwen3.8-max`.
