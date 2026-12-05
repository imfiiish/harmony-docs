---
title: "OH_AudioAccessoryInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio-oh-audioaccessoryinfo
fileName: capi-ohaudio-oh-audioaccessoryinfo
lang: en
section: "Guides and API references > API references > Media > Audio Kit > C APIs > Structs"
updated: "2026-12-02 11:54:34"
---
# OH_AudioAccessoryInfo

```
typedef struct {...} OH_AudioAccessoryInfo
```

#### Overview

Defines the basic information of an audio accessory.

Before passing this struct to the system, the caller must set **structSize** to sizeof(OH_AudioAccessoryInfo).

**Since:** 26.0.0

**Related module:** [OHAudio](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio)

**File to include:** [native_audio_accessory_common.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-accessory-common-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t structSize | Size of the struct, in bytes. The caller must initialize this field. The system verifies the struct size through this field. |
| const char *accessoryName | Name of the accessory (name of the external audio device), used for UX display. The system performs a deep copy of this field. |
| const char *manufacturer | Name of the manufacturer. The system performs a deep copy of this field. |
| const char *modelNumber | Model number. The system performs a deep copy of this field. |
| const char *macAddress | MAC address of the accessory. The system performs a deep copy of this field. |
| [OH_AudioAccessoryType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-accessory-common-h#oh_audioaccessorytype) type | Connection type of the accessory. |
| bool isUnidirectional | Whether the accessory is a unidirectional audio device. The value true indicates a unidirectional device, and false indicates a bidirectional device. |
