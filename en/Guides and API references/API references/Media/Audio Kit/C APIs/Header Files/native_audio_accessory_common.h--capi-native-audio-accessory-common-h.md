---
title: "native_audio_accessory_common.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-accessory-common-h
fileName: capi-native-audio-accessory-common-h
lang: en
section: "Guides and API references > API references > Media > Audio Kit > C APIs > Header Files"
updated: "2026-12-02 11:54:19"
---
# native_audio_accessory_common.h

#### Overview

Declares the public data structures of the external audio accessory device interfaces.

Defines the public types of the audio accessory interfaces.

**File to include:** <ohaudio/native_audio_accessory_common.h>

**Library:** libohaudio.so

**System capability:** SystemCapability.Multimedia.Audio.Core

**Since:** 26.0.0

**Related module:** [OHAudio](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio)

#### Summary

#### Structs

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [OH_AudioAccessoryManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio-oh-audioaccessorymanager) | OH_AudioAccessoryManager | Declares an audio accessory manager. |
| [OH_AudioAccessory](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio-oh-audioaccessory) | OH_AudioAccessory | Declares an audio accessory. |
| [OH_AudioAccessoryInputStream](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio-oh-audioaccessoryinputstream) | OH_AudioAccessoryInputStream | Declares an audio accessory input stream. |
| [OH_AudioAccessoryInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio-oh-audioaccessoryinfo) | OH_AudioAccessoryInfo | Defines the basic information about an audio accessory. |
| [OH_AudioAccessoryNoiseReductionCapability](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio-oh-audioaccessorynoisereductioncapability) | OH_AudioAccessoryNoiseReductionCapability | Defines the noise reduction capability of an audio accessory. |
| [OH_AudioAccessoryCapabilities](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio-oh-audioaccessorycapabilities) | OH_AudioAccessoryCapabilities | Defines the capabilities of an audio accessory. |

#### Enum

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [OH_AudioAccessoryType](#oh_audioaccessorytype) | OH_AudioAccessoryType | Enumerates the audio accessory connection types. |

#### Enum Description

#### OH_AudioAccessoryType

```
enum OH_AudioAccessoryType
```

**Description**

Enumerates the connection types of an audio accessory.

**Since:** 26.0.0

| enum item | Description |
| --- | --- |
| AUDIO_ACCESSORY_TYPE_BT_SPP = 1 | Bluetooth Serial Port Profile (SPP) connection. |
