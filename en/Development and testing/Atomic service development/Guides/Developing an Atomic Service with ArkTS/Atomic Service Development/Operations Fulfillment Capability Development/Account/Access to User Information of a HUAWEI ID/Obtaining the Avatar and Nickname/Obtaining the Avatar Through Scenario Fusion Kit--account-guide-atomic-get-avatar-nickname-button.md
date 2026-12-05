---
title: "Obtaining the Avatar Through Scenario Fusion Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-guide-atomic-get-avatar-nickname-button
fileName: account-guide-atomic-get-avatar-nickname-button
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ArkTS > Atomic Service Development > Operations Fulfillment Capability Development > Account > Access to User Information of a HUAWEI ID > Obtaining the Avatar and Nickname"
updated: "2026-11-19 02:50:34"
---
# Obtaining the Avatar Through Scenario Fusion Kit

#### Use Cases

If an atomic service requires a user's avatar, it can call the avatar selection button provided by Scenario Fusion Kit to bring up the avatar selection screen of Account Kit, on which the user can choose to use the HUAWEI ID avatar or another picture.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/JQvsfbHiT5CvnFZhSL0F2g/en-us_image_0000002816146931.png?HW-CC-KV=V1&HW-CC-Date=20261205T130653Z&HW-CC-Expire=31536000000&HW-CC-Sign=52E0B4E8B2CA7FEB03DF4EC02CF15A1A769928156D6029A50EC55463EEDE51F4)

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/-SmuJQ7AQviFL4y50rLaXw/en-us_image_0000002787187406.png?HW-CC-KV=V1&HW-CC-Date=20261205T130653Z&HW-CC-Expire=31536000000&HW-CC-Sign=F4EBD0BFBE4627FB5F63E4C631F06D133BC2C2040DBA25E322817722C298B410)

Process description:

1. An atomic service calls the **Button** component of Scenario Fusion Kit and selects the **CHOOSE_AVATAR** mode.
2. A user taps the button to access the avatar selection screen.
3. The user can set an avatar by using the HUAWEI ID avatar, selecting one from the gallery, or taking a photo. After the user selects one of the three methods, Account Kit returns the avatar URI to the button. Then, the atomic service refreshes the button and displays the avatar.
  If a user updates the HUAWEI ID avatar, the original avatar link will become invalid immediately. To ensure that the avatar can be properly displayed, it is advised to download and save the avatar before using it. This prevents service processes from being affected due to invalid avatar links.

#### Prerequisites

Before coding, make sure that you have [configured signing information and added a fingerprint](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-atomic-sign-fingerprints) and also [set the client ID](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-atomic-client-id). No scopes need to be requested for this scenario.

#### Development Procedure

Complete your development by referring to [Avatar Selection Button](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scenario-fusion-button-chooseavatar) in the Scenario Fusion Kit development guide.
