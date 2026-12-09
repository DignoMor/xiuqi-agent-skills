# Train or resume

Keep fixed run choices in `config.json` and concrete tunable values in
`hp.json`; hyperparameters do not override fixed configuration. Training
reads input dimensions and channel order from the dataset manifest.
The documented alpha supports `dilated_cnn`, `reconstruction`, and `adamw`
with CUDA training. Validate layer resolution transitions against the window
length using the configuration constraints documented on the official website.

```bash
track-encoder train --config /absolute/path/to/config.json --hp /absolute/path/to/hp.json
track-encoder train --config /absolute/path/to/config.json --hp /absolute/path/to/hp.json --resume /absolute/path/to/run/latest.pt
```

Resume requires identical dataset identity, configuration, hyperparameters,
and resolved experiment. `run.epochs` is the total target, so an edited epoch
budget is not a compatible resume. Use `latest.pt` to continue an interrupted
run; `best.pt` is selected by validation loss. At completion, inspect
`metrics.jsonl`, `summary.json`, and the encoder-only `encoder.json` plus
`encoder.pt`. The held-out test score is evaluated once after model selection.
