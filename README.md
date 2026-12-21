# VRET: Virtual Reality Eye Tracking for Immersive Sensory Research

**Target: PICO Neo3 Pro Eye, standalone Android.** This public repository contains the configuration, documentation and verification tools for a preserved Unity prototype. **It cannot be built from a clone alone.** The original project selects a modified Tobii example that is not distributed here. It is not a validated experiment, a recreation of a published protocol or an established recording pipeline.

**Tobii Ocumen must be purchased and licensed separately.** No Ocumen entitlement, key, recording or paid SDK is distributed here. The ordinary Tobii XR package reference does not establish access to advanced signals. See [licensing and hardware](docs/HARDWARE_REQUIREMENTS.md).

## Research objective

Immersive presentations let researchers examine where people direct their eyes as the viewpoint changes. To compare stimuli, a study must link each measurement to the actual scene, time and opportunity to view it. This baseline preserves a demonstration of gaze-responsive objects. The research goal is to establish a traceable route from calibrated gaze to stimulus exposure, object assignment and independently checked events. A highlight alone proves none of those steps.

## Start here

1. Read the [audit](docs/UNITY_PROJECT_AUDIT.md) and [upload report](docs/REPOSITORY_UPLOAD_REPORT.md). A checkout alone omits third-party content, including the enabled scene. Do not open the incomplete project in Unity.
2. With Git LFS and Python 3.10+ installed, run `git lfs pull` in a clone with an authorised origin, then `python3 tools/check_source.py`. In the prepared local working copy the LFS files are already materialised.
3. Follow the [installation guide](docs/INSTALLATION_GUIDE.md) to restore the licensed assets, provide the two external packages and check `python3 tools/check_source.py --full --sdk`. The last check must fail if either SDK is missing. It cannot certify compatibility.
4. Only then open a disposable working copy with **Unity 2022.3.10f1** and matching Android support. Do not migrate with the newer installed Editor. Inspect Console, package resolution and references before Play.
5. For a bench test use `Assets/Samples/Tobii XR SDK/3.0.1/Getting Started/Example_GettingStarted.unity`. Android uses PXR, IL2CPP, ARM64 and URP. Preserve existing build scenes. Build to a private, ignored output folder; verify the manifest and use a dedicated test device. Editor Play mode is not evidence of eye tracking.

## What the project does

The local enabled scene contains a camera rig, plane, four focusable boxes and references to three bakery prefabs. The focus callback changes colour. It is not evidence that the food meshes are AOIs. The scene named `VR + ET` is a copy of the Developer Tools example and is disabled in Build Settings. No verified participant registration, condition schedule, trial clock, study logger, CSV schema or fixation detector was found in the supplied source.

The manifest selects XR Management 4.4.0, OpenXR 1.14.0, XR Interaction Toolkit 2.6.4 and URP 14.0.12. Two local dependencies are required: PICO Unity Integration SDK and Tobii XR SDK. The standalone desktop OpenXR configuration is separate from the Android path. [Eye-tracking implementation](docs/EYE_TRACKING_IMPLEMENTATION.md) distinguishes device capabilities, application logic and missing measurements.

## Research and maintenance

- [Protocol](docs/EXPERIMENTAL_PROTOCOL.md): what is configured and what still needs approval.
- [Data dictionary](docs/DATA_DICTIONARY.md): current in-memory fields versus proposed measurements. The [synthetic example](examples/synthetic_data/README.md) is not an application export.
- [Validation protocol](docs/VALIDATION_PROTOCOL.md): offline tests, headset checks and evidence needed before collection.
- [Troubleshooting](docs/TROUBLESHOOTING.md) and [contributor instructions](AGENTS.md).

`Assets/` retains Unity assets and GUIDs, `Packages/` holds the manifest and lock, and `ProjectSettings/` holds the Editor and player configuration. `docs/` contains the reports and [file inventory](docs/SOURCE_INVENTORY.tsv); `tools/` checks and restores the baseline. `LocalSDKs/` is a private, ignored location, not a package distribution. `.github/` contains the review checklist.

Keep real participant data, raw gaze, consent, signing files and credentials **outside this repository**, even if access is private. Do not attach real data to issues, logs, screenshots or pull requests. Check rights before sharing any source asset. Changes and proposed milestones are in the [changelog](CHANGELOG.md). No project-wide licence, ownership or authorship is assigned here.

## Third-party notice

**com.unity.template.vr copyright © 2023 Unity Technologies** (version 6.0.2). The Unity template components are licensed under the [Unity Companion License for Unity-dependent projects](https://unity.com/legal/licenses/unity-companion-license). They are supplied as is, without warranties. Retain the Unity notice and applicable terms. This notice covers Unity content, not the entire repository. The [original template package](https://download.packages.unity.com/com.unity.template.vr/-/com.unity.template.vr-6.0.2.tgz) contains the upstream notice.

## Affiliation and citation

Hungarian University of Agriculture and Life Sciences (MATE)

Institute of Food Science and Technology

Digital Sensory Research

For internal reproducibility record the project title, exact commit, asset inventory, SDK builds, firmware and approved protocol revision. No release DOI or citable validated version has been established. Confirm contributors and a publication record before issuing a formal citation.
