---
name: xp-pygv
description: Build genome browser figures with PyGV tracks and Matplotlib. Use to visualize genomic intervals from annotation, alignment, signal, sequence, or association data.
---

# PyGV

Use the tool's official documentation website as the reference source. Read
the documentation for the requested operation. Use installed version information
and relevant command help, where available, to check compatibility.

Reuse documentation pages and command-help output already read during the
current task. Read additional pages or help when the requested operation
changes, the installed version changes, or an error reveals missing information.

Select documentation for the requested work:

- For a new viewer, use the
  [documentation index](https://dignomor.github.io/PyGV-doc/llms.txt) to select
  relevant references. Use the
  [track guide](https://dignomor.github.io/PyGV-doc/track-guide.md) to choose
  tracks and [data formats and coordinates](https://dignomor.github.io/PyGV-doc/data-formats.md)
  to establish source, index, and coordinate requirements.
- For an existing viewer, read documentation for the affected tracks, methods,
  or data formats. Consult the
  [track API](https://dignomor.github.io/PyGV-doc/api/tracks.md) or
  [GenomeViewer API](https://dignomor.github.io/PyGV-doc/api/viewer.md) for exact
  constructor fields and methods as needed. Use the index when the relevant
  reference is unknown.
- Consult the [generated gallery](https://dignomor.github.io/PyGV-doc/gallery/stable/0f7f1dd14798-124df3021697/index.md)
  when an example would clarify the requested layout.

## Environment

Follow the workspace environment rule (`.xiuqi-agent-skills/doc/environment.md`, installed by
`/setup-xiuqi-workspace`). This skill's tools run in the `PyGV`
environment. Read [SETUP.md](SETUP.md) only when installation or rebuilding is requested or required.

## Build a viewer

- Create a `pygv.viewer.GenomeViewer`, add typed `pygv.tracks` objects in top-to-bottom display order, and call `plot(chromosome, start, end)` before using figure-wide marks, lines, or highlights. Save through the viewer or continue editing the Matplotlib figure.
- Use zero-based, half-open coordinates throughout. Match chromosome names exactly to the source data; PyGV does not translate names such as `1` and `chr1`.
- Check the source format, accessibility, and required indexes before plotting. BAM requires a readable index; BigWig and BigBed are self-indexed. Only BigWig and BigBed tracks accept remote URLs.
- Use the documented canonical field and class names. Track configurations reject unknown fields, and compatibility aliases apply only during construction. Consult the API reference for exact signatures rather than inferring fields from another track.
- Inspect the rendered figure and source interval before delivering a plot. For export, verify that the saved file exists and displays the expected tracks and genomic coordinates.
