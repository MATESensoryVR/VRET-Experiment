# Restore, open and build

## 1. Choose the correct source

The original project and a separate pre-edit snapshot are preserved. The prepared working tree already contains the baseline scenes, vendor samples and models. A **Git clone alone is incomplete**: it omits licensed or unreviewed content, machine state and the two external SDKs. Do not start Unity until the checks below pass. Never import an incomplete scene and save over the original.

Use Git, Git LFS and Python 3.10 or later. Clone the public baseline and enter its root:

```sh
git clone https://github.com/MATESensoryVR/VRET-Experiment.git
cd VRET-Experiment
```

If you already have the repository, start here from its root:

```sh
git lfs install --local
git lfs ls-files
python3 tools/check_source.py
```

In a clone with an authorised origin, run `git lfs pull` before checking if pointers have not hydrated. The default check verifies the 130 source files intended for Git. It reports absent SDKs separately. A pointer is not a texture.

## 2. Restore authorised assets before opening Unity

Run `python3 tools/check_source.py --full`. If the licensed files are absent, obtain the exact authorised source with its original metadata from the institution. Inspect the inventory and script first. Close the Editor. Only if entitled to use every held item, replace the example path with the donor Unity root:

```sh
python3 tools/check_source.py --restore-from "/path/to/authorised-project" --authorised
python3 tools/check_source.py --full
```

The tool checks all proposed copies against the inventory before writing. It refuses to overwrite a differing file, follows no project symlinks and does not restore account configuration, SDKs or credentials. Allow space for approximately 2.32 GB of restored assets plus the Editor's generated caches. It expects exactly 2,754 non-account baseline files, not a byte-for-byte reconstruction of private settings. Avoid reimporting stock samples as a substitute: the enabled scene is modified. Do not commit the restored directories.

## 3. Recover both external packages

Obtain the original package roots and verify version, source, allowed users and checksums from the project custodian. Check each `package.json`, not just its directory name. Copy approved dependencies privately to these exact locations, without a nested extra directory:

| Project-relative descriptor | Expected package name |
|---|---|
| `LocalSDKs/PICO Unity Integration SDK_250/package.json` | `com.unity.xr.picoxr` |
| `LocalSDKs/TobiiXRSDK_3.0.1.179/package.json` | `com.tobii.xr.sdk` |

Both paths in manifest and lock are relative to `Packages/`, using `file:../LocalSDKs/…`. See [Unity local dependencies](https://docs.unity3d.com/2022.3/Documentation/Manual/upm-localpath.html). Neither package was resolved at inspection. Do not remove a dependency or substitute the newest version. **Tobii Ocumen requires separate purchase and licensing** and is not one of these two local paths. Never put licence keys in the project.

Run `python3 tools/check_source.py --full --sdk`. Exit 1 means a baseline or integrity problem. Exit 2 means required SDK descriptors are absent. Exit 0 verifies only the requested checks, not compilation. Run `git status --short` to confirm no unexpected tracked changes.

## 4. Open a disposable, fully restored copy

1. Obtain approval for the exact **2022.3.10f1** Editor and its Android Build Support, SDK, NDK and OpenJDK modules. The installed 6000.6.12f1 is not a substitute. Keep old software in a controlled environment and check institutional security requirements.
2. Open the root with Assets, Packages and ProjectSettings. Cancel migration or package-upgrade offers. Check Console and Package Manager, compare the lock, inspect missing scripts, confirm URP shaders and validate all PXR/Tobii bindings. Resolve licence prompts through the authorised account holder.
3. Inspect the enabled scene at `Assets/Samples/Tobii XR SDK/3.0.1/Getting Started/Example_GettingStarted.unity`. Check its food prefabs, four focus targets, rig and camera. Play mode is a visual and dependency test only. Do not change the enabled scene or save overrides.
4. Provision approved application identifiers and signing through the private build process where required. The source copy contains no usable platform app ID. Keep build-specific settings, developer account files and regenerated credentials out of the index. Do not deploy unsigned or unidentified historical builds.

## 5. Android bench build for PICO Neo3 Pro Eye

In the disposable copy select Android. Verify the PXR loader, XR initialisation, PXR manager binding, eye-tracking and calibration selection, ARM64, IL2CPP, minimum API 29, automatic target resolution and existing URP quality settings. Leave Android on PXR; desktop OpenXR is not the Android loader. Confirm device firmware and supported target SDK before attempting installation. Record the resolved API, graphics backend and exact package versions.

Build into ignored `Builds/`. Check the merged manifest for `com.picovr.permission.EYE_TRACKING`, other permissions, identifier and ABI. Keep signing and build artefacts private. Confirm a dedicated device and no conflict with installed research apps before deploying. Run the [bench validation](VALIDATION_PROTOCOL.md) without participant data; check calibration, eye input source and behaviour on denial. Archive a private build hash and test log. No current build was performed here.
