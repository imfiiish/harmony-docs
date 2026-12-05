---
title: "Constants"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-c
fileName: arkts-apis-audio-c
lang: en
section: "Guides and API references > API references > Media > Audio Kit > ArkTS APIs > @ohos.multimedia.audio (Audio Management)"
updated: "2026-12-02 11:54:34"
---
# Constants

The initial APIs of this module are supported since API version 7. Newly added APIs will be marked with a superscript to indicate their earliest API version.

| Name | Type | Read-Only | Description |
| --- | --- | --- | --- |
| DEFAULT_VOLUME_GROUP_ID9+ | number | Yes | Default volume group ID. **System capability:** SystemCapability.Multimedia.Audio.Volume |
| DEFAULT_INTERRUPT_GROUP_ID9+ | number | Yes | Default audio interrupt group ID. **System capability:** SystemCapability.Multimedia.Audio.Interrupt |

**Example**

```
import { audio } from '@kit.AudioKit';

const defaultVolumeGroupId = audio.DEFAULT_VOLUME_GROUP_ID;
const defaultInterruptGroupId = audio.DEFAULT_INTERRUPT_GROUP_ID;
```
