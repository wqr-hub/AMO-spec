# Home Observation Profile

- Status: Draft
- Proposed version: `amo.home 0.2.0`
- Related records: [Asset](../../../schemas/core/asset.schema.json), [Region](../../../schemas/core/region.schema.json), [Evidence](../../../schemas/core/evidence.schema.json)
- Schema: [observation.schema.json](../../../schemas/extensions/home/observation.schema.json)

## 1. Purpose

Observation Profile defines stable relationships among household images, regions, item observations, and evidence. It does not define recognition models, prompts, or application-specific fingerprint algorithms.

## 2. Asset and Region

- An Asset uses a stable `asset_id` and verifiable content digest.
- A Region references an `asset_id` and declares coordinate system, origin, direction, and units.
- The draft uses normalized 0-1 bounding boxes. Other coordinate systems must be converted or explicitly preserved at import; implementations must not assume all use 0-1000.
- One image may contain multiple Regions and multiple items. Neither the whole image nor a region name automatically identifies an object.
- Region is not a Core Object. Link it to objects through explicit record references, not by reusing Relation fields designed only for object IDs.

## 3. Observation

An Observation should include:

- `observation_id`.
- Stable household ID.
- `asset_id` and Region list.
- Explicit Region-to-object, label, or unresolved-reference information.
- Detector or observer identity, model information, observation time, and record time.
- Evidence references.

A model observation is not user confirmation. Confidence does not replace confirmation and must not directly advance inventory or relation versions.

## 4. Import and Retrieval

- Missing package Assets, broken Region references, or incomplete asynchronous snapshots must produce partial results and cannot be labeled fully portable solely because a test title passed.
- Embedding References preserve Asset/Region source, model signature, and preprocessing version.
- Matching dimensionality does not imply vector compatibility. When a model is unavailable or an index needs rebuilding, preserve the record and mark retrieval unavailable.
- Revoking shared attachment access must revoke shared indexes and access without deleting valid private copies in other authorized contexts.

## 5. Open Questions

- Bbox rotation, cropping, multiple pages, and video timelines.
- Entity resolution for repeated items in the same image.
- Whether Observation needs an independent version.
- Resource addressing and integrity verification for Asset/Region in `.amo` Packages.
