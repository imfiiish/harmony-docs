---
title: "Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/knock-share-pc-phones-overview
fileName: knock-share-pc-phones-overview
lang: en
section: "Guides and API references > Guides > Application Services > Share Kit > Tap to Transfer > Tap to Transfer Between a Phone and a PC/2-in-1 Device"
updated: "2026-12-02 11:49:28"
---
# Overview

#### Use Cases

Share Kit supports Tap to Transfer between a phone and a PC/2-in-1 device. The PC/2-in-1 device can sense screen touch and identify the touch action and position, implementing window-level interaction with the phone.

**Starting from 6.1.0(23), Tap to Transfer between phones and tablets is supported.**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/I9mF_vW8TKydIoalDBAprg/en-us_image_0000002800270588.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130506Z&HW-CC-Expire=31536000000&HW-CC-Sign=7212F255165443EA559077F1B121A8D2F3E2BF913BD316128CF1333C2E4CE091)

#### Service Process

- PC/2-in-1 device as the data receiver
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/xFCL5fwmQsGUMfcALG6KlA/en-us_image_0000002800110664.png?HW-CC-KV=V1&HW-CC-Date=20261205T130506Z&HW-CC-Expire=31536000000&HW-CC-Sign=679F452E87E158E43A5397322B2BE85B5B89B931352E0B01A6240159205FDBB1)
- PC/2-in-1 device as the data sender
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/2lKpYca-Qz2dQOjBz_mpQg/en-us_image_0000002828550557.png?HW-CC-KV=V1&HW-CC-Date=20261205T130506Z&HW-CC-Expire=31536000000&HW-CC-Sign=7E62A27F6FFC59F3EFCD1955428F3D203D554EFC0C96133740AAA6D876238893)

#### Restrictions on Two-Way Sharing

Starting from 6.0.0(20) Beta5, two-way sharing is not supported between a phone and a PC/2-in-1 device. The following mechanism is used:

- When a phone has shareable content in the foreground, the phone is preferentially used as the sender and the PC/2-in-1 device as the receiver, regardless of whether the PC/2-in-1 device has shareable content in the foreground.
- When a phone does not have shareable content in the foreground but the PC/2-in-1 device does, the PC/2-in-1 device is used as the sender and the phone as the receiver.
- When no shareable content is available in the foreground of both a phone and a PC/2-in-1 device, the no-content-sharing logic is applied.

For 6.0.0(20) Beta3 and earlier versions, if both a phone and a PC/2-in-1 device have shareable content in the foreground, two-way sharing is supported (a device can send and receive shared content at the same time).

#### Constraints

- Both the phone and PC/2-in-1 device must be signed in to the same HUAWEI ID to share content using Tap to Transfer.
- Only bar-type phones or foldable phones in bar mode can share content with PCs/2-in-1 devices using Tap to Transfer.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9/v3/MZjiSPcSTdqU9Cy4Qtkumw/en-us_image_0000002828670489.png?HW-CC-KV=V1&HW-CC-Date=20261205T130506Z&HW-CC-Expire=31536000000&HW-CC-Sign=C93406742421E243C92745A7BF34BFCB7582BA4BD698C0C489C467E0B0ED37CD)
- Constraints on screen touch interaction:
  - The top-down angle between the phone and the PC/2-in-1 device screen must be less than or equal to 5°.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/lycWNWpgTMKBwx6WM4IXoQ/en-us_image_0000002800270602.png?HW-CC-KV=V1&HW-CC-Date=20261205T130506Z&HW-CC-Expire=31536000000&HW-CC-Sign=3B26923DEA815235DC7C779F0ABDA74FC8EE75771F906C14B779AAEBF28301FF)
  - The side-view angle between the phone and the PC/2-in-1 device screen must be greater than 35°.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/AaDPBtWdQaqzZcAzVq-34g/en-us_image_0000002800110666.png?HW-CC-KV=V1&HW-CC-Date=20261205T130506Z&HW-CC-Expire=31536000000&HW-CC-Sign=EFECE377EAB7176875230B0DFC6B3A41CB19058F92766706B58A3EA9B86A510A)
  - The front-view angle between the phone and the PC/2-in-1 device screen must be less than or equal to 25°.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/tAhNtyPtQymWYSDF8fMeQg/en-us_image_0000002828550559.png?HW-CC-KV=V1&HW-CC-Date=20261205T130506Z&HW-CC-Expire=31536000000&HW-CC-Sign=46FE0A2E76802381CDA7AFC6CF4FB1A3906C1794A2AD2E82CECCBB06F33516C4)
  - The phone cannot extend beyond the PC/2-in-1 device screen.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0e/v3/yovjV-tpQa2i0ZXA-r8CJQ/en-us_image_0000002828670491.png?HW-CC-KV=V1&HW-CC-Date=20261205T130506Z&HW-CC-Expire=31536000000&HW-CC-Sign=22F023320BB618F6E55C7783D60A0190A315DCB248D0947EADB078FC9A98DF1E)
- Official phone cases are supported; overly thick cases are not compatible.

#### Environment Requirements

- Supported PC/2-in-1 device systems: [HarmonyOS 6.0.0 Beta1](https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/overview-600#section1836613212578) or later.
- Integrated development environment: [DevEco Studio 6.0.0 Beta1](https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/overview-600#section1836613212578) or later.

#### Sample Code

- When a PC/2-in-1 device functions as the sender, please refer to [Sending the Shared Data](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/knock-share-between-phones-content#sending-the-shared-data).
- When a PC/2-in-1 device functions as the receiver, please refer to [Sharing Content to a Specified In-app Page](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/knock-share-pc-phones-sandbox).
