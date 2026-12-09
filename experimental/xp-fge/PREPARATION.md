# Prepare a dataset

The researcher supplies fixed-length genomic elements, a reference FASTA,
ordered named signal arrays, and split assignments established upstream.
Confirm the genome assembly and row alignment before preparation: row `i`
must identify the same genomic element in the region table, every track, and
the split array. Each track has shape `(elements, positions)`; splits have
shape `(elements,)`, dtype `uint8`, and values `0`, `1`, `2` for train,
validation, and test, with every split nonempty.

Choose each track's `none` or `absolute` transform deliberately. After
transformation, signals must be finite and nonnegative, and every element's
joint sum must be positive. The supported `genomic` orientation and
`joint_sum` normalization preserve relative allocation across channels and
positions while removing total signal magnitude. Confirm that this matches
the analysis before preparing data.

```bash
track-encoder prepare --config /absolute/path/to/prepare.json
```

Check `dataset.json` and the emitted `signals.npy`, region table, and
`split.npy`: signals are `float32` with shape `(elements, channels, positions)`.
Confirm channel order, element count, window length, and split counts before
training. Paths in configurations and manifests are absolute; retain the
manifest's referenced files at those locations.
