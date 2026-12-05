---
title: "OH_CloudDisk_DehydrateInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-clouddisk-oh-clouddisk-dehydrateinfo
fileName: capi-clouddisk-oh-clouddisk-dehydrateinfo
lang: en
section: "Guides and API references > API references > Application Framework > Core File Kit > C APIs > Structs"
updated: "2026-12-02 11:58:33"
---
# OH_CloudDisk_DehydrateInfo

```
typedef struct OH_CloudDisk_DehydrateInfo {...} OH_CloudDisk_DehydrateInfo
```

#### Overview

Dehydration authorization information.

**Since:** 26.0.1

**Related module**: [CloudDisk](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-clouddisk)

**Header File:** [oh_cloud_disk_manager.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-cloud-disk-manager-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [CloudDisk_PathInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-clouddisk-clouddisk-pathinfo) filePath | Relative file path within the sync root. **Since:** 26.0.1 |
| bool allow | Whether dehydration is allowed. The value true indicates that dehydration is allowed for this file; the value false indicates that dehydration is not allowed, and the application should skip the dehydration operation for this file. **Since:** 26.0.1 |
