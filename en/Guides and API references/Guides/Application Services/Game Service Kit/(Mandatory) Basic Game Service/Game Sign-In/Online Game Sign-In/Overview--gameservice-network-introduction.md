---
title: "Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/gameservice-network-introduction
fileName: gameservice-network-introduction
lang: en
section: "Guides and API references > Guides > Application Services > Game Service Kit > (Mandatory) Basic Game Service > Game Sign-In > Online Game Sign-In"
updated: "2026-12-02 11:49:38"
---
# Overview

An online game is a game that requires Internet connection.

After integrating the basic game service, an online game allows users to sign in with a HUAWEI ID or an official game account on the multi-provider sign-in panel.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/OgZsj7mvRdWydmpE5dC0VA/en-us_image_0000002828550257.png?HW-CC-KV=V1&HW-CC-Date=20261205T130458Z&HW-CC-Expire=31536000000&HW-CC-Sign=23D8073D2FD051E6516B9CCFA805F636D634DCEC4ECE6F4D80C5A6B7B0A3C50D)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/fBGhBeXdQ1uLN9feVRMuJQ/en-us_image_0000002828670187.png?HW-CC-KV=V1&HW-CC-Date=20261205T130458Z&HW-CC-Expire=31536000000&HW-CC-Sign=946889657A170DF14CFFAC32842A93B473E73A64FD3F30394CAE161C898181D6)

#### Use Cases

#### Sign-In with a HUAWEI ID

An online game must integrate HUAWEI ID sign-in.

After the integration, Huawei's platform assigns a player's **playerId**/**openId** on HarmonyOS 4 or earlier to their **gamePlayerId** on HarmonyOS 5.0 or later, enabling interoperability for account assets (such as the role, server information, and game progress information) across versions. This will not cause any changes to the HUAWEI IDs, your server, or database.

For HUAWEI IDs, the basic game service provides identity verification and anti-addiction for minors, and IAP Kit provides payment compliance control (for example, payment limits for minors).

#### Sign-In with an Official Game Account

If your game has an official package and its own official account system, it must support sign-in based on the official game account. In addition, the game needs to implement interoperability for account assets between the official game package and the game package for HarmonyOS 5.0 and later.

You need to implement identity verification, anti-addiction for minors, and payment compliance control yourself for the official game account.

When users sign in with the official game account, devices running HarmonyOS 5.0 or later have an additional requirement: the device's basic game service will perform identity verification and anti-addiction for minors based on the HUAWEI ID signed in on the device. Even so, you still need to implement identity verification, anti-addiction for minors, and payment compliance control for sign-in based on the official game account.

#### Account Relationship Overview

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/aPfibDu8QtCjwyRyE-c5hA/en-us_image_0000002800270296.png?HW-CC-KV=V1&HW-CC-Date=20261205T130458Z&HW-CC-Expire=31536000000&HW-CC-Sign=17E527049E5A32B2313754E227C40654E83FF0CDA2BAF4D7914BFA22D4111FBA)

#### User Experience of Online Games

This section describes the game sign-in experience.

#### First Sign-In

When a user launches the game for the first time, the multi-provider sign-in panel is displayed.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/xojXc_zcSFy7AkdksVRNTA/en-us_image_0000002828670187.png?HW-CC-KV=V1&HW-CC-Date=20261205T130458Z&HW-CC-Expire=31536000000&HW-CC-Sign=882CE347529BF0F5EFA134AB30138C55135DE99D523FCEE1375A70A53292E36D)

- Tap **Sign in with Let's play account**. The official game account sign-in page is displayed. The user enters the game after correctly entering their account information.
- Tap **Sign in with HUAWEI ID**. The user signs in to the game with their HUAWEI ID, and a welcome banner is displayed on the top.

#### Subsequent Sign-Ins

On subsequent launches, the game automatically uses the sign-in account from the user's previous session. For details about scenarios such as account switch and re-sign-in, please refer to [In-Game Account Switch](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/gameservice-gameplayer-official#performing-an-in-game-account-switch).
