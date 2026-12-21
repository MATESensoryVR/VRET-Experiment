# Hardware, access and licensing

## Target configuration

Use a **PICO Neo3 Pro Eye** with integrated Tobii eye tracking, compatible controllers if the selected scene uses them, adequate fit and a dedicated, authorised development unit. Check the exact model and runtime, battery, storage and lens condition. Record firmware and selected tracking mode without sharing serial numbers. A non-eye edition is not a substitute. See the [PICO specifications](https://business.picoxr.com/us/products/neo3-pro-eye/specs) and [Tobii integration notes](https://www.tobii.com/products/integration/xr-headsets/device-integrations/pico-neo-3-pro-eye).

Tobii lists **60/90 Hz** binocular sampling modes. Neither number is an observed logging rate. Identify the mode on the device; measure unique sample intervals, missing periods and exported rows independently of display refresh, render rate and application polling. No effective frequency is established for this project.

The intended route is an Android build running on the headset using PXR. The saved desktop Standalone profile uses OpenXR with eye gaze interaction disabled. PC streaming, desktop tracking and cross-platform equivalence have not been verified. A desktop preview cannot supply a hardware validation result.

## Software and access

Use the exact Editor and Android modules in the [installation guide](INSTALLATION_GUIDE.md). Recover the PICO Integration and Tobii XR packages from approved sources. The saved project requests tracking and calibration. Verify eye-tracking permission in the built manifest and runtime, and use the built-in headset calibration for each wearer. Confirm independent target accuracy after fitting, refitting or resuming; there is no validated acceptance rule in the supplied scene.

**Tobii Ocumen must be purchased and licensed separately.** It is not included with this repository. A Tobii XR SDK directory or headset purchase is not proof of Ocumen access. Contact the authorised supplier for purchase and obtain the appropriate institutional terms before using advanced signals or recording. Confirm the use, storage and analysis rights applicable to the actual SDK and protocol. Keep all licences and activation material outside version control. The ordinary interaction example must not be presented as an Ocumen recorder. See [Ocumen overview](https://developer.tobii.com/xr/ocumen/overview/), [advanced API access](https://developer.tobii.com/xr/ocumen/ocumen-advanced-signals/unity/advanced-api/) and [Tobii development terms](https://developer.tobii.com/vr/sdla/).

The [Tobii Neo3 setup guide](https://developer.tobii.com/xr/ocumen/hardware-setup/pico-neo-3-pro-eye/) describes a potential sleep/resume issue. Test this separately before any research use. If valid gaze does not resume, stop the test and document the failure. Do not silently disable tracking, substitute head orientation or alter the protocol.
