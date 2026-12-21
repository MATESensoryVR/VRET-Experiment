# Troubleshooting the preserved baseline

| Symptom | Safe next step |
|---|---|
| Editor offers migration | Cancel. Target 2022.3.10f1 with matching Android modules in a separate working copy. Do not upgrade or resave the baseline. |
| Missing build scene or pink materials | Close Unity. Check the [inventory](SOURCE_INVENTORY.tsv), LFS status and authorised restoration. Restore exact metadata, samples, pipeline and lighting assets before reopening. Do not generate replacement GUIDs. |
| Package Manager reports an absent local package | Check the two descriptor paths in the [installation guide](INSTALLATION_GUIDE.md). Verify identifiers, package root and exact approved versions. Do not publish SDK archives, keys or developer paths. |
| Source check exits 1 | Check for pointers with `git lfs ls-files` and verify `git lfs fsck`. Compare local edits with the preserved source. Do not overwrite work or weaken the inventory to obtain a pass. Exit 2 with `--sdk` means missing descriptors. |
| Android opens an example | Expected. Getting Started is the only enabled scene. A scene called VR + ET is not evidence of a complete experiment. Establish the intended build with the study lead. |
| No eye data or unexpected highlighting | Check exact headset model, calibration, runtime permission, PXR loader, rig bindings, input source and fallback modes. Confirm whether the selected API needs separate Ocumen access. Colour feedback is not a sample export. |
| Tracking fails after sleep | Stop that test. Record the interruption and investigate firmware/SDK recovery on a bench unit. Recheck calibration and data continuity; do not merge sessions silently. |
| No CSV or fixation file | No verified study writer or classifier was found. Do not infer metrics from highlight transitions, polling rate or frame counts. |
| LFS pull fails or upload is blocked | Verify the origin is `https://github.com/MATESensoryVR/VRET-Experiment.git`, then check access rights, bandwidth and stored objects. Never bypass safeguards, force-push or add a binary as text. |
| A credential or participant file appears | Stop before any push. Keep evidence private. Notify the responsible custodian, revoke any exposed key through the owner and resolve any history exposure before proceeding. Never paste secrets into a ticket. |

For a support request use synthetic input, a minimal error description and version numbers. Remove usernames, paths, identifiers, private logs, screenshots and licence details. If a rights-held file is missing, obtain it from its authorised source rather than another repository.
