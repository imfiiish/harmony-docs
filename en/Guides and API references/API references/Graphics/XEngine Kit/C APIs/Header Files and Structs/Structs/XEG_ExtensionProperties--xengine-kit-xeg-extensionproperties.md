---
title: "XEG_ExtensionProperties"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-extensionproperties
fileName: xengine-kit-xeg-extensionproperties
lang: en
section: "Guides and API references > API references > Graphics > XEngine Kit > C APIs > Header Files and Structs > Structs"
updated: "2026-12-02 11:53:49"
---
# XEG_ExtensionProperties

#### Overview

Describes the XEngine extension set obtained through the [HMS_XEG_EnumerateDeviceExtensionProperties](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_enumeratedeviceextensionproperties) API.

**Since:** 5.0.0(12)

**Related module:** [XEngine](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine)

**Header file:** [xeg_vulkan_extension.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-vulkan-extension-8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| char [extensionName](#extensionname) [[XEG_MAX_EXTENSION_NAME_SIZE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_max_extension_name_size)] | Extension name supported by XEngine. |
| uint32_t [version](#version) | Extension version supported by XEngine. |

#### Struct Member Variable Description

#### extensionName

```
char XEG_ExtensionProperties::extensionName[XEG_MAX_EXTENSION_NAME_SIZE]
```

**Description**

Extension name supported by XEngine.

#### version

```
uint32_t XEG_ExtensionProperties::version
```

**Description**

Extension version supported by XEngine.
