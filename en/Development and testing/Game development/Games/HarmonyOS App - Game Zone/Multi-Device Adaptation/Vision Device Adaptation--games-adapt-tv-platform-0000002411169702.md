---
title: "Vision Device Adaptation"
source: https://developer.huawei.com/consumer/en/doc/doccenter-games/games-adapt-tv-platform-0000002411169702
fileName: games-adapt-tv-platform-0000002411169702
lang: en
section: "Development and testing > Game development > Games > HarmonyOS App - Game Zone > Multi-Device Adaptation"
updated: "2026-11-17 12:20:02"
---
# Vision Device Adaptation

The next-generation HUAWEI Vision device shares the same platform and system capabilities with phones and tablets, making it an ultra-large phone or tablet. This further enhances the differentiated competitiveness of the Vision device in the "giant-screen phone" ecosystem.

|  |  |
| --- | --- |
|  |  |

#### Adding a Device Type

Add

tv

to the

deviceTypes

field in the

module.json5

file.

```
"deviceTypes": [
      "phone",
      "tablet",
      "2in1",
      "tv"
],
```

#### Differentiation

Compared with phones and tablets, Huawei Vision has the following differences:

#### Ads Kit

If your game integrates [Ads Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ads-kit-guide), Huawei Vision does not support obtaining ad revenue through ad content in the game.

#### Third-Party Sign-in

If your game integrates third-party accounts, Huawei Vision does not support WeChat/QQ client authorization for sign-in. You are advised to scan the QR code for sign-in instead.

#### Dark Mode

Only the dark mode is supported, and the default style of ArkUI components on Huawei Vision is different.

If **fontColor** is not explicitly specified for **TextInput**, the default value is **#E5000000** on phones/tablets and **#E6FFFFFF** on Huawei Vision.

#### UI

The aspect ratio of Huawei Vision is 16:9. You need to ensure that the game UI is adapted to this aspect ratio.

#### Link Opening Mode

Links cannot be opened using a browser.

#### FAQs

#### Can I use the same release certificate for my phone and Huawei Vision?

Sure.

Different devices that support the same game must use the same release certificate. For details about how to request a release certificate, please refer to [Requesting a Release Certificate](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-cert-0000002283336729).

#### Should I submit a new package for Huawei Vision, or place it in the same package as the released HarmonyOS game?

Either is fine.

You can export a separate game package for Huawei Vision for review and release, or place the supported devices in the same game package for review and release.

When submitting a game for review and release, ensure that the supported devices are consistent with the enumerated values of **deviceTypes** in the game package.
