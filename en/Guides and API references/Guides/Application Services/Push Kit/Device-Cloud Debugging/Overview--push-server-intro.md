---
title: "Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/push-server-intro
fileName: push-server-intro
lang: en
section: "Guides and API references > Guides > Application Services > Push Kit > Device-Cloud Debugging"
updated: "2026-12-02 11:48:35"
---
# Overview

The [Pushing Scenario-Specific Messages](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/push-scenes-send) section describes all push scenarios of Push Kit. The development of each scenario can be roughly divided into two major steps:

1. Obtain a push token and complete push scenario ArkTS code development for the device side.
2. Send a request to the Push Kit server to send a scenario-specific message.

This section provides more detailed server-side (also referred to as "cloud-side") development content based on the major steps, so you can better conduct device-cloud debugging after device-side development. Before performing operations in this section, ensure that you have successfully [obtained a push token](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/push-get-token).

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/_03MzIeUR86jZKgvgeTjvg/en-us_image_0000002800270538.png?HW-CC-KV=V1&HW-CC-Date=20261205T130504Z&HW-CC-Expire=31536000000&HW-CC-Sign=247A4B2722F8C94A426AB2D664D6572FFD3B8471D5376312BFE700F6ED13C755)

The main service process on the Push Kit server is as follows:

1. The app server sends a request to the Push Kit server for [pushing a scenario-specific message](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/push-scenes-send). Then the app server receives a response from the Push Kit server.
2. The Push Kit server delivers the scenario-specific message to the device where the app is installed, and the Push Kit client returns the response status to the Push Kit server.
3. The Push Kit server sends a message receipt to the app server. You can complete operations in [(Optional) Developing the Message Receipt](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/push-msg-receipt), so your server can receive the returned status after the Push Kit server delivers the message to the device side. If the message receipt function is not enabled, message delivery will not be affected.
