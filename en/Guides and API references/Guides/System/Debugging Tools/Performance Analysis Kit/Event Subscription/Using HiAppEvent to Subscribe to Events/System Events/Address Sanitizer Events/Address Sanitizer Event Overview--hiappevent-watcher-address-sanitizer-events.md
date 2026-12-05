---
title: "Address Sanitizer Event Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-address-sanitizer-events
fileName: hiappevent-watcher-address-sanitizer-events
lang: en
section: "Guides and API references > Guides > System > Debugging Tools > Performance Analysis Kit > Event Subscription > Using HiAppEvent to Subscribe to Events > System Events > Address Sanitizer Events"
updated: "2026-12-02 11:53:33"
---
# Address Sanitizer Event Overview

#### Overview

An address sanitizer event indicates that an invalid address has been accessed, causing the application to behave abnormally. In most cases, the application crashes.

You can subscribe to address sanitizer events through the HiAppEvent APIs. Both ArkTS and C/C++ APIs are available. Choose the one that fits your scenario.

- [Subscribing to Address Sanitizer Events (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-address-sanitizer-events-arkts)
- [Subscribing to Address Sanitizer Events (C/C++)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-address-sanitizer-events-ndk)

Address sanitizer events can be subscribed to through HiAppEvent in [application clones](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/app-clone). Since API version 22, this capability is also supported in [input method applications](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/inputmethod-application-guide). It is not supported in atomic services.

#### Detection Principles

For details, see [Address Sanitizer Detection](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/address-sanitizer-guidelines).

#### Page Switch Log Custom Parameters

Since **API version 24**, page switch log configuration is supported. When an address sanitizer fault occurs in an application, the system can collect and report page switch logs to help you locate the issue.

#### configEventPolicy

| API | Description |
| --- | --- |
| [configEventPolicy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-hiviewdfx-hiappevent#hiappeventconfigeventpolicy22) (policy: EventPolicy): Promise<void> | Sets the policy parameters for address sanitizer events and enables page switch log collection for address sanitizer events. |

#### Parameters of configEventPolicy

You can enable page switch log collection for address sanitizer events by setting parameters in [EventPolicy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-hiviewdfx-hiappevent#eventpolicy22).

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| addressSanitizerPolicy | [AddressSanitizerPolicy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-hiviewdfx-hiappevent#addresssanitizerpolicy24) | No | Yes | Configuration policy for address sanitizer events. |

Example:

```
import { hilog, hiAppEvent } from '@kit.PerformanceAnalysisKit';
import { BusinessError } from '@kit.BasicServicesKit';

let policy: hiAppEvent.EventPolicy = {
    "addressSanitizerPolicy": {
        "pageSwitchLogEnable": true // Enable page switch logs.
    }
};
hiAppEvent.configEventPolicy(policy).then(() => {
    hilog.info(0x0000, 'hiAppEvent', `Set addressSanitizer config policy successfully.`);
}).catch((err: BusinessError) => {
    hilog.error(0x0000, 'hiAppEvent', `Failed to set addressSanitizer config policy. code: ${err.code}, message: ${err.message}`);
});
```

#### Event Fields

#### params

The **params** field in address sanitizer event information is described as follows:

| Name | Type | Description |
| --- | --- | --- |
| time | number | Time when the event is triggered, in ms. |
| bundle_version | string | Application version. |
| bundle_name | string | Application name. |
| pid | number | Process ID of the application. |
| uid | number | User ID of the application. |
| type | string | Address out-of-bounds error type. For details about the value range, see [type](#type). |
| external_log | string[] | Path of the fault log file. **To prevent new log files from failing to be written because the directory storage exceeds the limit (see log_over_limit), delete the log files promptly after they are processed.** |
| log_over_limit | boolean | Whether the total size of generated and existing fault log files exceeds the 5 MB upper limit. The value **true** indicates that the limit is exceeded and log writing fails; **false** indicates that the limit is not exceeded. When [minidump](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/performance-analysis-kit-terminology#minidump) is enabled, the upper limit is adjusted to 35 MB; when minidump is disabled, the upper limit is restored to 5 MB. |
| page_switch_log | string | Path of the page switch log. For details, see [Page Switch Logs](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/pageswitch-log). **NOTE**: Supported since API version 24. |

#### type

The **type** field in address sanitizer event information is described as follows:

| Value | Description |
| --- | --- |
| GWP-ASAN | Error type triggered by GWP-ASan. |
| UBSAN | Error type triggered by [UBSan](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-ubsan-detection). |
| TSAN | Error type triggered by TSan. |
| FDSAN | Since API version 20, you can subscribe to error types triggered by [fdsan](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/fdsan). |
| ARKTS_ENVSAN | Since API version 26.0.0, you can subscribe to events reported by [Ark multi-thread detection](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-ark-runtime-detection#section75786272088). |
| stack tag-mismatch | [HWASan](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-hwasan-detection) detects a stack tag mismatch, which may be caused by use after return, out-of-scope stack access, or out-of-bounds access. |
| alloc-dealloc-mismatch | The memory allocation and deallocation methods do not match. |
| allocation-size-too-big | Heap memory that is too large is allocated. |
| calloc-overflow | A memory allocation error occurs in **calloc**. |
| container-overflow | Container overflow occurs. |
| double-free | Memory is freed repeatedly. |
| dynamic-stack-buffer-overflow | Buffer access exceeds the boundary of a stack-allocated object. |
| global-buffer-overflow | Global buffer overflow occurs. |
| heap-buffer-overflow | Heap buffer overflow occurs. |
| heap-use-after-free | Released heap memory is accessed. |
| invalid-allocation-alignment | An invalid memory allocation alignment is used. |
| memcpy-param-overlap | **memcpy** does not support overlapping memory regions. |
| new-delete-type-mismatch | The deallocated memory size does not match the allocated size. |
| stack-buffer-overflow | Stack buffer overflow occurs. |
| stack-buffer-underflow | Stack buffer underflow occurs. |
| stack-use-after-return | Stack memory is used after the function returns. |
| stack-use-after-scope | Stack memory outside the valid scope is used. |
| strcat-param-overlap | An error occurs because memory is moved in overlapping buffers. |
| use-after-poison | A poisoned memory address is accessed. |
