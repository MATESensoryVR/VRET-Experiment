# Data dictionary

## Observed configuration and runtime values

No participant-level CSV, raw gaze file or project-specific export writer was identified in the supplied Unity source. This is not a schema for an earlier research dataset. An SDK can expose fields without the application persisting them.

| Name | Type and unit | Source and cadence | Frame, validity and missingness | Meaning |
|---|---|---|---|---|
| `eyeTracking` | Boolean switch, serialised 0/1 | PXR project resource and enabled scene, configuration | No spatial frame; require verified provider. Absence means unknown. | Tracking requested, not valid gaze. |
| `eyetrackingCalibration` | Boolean switch, 0/1 | PXR project resource, configuration | No frame; missing means unknown. | Calibration requested, not a result. |
| `hasFocus` | Boolean, unitless | `GazeFocusChanged` argument on focus transition | Object context, no spatial coordinates. Absent callback is not false. | Focus state change, not a sampled gaze or event duration. |
| `highlightColor` | Unity Color, RGBA | Highlight component, per object | Renderer property, not a coordinate. Requires assigned renderer. | Feedback setting only. |
| `animationTime` | Float, seconds | Highlight component, stored 0.1 in the enabled scene | No frame; positive for meaningful interpolation. No missing-value convention. | Colour smoothing parameter, not trial length. |
| `Time.deltaTime` | Float, seconds | Unity frame update | Application time, not a sensor timestamp. No study validity check. | Frame interval used by the colour interpolation. |
| `TobiiXR.FocusedObjects` | Collection of candidates | Read by other hand-eye sample scripts during interaction | Object references, not retained spatial data. No provider-validity log. | Example selection logic, not a gaze log or validated AOI. |

## Proposed fields only

These are recommendations, **not implemented columns**. Use explicit stream and clock identifiers. In the proposed CSV convention, blank means unavailable or inapplicable; zero is a value. A valid no-hit uses `NONE` for the hit object. A blank hit during loss is not a miss. IDs are strings, never names. SI units and coordinate conventions below must be verified before use. The [synthetic subset](../examples/synthetic_data/README.md) contains no human data.

| Proposed variable(s) | Type, unit and frame | Source / recording point | Validity, missingness and interpretation |
|---|---|---|---|
| Participant_ID, Session_ID | Opaque strings; no units or frame | Private registration, once per session, referenced by rows | Unique, approved linkage. Missing required ID invalidates a human session; no re-identification key here. |
| Trial_ID, Stimulus_ID, Condition_ID | Strings, no frame | Approved schedule at trial assignment and markers | Must map to the versioned trial catalogue. Blank only outside a trial. Distinguish exposure from assignment. |
| AOI_ID | String, scene registry | Per assigned hit or derived interval | Must resolve to the active geometry. Blank if unassigned, excluded or invalid; inspect validity and hit. |
| Timestamp | Int64, µs in declared clock | Each physical capture or marker, not every poll | Require a time base, monotonicity and a duplicate policy. Missing time invalidates timing. Retain the original value alongside any conversion. |
| Elapsed_Time | Float64, s since defined session start | Derived for timed rows | Compute after clock alignment; blank if mapping is unknown. |
| Frame_ID | Integer, render sequence | Each application read or presentation marker | May repeat across samples. Blank for unlinked sensor records. Not a capture ID. |
| Gaze_Origin_X, Gaze_Origin_Y, Gaze_Origin_Z | Float32, m, named eye or camera frame | Provider, per unique sample and eye stream | Finite and valid origin required. Missing components invalidate the ray. |
| Gaze_Direction_X, Gaze_Direction_Y, Gaze_Direction_Z | Float32, unit vector, same frame as origin | Provider, per sample and stream | Require valid finite direction and accepted norm. Blank on loss; zero vector is not gaze. |
| Gaze_Valid | Nullable Boolean, 1/0 | Source validity plus documented checks per ray | 1 valid, 0 invalid, blank unknown or non-sample. Preserve per-field flags separately. |
| Hit_Object | String, scene identifier | Intersection at valid capture | Registered nearest visible object or NONE. Blank if not tested. Object identity is not AOI identity. |
| Hit_Position_X, Hit_Position_Y, Hit_Position_Z | Float32, m, world frame | Each accepted intersection | Finite and on the surface; blank on miss or invalid ray. Not a 2D screen position. |
| Head_Position_X, Head_Position_Y, Head_Position_Z | Float32, m, tracking origin | Pose aligned to each capture | Require valid timed pose, orientation and transform metadata. Blank if alignment fails. |
| Event_Type | Enum, no units | Event source per transition or sample row | Require documented semantics such as onset, offset or sample. Blank is not an implicit event. |

Record left, right and combined streams separately; do not infer one from another. For an approved provider add per-eye pupil diameter (mm if confirmed), openness (document range), blink flags, pose orientation, device and host times, marker source, clock fit, loss reason and sequence IDs. Require field-specific validity and units. Do not equate eyelid openness with a blink state.

## Derived outcomes, not recorded here

Define exposure windows and classifier rules in advance. Keep event IDs and links to samples. Suggested definitions below require valid data and explicit rules for boundaries, tracking gaps and censoring.

| Quantity | Definition and units |
|---|---|
| Gaze position | Intersection of a valid ray with a declared surface, in that surface’s coordinates. Cannot be inferred from direction alone. |
| Fixation count | Number of distinct eligible classifier events assigned to an AOI in the interval. Do not count frames, samples or focus changes. |
| Fixation duration | Event end minus start in ms with an explicit interval convention. |
| Time to first fixation | First eligible onset minus verified stimulus onset, ms. No event is censored or missing, not zero. |
| First fixation duration | Duration of the first qualifying event, ms; undefined without a first event. |
| Total / average fixation duration | Sum of eligible clipped durations in ms; average divides that sum by the qualifying count and is undefined for zero events. |
| Visit count | Distinct AOI entries under a predefined exit, re-entry and gap policy. |
| Dwell time | Integrated eligible time assigned to the AOI in ms. State whether non-fixation periods count. Do not bridge loss by default. |
| Tracking loss | Count and duration of invalid or absent intervals against recorded opportunity. Report invalid samples separately from timestamp gaps. |

An observed zero requires adequate observable exposure, a valid record and a defined denominator. Otherwise retain uncertainty.
