# Export embeddings

```bash
track-encoder embed --dataset /absolute/path/to/dataset --checkpoint /absolute/path/to/run --output /absolute/path/to/embeddings
```

`--checkpoint` takes the directory containing `encoder.json` and `encoder.pt`,
or `encoder.json` itself. Resumable `.pt` checkpoints serve the training stage.
The dataset must match the encoder's ordered channels, window length,
orientation, and normalization; content identities are verified on load.

Check `embeddings.json`, the copied region table, and `embeddings.npy` with
dtype `float32` and shape `(elements, embedding_dim)`. Export includes every
dataset row in order, including all splits. Join embeddings through the
copied region table while preserving row position and recorded identities.
