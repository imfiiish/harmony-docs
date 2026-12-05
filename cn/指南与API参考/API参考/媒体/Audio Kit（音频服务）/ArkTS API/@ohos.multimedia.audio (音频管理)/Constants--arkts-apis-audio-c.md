---
title: "Constants"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-audio-c
fileName: arkts-apis-audio-c
lang: cn
section: "指南与API参考 > API参考 > 媒体 > Audio Kit（音频服务） > ArkTS API > @ohos.multimedia.audio (音频管理)"
updated: "2026-11-30 07:16:14"
---
# Constants

本模块首批接口从API version 7开始支持。后续版本的新增接口，采用上角标单独标记接口的起始版本。

| 名称 | 类型 | 只读 | 说明 |
| --- | --- | --- | --- |
| DEFAULT_VOLUME_GROUP_ID9+ | number | 是 | 默认音量组ID。 **系统能力：** SystemCapability.Multimedia.Audio.Volume |
| DEFAULT_INTERRUPT_GROUP_ID9+ | number | 是 | 默认音频中断组ID。 **系统能力：** SystemCapability.Multimedia.Audio.Interrupt |

**示例：**

```
import { audio } from '@kit.AudioKit';

const defaultVolumeGroupId = audio.DEFAULT_VOLUME_GROUP_ID;
const defaultInterruptGroupId = audio.DEFAULT_INTERRUPT_GROUP_ID;
```
