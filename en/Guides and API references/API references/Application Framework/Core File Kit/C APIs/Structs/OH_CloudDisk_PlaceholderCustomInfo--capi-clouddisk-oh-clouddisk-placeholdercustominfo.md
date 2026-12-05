---
title: "OH_CloudDisk_PlaceholderCustomInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-clouddisk-oh-clouddisk-placeholdercustominfo
fileName: capi-clouddisk-oh-clouddisk-placeholdercustominfo
lang: en
section: "Guides and API references > API references > Application Framework > Core File Kit > C APIs > Structs"
updated: "2026-12-02 11:58:22"
---
# OH_CloudDisk_PlaceholderCustomInfo

```
typedef struct OH_CloudDisk_PlaceholderCustomInfo OH_CloudDisk_PlaceholderCustomInfo
```

#### Overview

Opaque custom information associated with a placeholder.

**Since:** 26.0.1

**Related module**: [CloudDisk](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-clouddisk)

**Header File:** [oh_cloud_disk_manager.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-cloud-disk-manager-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| size_t dataLength | Length of the custom information, in bytes. **Since:** 26.0.1 |
| const uint8_t *data | Pointer to the custom information. **Since:** 26.0.1 |
