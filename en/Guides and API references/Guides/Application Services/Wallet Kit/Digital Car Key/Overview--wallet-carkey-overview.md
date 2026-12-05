---
title: "Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/wallet-carkey-overview
fileName: wallet-carkey-overview
lang: en
section: "Guides and API references > Guides > Application Services > Wallet Kit > Digital Car Key"
updated: "2026-12-02 11:48:37"
---
# Overview

Wallet Kit provides the digital car key capability by simulating physical keys through Huawei's "chip-device-cloud" technology. These digital car keys offer enhanced security and comply with the standards of the Intelligent Car Connectivity Industry Ecosystem Alliance (ICCE).

With this capability integrated, a user's device that is connected with a car through Bluetooth or NFC can be used as a key to unlock and start the car. Security of the service is ensured by SE and TEE.

Currently, this kit is available only in the Chinese mainland.

#### Architecture

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e/v3/lclH2FV8Rkm4X49DROn0BA/en-us_image_0000002800270610.png?HW-CC-KV=V1&HW-CC-Date=20261205T130506Z&HW-CC-Expire=31536000000&HW-CC-Sign=4DCBF6EF364695AC4664E61BBFADD2BD00B65FC45493A708CE6006E568636576)

#### Roles Involved

| Role | Description |
| --- | --- |
| DK | Digital key |
| Car key applet | Huawei provides a secure channel for automotive manufacturers to write the key and unique data to an applet instance. |
| BLE | Bluetooth Low Energy |
| NFC | Near Field Communication |

#### Typical Service Interaction

When a user applies to enable a digital key in the car owner app on the phone:

The DK management service sends the key card information to HUAWEI Wallet through the HUAWEI Wallet server and writes the information to the car key applet instance of the mobile security chipset.

The car communicates with the mobile device in either of the following modes:

- Through the NFC module (usually located in the driver-side rearview mirror or B-pillar): The car communicates with the mobile security chipset through the NFC channel.
- Through the BLE module: The car communicates with the mobile security chipset through HUAWEI Wallet using Bluetooth.
