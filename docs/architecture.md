# Architecture

The package is intentionally small and model-agnostic. ASR systems feed transcript-shaped data into adapters, then the library handles deterministic post-processing.

## Layers

1. `adapters` turn common recognizer outputs into `TranscriptDocument` objects.
2. `normalization`, `segmentation`, `metrics`, `glossary`, and `manifest` provide independent utilities.
3. `pipeline` combines the independent utilities for common workflows.
4. `cli` exposes the same behavior for shell scripts.

The code avoids heavyweight runtime dependencies so CI and downstream projects can exercise the package without downloading speech models.
