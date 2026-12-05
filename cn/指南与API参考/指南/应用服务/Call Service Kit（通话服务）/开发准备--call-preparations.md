---
title: "开发准备"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/call-preparations
fileName: call-preparations
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Call Service Kit（通话服务）"
updated: "2026-11-30 07:06:29"
---
# 开发准备

在开通应用内通话服务之前，请先参考“[应用开发准备](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/application-dev-overview)”完成基本准备工作，再继续进行以下开发活动。

#### 开通Push Kit（推送服务）

如[与相关Kit的关系](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/call-introduction#与相关kit的关系)所述，开发者在开通Call Service Kit之前，需要开通Push Kit（推送服务），开通方法详见[开通推送服务](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/push-config-setting)。

#### 申请权限

开发者需要根据实际场景申请对应权限，具体申请方式请参见[声明权限](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/declare-permissions)。

| 权限 | 使用场景 | 备注 |
| --- | --- | --- |
| [ohos.permission.MICROPHONE](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/permissions-for-all-user#ohospermissionmicrophone) | 用于在语音通话中，使用麦克风。 | 必须申请。 |
| [ohos.permission.CAMERA](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/permissions-for-all-user#ohospermissioncamera) | 用于在视频通话中，使用相机。 | 如果应用支持视频通话业务，则需要申请。 |
| [ohos.permission.MANAGE_CALL_FOR_DEVICES](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/restricted-permissions#ohospermissionmanage_call_for_devices) | 用于在远端设备上控制本设备的VoIP通话，如接听、拒接来电，挂断通话。 | 如果使用[外设VoIP通话控制](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/remote-voip-call-control)能力，则需要申请。 |

#### 示例代码

该指南涉及到的示例代码均为片段，全量示例代码请参考：[Samplecode](https://gitcode.com/harmonyos_samples/callkit-samplecode-voipdemo-arkts)。
