---
title: "CloudDisk_PathInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-clouddisk-clouddisk-pathinfo
fileName: capi-clouddisk-clouddisk-pathinfo
lang: en
section: "Guides and API references > API references > Application Framework > Core File Kit > C APIs > Structs"
updated: "2026-12-02 11:57:49"
---
# CloudDisk_PathInfo

```
typedef struct CloudDisk_PathInfo {...} CloudDisk_PathInfo
typedef struct CloudDisk_PathInfo CloudDisk_FileIdInfo
typedef struct CloudDisk_PathInfo CloudDisk_SyncFolderPath
```

#### Overview

A struct that encapsulates the file path information.

**Since**: 21

**Related module**: [CloudDisk](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-clouddisk)

**Header file**: [oh_cloud_disk_manager.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-cloud-disk-manager-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| char *value | Pointer to the file path, which ends with '\0'. |
| size_t length | Length of the file path, excluding the '\0' character at the end. |
