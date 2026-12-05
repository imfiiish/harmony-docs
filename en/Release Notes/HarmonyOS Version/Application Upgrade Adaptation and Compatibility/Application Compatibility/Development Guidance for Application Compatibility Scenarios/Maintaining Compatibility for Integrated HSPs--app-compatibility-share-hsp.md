---
title: "Maintaining Compatibility for Integrated HSPs"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/app-compatibility-share-hsp
fileName: app-compatibility-share-hsp
lang: en
section: "Release Notes > HarmonyOS Version > Application Upgrade Adaptation and Compatibility > Application Compatibility > Development Guidance for Application Compatibility Scenarios"
updated: "2026-09-14 03:12:16"
---
# Maintaining Compatibility for Integrated HSPs

During application development, some large-scale development teams may provide integrated HSPs for application integration. Compatibility issues can also arise between the application HAP and the integrated HSP due to differences in their configured SDK version attribute fields.

For integrated HSP development, it is recommended that you use the latest released SDK version for compilation. By implementing API compatibility checks, you should set the minimum supported SDK version (**compatibleSdkVersion**) as low as possible to maximize the range of applications that can integrate your HSP. Be aware that this may require adding numerous API compatibility checks, so you should configure this value based on the actual API version distribution across existing devices.

- SDK version for compilation (compileSdkVersion): compileSdkVersion configured in the application HAP and the integrated HSP can differ. You must implement API compatibility checks for any APIs with a "since" version higher than the configured compatibleSdkVersion.
- Target SDK version (targetSdkVersion): targetSdkVersion configured in the application HAP and the integrated HSP can differ. The specific API behavior at runtime is determined by targetSdkVersion configured in each package.
- Minimum SDK version (compatibleSdkVersion): The application HAP's compatibleSdkVersion should be greater than or equal to the integrated HSP's. Otherwise, if the application's compatibleSdkVersion is earlier than the HSP's, the application may still be distributed to a device that meets the HSP's minimum version requirement. However, in this case, the integrated HSP may malfunction at runtime due to version incompatibility between the application and the HSP.

Beyond these SDK version specifications, additional packaging rules apply when multiple HAPs/HSPs are bundled into an app package. For details, see [APP Packing Command](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/packing-tool#app-packing-command).
