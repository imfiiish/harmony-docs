---
title: "Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-profile-overview-0000002283260125
fileName: agc-help-profile-overview-0000002283260125
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Managing Profiles"
updated: "2025-12-15 08:20:07"
---
# Overview

A profile is in .p7b format and includes the HarmonyOS app or atomic service package name, digital certificate information, certificate permissions that can be requested by the HarmonyOS app or atomic service, and the list of devices that allow app or atomic service debugging (if the HarmonyOS app or atomic service is of the release type, the device list is empty). Each HarmonyOS app or atomic service package must contain a profile.

You can use different types of profiles based on business and scenario requirements.

| Profile Type | Application Scenario |
| --- | --- |
| [Debug profile](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-debug-profile-0000002248181278) | Used for debugging an app or atomic service. In the debugging phase, you need to configure a debug profile to perform manual signing. |
| [Release profile](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-profile-0000002248341090) | Used for releasing an app or atomic service. In the release phase, you need to perform manual signing using a release profile before compiling and building the package for release. |
| [In-house release profile](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-inhouse-profile-0000002283340021) | Used for releasing an in-house app. When releasing an in-house app, you need to perform manual signing using an in-house release profile before compiling and building the package for release. |
