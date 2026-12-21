# Unity project audit | PICO Neo3 Pro Eye

**21 December 2026 · Static source and historical build inspection.** No Editor import, execution, calibration, participant run or timing measurement was performed. “Implemented” means present in supplied files, not hardware-validated. “Partial” means configuration or demonstration without a verified end-to-end route. “Missing” refers to the inspected application source; absent packages cannot be inspected.

## Finding that determines the scope

The only enabled build scene is a modified Tobii Getting Started example. It references food props and shows focus feedback. The scene named `VR + ET` is disabled and has exactly the same SHA-256 as `Example_DevTools.unity`. Neither the name of the project nor earlier research documents establish which build ran a particular experiment. There is no verified connection to a participant workbook, Ocumen recording or label experiment here.

## Editor, packages and platform

| Area | Evidence and assessment |
|---|---|
| Editor | `ProjectSettings/ProjectVersion.txt` records 2022.3.10f1, revision ff3792e53c62. Only 6000.6.12f1 (Apple silicon, Android support) was detected. **Blocked:** do not open with a newer Editor. |
| Serialisation | `EditorSettings.asset` mode 2, Visible Meta Files. All 1,465 original GUIDs are unique and unchanged. No unmatched non-hidden asset or orphaned meta was detected. Binary lightmaps remain binary. |
| Rendering | URP 14.0.12. GraphicsSettings resolves to Performance URP Config. QualitySettings selects Android index 1 (Low) with the same pipeline; linear colour space. The alternate quality assets and renderer profiles are unchanged. |
| Packages | The lock has 65 entries: 39 built-in, 24 registry and 2 local. Original cache folder names match all 24 registry pins, not proof of clean import. Complete dependency edges are in [the lock](../Packages/packages-lock.json). |
| XR | XR Management 4.4.0, Interaction Toolkit 2.6.4, OpenXR 1.14.0, Oculus 4.5.0, Core Utilities 2.5.1, legacy helpers 2.1.12 and Input System 1.11.2. The copied XRI samples are **2.4.3**, not 2.6.4. Do not silently replace them. |
| Vendor dependencies | `com.unity.xr.picoxr` and `com.tobii.xr.sdk` were absolute local paths that do not resolve. Their directory labels suggest PICO SDK 250 and Tobii 3.0.1.179, not verified versions. Copied Tobii samples are labelled 3.0.1. No confirmed Ocumen installation, entitlement, VIVE XR, Wave or SRanipal package. |
| Android | `ProjectSettings.asset`: API floor 29, target 0 (automatic), architecture 2 (ARM64), scripting backend 1 (IL2CPP), new Input System, no custom main manifest or custom Android keystore selected. No signing material was imported. |
| Loader choice | `Assets/XR/XRGeneralSettings.asset` selects PXR Loader on Android and Open XR Loader on desktop Standalone. EyeGazeInteraction feature entries are disabled in Open XR Package Settings. A controller profile is not a headset eye-tracking integration. The intended standalone headset uses the **Android** target. |
| Earlier builds | Both excluded APKs report min API 29, target 32, arm64-v8a and `com.picovr.permission.EYE_TRACKING`. Native libraries include PXR, IL2CPP, Tobii G2OM and Stream Engine. Historical build settings do not predict the next resolved target API, establish source identity or prove runtime permission. |

PICO requests XR Management 4.0.0 and XRI 2.0.0 in the lock; Tobii requests XR Management 3.2.16. Unity selected the higher versions above. Verify resolution and APIs using the actual SDK descriptors before accepting compatibility. The complete package list includes the VR and development feature sets, TextMesh Pro, Timeline, Visual Scripting and the tutorial framework. No SDK has been upgraded.

## Scene and asset inventory

