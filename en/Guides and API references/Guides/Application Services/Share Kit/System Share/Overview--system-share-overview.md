---
title: "Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/system-share-overview
fileName: system-share-overview
lang: en
section: "Guides and API references > Guides > Application Services > Share Kit > System Share"
updated: "2026-12-02 11:48:36"
---
# Overview

#### Use Cases

The sharing panel is displayed in modal mode on a phone, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/VIowWxdDTcqxJMV4ZArjsA/en-us_image_0000002828550545.png?HW-CC-KV=V1&HW-CC-Date=20261205T130506Z&HW-CC-Expire=31536000000&HW-CC-Sign=A481AAE61493DF3E0CA7B1CA12AAE7DD8FBFCB0C5EE6B5A52C6EF407FCB86351)

The sharing panel is displayed in a pop-up window on a 2-in-1 device, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/9LX_34Y2RMWkDyeX_ZN8yA/en-us_image_0000002828670477.png?HW-CC-KV=V1&HW-CC-Date=20261205T130506Z&HW-CC-Expire=31536000000&HW-CC-Sign=7E928673A32323E373F1A1151350E699256D1BB966FEFEA2EC5FD4D754556B2C)

1. The host app can share a piece of text, a file, or a memo to other apps.
2. The host app can also share multiple items, such as texts and images, to other apps.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/ywNie0JBROKmQoZzmKq4EQ/en-us_image_0000002800270590.png?HW-CC-KV=V1&HW-CC-Date=20261205T130506Z&HW-CC-Expire=31536000000&HW-CC-Sign=D47DC14E52A0453B2C9C78EC2324E7DFB40B572E64B84107B355A7467D0297B2)

The process is as follows:

1. The host app constructs the data to be shared and **ShareController**, and registers the sharing panel status listener. The listener registration is optional.
2. The host app starts the sharing panel.
3. The user selects a target device or app.
4. The target app processes the shared data and closes the sharing panel.

#### Design Specifications

When integrating your host app with Share Kit, you need to choose proper display modes for different types of shared content. For details, please refer to [Sharing Design Guide](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/share-0000001957076313).
