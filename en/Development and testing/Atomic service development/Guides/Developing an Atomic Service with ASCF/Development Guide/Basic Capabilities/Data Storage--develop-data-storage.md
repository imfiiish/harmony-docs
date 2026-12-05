---
title: "Data Storage"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/develop-data-storage
fileName: develop-data-storage
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ASCF > Development Guide > Basic Capabilities"
updated: "2026-11-19 02:50:14"
---
# Data Storage

Each atomic service can have its own local cache. You can read, write, and clear a local cache through the following APIs.

| API | Description |
| --- | --- |
| [has.setStorage](https://developer.huawei.com/consumer/en/doc/atomic-references/apis-data-storage#hassetstorage) | Stores data in the specified key in the local cache. |
| [has.setStorageSync](https://developer.huawei.com/consumer/en/doc/atomic-references/apis-data-storage#hassetstoragesync) | Synchronous version of **has.setStorage**. |
| [has.getStorage](https://developer.huawei.com/consumer/en/doc/atomic-references/apis-data-storage#hasgetstorage) | Obtains the cache of the specified key. |
| [has.getStorageSync](https://developer.huawei.com/consumer/en/doc/atomic-references/apis-data-storage#hasgetstoragesync) | Synchronous version of **has.getStorage**. |
| [has.clearStorage](https://developer.huawei.com/consumer/en/doc/atomic-references/apis-data-storage#hasclearstorage) | Clears the local cache. |
| [has.clearStorageSync](https://developer.huawei.com/consumer/en/doc/atomic-references/apis-data-storage#hasclearstoragesync) | Synchronous version of **has.clearStorage**. |
| [has.removeStorage](https://developer.huawei.com/consumer/en/doc/atomic-references/apis-data-storage#hasremovestorage) | Removes the cache of the specified key. |
| [has.removeStorageSync](https://developer.huawei.com/consumer/en/doc/atomic-references/apis-data-storage#hasremovestoragesync) | Synchronous version of **has.removeStorage**. |
| [has.getStorageInfo](https://developer.huawei.com/consumer/en/doc/atomic-references/apis-data-storage#hasgetstorageinfo) | Obtains cache information. |
| [has.getStorageInfoSync](https://developer.huawei.com/consumer/en/doc/atomic-references/apis-data-storage#hasgetstorageinfosync) | Synchronous version of **has.getStorageInfo**. |

**Example:**

```
has.setStorageSync('key1', 'test-data');
let res = has.getStorageSync('key1');
console.info(`res = ${res}`);
```

#### Isolation Policy

Each user is allocated 10 MB of storage capacity for the same atomic service.

Storage is isolated by user, meaning that on the same device, user A cannot read data of user B. Atomic services are also mutually isolated, preventing cross-service data read and write.

#### Cleanup Policy

The timing for clearing the local cache is the same as that for clearing an installation package. The local cache is cleared only when the installation package is cleared.
