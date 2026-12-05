---
title: "About This Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/call-introduction
fileName: call-introduction
lang: en
section: "Guides and API references > Guides > Application Services > Call Service Kit"
updated: "2026-12-02 11:48:08"
---
# About This Kit

Call Service Kit is an in-app call management service provided by HarmonyOS.

By integrating Call Service Kit, you can enable features such as one-tap answering, banner notifications, and muting and unmuting, enhancing user experience.

#### Use Cases

In-app calls include incoming and outgoing calls.

- Incoming call
  The app receives a voice or video call through the network.
  The app needs to report incoming call information to Call Service Kit, and the system will then display a notification banner to the user. The user can answer or reject the call, mute or unmute it, or hang up through the banner.
  Additionally, Call Service Kit supports lock screen notifications and multi-call notifications.
- Outgoing call
  The app initiates a voice or video call. Services for outgoing calls are similar to those for incoming calls, with the following differences:
  - When an outgoing call is made, the call capsule appears in the upper left corner of the screen since the app is in the foreground and no notification banner is needed.
  - Multiple outgoing calls cannot occur simultaneously. That is, only one outgoing call can be made at a time.
- VoIP call control from peripherals
  A user can control VoIP calls on the local device using a remote device, such as a third-party wearable. In this scenario, an app can answer or reject an incoming call, or end the current call. For details, see [VoIP Call Control from Peripherals](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/remote-voip-call-control).

#### Relationship with Other Kits

1. When the app is running in the background and an incoming call is received, [Push Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/push-kit-introduction) needs to be used to launch the app's main process before the app can report the call to Call Service Kit.
  Service process:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/B4LbaLnIQyGqaeJMrNSQXg/en-us_image_0000002828550215.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130456Z&HW-CC-Expire=31536000000&HW-CC-Sign=088277F093DABD007482177A9ECD9B06221C6B7528331D78D30CEA771275CBE9)
2. When an incoming or outgoing call is made, the app uses the other party's mobile number to privately query the corresponding enterprise service information. This functionality relies on the privacy-preserving query capability provided by [Data Protection Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/dlp-overview) to ensure the privacy and security of both the queried mobile number and the returned data.

#### Constraints

#### Supported Device Types

Sample code provided in this guide is supported only on standard systems and is not compatible with the Emulator.

| Capability | Supported Device Types |
| --- | --- |
| Incoming call | Phones, tablets, PCs/2-in-1 devices, and wearables |
| Outgoing call | Phones, tablets, PCs/2-in-1 devices, and wearables |
| VoIP call control from peripherals | Phones, tablets, PCs/2-in-1 devices, and wearables |
| Displaying enterprise contact information on the incoming or outgoing call screen | Phones, tablets, PCs/2-in-1 devices, and wearables |
| Displaying enterprise service information on the incoming or outgoing call screen | Phones, tablets, PCs/2-in-1 devices, and wearables |
| Redirecting to the unknown number and information identification page | Phones, tablets, PCs/2-in-1 devices, and wearables |

#### Number of Calls

- A maximum of three in-app incoming calls are supported at the same time.
- A maximum of one in-app outgoing call is supported at the same time.

#### Supported Countries/Regions

Call Service Kit is now available only in the Chinese mainland.

#### Relevant Kits

Since Call Service Kit relies on Push Kit, it is also necessary to refer to the [constraints for Push Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/push-kit-introduction#constraints).

#### Supported Emulators

This kit is not supported on the Emulator.