| Local scene or group | Count | Build state and observed function |
|---|---:|---|
| Getting Started / Example_GettingStarted | 1 | Enabled. Four Gaze Focusable Objects with BoxCollider and highlight behaviour; plane with MeshCollider; rig, camera, lighting and three bakery prefab references. |
| VR + ET / VR + ET | 1 | Disabled. Seven highlight behaviours, movement, scaling and rotation in the copied DevTools example. |
| Scenes / SampleScene and BasicScene | 2 | SampleScene disabled; BasicScene unlisted. Template environment and basic scene. |
| DevDen / ArchViz | 1 | Unlisted architectural environment. Not evidence of the study scene. |
| XRI / DemoScene | 1 | Unlisted Starter Assets demonstration. |
| Tobii Example_DataTransparency, Example_DevTools, Example_HandEyeCoordination | 3 | Unlisted demonstrations. A transparency sample is not consent processing. |
| Tobii UI: Example_UI_TouchpadMenu and three Example_UI_TriggerMenu variants | 4 | Unlisted. The three trigger-menu files match byte for byte but have separate GUIDs. |

[Source inventory](SOURCE_INVENTORY.tsv) lists relative names, sizes, digests, GUIDs and distribution status. There are 13 scenes, 144 prefabs, 278 materials, 121 FBX and 13 OBJ models, 470 PNG, 34 TGA, 13 EXR, 13 PSD, three TIF, three texture2D and one HDR file. The single animation is AnchorFadeScale. The template includes an onboarding MP4; the three WAVs are interface sounds. XRI provides the input-actions file. None of these counts establishes use in the enabled scene.

The bakery set includes Cake, Donuts, HamEgg, Hambuger, IceCream, Milk and Waffle. The enabled scene refers to **Cake, Hambuger and IceCream** by prefab GUID. These names preserve source spelling. No label-specific task or direct link between the four focus targets and the three food meshes was established. The 36 scripts comprise 16 Tobii samples, six XRI samples and 14 template scripts. No separate study C# assembly was found. The two external SDKs may contribute further components.

## Scientific and engineering assessment

| Function | Status | What the source establishes |
|---|---|---|
| Eye activation and permission | Partial | `PXR_ProjectSetting.asset` requests tracking and calibration; the enabled scene has `eyeTracking: 1`. Verify actual manager binding, merged manifest, permission and denial handling. The EULA field in the source is false; no agreement was accepted here. |
| Calibration quality | Missing | No verified target error, precision, acceptance limit, drift rule or outcome log. |
| Gaze focus | Implemented, untested | Getting Started implements `IGazeFocusable.GazeFocusChanged(bool)` and colour interpolation. Other samples use `TobiiXR.FocusedObjects`. No proof of runtime focus, accurate raycasts or fixation. |
| Combined and per-eye signals, origins, vectors and transforms | Unverified | No application sample export, retained frame mapping, validity series or calibrated world ray located. Inspect licensed provider code when available. |
| AOI and fixation identification | Missing | Generic colliders are not validated AOIs. No labelled geometry registry, exposure-aware assignment or event classifier found. |
| Participant workflow and trial logic | Missing | No demonstrated enrolment, participant key, counterbalancing, timed experimental presentation, event markers or response capture. Template steps and throwing examples serve other purposes. |
| Clocks, frequency and loss | Missing | No verified capture clock, frame-to-device alignment, sample deduplication, gap policy, measured Hz, frame stability or recovery metrics. |
| Persistence | Missing | No study CSV writer, complete session file or application data dictionary was found. Historical APKs and diagnostic logs are not scientific exports. |
| Resilience | Partial | XRI sample code allows fallback when eye input is missing. No verified study guard against head-gaze substitution, device restart, permission loss, storage failure or unsaved output. |

## Preservation and release decision

A local snapshot outside Git retains the three original source roots. The original Unity folder had no Git repository, staged work, history, root ignore rules or remote. The nested Inter font attributes were preserved locally. In the copy, only four files differ: the two package files now use private, relative SDK locations; `ProjectSettings/ProjectSettings.asset` omits a passcode and two cloud identifiers; `Assets/Resources/PXR_PlatformSetting.asset` omits the app ID. No timing, scene, camera, material, script, GUID or rendering change was made. Re-provision any required identifiers privately in a build copy. The working tree includes ignored content. [Distribution and security findings](REPOSITORY_UPLOAD_REPORT.md) explain why a plain clone is incomplete.

**Recommendation:** recover the original SDK builds first. Establish which scene and build implement the intended study before implementing or validating any scientific change. Use the [validation protocol](VALIDATION_PROTOCOL.md); do not infer missing procedures from a paper or another project.
