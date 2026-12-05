---
title: "Functions"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-arkts-utils-f
fileName: arkts-apis-arkts-utils-f
lang: en
section: "Guides and API references > API references > Application Framework > ArkTS > ArkTS APIs > @arkts.utils (ArkTS Utils)"
updated: "2026-12-02 11:56:22"
---
# Functions

The initial APIs of this module are supported since API version 12. Newly added APIs will be marked with a superscript to indicate their earliest API version.

This module can be imported only to ArkTS files (with the file name extension .ets).

#### Modules to Import

```
import { ArkTSUtils } from '@kit.ArkTS';
```

#### ArkTSUtils.isSendable

isSendable(value: Object | null | undefined): boolean

Checks whether the passed-in value is of the sendable data type.

**Atomic service API**: This API can be used in atomic services since API version 12.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Utils.Lang

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | Object \| null \| undefined | Yes | Object to be checked for whether it is a Sendable data type. |

**Return value**

| Type | Description |
| --- | --- |
| boolean | Check result. The value **true** is returned if the passed-in value is of the sendable data type; otherwise, **false** is returned. |

**Example**

```
import { ArkTSUtils } from '@kit.ArkTS';

@Sendable
function sendableFunc() {
  console.info("sendableFunc");
}

if (ArkTSUtils.isSendable(sendableFunc)) {
  console.info("sendableFunc is Sendable");
} else {
  console.info("sendableFunc is not Sendable");
}
// Expected output: 'sendableFunc is Sendable'
```
