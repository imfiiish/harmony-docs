---
title: "@ohos.customization.customConfig (Custom Configurations)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-customization-customconfig
fileName: js-apis-customization-customconfig
lang: en
section: "Guides and API references > API references > System > Basic Functions > Basic Services Kit > ArkTS APIs > Others"
updated: "2026-12-02 12:02:23"
---
# @ohos.customization.customConfig (Custom Configurations)

This module provides APIs for applications to obtain custom configurations, such as channel IDs.

The initial APIs of this module are supported since API version 12. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### Modules to Import

```
import { customConfig } from '@kit.BasicServicesKit';
```

#### customConfig.getChannelId

getChannelId(): string

Obtains a pre-installed channel ID of this application.

**Atomic service API**: This API can be used in atomic services since API version 13.

**System capability:** SystemCapability.Customization.CustomConfig

**Return value**

| Type | Description |
| --- | --- |
| string | Channel ID obtained. |

**Example**

```
import { customConfig } from '@kit.BasicServicesKit';

let channelId: string = customConfig.getChannelId();
console.info('app channelId is ' + channelId);
```
