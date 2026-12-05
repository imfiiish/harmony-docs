---
title: "ResourceManager_Configuration"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-resourcemanager-resourcemanager-configuration
fileName: capi-resourcemanager-resourcemanager-configuration
lang: en
section: "Guides and API references > API references > Application Framework > Localization Kit > C API > Structs"
updated: "2026-12-02 11:57:45"
---
# ResourceManager_Configuration

```
typedef struct ResourceManager_Configuration {...} ResourceManager_Configuration
```

#### Overview

Describes the device status.

**Since**: 12

**Related module**: [resourcemanager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-resourcemanager)

**Header file**: [resmgr_common.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-resmgr-common-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [ResourceManager_Direction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-resmgr-common-h#screendensity) direction | Screen direction. |
| char* locale | Language, script, country, or region, for example, zh_Hans_CN. |
| [ResourceManager_DeviceType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-resmgr-common-h#resourcemanager_devicetype) deviceType | Device type. |
| [ScreenDensity](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-resmgr-common-h#screendensity) screenDensity | Screen density. |
| [ResourceManager_ColorMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-resmgr-common-h#resourcemanager_direction) colorMode | Color mode. |
| uint32_t mcc | Mobile country code (MCC). |
| uint32_t mnc | Mobile network code (MNC). |
| uint32_t reserved[20] | Reserved. |
