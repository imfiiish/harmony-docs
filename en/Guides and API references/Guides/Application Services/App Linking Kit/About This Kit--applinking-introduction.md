---
title: "About This Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/applinking-introduction
fileName: applinking-introduction
lang: en
section: "Guides and API references > Guides > Application Services > App Linking Kit"
updated: "2026-12-02 11:48:08"
---
# About This Kit

App Linking Kit provides a range of enhanced linking features.

- App Linking Kit supports [starting an app with the app link capability](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-linking-startupapp) to implement cross-app redirection. If the target app is installed, it will be started to display the intended content. If the app is not installed, the corresponding web page content will be displayed in the system browser.
  In addition, App Linking Kit offers competitive features such as direct access to AppGallery and deferred link, significantly enhancing App Linking capabilities, improving the link redirection experience, and boosting the link conversion rate.
  - [Redirecting to an app download page through direct access to AppGallery](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/applinking-direct-to-ag): If an app is not installed, App Linking opens the web page corresponding to the link through the system browser by default. However, with the capability of direct access to AppGallery, users are redirected straight to AppGallery when the app is not installed. This removes the need for intermediate steps, making the redirection experience smoother.
  - [Redirecting to an app details page using the deferred link capability](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/applinking-deferredlink): When a user taps an app promotion link but the app is not yet installed, the system automatically caches the tapping information for 10 minutes. After the user installs and launches the app, the tapping parameters can still be obtained, avoiding conversion loss and enhancing user experience.
- App Linking Kit supports [redirecting to an app in a specified way using the cross-platform link capability](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/applinking-cross-platform). When a user taps a cross-platform link in the HarmonyOS system, the deep link is opened by the system browser by default. However, with the cross-platform link capability, users can be redirected to a HarmonyOS preview page, an app details page on AppGallery, a custom URL, a deep link, or another designated page.

#### Use Cases

- App Linking applies to scenarios such as [scan-to-access](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scan-directservice), social sharing, inactive user engagement, and advertising.
- App Linking applies to scenarios with high security requirements. It helps prevent app spoofing.
- App Linking applies to apps that aim to provide ultimate user experience. Users can directly access the content regardless of whether the target app is installed.

#### Constraints

#### Supported Devices

| Capability | Supported Device |
| --- | --- |
| App link | Phones, tablets, PCs/2-in-1 devices, and TVs |
| Direct access to AppGallery | Phones, tablets, and PCs/2-in-1 devices |
| Deferred link | Phones, tablets, and PCs/2-in-1 devices |
| Cross-platform link | Phones, tablets, and PCs/2-in-1 devices |

#### Supported Countries/Regions

Currently, this kit is available only in the Chinese mainland.

#### Supported Signing Modes

Currently, only [manual signing](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-signing-manual) is supported.

#### Emulator Support

This kit is supported on the Emulator.

There are some general differences between the Emulator and real devices. For details, please refer to [Differences Between the Emulator and the Real Device](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-emulator-specification).
