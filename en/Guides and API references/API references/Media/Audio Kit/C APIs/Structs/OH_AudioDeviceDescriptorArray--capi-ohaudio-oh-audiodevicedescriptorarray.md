---
title: "OH_AudioDeviceDescriptorArray"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio-oh-audiodevicedescriptorarray
fileName: capi-ohaudio-oh-audiodevicedescriptorarray
lang: en
section: "Guides and API references > API references > Media > Audio Kit > C APIs > Structs"
updated: "2026-12-02 11:54:19"
---
# OH_AudioDeviceDescriptorArray

```
typedef struct OH_AudioDeviceDescriptorArray {...} OH_AudioDeviceDescriptorArray
```

#### Overview

Declares the audio device descriptor array struct.

**Since**: 12

**Related module**: [OHAudio](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio)

**Header file**: [native_audio_device_base.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-device-base-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t size | Number of elements in the audio device descriptor array. |
| [OH_AudioDeviceDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio-oh-audiodevicedescriptor)** descriptors | Double pointer to the audio device descriptors in the array. |
