---
title: "RawFileDescriptor"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-rawfiledescriptor
fileName: js-apis-rawfiledescriptor
lang: en
section: "Guides and API references > API references > Application Framework > Localization Kit > ArkTS APIs > Globalization"
updated: "2026-12-02 11:56:21"
---
# RawFileDescriptor

This module provides the file descriptor information of the HAP package where the rawfile is located, including the file descriptor, the start offset of the rawfile, and the file length.

The initial APIs of this module are supported since API version 8. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### Import a module.

```
import { resourceManager } from '@kit.LocalizationKit'
```

#### RawFileDescriptor

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.Global.ResourceManager

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| fd | number | No | No | Pointer to the file descriptor. |
| offset | number | No | No | Start offset, which indicates the start position of the rawfile in the HAP package. The unit is Byte. |
| length | number | No | No | File length, which indicates the size of the rawfile. The unit is Byte. |
