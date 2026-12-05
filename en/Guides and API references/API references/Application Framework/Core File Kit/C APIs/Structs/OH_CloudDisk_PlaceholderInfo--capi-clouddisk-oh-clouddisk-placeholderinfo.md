---
title: "OH_CloudDisk_PlaceholderInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-clouddisk-oh-clouddisk-placeholderinfo
fileName: capi-clouddisk-oh-clouddisk-placeholderinfo
lang: en
section: "Guides and API references > API references > Application Framework > Core File Kit > C APIs > Structs"
updated: "2026-12-02 11:58:16"
---
# OH_CloudDisk_PlaceholderInfo

```
typedef struct OH_CloudDisk_PlaceholderInfo {...} OH_CloudDisk_PlaceholderInfo
```

#### Overview

File metadata information used by placeholder-related operations.

**Since:** 26.0.1

**Related module**: [CloudDisk](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-clouddisk)

**Header File:** [oh_cloud_disk_manager.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-cloud-disk-manager-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint64_t logicalSize | Logical size of the placeholder file, indicating the size of its corresponding cloud file, in bytes. **Since:** 26.0.1 |
| uint64_t atimeMs | Creation time of the cloud file corresponding to the placeholder file, in milliseconds. **Since:** 26.0.1 |
| uint64_t mtimeMs | Last modification time of the cloud file corresponding to the placeholder file, in milliseconds. **Since:** 26.0.1 |
