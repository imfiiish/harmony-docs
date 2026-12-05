---
title: "Configuring a Callback Address"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/gameservice-address
fileName: gameservice-address
lang: en
section: "Guides and API references > Guides > Application Services > Game Service Kit > Appendixes"
updated: "2026-12-02 11:48:28"
---
# Configuring a Callback Address

To receive event notifications from the Huawei game server when a key event occurs, configure the callback address of your server in AppGallery Connect. For details about the notification sending API, such as its prototype, please refer to [Account Disassociation Notification](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-unbindplayer-notification). The key event and its corresponding processing logic are described in the following table.

| Key Event | Processing Logic to Be Implemented by the Game |
| --- | --- |
| A user deletes their HUAWEI ID. | Clear the account data. |

To configure the callback address of your server in AppGallery Connect, perform the following steps:

1. Sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html), click **Development and services**, and select the target project and game.
2. Choose **Build** > **Game Service** from the navigation pane on the left, and set **Account Scheme Access Callback Address Configuration** to your server address. The callback address must support HTTPS and have a valid commercial certificate. This address is used by the Huawei game server to send event notifications when key events occur.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/Vdrl9s8BRv27sUxOzi-Pxg/en-us_image_0000002800110382.png?HW-CC-KV=V1&HW-CC-Date=20261205T130458Z&HW-CC-Expire=31536000000&HW-CC-Sign=FC4E5C21EF506F69CD6751F93BB6DC1C38722EF828BD71739395C2DFBFB70B69)
