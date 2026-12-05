---
title: "Checking Whether NearLink Is Supported"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/nearlink-issupported
fileName: nearlink-issupported
lang: en
section: "Guides and API references > Guides > System > Network > NearLink Kit"
updated: "2026-12-02 11:52:45"
---
# Checking Whether NearLink Is Supported

#### Use Cases

Since version 6.1.0(23), the capability of checking whether NearLink is supported has been added. Not all devices support NearLink. Before using NearLink-related functions, you can proactively check whether the current device supports NearLink.

#### API Description

Provides a method for checking whether the current device supports NearLink.

| API | Description |
| --- | --- |
| [isNearLinkSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/nearlink-manager#isnearlinksupported)(): boolean | Proactively checks whether the current device supports NearLink. |

#### Development Procedure

You can check whether the current device supports NearLink by going to Settings > Multi-Device Collaboration > NearLink (or Settings > NearLink and Bluetooth > NearLink for different products or system versions).

If you call NearLink-related APIs on a device that does not support NearLink, the error code [801](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal#section801-api-not-supported) may be returned.

1. Import required modules.
  ```
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { manager } from '@kit.NearLinkKit';
  ```
2. Initiate a query to check whether the current device supports NearLink.
  ```
  try {
    let supported: boolean = manager.isNearLinkSupported();
    // ...
    if (supported) {
      hilog.info(this.domainId, this.logTag, `NearLink is supported on this device.`);
      // ...
    } else {
      hilog.info(this.domainId, this.logTag, `NearLink is not supported on this device.`);
      // ...
    }
  } catch (err) {
    hilog.error(this.domainId, this.logTag,
      `errCode: ${(err as BusinessError).code}, errMessage: ${(err as BusinessError).message}`);
  }
  ```
