# Eye-tracking implementation

## What runs in the inspected scripts

The Android loader reference resolves to PXR. The project resource requests eye tracking and calibration; the enabled scene also sets `eyeTracking: 1`. The historical APKs declare the PICO eye permission. Runtime access, actual provider identity, package implementation and calibration quality are unknown.

In the enabled example, four scene objects combine a BoxCollider with `Getting Started/Scripts/HighlightAtGaze.cs`. The script implements Tobii G2OM’s `IGazeFocusable`. A Boolean focus transition selects a highlight or original colour. `Update` interpolates the colour using `Time.deltaTime`. The transition and the frame loop are neither regular gaze samples nor logged fixation events. A separate mesh collider belongs to the plane. No one-to-one mapping from a focus target to a food AOI was established.

The hand-eye examples read `TobiiXR.FocusedObjects` and use Unity time for interaction memory. The XRI starter sample can fall back if eye tracking is unavailable. These are separate examples, not evidence that the enabled scene records rays, labels an AOI, detects a fixation or saves measurements. Inspect missing package components and determine the actual input source on hardware.

## Signal availability

| Quantity | Interface capability to check | Evidence in this application |
|---|---|---|
| Binocular and combined gaze | PICO documents combined gaze centre and direction in camera space. Tobii describes binocular sampling. | No retained ray stream or effective rate verified. A combined ray does not provide both eye rays. |
| Left/right gaze, pupil, openness | Check exact PICO SDK methods, supported firmware and provider. Ocumen Advanced signals expose selected per-eye quantities under licence. Blink state is not continuous openness. | No confirmed field values, units or per-eye validity log. |
| Device and host clocks | Some licensed signals have distinct capture-clock and synchronised host timestamps. | No observed capture timestamp series, clock calibration or frame mapping. |
| Quality and loss | Require separate validity and availability for each field. | No tested invalid-sample policy, dropout logging or fallback exclusion. |

See the [PICO legacy API](https://developer.picoxr.com/reference/unity/client-api/PXR_EyeTracking/), [PICO eye-tracking guide](https://developer.picoxr.com/document/pico-unity-pico-xr-guide/eye-tracking/) and [Tobii advanced signal reference](https://developer.tobii.com/xr/ocumen/ocumen-advanced-signals/unity/advanced-api/). These describe possible interfaces, not the contents of missing SDK packages. **Ocumen must be purchased and licensed separately**; there is no verified recorder or entitlement in this project.

## What a validated measurement would require

A ray comprises an origin and direction in a named frame. A point of regard requires a surface or a depth rule. For a future camera-local signal, align the pose to sample time, transform the origin as a point and the direction as a vector without translation. Verify handedness, scaling and normalisation before intersection. Record the transform version, layer mask, trigger policy, nearest visible hit, occluders and scene state. A physics hit need not be the same as a G2OM focus decision. No validated study-specific raycasting pipeline was located.

Keep sensor timestamps, receipt times, scene frames and onsets distinct. Repeated polls can return the same sample. Measure unique captures, valid fraction, inter-sample gaps and delayed writes separately. Never assign a fixation based solely on a ray hit, uninterrupted highlight or repeated sample. A specified classifier and reference events are required for derived metrics. See [dictionary](DATA_DICTIONARY.md) and [validation](VALIDATION_PROTOCOL.md).
