---
title: "Enabling Grab & Drop on a Device"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/gestures-share-open
fileName: gestures-share-open
lang: en
section: "Guides and API references > Guides > Application Services > Share Kit > Grab & Drop"
updated: "2026-12-02 11:48:48"
---
# Enabling Grab & Drop on a Device

To use the Grab & drop feature, enable it first.

Enabling path: **Settings** > **System** > **Shortcuts & gestures** > **Grab & drop**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/gSnPdp9QRTKNe3K9eqR8EQ/en-us_image_0000002828550561.png?HW-CC-KV=V1&HW-CC-Date=20261205T130506Z&HW-CC-Expire=31536000000&HW-CC-Sign=C477382E8744FC5461E24B9B7861E087E100CC9EE624D5939FDBD3C1D98021F2)

#### Association Between "Grab & Drop" and Grabshot

"Grab & drop" and grabshot are triggered by the same gesture. Their impact on each other is as follows.

| Grab & Drop Enabled | Grab & Drop Disabled |
| --- | --- |
| Grabshot enabled: Original images are transferred in gallery scenarios. Screenshots are transferred in other scenarios. Grabshot disabled: Original images are transferred in gallery scenarios. No screenshot is captured or transferred in other scenarios. | Grabshot enabled: Screenshots are only captured, but not transferred. Grabshot disabled: No screenshot is captured or transferred. |

When both features are enabled and the current app has registered the Grab & drop event, clenching the fist will trigger both features. Under the image transferred using Grab & drop, there is the **Save screenshot to this device** option (deselected initially by default).

The user can manually select the option to save the screenshot locally, and the system will record the choice as the default setting for the next operation. If the user chooses to save the screenshot, the screenshot will be saved to the gallery while being transferred.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9/v3/mKyH22wKRx6Tlay9jMoLbQ/en-us_image_0000002828670493.png?HW-CC-KV=V1&HW-CC-Date=20261205T130506Z&HW-CC-Expire=31536000000&HW-CC-Sign=78D7BB9168F1EF6C767E30470FC38ED18945D59E79331AE2441BB5FB8BB42FC6)
