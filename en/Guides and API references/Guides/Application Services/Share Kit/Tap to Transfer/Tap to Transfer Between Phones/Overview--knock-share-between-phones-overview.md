---
title: "Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/knock-share-between-phones-overview
fileName: knock-share-between-phones-overview
lang: en
section: "Guides and API references > Guides > Application Services > Share Kit > Tap to Transfer > Tap to Transfer Between Phones"
updated: "2026-12-02 11:49:27"
---
# Overview

Share Kit provides the Tap to Transfer feature, allowing users to initiate cross-device sharing simply by tapping the tops of the sending and receiving devices together. This feature enables image transfer, Wi-Fi sharing, and more.

#### Use Cases

- A host app displays a page with a shareable item, for example, when a user opens or selects a file, a memo, a contact's details, or a personal hotspot/Wi-Fi.
- A host app displays a page with multiple shareable items, for example, when a user selects multiple images.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/PoQVUbMNQDyKB_GZnUhfGQ/en-us_image_0000002828670475.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130506Z&HW-CC-Expire=31536000000&HW-CC-Sign=E002711ACD0D89436E43D00D9EDAB46C698C346BA4E47D4CE7D22425C8C86B55)

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/CCal7tAQRiGfd-b2rM7yeA/en-us_image_0000002828670481.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130506Z&HW-CC-Expire=31536000000&HW-CC-Sign=58B25CCD2AD0FA3E9D6CAF0451390043D3AD3D90B7E6AEB34F19A91D8A0D27AD)

The process is as follows:

1. The host app registers a Tap to Transfer event listener and is tapped against a screen-on, unlocked target device.
2. The host app detects the target device, calls the Tap to Transfer event callback, constructs the data to be shared in the callback event, and sends the data.
3. The target device receives and processes the shared data.
4. The host app unregisters the Tap to Transfer event listener.

#### Constraints

To initiate the Tap to Transfer function from a mobile app, both devices must be **unlocked with the screen on**, and have the Huawei Share service enabled (enabled by default). A gentle tap at the tops of the devices will trigger the sharing process. If a user has manually disabled Huawei Share, the user will receive a system notification when a Tap to Transfer event is triggered, asking them to enable Huawei Share.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/6rcMycqmRCWA_X4P9gy8yA/en-us_image_0000002800270594.png?HW-CC-KV=V1&HW-CC-Date=20261205T130506Z&HW-CC-Expire=31536000000&HW-CC-Sign=E2E97515860C0EF82D61EEC9E997CA3D3FAB273678DA6774D2903209BC49EC65)

Processing mechanism of Share Kit:

- If either device does not support the Tap to Transfer function, there will be no response when the tops of two devices are tapped together.
- Share Kit does not send sharing results to host apps. Instead, Share Kit notifies the users who initiate sharing of the sharing result (accepted or rejected) through system notifications.

#### Environment Requirements

- Supported phone systems: HarmonyOS NEXT Release or later. You can use [canIUse](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-syscap#caniuse) to check whether a system capability is supported.
  ```
  if (canIUse('SystemCapability.Collaboration.HarmonyShare')) {
    // Support the Tap to Transfer capability.
  }
  ```
- Integrated development environment: DevEco Studio NEXT Beta1 or later.
