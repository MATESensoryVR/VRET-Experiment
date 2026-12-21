# Experimental procedure: current evidence and study requirements

**Status: demonstration only.** This project is not a verified executable copy of a human study. The following distinguishes observed scene configuration from an approval checklist. It does not set new durations, modify a condition or prescribe a participant session.

## What can be reconstructed

Android initialisation is configured to request PXR. The sole enabled scene is a modified Tobii Getting Started scene with a plane, lighting, headset rig, camera, four focusable boxes and three referenced food prefabs. The focus callback changes a renderer's target colour. It does not register a trial. The food models are not confirmed as the four gaze targets. An architectural environment, menu scenes and additional bakery assets are present but not enabled as separate build scenes.

The project requests eye tracking and calibration. The files do not establish which SDK build actually ran, whether permission was granted, calibration succeeded, objects were visible throughout or the example scene was used in any participant experiment. A text search and scene reference check did not establish a sustainability-label presentation sequence.

## Before planning a study

| Stage | What is missing or needs independent confirmation |
|---|---|
| Registration and instructions | Approved protocol, consent route, inclusion criteria, private participant/session key and exact instructions. No registration form or eligibility workflow was identified. |
| Fitting and calibration | Device, firmware, fit and correction, authorised calibration method, held-out target check, failure, repeat and stopping rules. Do not assume the checkbox is a calibration outcome. |
| Stimuli and conditions | Approved stimulus catalogue, source hashes, geometry, lighting, assignment, visible surfaces, control conditions and exposure opportunity. Food props are not a trial schedule. |
| Trial order | Specify the actual order algorithm, random seed or counterbalancing schedule, repeats, interruptions and resume policy. No study randomiser was found. |
| Timing | Define intended duration, inter-stimulus interval, onset and offset observations, frame boundaries and acceptable error. None was established. The 0.1 colour interpolation parameter is not exposure time. |
| AOIs | Register semantic IDs, collider boundaries, reference frame, visibility, occlusion, overlap and version. Validate independently before interpreting food or label differences. |
| Acquisition | Identify the authorised provider, sample clock and validity flags, marker schema and dropout policy. Do not allow controller, head or simulated gaze to masquerade as eye input. |
| Completion | Verify private storage, session close, row counts, missingness and hashes. No tested study export or recovery mechanism was found. |

## Condition for use

Obtain protocol and data-governance approval, confirm the required SDK and analytical licences, recover or independently verify the intended scene, and pass the [validation plan](VALIDATION_PROTOCOL.md) before recruitment. Preserve the baseline; make approved changes on a separate development branch. Do not infer trial timing or sample-to-participant links from a separate analysis file.
