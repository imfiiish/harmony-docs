---
title: "Metadata"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager-metadata
fileName: js-apis-bundlemanager-metadata
lang: en
section: "Guides and API references > API references > Application Framework > Ability Kit > ArkTS APIs > Dependent Elements and Definitions > bundleManager"
updated: "2026-12-02 12:00:06"
---
# Metadata

The module defines a metadata object. An application can obtain the metadata through [bundleManager.getBundleInfoForSelf](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager#bundlemanagergetbundleinfoforself), with **GET_BUNDLE_INFO_WITH_METADATA** passed in for [bundleFlags](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager#bundleflag). This object is contained in [ApplicationInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager-applicationinfo), [HapModuleInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager-hapmoduleinfo), [AbilityInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager-abilityinfo), and [ExtensionAbilityInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager-extensionabilityinfo).

The module provides the configuration about the module, UIAbility, and ExtensionAbility. The value is of the array type. The configuration is valid only for the current module, UIAbility, or ExtensionAbility.

The initial APIs of this module are supported since API version 9. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### Modules to Import

```
import { bundleManager } from '@kit.AbilityKit';
```

#### Metadata

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.BundleManager.BundleFramework.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| name | string | No | No | Metadata name. |
| value | string | No | No | Metadata value. |
| resource | string | No | No | Metadata resource descriptor. For details, see **$profile:config_file**, which indicates the **config_file.json** file configured in the **profile** directory. |
| valueId18+ | number | Yes | Yes | ID of the metadata value. If **valueId** is not set to **0**, the current metadata value is customized, and **valueId** must be used to obtain the corresponding value from the resource manager module. If **valueId** is set to **0**, the current metadata value is a fixed string. |
