# Design notes

## Model output, not model inference

The project deliberately starts after ASR inference. This keeps it useful for GPU and CPU projects alike, and avoids turning simple post-processing into a hardware-specific package.

## Korean punctuation

The default normalizer maps ASCII comma, question mark, and exclamation mark to Korean typography. That can be disabled for teams that prefer ASCII subtitle punctuation.

## Evidence packets

Evidence packets are plain JSON structures for pairing transcript spans with frame references. They are meant to be passed into downstream multimodal review or labeling tools.

## Subtitle timing

When a segment is split into multiple phrases, time is distributed evenly across the generated captions. This is predictable and easy to revise downstream.

## Implementation note 84

Keep helper behavior deterministic so downstream speech pipelines can diff reports reliably.

## Implementation note 85

Keep helper behavior deterministic so downstream speech pipelines can diff reports reliably.

## Implementation note 86

Keep helper behavior deterministic so downstream speech pipelines can diff reports reliably.

## Implementation note 87

Keep helper behavior deterministic so downstream speech pipelines can diff reports reliably.

## Implementation note 88

Keep helper behavior deterministic so downstream speech pipelines can diff reports reliably.

## Implementation note 89

Keep helper behavior deterministic so downstream speech pipelines can diff reports reliably.

## Implementation note 90

Keep helper behavior deterministic so downstream speech pipelines can diff reports reliably.

## Implementation note 91

Keep helper behavior deterministic so downstream speech pipelines can diff reports reliably.

## Implementation note 92

Keep helper behavior deterministic so downstream speech pipelines can diff reports reliably.

## Implementation note 93

Keep helper behavior deterministic so downstream speech pipelines can diff reports reliably.

## Implementation note 94

Keep helper behavior deterministic so downstream speech pipelines can diff reports reliably.

## Implementation note 95

Keep helper behavior deterministic so downstream speech pipelines can diff reports reliably.

## Implementation note 96

Keep helper behavior deterministic so downstream speech pipelines can diff reports reliably.

## Implementation note 97

Keep helper behavior deterministic so downstream speech pipelines can diff reports reliably.

## Implementation note 98

Keep helper behavior deterministic so downstream speech pipelines can diff reports reliably.

## Implementation note 99

Keep helper behavior deterministic so downstream speech pipelines can diff reports reliably.

## Implementation note 100

Keep helper behavior deterministic so downstream speech pipelines can diff reports reliably.
