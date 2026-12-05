---
title: "Preparations"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/call-preparations
fileName: call-preparations
lang: en
section: "Guides and API references > Guides > Application Services > Call Service Kit"
updated: "2026-12-02 11:48:11"
---
# Preparations

Before you start integration, make [necessary preparations](https://developer.huawei.com/consumer/en/doc/harmonyos-guides/application-dev-overview).

#### Enabling Push Kit

As described in [Relationship with Other Kits](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/call-introduction#relationship-with-other-kits), you need to enable Push Kit before enabling Call Service Kit. For details, please refer to [Enabling Push Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/push-config-setting).

#### Requesting Permissions

You need to request permissions according to your actual needs. For details, please refer to [Declaring Permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/declare-permissions).

| Permission | Scenario | Remarks |
| --- | --- | --- |
| [ohos.permission.MICROPHONE](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/permissions-for-all-user#ohospermissionmicrophone) | Using the microphone during a voice call. | Mandatory. |
| [ohos.permission.CAMERA](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/permissions-for-all-user#ohospermissioncamera) | Using the camera during a video call. | Requested when the app supports video calls. |
| [ohos.permission.MANAGE_CALL_FOR_DEVICES](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/restricted-permissions#ohospermissionmanage_call_for_devices) | Controlling VoIP calls on the local device from a remote device, such as answering/rejecting incoming calls and ending ongoing calls. | Requested when the capability of [VoIP call control from peripherals](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/remote-voip-call-control) is needed. |

#### Sample Code

This guide provides only code snippets. For the complete sample code, please refer to the [sample code](https://gitcode.com/harmonyos_samples/callkit-samplecode-voipdemo-arkts).
