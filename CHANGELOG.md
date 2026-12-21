# Change record

## Public baseline | 21 December 2026

Documented the public GitHub destination and Unity template attribution. The public subset excludes the vendor demonstration and other local-only research assets. The publication changes documentation only; the Unity files, SDK pins and data exclusions are unchanged.

## Initial local import | 21 December 2026

Prepared a source-derived local Git working tree for PICO Neo3 Pro Eye. Preserved all Unity source GUIDs, scenes, scripts, textures, materials, animation, build-scene choices and experimental behaviour. The original source is unchanged.

- In the Git copy only, replaced the two absolute SDK references in both package files with project-relative local dependencies. Cleared a platform passcode, cloud project and organisation identifiers and the PICO application ID. Account state remains local. See the [audit](docs/UNITY_PROJECT_AUDIT.md).
- Added source checks, a restricted-content restore procedure, file inventory, Git/LFS controls, research documentation and a synthetic illustration. No application or data pipeline was implemented. Ocumen is a separate purchase.
- No tag, release, migration, headset validation or public distribution is implied.

## Proposed workflow

Keep `main` for stable reviewed revisions and introduce `develop` only when active development starts. Branch from it as needed: `feature/eye-tracking` for acquisition, `feature/experimental-protocol` for conditions, `feature/data-logging` for exports, `feature/validation` for tests and `fix/<issue>` for isolated repairs. Review the diff, test evidence, protocol impact, access rights and asset hashes before merging. Tag only an approved commit; record the exact SDKs, device firmware, protocol revision and evidence with each tag.

| Proposed tag | Required evidence, not a claim of completion |
|---|---|
| v0.1.0 | Source import approved and recoverable from a clean checkout plus authorised assets |
| v0.2.0 | Eye-tracking path verified on the target device |
| v0.3.0 | Trial procedure and timing verified against the approved protocol |
| v0.4.0 | Logging, recovery and exported values validated independently |
| v1.0.0 | Hardware, protocol, data governance and scientific acceptance signed off |
