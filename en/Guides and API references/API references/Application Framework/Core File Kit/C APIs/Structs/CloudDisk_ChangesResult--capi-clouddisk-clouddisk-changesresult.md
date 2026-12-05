---
title: "CloudDisk_ChangesResult"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-clouddisk-clouddisk-changesresult
fileName: capi-clouddisk-clouddisk-changesresult
lang: en
section: "Guides and API references > API references > Application Framework > Core File Kit > C APIs > Structs"
updated: "2026-12-02 11:57:10"
---
# CloudDisk_ChangesResult

```
typedef struct CloudDisk_ChangesResult {...} CloudDisk_ChangesResult
```

#### Overview

A struct that encapsulates the file change result under the sync root path. It includes the next change sequence number, end flag, and an array of change data items.

**Since**: 21

**Related module**: [CloudDisk](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-clouddisk)

**Header file**: [oh_cloud_disk_manager.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-cloud-disk-manager-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint64_t nextUsn{0} | Valid start change sequence number that can be queried next time. |
| bool isEof{false} | Whether the change is the last entry in the sync root path's change history. The value **true** means it is the last one; the value **false** means it is not. |
| size_t bufferLength{0} | Number of elements in the change history array. |
| [CloudDisk_ChangeData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-clouddisk-clouddisk-changedata) changeDatas[] | Change history array. |
